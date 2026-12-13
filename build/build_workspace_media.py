#!/usr/bin/env python3
"""Build review-only RCC videos from illustrations or local docs captures.

No live RCC application, private site configuration, or external TTS service is
contacted. Existing production-media release gates remain unchanged. Supply
one consented, reviewed narration WAV per scene, or explicitly request a
silent visual preview. The established macOS Daniel backend is also available.
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import html
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "media/current-workspace/scenes.json"
BASE_FILTER = (
    "highpass=f=75,lowpass=f=10500,"
    "deesser=i=0.22:m=0.45:f=0.5,"
    "acompressor=threshold=0.10:ratio=2.2:attack=18:release=180:makeup=1.5"
)


def command(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, check=True, text=True, capture_output=True)


def probe(path: Path) -> dict:
    return json.loads(command([
        "ffprobe", "-v", "error", "-show_format", "-show_streams",
        "-of", "json", str(path),
    ]).stdout)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def timecode(seconds: float, separator: str = ".") -> str:
    milliseconds = round(seconds * 1000)
    hours, milliseconds = divmod(milliseconds, 3600000)
    minutes, milliseconds = divmod(milliseconds, 60000)
    seconds, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02}{separator}{milliseconds:03}"


def script_scenes(path: Path) -> list[tuple[str, str]]:
    text = path.read_text()
    headings = list(re.finditer(r"^## Scene \d+: (.+)$", text, re.M))
    return [(
        match.group(1),
        " ".join(text[match.end():headings[i + 1].start() if i + 1 < len(headings) else len(text)].split()),
    ) for i, match in enumerate(headings)]


def validate_scripts(manifest: dict) -> None:
    for lesson in manifest["lessons"]:
        expected = script_scenes(ROOT / lesson["script"])
        actual = [(s["title"], s["narration"]) for s in lesson["scenes"]]
        if expected != actual:
            raise SystemExit(f"Narration and scene manifest differ: {lesson['id']}")


def validate_audio(manifest: dict, audio_dir: Path, provenance_path: Path) -> None:
    provenance = json.loads(provenance_path.read_text())
    records = {row["file"]: row for row in provenance.get("segments", [])}
    for lesson in manifest["lessons"]:
        for scene in lesson["scenes"]:
            record = records.get(scene["audio_file"])
            expected = hashlib.sha256(scene["narration"].encode()).hexdigest()
            if not record or record.get("script_sha256") != expected:
                raise SystemExit(f"Missing or stale voice provenance: {scene['audio_file']}")
            path = audio_dir / scene["audio_file"]
            if not path.is_file() or digest(path) != record.get("sha256"):
                raise SystemExit(f"Narration file does not match provenance: {scene['audio_file']}")


def write_transcripts(manifest: dict) -> None:
    text = """# Video updates and transcripts

The new short lessons cover the research workspace, macOS and Windows client
setup, reproducible analysis, and coding clients. The complete scripts are
available below while recordings are reviewed. The review bundle contains
illustrated narration previews using the documentation's Research Workspace
palette. They are teaching diagrams and command examples, not application
screenshots or evidence of deployed RCC interfaces.

## Recording and publication status

| Material | Current status | What you can use now |
|---|---|---|
| Four new short lessons | Review candidates; voice, captions and content require listening and viewing approval | Written lessons and complete transcripts below |
| Existing Classes 1–17 | Seventeen baseline recordings prepared; the previous media destination needs replacement and verification | Written class pages, exercises and captions |
| Class 15 storage video | Narration changed after the earlier recording; rerender required | Current written storage lesson |
| Class 18 coding agents | Written and illustrated lesson available; no released class recording | The complete written lesson and exercise |

The published site keeps video players disabled until the media location is
verified. A silent visual preview, if provided, is labelled as silent. A
candidate with a new synthetic narrator is labelled for voice review. Neither
label represents acceptance against the established narration baseline.

The existing baseline uses the British English Daniel voice, pronunciation
editing, noise-band cleanup, de-essing, compression and loudness processing.
New recordings must retain clear speech, readable commands, accurate captions
and the same scientific teaching outcomes. Technical measurements support a
listening review; they do not replace one.

