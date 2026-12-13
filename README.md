# RCC documentation

Practical guidance for researchers using RCC: project data, notebooks,
Snakemake and Nextflow workflows, scientific software, scheduled compute,
local AI, collaboration and research-data retention.

## Start with a task

- [Your first 15 minutes](docs/getting-started/index.md): account, project,
  Files, Analysis and a result you can inspect.
- [RCC Analysis](docs/analysis/rcc-analysis.md): notebooks and repeatable
  workflows with durable project results.
- [Bring an external notebook](docs/analysis/external-notebooks.md): complete
  source, dependencies, registered kernels and graphics.
- [Local AI and the RCC expert](docs/analysis/local-and-rcc-ai.md): Mac OpenCode,
  local models, explicit RCC model access and T3.
- [seqdata research example](docs/analysis/seqdata.md): wastewater/freshwater,
  isolates, qualified evidence and reproducible study releases.
- [The course](docs/course/index.md) and [reference](docs/reference/index.md):
  guided practice and commands for returning users.

Browser access is the usual starting point. SSH, VS Code and direct Slurm
remain supported advanced routes; they are not prerequisites for ordinary
Files and Analysis tasks.

## This documentation edition

The user-facing text describes the completed RCC rollout, as requested by the
project owner. It is prepared ahead of publication. Actual site/media release
records and deployment pins remain separate from that writing assumption.
See [the edition and source-integration record](meta/DOCUMENTATION_EDITION_2026-12-13.md).

The canonical documentation origin is
[https://rcc.ikim.uk-essen.de/docs/](https://rcc.ikim.uk-essen.de/docs/).
The site repository controls which reviewed source revision is built and
published there. This repository change does not update that deployment pin.

## Build and validate

Use the pinned dependencies and the existing validation command:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r ci/requirements.txt
.venv/bin/python tools/validate_repo.py
```

`tools/build_site.py` is the canonical site builder. `mkdocs.yml` retains the
same page inventory for content/navigation tooling; `mkdocs serve` does not
reproduce the deployed design.

For a local preview:

```bash
.venv/bin/python tools/build_site.py   --output site-preview   --site-name "RCC Documentation"   --no-status-badge   --analysis-live   --color-scheme system
.venv/bin/python -m http.server 8765 --bind 127.0.0.1 --directory site-preview
```

Open <http://127.0.0.1:8765/>. Search uses the local generated index and makes
no external search request. Runtime service links point to the configured
RCC services; the preview does not implement those services.

Site builds may pass `--overlay` for additional site-owned pages and repeat
`--legal-link "Label=https://…"` for institutional footer links. Overlays add
pages without replacing the shared guides. Retain the site's existing build
options and source qualification when promoting a documentation revision.

## Source, exercises and media

`docs/` is the current written user guide. Examples are linked from their
classes and use synthetic or explicitly shareable inputs. Scientific examples
are teaching material, not validated clinical pipelines or evidence of
transmission, diagnostic performance or causal effects.

Original long-form sources, narration, captions, slide frames and Office/PDF
exports are retained for review and provenance. Recordings are published
separately from ordinary Git history. Changed written guidance does not imply
that an older recording or export was regenerated. Unverified recordings are
omitted from the learner site while written lessons remain complete.

The workspace-media builder produces review artifacts for four lessons. In particular,
`build/build_workspace_media.py --transcripts-only` writes under its output
directory and cannot replace the learner video catalogue. See the edition
record for the narration that needs alignment before publication.

## Contributing

Keep user pages centred on a task, the expected result and recovery from common
failures. Link a shared reference rather than duplicating authentication,
storage or scientific-policy rules. Keep physical inventories, credentials,
private data and rollout evidence out of user examples.

When changing a guide, update both navigation definitions when needed, check
its linked example and environment contract, and run the existing validator.
The [publication runbook](meta/PUBLICATION_RUNBOOK.md) describes the current
site-owned RCC publication path and preserves the earlier media procedure
separately. A passing content build is not live service acceptance.
