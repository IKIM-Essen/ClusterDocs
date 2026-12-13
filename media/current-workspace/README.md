# Research Workspace learning previews

These four short lessons accompany the site-configured macOS and Windows
client defaults. They supplement the existing eighteen-class written course;
they do not replace or claim to rerecord all seventeen baseline videos.

The scripts are under `narration/current-workspace/`. `scenes.json` pins each
spoken segment to its written source page and audio filename.
`illustrations.json` contains precise teaching diagrams, command examples and
tables. The new presentation follows the palette and geometry in RCC Core
`styles/rcc-brand.css` at
`910a1143b2aa4beb7bfcdb6cb9b7d89c28bf5d40`, the open Research Workspace design
candidate. That source relationship is not an application deployment claim.

## Reproduce the documentation preview

Use the repository's canonical renderer, not `mkdocs serve`:

```bash
python3 -m venv --system-site-packages .venv
.venv/bin/python -m pip install -r ci/requirements.txt
.venv/bin/python build/build_workspace_media.py --transcripts-only
.venv/bin/python tools/build_site.py --output site-preview
.venv/bin/python tools/check_site_links.py site-preview
```

Open `site-preview/index.html` locally, or serve the output with a local static
server. Every public page stays in both navigation lists. Existing service
availability and production-media gates are unchanged.

## Reproduce narrated illustrated previews

Requirements: Python 3.10 or later, FFmpeg and ffprobe, ReportLab, PyMuPDF and
the DejaVu Sans/Mono fonts. Browser capture additionally needs Playwright and
an installed Chromium. The illustrated mode does not need a browser.
Install the pinned Python rendering dependencies with
`python3 -m pip install -r ci/media-requirements.txt`.

Generate the scene WAVs and provenance using the separately documented voice
builder in `build/WORKSPACE-VOICE.md`, or use the existing Daniel route below.
Then run:

```bash
python3 build/build_workspace_media.py \
  --visual-source illustrated \
  --audio-dir /path/to/scene-wavs \
  --voice-provenance /path/to/scene-wavs/voice-provenance.json \
  --output /path/to/review-bundle/videos
```

The tool checks every narration and WAV hash before rendering. It produces
1920×1080 H.264 MP4 files, AAC 48 kHz stereo narration, draft SRT/WebVTT captions,
posters, an HTML review gallery and `review-report.json`. The report records
the actual source asset hashes, audio provenance, scene durations, output
hashes and measured final loudness/true peak. Existing baseline MP4 hashes and
the production manifest are not changed.

Use `--visual-preview` instead of audio arguments for an explicitly silent
review. Use `--visual-source browser --chromium /path/to/chromium` to capture
the canonical local documentation in an environment with an authorized
installed browser. Browser capture has not been exercised in the current
build environment: its wrapper lacks the binary, the official browser download
was denied by platform policy, and the cloud browser could not reach the local
preview. The supplied videos therefore use labelled illustrations, not
application footage or a claimed browser recording.

The previous macOS production narrator remains available:

```bash
python3 build/build_workspace_media.py \
  --visual-source illustrated --daniel \
  --output /path/to/daniel-review
```

This uses macOS `say`, Daniel at 172 words per minute, and the established
pronunciation/cleanup chain from `build/build_videos.py`. It fails clearly
when that backend is unavailable; there is no silent fallback to a different
voice. The neural narrator is a review candidate, not an accepted replacement.

## Review against the existing course

The baseline reports in `meta/video-build-report.json` and
`meta/course-video-build-report.json` describe seventeen prepared recordings.
Their established delivery is 1280×720 H.264 with 48 kHz stereo AAC, Daniel
British-English narration, pronunciation editing, high/low-pass cleanup,
de-essing, compression and a −16 LUFS / −1.5 dBTP mastering target. The new
builder keeps those speech-processing objectives and measures the finished
AAC output after encoding. Numerical results do not prove that the voice is
as pleasant, intelligible or instructionally effective as the originals.

On 13 December 2026, the current trees of 32 remote branches and two tags,
main's reachable media-file history, and GitHub release metadata were checked.
No original MP4 or narration audio was found in those locations; no
`.gitattributes` declaration was present at those branch/tag tips. A wider
whole-history object walk exceeded the bounded search and was stopped. The
user's laptop copies have not been accessed. Therefore a direct listening
comparison remains open; absence from the checked locations is not a claim
that the recordings do not exist elsewhere.

Review all four new lessons for factual accuracy, pronunciation, pacing,
listening comfort, caption timing and readable visuals. Caption alignment is
word-weighted within measured scene audio, not forced alignment. Check and
correct it by listening before release. Native macOS/Windows acceptance and
application footage are also pending. Class 15 retains its existing rerender
requirement after its storage narration changed.

After the user has previewed and approved the result, maintainers can follow
the established media review and publication runbook. Do not enable production
players until the new media destination and files are verified. No merge or
publication is part of this preview build.
