# Reproducible workspace narration

`render_workspace_voice.py` renders the narration in
`media/current-workspace/scenes.json` using local Kokoro ONNX assets. It does not
edit the manifest, written narration, video builder or publication state. It
does not download models, install packages or contact a speech service.

The default voice is `bm_george`, language `en-gb`, speed `1.02`. Inference uses
the CPU execution provider with four intra-operation threads and one
inter-operation thread. Output is mono, 24 kHz, 24-bit PCM WAV. This reproduces
the synthesis settings used for the current neural narration preview; it does
not replace listening review, baseline comparison or approval of the videos.

## Local dependencies

Use a dedicated Python environment, with locally available wheels and the
bundled eSpeak NG runtime. The current preview environment was Python 3.12 with:

| Package | Recorded version |
| --- | --- |
| `kokoro-onnx` | `0.6.1` |
| `onnxruntime` | `1.32.0` |
| `soundfile` | `0.13.1` |
| `numpy` | `2.5.5` |
| `phonemizer` | `3.6.0` |
| `espeakng-loader` | `0.2.4` |
| libsndfile, loaded by SoundFile | `1.2.2` |

The script requires Python 3.10 or later; the selected dependency wheels may
require a newer Python on a particular operating system. Provision dependencies
separately through the approved software route. For example, with a complete
local wheelhouse prepared for the selected Python and platform:

```bash
python3 -m venv .venv-voice
.venv-voice/bin/python -m pip install --no-index --find-links /path/to/wheelhouse \
  kokoro-onnx==0.6.1 onnxruntime==1.32.0 soundfile==0.13.1 \
  numpy==2.5.5 phonemizer==3.6.0 espeakng-loader==0.2.4
```

On Windows, invoke the environment's `Scripts\python.exe`. The wheelhouse must
also include compatible transitive dependencies. Preserve its wheel hashes and
the complete environment lock when distributing a reproducible build
environment. The generator records the listed runtime package versions,
libsndfile version, eSpeak library hash, Python version and platform in its
provenance; that is not a full software supply-chain lock.

An explicit `PHONEMIZER_ESPEAK_LIBRARY` override is refused, and the packaged
library is checked before Kokoro can fall back to a system library. An absent
dependency or local asset produces an error; no download fallback exists.

## Pinned model assets

Obtain these exact files separately and keep their original license notices.
The links below are provenance references, not automatic download instructions.
The renderer checks both size and SHA-256 before importing inference packages
or writing any output. There is no command-line option to bypass the pins.

| Asset | Bytes | SHA-256 |
| --- | ---: | --- |
| `kokoro-v1.0.onnx` | 325505369 | `beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a` |
| `voices-v1.0.bin` | 28214398 | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` |

Both belong to the upstream
[`model-files-v1.1` release](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1):
[`kokoro-v1.0.onnx`](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx)
and [`voices-v1.0.bin`](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin).
The file names alone are insufficient: other release assets can use the same
names with different content. Updating a pin requires reviewing the source and
voice/model change in code.

## Preview the work, then render changed scenes

From the ClusterDocs repository root, inspect the cache without writing output
or loading an inference session:

```bash
.venv-voice/bin/python build/render_workspace_voice.py \
  --model /path/to/kokoro-v1.0.onnx \
  --voices /path/to/voices-v1.0.bin \
  --output /path/to/workspace-audio \
  --check
```

Remove `--check` to render only missing or changed segments:

```bash
.venv-voice/bin/python build/render_workspace_voice.py \
  --model /path/to/kokoro-v1.0.onnx \
  --voices /path/to/voices-v1.0.bin \
  --output /path/to/workspace-audio
