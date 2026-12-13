# Eighteen-class RCC learning path

The classes are sequential for new users, but experienced users can take the readiness gates and skip material they already know.

> **Availability note:** RCC workers/Slurm, Snakemake, and SSH access are
> **ready now**. Existing instrument Samba shares are **in service** and new
> shares are set up on request. Managed Nextflow-to-Slurm support is
> **validating**. The RCC Admin and RCC Files browser services are **not yet
> released**. Project vhosts, Ardia
> integration, and RCC-to-Coscine transfer are **not yet released**. The
> Class 8 (project vhosts), Class 17 (RCC-to-Coscine), and
> the Ardia parts of Class 16 are preparation for those future services.

## Prefer to learn by video?

Start with the [current workspace short lessons](../learning/current-workspace.md)
for the client setup preview and the path from a research question to a
reproducible result. The [video update page](../learning/videos.md) records
which recordings are awaiting narration, review or publication. Pair these
lessons with the [official remote classes and tutorials](../learning/remote-classes.md).

The existing seventeen video lessons are listed below. Their written lessons
and exercises are available now. Players remain disabled until a working media
location has been verified; the cards do not imply that recordings are live.

<div class="video-course-grid">
  <a class="video-course-card" href="class-01-safe-access.md#watch-first"><img src="../assets/video-posters/part1.png" alt="Class 1 video title: Your first day on the RCC cluster"><span><strong>Class 1 · Safe access</strong><small>8 min video</small></span></a>
  <a class="video-course-card" href="class-02-workflows.md#watch-first"><img src="../assets/video-posters/part2.png" alt="Class 2 video title: Reproducible scientific workflows"><span><strong>Class 2 · Workflows</strong><small>9 min video</small></span></a>
  <a class="video-course-card" href="class-03-performance.md#watch-first"><img src="../assets/video-posters/part3.png" alt="Class 3 video title: Performance and efficient I/O"><span><strong>Class 3 · Performance</strong><small>11 min video</small></span></a>
  <a class="video-course-card" href="class-04-containers.md#watch-first"><img src="../assets/video-posters/part4.png" alt="Class 4 video title: Containers with Apptainer"><span><strong>Class 4 · Containers</strong><small>10 min video</small></span></a>
  <a class="video-course-card" href="class-05-slurm.md#watch-first"><img src="../assets/video-posters/class5.png" alt="Class 5 video title: Slurm acceptance patterns"><span><strong>Class 5 · Slurm</strong><small>3 min video</small></span></a>
  <a class="video-course-card" href="class-06-snakemake.md#watch-first"><img src="../assets/video-posters/class6.png" alt="Class 6 video title: Snakemake on RCC"><span><strong>Class 6 · Snakemake</strong><small>6 min video</small></span></a>
  <a class="video-course-card" href="class-07-nextflow.md#watch-first"><img src="../assets/video-posters/class7.png" alt="Class 7 video title: Nextflow on RCC"><span><strong>Class 7 · Nextflow</strong><small>7 min video</small></span></a>
  <a class="video-course-card" href="class-08-vhosts.md#watch-first"><img src="../assets/video-posters/class8.png" alt="Class 8 video title: Protected project websites"><span><strong>Class 8 · Websites</strong><small>3 min video</small></span></a>
  <a class="video-course-card" href="class-09-python-notebooks.md#watch-first"><img src="../assets/video-posters/class9.png" alt="Class 9 video title: Python notebooks for large datasets"><span><strong>Class 9 · Python</strong><small>4 min video</small></span></a>
  <a class="video-course-card" href="class-10-r-analysis.md#watch-first"><img src="../assets/video-posters/class10.png" alt="Class 10 video title: R notebooks and large-data analysis"><span><strong>Class 10 · R</strong><small>2 min video</small></span></a>
  <a class="video-course-card" href="class-11-shiny.md#watch-first"><img src="../assets/video-posters/class11.png" alt="Class 11 video title: Shiny applications on RCC"><span><strong>Class 11 · Shiny</strong><small>2 min video</small></span></a>
  <a class="video-course-card" href="class-12-notebook-to-service.md#watch-first"><img src="../assets/video-posters/class12.png" alt="Class 12 video title: From notebooks to governed services"><span><strong>Class 12 · Services</strong><small>2 min video</small></span></a>
  <a class="video-course-card" href="class-13-biomedical-data-privacy.md#watch-first"><img src="../assets/video-posters/class13.png" alt="Class 13 video title: Biomedical data protection"><span><strong>Class 13 · Data protection</strong><small>7 min video</small></span></a>
  <a class="video-course-card" href="class-14-efficient-io.md#watch-first"><img src="../assets/video-posters/class14.png" alt="Class 14 video title: Efficient local I/O"><span><strong>Class 14 · Efficient I/O</strong><small>6 min video</small></span></a>
  <a class="video-course-card" href="class-15-storage-architecture.md#watch-first"><img src="../assets/video-posters/class15.png" alt="Class 15 video title: RCC storage architecture"><span><strong>Class 15 · Storage</strong><small>5 min video</small></span></a>
  <a class="video-course-card" href="class-16-wet-lab-data-workflows.md#watch-first"><img src="../assets/video-posters/class16.png" alt="Class 16 video title: Instrument to analysis"><span><strong>Class 16 · Wet lab</strong><small>5 min video</small></span></a>
  <a class="video-course-card" href="class-17-data-lifecycle.md#watch-first"><img src="../assets/video-posters/class17.png" alt="Class 17 video title: Research data lifecycle"><span><strong>Class 17 · Data lifecycle</strong><small>6 min video</small></span></a>
