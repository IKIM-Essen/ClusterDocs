# Class 10: R notebooks and large-data analysis

<section class="course-video-hero" id="watch-first">
  <p class="course-video-kicker">Recommended starting point · 2 min video</p>
  <h2>Watch the class first</h2>
  <p>Recommended R workflows, efficient table handling, reproducibility, and good cluster patterns. Watch the complete lesson, then use the written page below for copyable commands, exercises, and reference details.</p>
  <video controls preload="metadata" playsinline poster="../../assets/video-posters/class10.png" src="{{ media_base_url }}/RCC_Onboarding_Class_10_Video_Enhanced.mp4?v=ee5ab763">
    <track kind="captions" srclang="en" label="English captions" src="../../assets/captions/RCC_Onboarding_Class_10_Captions.vtt" default>
    Your browser does not support embedded video.
  </video>
</section>

Use **RCC Analysis → Notebook** with a registered R kernel to inspect,
visualize and explain project data. Move repeated or expensive computation to
**Workflow**. R code, data and figures remain ordinary project files.

Workflow authors can also use local VS Code over SSH for R scripts and batch
jobs. Open the code directory and exclude data, package libraries and generated
results from workspace-wide search and file watching.

## Learning goals

After this class, you can:

- select a registered R environment in JupyterLab;
- distinguish notebook environment preparation from command-line Conda use;
- analyse larger tables with `data.table`, DuckDB, Arrow, and `dplyr` patterns;
- build figures with `ggplot2`;
- separate exploratory notebooks from batch analysis;
- prepare R code that can be rerun by a colleague.

## Start an R notebook

1. Select the project and input files in **Files**.
2. Open **Analysis → Notebook → Open notebook**, then **Open JupyterLab**.
3. Open the R notebook and select a compatible registered R kernel.
4. Run a small calculation, save the notebook and its outputs in the project,
   then restart the kernel and rerun to check for hidden state.
5. Stop the session when finished.

The kernel's prepared environment supplies R and its packages. Internet
`install.packages()` and Bioconductor downloads do not run inside the
network-isolated notebook. Keep `DESCRIPTION`, package locks and helper scripts
with the source and use the
[environment preparation route](../analysis/external-notebooks.md#prepare-a-missing-environment)
for missing software. An R package does not automatically supply a browser
widget or a Shiny service.

## Optional: R batch analysis

For command-line work, start from the provided example:

```bash
cp -a examples/interactive-workflows/r my-r-analysis
cd my-r-analysis
sbatch r.sbatch
```

For a manually managed interactive R notebook, use the Jupyter example from
[Class 9](class-09-python-notebooks.md) with its declared R environment. This
advanced route uses a Slurm job and SSH tunnel.

## Handling larger tables

Do not begin by loading every file into memory. First check:

- file size;
- number of columns;
- expected row count;
- whether the file is compressed;
- whether the analysis needs all columns;
- whether the operation is streaming, grouped, or random-access.

Good starting points:

| Pattern | R tool | Why it helps |
|---|---|---|
| Fast delimited file input | `data.table::fread()` | Efficient and familiar. |
| Tidy transformations | `dplyr` | Clear pipelines for moderate data. |
| Larger-than-memory query | DuckDB | SQL over local files without loading everything. |
| Columnar data | Arrow | Efficient column selection and interchange. |
| Reproducible plotting | `ggplot2` | Stable, reviewable figures. |

## Reproducibility

Browser notebooks use registered R kernels prepared from reviewed software
inputs. The optional batch examples declare a Conda environment. Retain the
exact environment and package versions with the method. Larger R projects may
also use `renv` as a dependency record; prepare or restore dependencies through
the supported route before isolated computation. Keep active libraries with
many small files on local job storage or in a reviewed container.

## Copyable example

The course includes:

- `examples/interactive-workflows/notebooks/r-large-data.ipynb`
- `examples/interactive-workflows/r/analysis.R`
- `examples/interactive-workflows/r/r.sbatch`
- `examples/interactive-workflows/r/environment.yml`

The notebook demonstrates group summaries and a sampled figure. The batch example writes reproducible output into a results directory.

## Good cluster patterns for R users

- Request only the CPU and memory your script can use.
- Keep raw data compressed where tools support it.
- Avoid thousands of tiny temporary files on shared storage.
- Use node-local scratch for intermediate output.
- Save final tables and figures back to the project area.
- Use `sacct` after completion to compare requested and observed memory.

## Security habits

- Never store passwords or database credentials inside an `.RData` file.
- Do not publish notebooks with hidden patient identifiers in output cells.
- Do not reuse a colleague's RCC account to access a project.
- Use named project membership and named device accounts for instruments.

## Completion gate

Run:

```bash
python3 exercises/interactive/validate-interactive-examples.py
```

For the browser exercise, open the synthetic R notebook, run it with a
compatible kernel, save its figure and table, and retrieve them in Files.
For the command-line exercise, submit the R batch job once and verify its
result. Explain how the same method becomes a declared, repeatable Workflow
without changing its scientific choices.

## Self-check questions

1. When should you prefer DuckDB or Arrow over a plain data frame?
2. Why should active R package libraries avoid shared storage during computation?
3. Why does a plot usually use a sample rather than every row?
4. What information should be recorded so another person can rerun your R analysis?
