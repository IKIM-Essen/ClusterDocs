# Completed-rollout documentation edition — 13 December 2026

## Scope and authoring assumption

Folker requested a documentation update written as if the RCC rollout is
complete, with publication held until implementation is rolled out. The user
pages therefore describe the intended completed experience in present tense.
This edition is a source and preview change. It is not a deployment receipt,
a live service acceptance report or a new release procedure.

`config/public.yml` declares `documentation_edition: completed_rollout`.
Its feature registry describes that authoring target. `site_status: staging`,
media publication records, review records and the site-owned source pin retain
their actual meaning. No site pin, deployment manifest or live service is
changed by this documentation work.

## User journeys covered

- Browser account, project membership, Files, Analysis and durable results.
- Imported notebooks, complete source, dependency preparation, registered
  Python/R kernels, offline graphics and notebook-to-workflow preparation.
- Managed Snakemake and Nextflow paths, direct Slurm for advanced users, local
  I/O, reproducible environments, resource measurement and result collection.
- Mac/Windows client defaults; native OpenCode, local Ollama, explicit RCC
  expert access, T3 supervision and its separate background-model settings.
- Model inference, client tools and project data as separate locations and
  authorities; MCP as a tool/context interface rather than a GPU-memory pool.
- seqdata as the central research example: environmental time series, isolate
  references and appropriate clinical evidence, with missingness, provenance
  and scientific interpretation limits retained.
- Group affiliation versus Unix identity, project collaboration, Remote Files,
  instrument intake, governed applications, Coscine and publication credit.

## Source integration

The working base is ClusterDocs PR110 at
`172280e880edc5d177be3f3afec1358ee7ac0694`. Its client defaults, learning source,
illustrations and media provenance are preserved. This change uses a separate
branch and retains PR110's preview-before-merge hold.

Existing contributions integrated where they apply:

| Source | Contribution |
|---|---|
| ClusterDocs PR109 `356f9f654a16d7c6cfc1c01307b342b7d6d14328` | Local static documentation search |
| ClusterDocs PR106 `c852fc930f00d2fae49c5acc5494333c235e7ee1` | Site branding, light/dark option, Analysis links, legal links, add-only site overlay and contributor links |
| Core dev `d0e90847933efd296d7b5a43e9ce86d0ab242bf8` | Current researcher, identity, storage, scheduler, Assistant and project-application contracts |
| Core PR848 `e3bb49a91aad94eaf1ee56270473b01fc8970ab9` | Notebook source preparation, environments, kernels and tutorial actions |
| Core PR862 `5521a4bffab7e28d344a7fdcb999f54bf6827e8b` | Reversible desktop client defaults |
| Core PR834 `6124c93e3cc47a645cf7c58922bbc1674380b2d3` | Mac OpenCode, Ollama, explicit expert consultation and T3 handoff |
| Core PR863 `bcc0ba099c6c0f509f00e60fbf3e741b770e2159` | Shared model gateway contract |
| seqdata PR89 `13e98ab7910240615b7256baf2c6d2479988dc63` | Longitudinal evidence/export semantics and scientific limits |

Source inspection supports documentation accuracy; it does not claim that
these changes are all deployed. The October 21 amendment to ADR-0360 and its
operator runbook supersede older project-application template prose about
static publishing and unrestricted applications on the shared RCC origin.

The deployed Essen documentation currently uses its site-owned source file
`web/clusterdocs.source.yml`. This edition retains the builder options it
needs. Promotion uses that existing integration and qualification path;
this document adds no command, approval queue or rollout gate.

## Media and source preservation

The current written user documentation lives in `docs/`. Original long-form
`source/part*.md`, narration, captions, slide frames, Office/PDF exports and
recording hashes remain retained source and review material. They are not
silently rewritten or claimed to match the new user guide.

Unverified recordings and their watch-first cards are omitted by the site
builder. The complete written lessons remain available. The existing two
publication flags still control whether a recording can be rendered. Neither
flag is promoted by this change.

Before publishing revised recordings, align the corresponding narration,
scene/caption sources and generated media through the existing media process:

- Workspace introduction and analysis lessons still describe a planned browser
  experience; client-setup narration still calls itself a review preview.
- The coding-client lesson needs the actual local/expert/T3 steps and the
  separate tool and background-model permissions.
- Class 18's old proposed narration describes a fixture-generation button that
  is not the supported exercise. The written exercise uses the existing
  downloadable synthetic sample instead.
- Class 8's recording teaches an older static/four-pattern application model.
- Class 15's recording predates the explicit POSIX/direct-S3 access distinction.
- Retained original Part 2 source has older Nextflow status and cache paths.

`build_workspace_media.py --transcripts-only` writes a review transcript under
its selected output directory and refuses the published docs tree. It cannot
overwrite `docs/learning/videos.md`. Narration text is preserved verbatim in
that review output.

The unchanged legacy Lab-network diagram is retained at
`source/previous-guides/lab-network-flow.svg`; current user guidance uses a
text table instead of displaying the obsolete availability labels.

## Verification

Use the repository's existing `python tools/validate_repo.py` command. It
checks the Expedition archive, publication content, documentation and example
tests, the canonical build and generated links. Updated assertions protect
project/data boundaries, resource bounds, workflow/controller behaviour,
caption/media provenance, search and deployment options instead of requiring
obsolete unavailable-service wording.

The full local run on 13 December passed 191 documentation/build tests and
6 protected-application example tests, plus publication lint, the Expedition
archive check and generated-site links. A content/build pass does not prove
live identity, model, scheduler, notebook, device or archive operation.

A local browser presentation check could not run: the installed Chromium
launcher has no browser binary, and the Playwright browser-runtime download
was blocked. No screenshots, visual acceptance or live-service checks are
claimed. The generated-site preview is available for browser review.