</div>

| Class | Main outcome | Typical time | Gate |
|---|---|---:|---|
| 1 | Connect safely using SSH and VS Code | 45-60 min | Local tools and one bounded SSH test |
| 2 | Organise a reproducible project and understand workflow dependencies | 45-60 min | Reviewed project layout and deterministic synthetic output |
| 3 | Choose CPU, RAM, GPU and I/O patterns | 45-60 min | Diagnose a synthetic bottleneck |
| 4 | Run a pinned Apptainer image | 45-60 min | Immutable image and clean environment |
| 5 | Submit three small Slurm acceptance jobs and choose an appropriate GPU request | 60-90 min | Byte-for-byte expected output and a justified GPU choice |
| 6 | Build and run a managed Snakemake workflow through Slurm | 75-100 min | Dry run, bounded `IKIM`-profile run, reuse, and provenance explanation |
| 7 | Prepare a bounded Nextflow/nf-core workflow for the planned RCC service | 75-100 min | Architecture and provenance gate now; synthetic `-resume` gate after release |
| 8 | Plan an appropriately scoped protected project website (vhosts not yet released) | 75-100 min | Local tests, scope decision and future vhost checklist |
| 9 | Use Python notebooks for large-data inspection, data science, and responsible AI exploration | 75-100 min | Loopback-only Jupyter job and example validation |
| 10 | Use R notebooks and batch scripts for statistical and larger tabular analysis | 75-100 min | R example job and reproducibility explanation |
| 11 | Develop Shiny apps safely and plan for a future vhost | 60-90 min | Tunnelled development session and future-vhost readiness decision |
| 12 | Convert notebooks into governed services or Slurm workflows | 60-90 min | Architecture statement and review checklist |
| 13 | Use biomedical data lawfully and safely in the RCC research enclave | 60-75 min | Scenario-based knowledge check and project-governance confirmation |
| 14 | Stage I/O-intensive work to job-local scratch and publish results safely | 60-90 min | Direct-versus-local synthetic comparison and justified storage choice |
| 15 | Trace RCC metadata, object-storage, network, and cache behavior | 45-60 min | Storage-path diagnosis and measurement plan |
| 16 | Move wet-lab instrument data into an approved RCC workflow | 60-90 min | Verified synthetic handoff plan with ownership and retention |
| 17 | Plan movement from project storage to Coscine (transfer not yet released) | 60-75 min | Synthetic instrument-to-Coscine lifecycle plan with verified acceptance criteria |
| 18 | Use an off-site coding agent without sharing real research data | 45-60 min | Invented task bundle, reviewed code, synthetic test, and bounded RCC run plan |

## Course rules

1. Never paste passwords, private keys, passkey exports, tokens, patient identifiers, or restricted sample sheets into exercises.
2. Run computation through Slurm rather than on the login host.
3. Use one small test at a time. Do not create job arrays, retry loops, connection loops, or host scans.
4. Store durable project data under the approved project area and use node-local temporary storage for high-I/O intermediate work.
5. Treat generated output as reproducible, not as a reason to bypass version control and provenance.
6. Ask for project membership rather than sharing another person's account.
7. Keep notebooks and web apps small enough that another person can review what they do.
8. Use `cpu_short` for jobs up to two hours, keep interactive work attended,
   and move long runners into bounded, restartable Slurm batch jobs on regular
   compute.
9. Keep direct identifiers and re-identification keys outside RCC; process genomic, imaging, and other biomedical research data only under the project governance that covers RCC.

## Progress bookkeeping

Progress is stored locally on the learner's computer; no central tracking is required:

```bash
python3 tools/coursectl.py status
python3 tools/coursectl.py mark 1 ssh-ready
```

The progress file contains only class and gate names. It never records credentials, host keys, filenames, project names, or research data.
