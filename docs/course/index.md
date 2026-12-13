# Learn to work with RCC

Choose lessons that match your task. Browser users can start with the
[first 15 minutes](../getting-started/index.md),
[short workspace lessons](../learning/current-workspace.md) and
[RCC Analysis](../analysis/rcc-analysis.md). You do not need to complete
command-line classes before using Files or a catalogue workflow.

## Choose a learning route

| Your starting point | Useful sequence |
|---|---|
| New to RCC | Account and project access → Files → one small Analysis run → inspect and save the result |
| Bringing an existing notebook | [External notebooks](../analysis/external-notebooks.md) → Python or R → environment and kernel checks → save a reproducible result |
| Developing a recurring analysis | Workflows → Snakemake or Nextflow → resource measurement → provenance and reuse |
| Working with environmental and isolate data | [seqdata](../analysis/seqdata.md) → data admission → metadata and missingness → workflows → evidence review |
| Using AI to help with code or analysis | [Local AI and the RCC expert](../analysis/local-and-rcc-ai.md) → review tool permissions → synthetic example → bounded project run |
| Operating a laboratory data flow | Instrument handoff → project storage → analysis → archive verification |

## Eighteen practical classes

The durations below are learning estimates. Each exercise uses a small,
reviewable example. Complete the practical checks before scaling up; these
are learning outcomes, not an extra permission system.

| Class | Main outcome | Typical time | Practical check |
|---|---|---:|---|
| [1 · Safe access](class-01-safe-access.md) | Sign in, find a project and use optional SSH or VS Code safely | 45–60 min | Browser access; one bounded SSH check if you need that route |
| [2 · Workflows](class-02-workflows.md) | Organise a reproducible project and its dependencies | 45–60 min | Deterministic output from a synthetic example |
| [3 · Performance](class-03-performance.md) | Choose CPU, RAM, GPU and I/O patterns | 45–60 min | Diagnose a small bottleneck |
| [4 · Containers](class-04-containers.md) | Run a pinned rootless Apptainer image | 45–60 min | Known image, clean environment and appropriate file mounts |
| [5 · Practical Slurm jobs](class-05-slurm.md) | Submit, monitor and stop bounded jobs | 60–90 min | Expected output and a justified resource request |
| [6 · Snakemake](class-06-snakemake.md) | Run a repeatable workflow through Slurm | 75–100 min | Dry run, small run, reuse and recorded provenance |
| [7 · Nextflow](class-07-nextflow.md) | Use Nextflow and nf-core with RCC task settings | 75–100 min | Bounded synthetic run, trace and successful resume |
| [8 · Project applications](class-08-vhosts.md) | Prepare a protected application with a named owner | 75–100 min | Scope, access, health, runtime and service handoff |
| [9 · Python notebooks](class-09-python-notebooks.md) | Explore and visualise data in a managed notebook | 75–100 min | Correct kernel, saved notebook and inspectable result |
| [10 · R analysis](class-10-r-analysis.md) | Use R interactively and in reproducible batch analysis | 75–100 min | Recorded environment and repeatable output |
| [11 · Shiny](class-11-shiny.md) | Develop an interactive analysis application | 60–90 min | Bounded development session and appropriate publication requirements |
| [12 · Notebook to service](class-12-notebook-to-service.md) | Separate exploration, workflow execution and a durable interface | 60–90 min | Reviewable architecture and recorded run |
| [13 · Biomedical data](class-13-biomedical-data-privacy.md) | Apply project governance before transfer and analysis | 60–75 min | Data-admission decision using a synthetic scenario |
| [14 · Efficient I/O](class-14-efficient-io.md) | Stage suitable work locally and collect durable results | 60–90 min | Measured comparison and justified storage choice |
| [15 · Storage architecture](class-15-storage-architecture.md) | Understand file, object, network and cache behaviour | 45–60 min | Storage-path diagnosis and measurement plan |
| [16 · Instrument data](class-16-wet-lab-data-workflows.md) | Move an instrument run into an approved project | 60–90 min | Complete, verified handoff with ownership and retention |
| [17 · Data lifecycle](class-17-data-lifecycle.md) | Select and verify a research archive | 60–75 min | Provenance, checksums, destination acceptance and separate cleanup decision |
| [18 · Coding agents](class-18-coding-agents.md) | Use a synthetic task to obtain and evaluate generated code | 45–60 min | Invented input, reviewed code, local test and bounded RCC run |

## Tutorials, videos and reference material

Use [official remote classes and tutorials](../learning/remote-classes.md) for
Jupyter, Python, R, workflow engines and genomics. The
[videos and written lessons](../learning/videos.md) page helps you find the
appropriate format. Written instructions and downloadable exercises are the
reference for RCC-specific behaviour.

Keep [the day-to-day reference](../reference/index.md) nearby. It covers
storage, sharing, SSH, scheduling, environments and common failures without
requiring you to repeat a class.

## Good practice throughout the course

1. Work with synthetic examples before introducing approved research data.
2. Use your own identity and the correct project; request membership when needed.
3. Run substantial computation through the scheduler, including interactive work.
4. Begin with a small, bounded task and inspect its output before scaling up.
5. Keep durable inputs, code and results in project storage; use temporary local
   storage for suitable intermediate work and collect the results.
6. Record code, input, reference and software versions, parameters and quality
   checks. Technical completion does not prove a scientific conclusion.
7. Keep credentials, direct patient identifiers and re-identification keys out
   of exercises, screenshots, support requests and coding-agent prompts.
8. Stop notebook or development sessions when you finish.

## Optional local progress record

Learners using the source course bundle can keep a local completion record:

```bash
python3 tools/coursectl.py status
python3 tools/coursectl.py mark 1 ssh-ready
```

This records class and exercise names on your own computer. It is not required
for browser access and does not send learning progress to a central service.
