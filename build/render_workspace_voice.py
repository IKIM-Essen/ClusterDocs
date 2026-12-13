#!/usr/bin/env python3
"""Render only changed workspace narration with local, pinned Kokoro assets.

No assets are downloaded. The canonical scene manifest is read, never modified.
See WORKSPACE-VOICE.md for dependencies, provenance and legacy cache adoption.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import importlib.metadata
import json
import math
import os
from pathlib import Path
import platform
import re
import sys
import tempfile
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCENES = ROOT / "media/current-workspace/scenes.json"
CACHE_SCHEMA = "rcc.workspace-voice-cache.v1"
PROVENANCE_SCHEMA = "rcc.workspace-voice.v1"
INTRA_THREADS = 4
INTER_THREADS = 1
MODEL = {
    "file": "kokoro-v1.0.onnx",
    "url": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx",
    "bytes": 325505369,
    "sha256": "beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a",
}
VOICES = {
    "file": "voices-v1.0.bin",
    "url": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin",
    "bytes": 28214398,
    "sha256": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
}
PRONUNCIATIONS = {
    "RCC": "R C C", "SSH": "S S H", "VS Code": "V S Code", "T3": "T three",
    "RStudio": "R Studio", "macOS": "mac O S", "JSON": "J S O N", "GLM": "G L M",
    "CPU": "C P U", "GPU": "G P U",
}
PACKAGES = ("kokoro-onnx", "onnxruntime", "soundfile", "numpy", "phonemizer", "espeakng-loader")
FILENAME = re.compile(r"[a-z0-9][a-z0-9._-]{0,150}\.wav\Z")


class VoiceError(ValueError):
    pass


def encoded(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest_file(path: Path) -> str:
    if path.is_symlink() or not path.is_file():
        raise VoiceError(f"Expected an ordinary local file: {path}")
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def verify_asset(path: Path, expected: dict[str, Any]) -> None:
    observed = digest_file(path)
    if observed != expected["sha256"] or path.stat().st_size != expected["bytes"]:
        raise VoiceError(f"{expected['file']} SHA-256/size mismatch; expected {expected['sha256']}, observed {observed}. No output was written.")


def read_json(path: Path, *, include_hash: bool = False) -> Any:
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 8 * 1024 * 1024:
        raise VoiceError(f"Expected a bounded ordinary JSON file: {path}")
    try:
        raw = path.read_bytes()
        value = json.loads(raw.decode("utf-8"))
        return (value, digest_bytes(raw)) if include_hash else value
    except (ValueError, UnicodeError) as exc:
        raise VoiceError(f"Invalid JSON: {path}") from exc


def scene_list(manifest: Any) -> list[dict[str, Any]]:
    if not isinstance(manifest, dict) or manifest.get("schema") != "rcc.learning-video.v1":
        raise VoiceError("Expected the canonical rcc.learning-video.v1 scene manifest")
    lessons = manifest.get("lessons")
    if not isinstance(lessons, list) or not lessons:
        raise VoiceError("The manifest has no lessons")
    scenes = []
    filenames = set()
    scene_ids = set()
    for lesson in lessons:
        if not isinstance(lesson, dict) or not isinstance(lesson.get("id"), str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,100}", lesson["id"]):
            raise VoiceError("Invalid lesson identifier")
        if not isinstance(lesson.get("scenes"), list) or not lesson["scenes"]:
            raise VoiceError("A lesson has no scenes")
        for scene in lesson["scenes"]:
            if not isinstance(scene, dict):
                raise VoiceError("Invalid scene record")
            filename, number, narration = scene.get("audio_file"), scene.get("number"), scene.get("narration")
            if not isinstance(filename, str) or not FILENAME.fullmatch(filename) or filename in filenames:
                raise VoiceError("Scene audio_file must be a unique plain WAV filename")
            if type(number) is not int or number < 1 or (lesson["id"], number) in scene_ids:
                raise VoiceError("Scene numbers must be positive and unique within each lesson")
            if not isinstance(narration, str) or not narration.strip() or len(narration) > 20000 or "\x00" in narration:
                raise VoiceError("Scene narration must be nonempty bounded text")
            filenames.add(filename)
            scene_ids.add((lesson["id"], number))
            spoken = narration
            for source, replacement in PRONUNCIATIONS.items():
                spoken = re.sub(r"\b" + re.escape(source) + r"\b", replacement, spoken)
            scenes.append({"lesson": lesson["id"], "scene": number, "file": filename,
                           "narration": narration, "spoken": spoken,
                           "script_sha256": digest_bytes(narration.encode("utf-8")),
                           "spoken_sha256": digest_bytes(spoken.encode("utf-8"))})
    return scenes


def runtime_versions() -> dict[str, str]:
    versions = {}
    for name in PACKAGES:
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError as exc:
            raise VoiceError(f"Missing local dependency {name}; see build/WORKSPACE-VOICE.md. Nothing will be downloaded.") from exc
    return versions


def settings(args: argparse.Namespace, versions: dict[str, str]) -> dict[str, Any]:
    if os.environ.get("PHONEMIZER_ESPEAK_LIBRARY"):
        raise VoiceError("Use the packaged eSpeak NG runtime for this reproducible renderer; PHONEMIZER_ESPEAK_LIBRARY is set")
    import soundfile as sf
    import espeakng_loader

    return {"engine": "kokoro-onnx", "versions": versions, "libsndfile": sf.__libsndfile_version__,
            "espeak_library_sha256": digest_file(Path(espeakng_loader.get_library_path())),
            "renderer_sha256": digest_file(Path(__file__)),
            "voice": args.voice, "language": args.language, "speed": args.speed,
            "provider": "CPUExecutionProvider", "intra_op_num_threads": INTRA_THREADS,
            "inter_op_num_threads": INTER_THREADS, "sample_format": "PCM_24", "sample_rate": 24000,
            "model_sha256": MODEL["sha256"], "voices_sha256": VOICES["sha256"],
            "pronunciation_expansions": PRONUNCIATIONS,
            "python": platform.python_version(), "platform": platform.system(), "machine": platform.machine()}


def input_digest(scene: dict[str, Any], config: dict[str, Any]) -> str:
    return digest_bytes(encoded({"renderer": config, "script_sha256": scene["script_sha256"],
                                 "spoken_sha256": scene["spoken_sha256"]}))


def legacy_matches(provenance: Any, config: dict[str, Any]) -> bool:
    if not isinstance(provenance, dict) or provenance.get("schema") == PROVENANCE_SCHEMA:
        return False
    pairs = {"engine": "kokoro-onnx", "version": config["versions"]["kokoro-onnx"],
             "onnxruntime": config["versions"]["onnxruntime"], "voice": config["voice"],
             "language": config["language"], "speed": config["speed"],
             "sample_format": "PCM_24", "pronunciation_expansions": PRONUNCIATIONS}
    if any(provenance.get(key) != value for key, value in pairs.items()):
        return False
    models = provenance.get("models")
    if not isinstance(models, list) or len(models) != 2 or not all(isinstance(item, dict) for item in models):
        return False
    return {(item.get("file"), item.get("sha256"), item.get("bytes")) for item in models} == {
        (item["file"], item["sha256"], item["bytes"]) for item in (MODEL, VOICES)}


def cache_key(inputs: str, audio_hash: str) -> str:
    return digest_bytes(encoded({"input_sha256": inputs, "audio_sha256": audio_hash}))


def cached_record(output: Path, scene: dict[str, Any], config: dict[str, Any],
                  legacy_records: dict[str, dict[str, Any]]) -> tuple[dict[str, Any] | None, str]:
    path = output / scene["file"]
    cache_path = output / "cache" / (scene["file"] + ".json")
    inputs = input_digest(scene, config)
    if not path.exists():
        return None, "audio-missing"
    if path.is_symlink():
        raise VoiceError(f"Refusing a linked output WAV: {path}")
    record = read_json(cache_path) if cache_path.exists() else legacy_records.get(scene["file"])
    if not isinstance(record, dict):
        return None, "cache-missing"
    for key in ("lesson", "scene", "file", "script_sha256"):
        if record.get(key) != scene[key]:
            return None, "scene-content-changed"
    if record.get("sample_rate") != 24000 or not isinstance(record.get("seconds"), (int, float)) or not 0 < record["seconds"] < 3600:
        return None, "invalid-audio-metadata"
    actual = digest_file(path)
    if record.get("sha256") != actual:
        return None, "audio-hash-changed"
    if record.get("schema") == CACHE_SCHEMA:
        if record.get("input_sha256") != inputs or record.get("cache_key_sha256") != cache_key(inputs, actual):
            return None, "renderer-inputs-changed"
        if record.get("spoken_sha256") != scene["spoken_sha256"]:
            return None, "spoken-text-changed"
        return record, "cached"
    if scene["file"] not in legacy_records:
        return None, "legacy-adoption-not-enabled"
    migrated = dict(record, schema=CACHE_SCHEMA, input_sha256=inputs,
                    cache_key_sha256=cache_key(inputs, actual), spoken_sha256=scene["spoken_sha256"],
                    render_origin="legacy-provenance-adoption",
                    legacy_note="Existing WAV and recorded inputs verified; the original renderer/source and complete dependency versions were not recorded.")
    return migrated, "legacy-cache-adopted"


def write_atomic(path: Path, content: bytes) -> None:
    if path.is_symlink():
        raise VoiceError(f"Refusing a linked output: {path}")
    descriptor, temporary = tempfile.mkstemp(prefix=".workspace-voice-", dir=path.parent)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


@contextmanager
def render_lock(output: Path):
    output.mkdir(parents=True, exist_ok=True)
    for name in ("scripts", "cache"):
        path = output / name
        if path.is_symlink():
            raise VoiceError(f"Refusing a linked output directory: {path}")
        path.mkdir(exist_ok=True)
    lock = output / ".render-workspace-voice.lock"
    try:
        descriptor = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise VoiceError("Another voice renderer is active; inspect the lock before retrying an interrupted run") from exc
    try:
        os.close(descriptor)
        yield
    finally:
        lock.unlink()


def make_model(args: argparse.Namespace):
    # Imports and the inference session are delayed until a segment needs audio.
    import onnxruntime as rt
    from kokoro_onnx import Kokoro
    import espeakng_loader
    import ctypes

    # Fail before Kokoro's system-library fallback can silently change speech.
    ctypes.CDLL(espeakng_loader.get_library_path())
    if not Path(espeakng_loader.get_data_path()).is_dir():
        raise VoiceError("The packaged eSpeak NG data is unavailable")
    options = rt.SessionOptions()
    options.intra_op_num_threads = INTRA_THREADS
    options.inter_op_num_threads = INTER_THREADS
    session = rt.InferenceSession(str(args.model), sess_options=options, providers=["CPUExecutionProvider"])
    model = Kokoro.from_session(session, str(args.voices))
    if args.voice not in model.get_voices():
        raise VoiceError(f"Voice {args.voice} is not present in the pinned voice file")
    return model


def render_scene(model: Any, scene: dict[str, Any], config: dict[str, Any], output: Path) -> dict[str, Any]:
    import numpy as np
    import soundfile as sf

    start = time.monotonic()
    samples, sample_rate = model.create(scene["spoken"], voice=config["voice"], speed=config["speed"], lang=config["language"])
    if sample_rate != 24000 or samples.ndim != 1 or not len(samples) or not np.isfinite(samples).all():
        raise VoiceError(f"Renderer returned invalid mono audio: {scene['file']}")
    peak = float(np.max(np.abs(samples)))
    if peak >= 1.0:
        raise VoiceError(f"Renderer returned clipping-risk samples for {scene['file']}; review gain before encoding")
    path = output / scene["file"]
    if path.is_symlink():
        raise VoiceError(f"Refusing a linked output WAV: {path}")
    descriptor, temporary = tempfile.mkstemp(prefix=".workspace-voice-", suffix=".wav", dir=output)
    os.close(descriptor)
    try:
        sf.write(temporary, samples, sample_rate, format="WAV", subtype="PCM_24")
        audio_hash = digest_file(Path(temporary))
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)
    inputs = input_digest(scene, config)
    return {"schema": CACHE_SCHEMA, "lesson": scene["lesson"], "scene": scene["scene"], "file": scene["file"],
            "seconds": round(len(samples) / sample_rate, 3), "sample_rate": sample_rate,
            "frames": len(samples), "sample_format": "PCM_24", "peak_before_encoding": peak,
            "render_seconds": round(time.monotonic() - start, 3), "script_sha256": scene["script_sha256"],
            "spoken_sha256": scene["spoken_sha256"], "sha256": audio_hash, "input_sha256": inputs,
            "cache_key_sha256": cache_key(inputs, audio_hash), "render_origin": "this-renderer"}


def save_scripts(output: Path, scene: dict[str, Any], record: dict[str, Any]) -> None:
    stem = Path(scene["file"]).stem
    for kind, content in (("narration", scene["narration"]), ("spoken", scene["spoken"])):
        name = f"scripts/{stem}.{kind}.txt"
        data = content.encode("utf-8")
        path = output / name
        if not path.exists() or digest_file(path) != digest_bytes(data):
            write_atomic(path, data)
        record[kind + "_file"] = name
        record[kind + "_file_sha256"] = digest_bytes(data)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, required=True, help="Local pinned kokoro-v1.0.onnx")
    parser.add_argument("--voices", type=Path, required=True, help="Local pinned voices-v1.0.bin")
    parser.add_argument("--output", type=Path, required=True, help="Local WAV/cache/provenance directory")
    parser.add_argument("--scenes", type=Path, default=DEFAULT_SCENES)
    parser.add_argument("--voice", default="bm_george")
    parser.add_argument("--language", default="en-gb", choices=("en-gb", "en-us"))
    parser.add_argument("--speed", type=float, default=1.02)
    parser.add_argument("--check", action="store_true", help="Validate and report changed scenes without writing or rendering")
    parser.add_argument("--adopt-legacy-cache", action="store_true", help="Reuse verified temporary-script WAVs once; record their incomplete historical provenance")
    args = parser.parse_args(argv)
    try:
        if not math.isfinite(args.speed) or not 0.5 <= args.speed <= 2.0:
            raise VoiceError("Speed must be between 0.5 and 2.0")
        if not re.fullmatch(r"[a-z]{2}_[a-z0-9_]{1,60}", args.voice):
            raise VoiceError("Invalid voice identifier")
        # Pins are checked before dependencies, cache, output directories or inference.
        verify_asset(args.model, MODEL)
        verify_asset(args.voices, VOICES)
        manifest, manifest_hash = read_json(args.scenes, include_hash=True)
        scenes = scene_list(manifest)
        versions = runtime_versions()
        config = settings(args, versions)
        output = args.output.absolute()
        if output.is_symlink():
            raise VoiceError("Output must be an ordinary local directory")
        legacy = {}
        old_provenance = output / "voice-provenance.json"
        if args.adopt_legacy_cache and old_provenance.exists():
            previous = read_json(old_provenance)
            if legacy_matches(previous, config):
                legacy = {row["file"]: row for row in previous.get("segments", [])
                          if isinstance(row, dict) and isinstance(row.get("file"), str)}
        if args.check:
            checks = []
            for scene in scenes:
                record, reason = cached_record(output, scene, config, legacy)
                checks.append({"file": scene["file"], "action": "reuse" if record else "render", "reason": reason})
            print(json.dumps({"check_only": True, "segments": checks,
                              "render_count": sum(row["action"] == "render" for row in checks)}, indent=2))
            return 0
        with render_lock(output):
            records = []
            model = None
            rendered = 0
            for scene in scenes:
                record, reason = cached_record(output, scene, config, legacy)
                if record is None:
                    if model is None:
                        model = make_model(args)
                    record = render_scene(model, scene, config, output)
                    rendered += 1
                save_scripts(output, scene, record)
                write_atomic(output / "cache" / (scene["file"] + ".json"), encoded(record))
                records.append(record)
                print(json.dumps({"file": scene["file"], "action": "rendered" if reason not in {"cached", "legacy-cache-adopted"} else "reused",
                                  "reason": reason, "sha256": record["sha256"]}), flush=True)
            # Always publish the complete index, including every reused segment.
            if digest_file(args.scenes) != manifest_hash:
                raise VoiceError("Scene manifest changed during rendering; complete indexes were not published. Rerun against the current source.")
            index = encoded(records)
            provenance = {"schema": PROVENANCE_SCHEMA, "engine": "kokoro-onnx",
                          "version": versions["kokoro-onnx"], "onnxruntime": versions["onnxruntime"],
                          "voice": args.voice, "language": args.language, "speed": args.speed,
                          "sample_format": "PCM_24", "source_manifest_sha256": manifest_hash,
                          "models": [MODEL, VOICES], "pronunciation_expansions": PRONUNCIATIONS,
                          "renderer": config, "segments_index_sha256": digest_bytes(index), "segments": records,
                          "state": "neural narration preview; baseline comparison and human approval pending"}
            write_atomic(output / "segments.json", index)
            write_atomic(output / "voice-provenance.json", encoded(provenance))
        print(json.dumps({"complete": True, "segments": len(records), "rendered": rendered,
                          "reused": len(records) - rendered, "total_seconds": round(sum(row["seconds"] for row in records), 3)}), flush=True)
        return 0
    except (VoiceError, OSError, ImportError, RuntimeError) as exc:
        print(f"Workspace voice: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
