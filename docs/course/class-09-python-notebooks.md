# Class 9: Python notebooks for large datasets

<section class="course-video-hero" id="watch-first">
  <p class="course-video-kicker">Recommended starting point · 4 min video</p>
  <h2>Watch the class first</h2>
  <p>Safe Jupyter access, large-data patterns, Python tools, reproducibility, and responsible AI exploration. The video illustrates the optional SSH-tunnel route. Follow the browser steps below for RCC Analysis Notebook.</p>
  <video controls preload="metadata" playsinline poster="../../assets/video-posters/class9.png" src="{{ media_base_url }}/RCC_Onboarding_Class_9_Video_Enhanced.mp4?v=345e66d3">
    <track kind="captions" srclang="en" label="English captions" src="../../assets/captions/RCC_Onboarding_Class_9_Captions.vtt" default>
    Your browser does not support embedded video.
  </video>
</section>

Use **RCC Analysis → Notebook** for interactive Python analysis. A notebook
helps you inspect data, calculate statistics, create figures and prototype a
method. Repeated, long-running or unattended work belongs in Workflow.

## Learning goals

After this class, you can:

- open, reopen and stop a browser notebook in an authorized project;
- select a compatible registered scientific kernel;
- bring a notebook with its local modules and dependency declarations;
- inspect a large dataset by sampling and summarizing;
- save a reproducible notebook, table and figure;
- measure memory/runtime and choose appropriate analysis tools; and
- move repeated work into a workflow.

## Before you start

You need an RCC account, browser sign-in and membership of an eligible project.
Open **Files** and select or upload your input data. The browser route does not
require SSH enrollment, worker selection, scheduler commands or a tunnel.

## Open and save a notebook

1. Open **Analysis → Notebook** and confirm the project.
2. Choose **Open notebook**, then **Open JupyterLab** when the session is ready.
3. Open an existing `.ipynb` or create a notebook with a registered Python
   kernel that contains the required packages.
4. Inspect the code and inputs; run a small subset first.
5. Save the notebook and its tables/figures in the project.
6. Reopen the saved files through Files and use **Stop notebook** when finished.

A running session can be reopened after leaving the page. Stopping or expiry
ends live processes and in-memory state, so save before the time limit shown
under **About notebook resources**. RCC creates the bounded Slurm allocation;
a notebook kernel still consumes real CPU, RAM and scratch resources.

### Existing code, packages and plots

Keep imported notebooks, sibling `.py` modules, configuration and small data
files in their original folder structure. Review the source before execution.
Use [external notebooks and software](../analysis/external-notebooks.md) for
tutorial copies, dependency preparation, graphics and native workflow
conversion.

Notebook computation has no internet access. Prepare packages, data, models and
browser graphics assets before running. Select an available registered kernel;
a package in another environment is not automatically available here. Do not
run internet installation cells or modify the managed runtime.

For a fixed project record, create a template or evidence snapshot through the
Notebook page's instructions. A snapshot retains the saved notebook and
selected environment, but does not prove that earlier cells ran with it or that
the outputs were reproduced. Restart the kernel and run from the beginning
when checking the method.

## Optional: manage Jupyter through Slurm and SSH

Use this route when you need to manage your own bounded session. Complete the
Class 1 SSH and Class 5 Slurm exercises first. From the course checkout:

```bash
cp -a examples/interactive-workflows/jupyter my-jupyter-session
cd my-jupyter-session
sbatch jupyter.sbatch
```

Read the job output for the allocated worker, loopback port, token and tunnel
command. Run that tunnel on your workstation, open its local `127.0.0.1`
address, and stop the job with `scancel <jobid>` when finished. Keep the token
enabled and the listener bound to loopback.

The screenshots below show the classic Jupyter interface used by this manual
route. Their hostnames, usernames, paths, ports and tokens are examples.
Do not reuse those values; use your own current job details. Never include a
notebook token in a support screenshot.

![Classic Jupyter file view through a local loopback tunnel](../assets/jupyter-home.png)

![Classic Jupyter notebook showing environment checks](../assets/jupyter-notebook.png)

## Large-data pattern

Use this sequence before writing a full analysis:

1. Describe the question in one sentence.
2. Inspect the file size and format.
3. Load a small sample or a small set of columns.
4. Summarise groups before plotting.
5. Check memory and runtime.
6. Save a small reproducible notebook.
7. Decide whether the full-scale work belongs in RCC Analysis Workflow or an
   authored Slurm workflow instead of the notebook.