Start with the [short written lessons](current-workspace.md), the
[client setup guide](../getting-started/client-setup.md), or the
[remote classes and tutorials](remote-classes.md). The
[eighteen-class course](../course/index.md) remains the detailed reference.

## Complete transcripts

"""
    for lesson in manifest["lessons"]:
        text += f"### {lesson['title']}\n\n"
        for scene in lesson["scenes"]:
            text += f"**{scene['number']}. {scene['title']}**\n\n{scene['narration']}\n\n"
    (ROOT / "docs/learning/videos.md").write_text(text)


def caption_files(lesson: dict, durations: list[float], output: Path) -> None:
    vtt = ["WEBVTT", ""]
    srt = []
    elapsed = 0.0
    index = 0
    for scene, seconds in zip(lesson["scenes"], durations):
        # Word-weighted draft alignment, explicitly awaiting listening review.
        chunks = []
        for sentence in re.split(r"(?<=[.!?])\s+", scene["narration"]):
            words = sentence.split()
            chunks.extend(" ".join(words[i:i + 14]) for i in range(0, len(words), 14))
        total = sum(len(chunk.split()) for chunk in chunks)
        local = elapsed
        for chunk in chunks:
            end = local + seconds * len(chunk.split()) / total
            index += 1
            vtt += [str(index), f"{timecode(local)} --> {timecode(end)}", html.escape(chunk), ""]
            srt += [str(index), f"{timecode(local, ',')} --> {timecode(end, ',')}", chunk, ""]
            local = end
        elapsed += seconds
    (output / (lesson["id"] + ".vtt")).write_text("\n".join(vtt))
    (output / (lesson["id"] + ".srt")).write_text("\n".join(srt))


async def capture_scene(browser, site: Path, scene: dict, destination: Path,
                        silent: bool) -> tuple[Path, Path]:
    destination.mkdir(parents=True, exist_ok=True)
    context = await browser.new_context(
        viewport={"width": 1600, "height": 900}, device_scale_factor=1,
        record_video_dir=str(destination),
        record_video_size={"width": 1600, "height": 900},
        reduced_motion="reduce",
    )
    page = await context.new_page()
    await page.goto((site / scene["page"]).as_uri(), wait_until="domcontentloaded")
    await page.evaluate("document.fonts.ready")
    await page.add_style_tag(content="html{scroll-behavior:auto!important}")
    if scene["heading_id"]:
        heading = page.locator("#" + scene["heading_id"])
        if await heading.count() != 1:
            raise RuntimeError(f"Missing or ambiguous source heading: {scene['heading_id']}")
        await heading.evaluate("el => window.scrollTo(0, window.scrollY + el.getBoundingClientRect().top - 125)")
    label = "SILENT VISUAL PREVIEW · NARRATION PENDING" if silent else "SOURCE PREVIEW · NARRATOR FOR REVIEW"
    await page.evaluate("""({label, title}) => {
      const badge = document.createElement('div');
      badge.style.cssText = 'position:fixed;bottom:0;left:0;right:0;z-index:1000;background:#202532;color:white;padding:11px 22px;display:flex;justify-content:space-between;font:600 16px system-ui;border-top:3px solid #536dfe';
      const state = document.createElement('span'); state.textContent = label;
      const scene = document.createElement('span'); scene.textContent = title;
      badge.append(state, scene); document.body.append(badge);
    }""", {"label": label, "title": scene["title"]})
    await page.wait_for_timeout(1400)
    poster = destination / "frame.png"
    await page.screenshot(path=str(poster))
    # Actual source-page motion, followed by a stable reading frame. Each
    # finished scene holds this frame for its narration duration.
    await page.mouse.wheel(0, 100)
    await page.wait_for_timeout(1700)
    video = await page.video.path()
    await context.close()
    return Path(video), poster


def ffconcat(paths: list[Path], destination: Path) -> None:
    def quote(path: Path) -> str:
        return str(path.resolve()).replace("'", "'\\''")
    destination.write_text("\n".join(f"file '{quote(path)}'" for path in paths) + "\n")


def loudness(path: Path, *, prefilter: bool = False) -> dict:
    filters = (BASE_FILTER + "," if prefilter else "") + "loudnorm=I=-16:LRA=7:TP=-1.5:print_format=json"
    result = command(["ffmpeg", "-hide_banner", "-i", str(path), "-af", filters, "-f", "null", "-"])
    # FFmpeg may append a stream summary after the final JSON block.
    return json.JSONDecoder().raw_decode(result.stderr[result.stderr.rfind("{"):])[0]


def master_audio(paths: list[Path], work: Path) -> tuple[Path, dict]:
    listing = work / "audio.ffconcat"
    ffconcat(paths, listing)
    combined = work / "combined.wav"
    command(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
             "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(combined)])
    measured = loudness(combined, prefilter=True)
    if not math.isfinite(float(measured["input_i"])):
        raise RuntimeError("Narration is silent or has invalid loudness")
    normalization = (
        "loudnorm=I=-16:LRA=7:TP=-1.5:linear=true:"
        f"measured_I={measured['input_i']}:measured_LRA={measured['input_lra']}:"
        f"measured_TP={measured['input_tp']}:measured_thresh={measured['input_thresh']}:"
        f"offset={measured['target_offset']}"
    )
    target = work / "mastered.wav"
    command(["ffmpeg", "-y", "-i", str(combined), "-af", BASE_FILTER + "," + normalization,
             "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(target)])
    return target, measured


async def build_lesson(browser, lesson: dict, args, output: Path) -> dict:
    work = output / "work" / lesson["id"]
    work.mkdir(parents=True, exist_ok=True)
    silent = args.visual_preview
    durations, audio_paths, clips, scene_report = [], [], [], []
    for scene in lesson["scenes"]:
        audio = args.audio_dir / scene["audio_file"] if args.audio_dir else None
        if not silent:
            if not audio or not audio.is_file():
                raise RuntimeError(f"Missing narration WAV: {scene['audio_file']}")
            audio_probe = probe(audio)
            if not any(s["codec_type"] == "audio" for s in audio_probe["streams"]):
                raise RuntimeError(f"No audio stream: {audio}")
            seconds = float(audio_probe["format"]["duration"])
            if seconds < 1:
                raise RuntimeError(f"Narration is unexpectedly short: {audio}")
            audio_paths.append(audio)
        else:
            seconds = 8.0
        durations.append(seconds)
        # Quantize cumulative boundaries, not each scene independently, so
        # rounding never accumulates beyond half a 25 fps frame.
        previous_frames = round(sum(durations[:-1]) * 25)
        end_frames = round(sum(durations) * 25)
        scene_frames = end_frames - previous_frames
        if args.visual_source == "illustrated":
            from workspace_illustrations import render_illustration
            illustrations = json.loads((ROOT / "media/current-workspace/illustrations.json").read_text())
            poster = render_illustration(
                illustrations["lessons"][lesson["id"]][scene["number"] - 1],
                lesson["id"], scene, len(lesson["scenes"]),
                work / f"scene-{scene['number']:02}",
            )
            capture_args = ["-loop", "1", "-framerate", "25", "-i", str(poster)]
            visual_filter = "scale=1920:1080:flags=lanczos"
        else:
            recording, poster = await capture_scene(
                browser, args.site, scene, work / f"scene-{scene['number']:02}", silent,
            )
            capture_args = ["-ss", "1.1", "-i", str(recording)]
            visual_filter = f"scale=1920:1080:flags=lanczos,tpad=stop_mode=clone:stop_duration={seconds:.6f}"
        clip = work / f"scene-{scene['number']:02}.mp4"
        # Both routes use exact source material. Illustrated previews carry a
        # persistent label; the browser route holds a real recorded page.
        await asyncio.to_thread(command, [
            "ffmpeg", "-y", *capture_args, "-vf", visual_filter,
            "-frames:v", str(scene_frames), "-r", "25", "-an", "-c:v", "libx264",
            "-preset", "fast", "-crf", "20", "-threads", "2", "-pix_fmt", "yuv420p", str(clip),
        ])
        clips.append(clip)
        scene_report.append({
            "scene": scene["number"], "title": scene["title"],
            "page": scene["page"], "heading_id": scene["heading_id"],
            "duration_seconds": seconds, "narration_sha256": hashlib.sha256(scene["narration"].encode()).hexdigest(),
            "video_boundary_error_seconds": end_frames / 25 - sum(durations),
            "audio_sha256": digest(audio) if audio else None,
            "capture_sha256": digest(poster),
        })
        if scene["number"] == 1:
            shutil.copyfile(poster, output / (lesson["id"] + ".png"))
    listing = work / "video.ffconcat"
    ffconcat(clips, listing)
    combined_video = work / "video.mp4"
    await asyncio.to_thread(command, ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(combined_video)])
    final = output / (lesson["id"] + ".mp4")
    if silent:
        shutil.copyfile(combined_video, final)
        measured = None
    else:
        mastered, _ = await asyncio.to_thread(master_audio, audio_paths, work)
        await asyncio.to_thread(command, [
            "ffmpeg", "-y", "-i", str(combined_video), "-i", str(mastered),
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
            "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{sum(durations):.6f}",
            "-movflags", "+faststart", str(final),
        ])
        measured = await asyncio.to_thread(loudness, final)
    caption_files(lesson, durations, output)
    return {"id": lesson["id"], "title": lesson["title"], "file": final.name,
            "sha256": digest(final), "bytes": final.stat().st_size,
            "media": probe(final), "measured_final_audio": measured,
            "caption_alignment": "word-weighted draft; human timing review pending",
            "human_content_and_voice_review": "pending", "scenes": scene_report}


async def produce(args, manifest: dict) -> None:
    args.output.mkdir(parents=True, exist_ok=True)
    lessons = [l for l in manifest["lessons"] if not args.lesson or l["id"] in args.lesson]
    if args.daniel:
        from build_videos import synthesize
        if not shutil.which("say"):
            raise SystemExit("Daniel narration requires macOS say; no lower-quality fallback is used")
        args.audio_dir = args.output / "daniel-audio"
        args.audio_dir.mkdir(exist_ok=True)
        for lesson in lessons:
            for scene in lesson["scenes"]:
                synthesize(scene["narration"], args.audio_dir / scene["audio_file"], "Daniel", 172)
    if args.visual_source == "illustrated":
        records = await asyncio.gather(*(build_lesson(None, l, args, args.output) for l in lessons))
    else:
        from playwright.async_api import async_playwright
        async with async_playwright() as playwright:
            browser = await playwright.chromium.launch(executable_path=args.chromium)
            try:
                records = await asyncio.gather(*(build_lesson(browser, l, args, args.output) for l in lessons))
            finally:
                await browser.close()
    provenance = json.loads(args.voice_provenance.read_text()) if args.voice_provenance else {"voice": "Daniel" if args.daniel else None}
    report = {
        "schema": "rcc.learning-video-review.v1", "status": "review_only_not_publication",
        "visual_preview_only": args.visual_preview, "design_source": manifest["design_source"],
        "visual_source": args.visual_source,
        "scene_manifest_sha256": digest(MANIFEST), "voice_provenance": provenance,
        "source_asset_sha256": {
            str(path.relative_to(ROOT)): digest(path)
            for path in [MANIFEST, ROOT / "media/current-workspace/illustrations.json",
                         Path(__file__).resolve(), ROOT / "build/workspace_illustrations.py",
                         ROOT / "build/render_workspace_voice.py",
                         ROOT / "tools/build_site.py", ROOT / "docs/assets/research-workspace.css",
                         ROOT / "docs/index.md", ROOT / "docs/getting-started/client-setup.md"]
            + sorted((ROOT / "docs/learning").glob("*.md"))
            + sorted((ROOT / "narration/current-workspace").glob("*.md"))
        },
        "docs_base_commit": command(["git", "-C", str(ROOT), "rev-parse", "HEAD"]).stdout.strip(),
        "working_tree_diff_sha256": hashlib.sha256(command(["git", "-C", str(ROOT), "diff", "--binary"]).stdout.encode()).hexdigest(),
        "target_audio": {"integrated_lufs": -16, "true_peak_dbtp": -1.5, "sample_rate": 48000},
        "baseline_comparison": "Existing baseline MP4 unavailable here; no listening equivalence claim",
        "videos": records,
    }
    (args.output / "review-report.json").write_text(json.dumps(report, indent=2) + "\n")
    cards = []
    state = "Silent visual preview — narration pending" if args.visual_preview else "Narrated review preview — voice and content approval pending"
    visual_description = "Precise teaching illustrations; these are not application screenshots or browser footage." if args.visual_source == "illustrated" else "Recordings of the canonical documentation build."
    for record in records:
        ident = record["id"]
        cards.append(f'''<article><h2>{html.escape(record['title'])}</h2><p>{state}</p>
<video controls preload="metadata" poster="{ident}.png"><source src="{ident}.mp4" type="video/mp4"><track default kind="captions" srclang="en" label="English draft captions" src="{ident}.vtt"></video>
<p><a href="{ident}.mp4">MP4</a> · <a href="{ident}.vtt">Captions</a></p></article>''')
    (args.output / "index.html").write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>RCC learning preview</title>
<style>body{margin:0;background:#f5f6fa;color:#202532;font:17px/1.6 system-ui}main{max-width:1120px;margin:auto;padding:36px 24px}h1{font-size:38px;line-height:1.15}article{background:white;border:1px solid #dfe3eb;border-radius:8px;padding:24px;margin:24px 0}video{width:100%;border-radius:6px}a{color:#303f9f}.status{border-left:4px solid #4051b5;padding:12px 18px;background:#eceefa}</style><main><p>RCC · REVIEW BEFORE MERGE</p><h1>Research workspace learning preview</h1><p class="status">''' + state + ". " + visual_description + ''' Native application acceptance and production media publication remain separate.</p><p><a href="review-report.json">Measured media and provenance report</a></p>''' + "".join(cards) + "</main></html>")
    print(args.output / "index.html")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=ROOT / "site-preview")
    parser.add_argument("--output", type=Path, default=ROOT / "workspace-video-preview")
    parser.add_argument("--audio-dir", type=Path)
    parser.add_argument("--voice-provenance", type=Path)
    parser.add_argument("--visual-preview", action="store_true")
    parser.add_argument("--visual-source", choices=("browser", "illustrated"), default="browser")
    parser.add_argument("--daniel", action="store_true", help="Use the existing macOS Daniel synthesis chain")
    parser.add_argument("--transcripts-only", action="store_true")
    parser.add_argument("--lesson", action="append")
    parser.add_argument("--chromium", default=shutil.which("chromium"))
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text())
    validate_scripts(manifest)
    if args.transcripts_only:
        write_transcripts(manifest)
        return
    if sum((bool(args.audio_dir), args.visual_preview, args.daniel)) != 1:
        parser.error("Choose exactly one: --audio-dir, --daniel, or --visual-preview")
    if args.audio_dir and not args.voice_provenance:
        parser.error("Provided narration requires --voice-provenance")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        parser.error("ffmpeg and ffprobe are required")
    if args.visual_source == "browser" and not args.chromium:
        parser.error("Browser capture requires an installed Chromium")
    if args.lesson and set(args.lesson) - {l["id"] for l in manifest["lessons"]}:
        parser.error("Unknown lesson identifier")
    args.site = args.site.resolve()
    args.output = args.output.resolve()
    if args.audio_dir:
        args.audio_dir = args.audio_dir.resolve()
        validate_audio(manifest, args.audio_dir, args.voice_provenance)
    asyncio.run(produce(args, manifest))


if __name__ == "__main__":
    main()