```

`--scenes` can select another compatible manifest; the default is the canonical
repository manifest. `--voice`, `--language` and `--speed` are explicit optional
overrides. Changing one of them invalidates the relevant cache inputs. The
default output directory is intentionally not guessed: always pass `--output`.

Per-scene reuse requires matching narration and expanded spoken-text hashes,
renderer source, voice/language/speed, model/voice pins, CPU settings and recorded
runtime fingerprint. The actual current WAV hash must match the cache too. A
changed scene rerenders by itself; changing a global rendering input rerenders
all affected scenes. Unrelated lesson titles and page locations do not change
the audio cache key. Existing WAVs are not trusted merely because a file exists.

### Adopting the existing preview cache

The original temporary generator recorded script/audio hashes, model pins,
engine/runtime version and voice settings, but not a renderer-source hash or
the complete runtime fingerprint. To preserve those already rendered WAVs once,
inspect the result with the explicit legacy-adoption option:

```bash
.venv-voice/bin/python build/render_workspace_voice.py \
  --model /path/to/kokoro-v1.0.onnx \
  --voices /path/to/voices-v1.0.bin \
  --output /path/to/existing-preview-audio \
  --adopt-legacy-cache --check
```

If the recorded inputs and actual WAV hashes match, remove `--check` to adopt
those records and render only stale scenes. The script marks adopted segments
`legacy-provenance-adoption` and preserves an explicit note about their missing
historical fields. It does not claim that those WAVs were originally rendered by
this committed script. New per-scene cache files then support ordinary future
runs without the adoption option. Adoption is never implicit.

## Outputs and update integrity

| Output | Purpose |
| --- | --- |
| One named `.wav` per manifest scene | Source narration audio for the video builder |
| `scripts/*.narration.txt` | Exact UTF-8 narration text from the manifest |
| `scripts/*.spoken.txt` | Text after the recorded pronunciation substitutions |
| `cache/*.wav.json` | Per-scene input key, actual audio hash and render provenance |
| `segments.json` | Complete ordered scene index, including cache hits |
| `voice-provenance.json` | Manifest hash, renderer/runtime inputs, pinned assets and full segment index |

Script files contain the exact text without an added newline, so their hashes
match the recorded text hashes. The pronunciation map expands RCC, SSH,
VS Code, T3, RStudio, macOS, JSON, GLM, CPU and GPU. That map is recorded and
included in cache inputs; the canonical written narration remains unchanged.

WAVs, per-scene records and final JSON indexes use atomic replacement. Every
completed run writes the full final index, even when only a middle scene changed
or no audio needed rendering. `voice-provenance.json` includes a SHA-256 digest
of that complete `segments.json`. A manifest change during rendering prevents
publication of the final indexes; rerunning reconciles against the current
source. Per-scene cache records retain completed work after an interrupted run.

Only one process should use an output directory. A process killed during a run
can leave `.render-workspace-voice.lock`; verify that the process is no longer
active before removing that lock. The generator does not prune extra old WAVs
or delete historical files. The final index includes only the current manifest.

New synthesis refuses empty/non-finite audio, unexpected sample rates and
samples at or beyond full scale before PCM encoding. This detects a limited set
of technical faults. Listen to the result for articulation, pace, edits and
pronunciation, and perform the video builder's loudness/true-peak and caption
checks before accepting the media. Identical recorded inputs improve
reproducibility; bit-identical re-synthesis across different CPUs, native
libraries or operating systems is not promised.

## License and attribution notes

The upstream [Kokoro ONNX project](https://github.com/thewh1teagle/kokoro-onnx)
identifies its adapter as MIT-licensed and the Kokoro model as Apache-2.0. The
[Kokoro model card](https://huggingface.co/hexgrad/Kokoro-82M) supplies the model
license and voice/model information. Preserve the relevant upstream model and
voice notices with any asset distribution; this repository does not bundle the
large model/voice files.

ONNX Runtime is distributed under its
[MIT license](https://github.com/microsoft/onnxruntime/blob/main/LICENSE).
SoundFile uses its [BSD-style license](https://github.com/bastibe/python-soundfile/blob/master/LICENSE)
and depends on libsndfile. The phonemization stack has separate terms:
[Phonemizer](https://github.com/bootphon/phonemizer) is GPL-3.0-or-later, and
[eSpeak NG](https://github.com/espeak-ng/espeak-ng) has its own GPL license and
associated notices. The [eSpeak loader](https://github.com/thewh1teagle/espeakng-loader)
packages a native library and data. A runtime/wheel distribution must retain the
notices and source/licensing obligations of its components; the model's license
does not replace those component licenses.

The synthetic preset voice is not a recording or impersonation of a member of
the RCC group. Keep that distinction in the media provenance. Generated preview
audio does not constitute a release approval or a claim that the illustrated
RCC services are deployed.