For tabular data, prefer columnar or chunked access. CSV is portable, but slow
for repeated analysis. Parquet, Arrow, DuckDB, or an indexed database table are
usually better for repeated interactive work.

## Copyable example

The course includes:

- `examples/interactive-workflows/notebooks/python-large-data.ipynb`
- `examples/interactive-workflows/python/analysis.py`
- `examples/interactive-workflows/python/python.sbatch`
- `examples/interactive-workflows/python/environment.yml`

The notebooks use synthetic data so that you can practice safely. Their
RiboSnake-inspired section builds a Bray--Curtis PCoA and a ranked waterfall
plot in both Python and R. Committed notebook outputs stay empty so that results
or restricted data cannot be published accidentally.

## Python tool choices

| Task | Suggested tool | Notes |
|---|---|---|
| Small to medium tables | pandas | Good default for teaching and quick work. |
| Larger local tables | Polars or DuckDB | Useful when memory becomes tight. |
| Numerical arrays | NumPy | Keep arrays typed and avoid unnecessary copies. |
| Statistics | SciPy, statsmodels | Record versions and assumptions. |
| Static plots | Matplotlib | Reliable for publication-oriented figures. |
| Interactive exploration | Notebook widgets sparingly | Avoid building long-running web apps in a notebook. |

## AI and data science techniques

Use notebooks to inspect data, establish baselines, compare techniques, and
explain results. Move full training, large hyperparameter searches, embedding
generation, repeated inference, and production analyses into bounded workflows.

A reviewable machine-learning workflow includes:

- data-quality and missingness checks;
- a subject-safe or time-safe train/validation/test split;
- preprocessing and feature engineering inside the versioned pipeline;
- a simple baseline;
- an evaluation measure chosen before tuning;
- calibration, uncertainty, subgroup behavior, and leakage checks;
- fixed seeds where deterministic behavior is possible; and
- versioned code, environment, parameters, metrics, and model artifacts.

Use GPUs only when the framework and measured workload benefit. A GPU is not a
“make notebook faster” switch. For larger-than-memory tables, try column
selection, Parquet, Arrow, DuckDB, Polars, and chunked processing before
introducing distributed computation.

## Keep notebook resources useful

Interactive notebooks are especially prone to accidental over-requesting. Avoid:

- many CPUs for mostly single-threaded code;
- large memory allocations “just in case”;
- GPU allocations with negligible GPU use;
- keeping a notebook allocation open while away from the browser;
- repeating the same notebook manually across samples; and
- using an interactive notebook to orchestrate thousands of tiny tasks.

The preferred progression is:

```text
Notebook -> measure -> right-size -> Workflow when repeated/scalable
```

RCC may recommend resource changes from aggregate scheduler/accounting evidence
without inspecting notebook content, filenames, commands, or research data.

## Good security and reproducibility habits

- Do not paste patient identifiers, tokens, private keys, or passwords into notebooks.
- Do not commit notebook outputs containing restricted data.
- Keep notebooks small enough that another person can review the reasoning.
- Put package versions in `environment.yml` or another reviewed environment definition.
- Use project membership rather than sharing another user account.
- Save durable outputs in project storage.
- Stop the notebook when finished; for a manually submitted session, cancel
  its Slurm job. Save project files before the session ends.

## Completion exercise

Using synthetic data:

1. Open a project notebook through **Analysis → Notebook**.
2. Select the compatible registered kernel and run a small analysis.
3. Save a notebook, a summary table and a figure in the project.
4. Restart the kernel and run from the beginning to check the saved method.
5. Retrieve the saved result in Files and stop the notebook session.
6. Explain which part should become a Workflow when repeated across samples.

For the optional command-line examples, validate the example structure first:

```bash
python3 exercises/interactive/validate-interactive-examples.py
```

Then start one manual Jupyter job, connect through its loopback SSH tunnel and
stop it with `scancel`. Do not run more than one notebook job for this exercise.

## Self-check questions

1. Why is a notebook kernel a Slurm workload even when the browser hides Slurm?
2. Why is a sampled plot safer than loading every row at once?
3. What should move from a notebook into a workflow?
4. Why should notebook listeners never become uncontrolled public services?
5. When is a GPU notebook justified?
6. Which notebook data must never be committed or pasted into support channels?
