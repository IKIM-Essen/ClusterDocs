# Data analysis path

Start with **Files → Analysis → Notebook or Workflow → Files**. Use this path
to explore research data, run statistical analyses, create figures, train or
evaluate models, and produce reproducible project results.

An RCC account, browser sign-in and membership of an eligible project are
enough for the browser route. Start with
[RCC Analysis: notebooks and workflows](../analysis/rcc-analysis.md) for the
step-by-step instructions.

## 1. Choose a project and bring the data

In Files, select the project that owns the work. Upload or select the inputs
with their metadata and sample sheet. Keep authoritative data and final results
in project storage. The project owner determines whether the data and purpose
fit the project's permissions and classification.

| Learn | Why it matters |
| --- | --- |
| [Class 13: biomedical data privacy](../course/class-13-biomedical-data-privacy.md) | Check the data and access rules before using a dataset |
| [Class 16: instrument handoff](../course/class-16-wet-lab-data-workflows.md) | Preserve acquisition metadata and verify transferred bytes |
| [Class 17: data lifecycle](../course/class-17-data-lifecycle.md) | Retain a documented scientific record and archive deliberately |

## 2. Explore in Notebook

Open **Analysis → Notebook**, confirm the project and choose **Open notebook**.
Use JupyterLab to inspect inputs, make a small summary, plot a subset and test
an idea. Save the notebook and outputs in the project, and stop the session
when you finish. Closing the browser alone does not save in-memory state or
stop the computation.

[Class 9](../course/class-09-python-notebooks.md) covers Python notebooks,
large tables, statistics and graphics.
[Class 10](../course/class-10-r-analysis.md) covers R notebooks, statistical
analysis and reporting. You can also
[bring an existing notebook, module or upstream tutorial](../analysis/external-notebooks.md).
Keep its source files together, select a compatible registered kernel, and
prepare missing dependencies before entering the network-isolated session.

For a research example connecting environmental and clinical-isolate evidence,
follow the [seqdata walkthrough](../analysis/seqdata.md). It distinguishes what
was measured from what a study can infer.

## 3. Repeat or scale in Workflow

Choose **Workflow** when work is repeated across samples, unattended,
long-running, resource-intensive or needed as a reproducible project result.
Select the data, workflow and scientific parameters, review the run summary,
and choose **Run analysis**. RCC handles the execution plan and records the
run. Return through **Your analyses** to retrieve its results.

If your method is in scripts or a document of commands, use
[from shell commands to a repeatable workflow](from-shell-scripts.md).
For notebook methods, use
[preparing a notebook for Analysis](../analysis/external-notebooks.md#turn-a-notebook-into-a-workflow).
Retain the scientific choices and expected outputs during conversion; adding
a workflow engine does not validate the method.

[Class 2](../course/class-02-workflows.md) teaches project organization and
reproducibility. Workflow authors can continue with
[Class 6: Snakemake](../course/class-06-snakemake.md) or
[Class 7: Nextflow](../course/class-07-nextflow.md).

## 4. Use resources efficiently

Start small and measure before scaling. Load the columns or records needed,
summarize before plotting, and avoid repeated full scans of large shared files.
Use [Class 3](../course/class-03-performance.md) for CPU, RAM and GPU decisions,
[Class 14](../course/class-14-efficient-io.md) for local scratch and safe result
publication, and [AI and data science](../reference/ai-data-science.md) for
model development and evaluation.

RCC selects normal browser resources. For advanced workloads, choose resources
that the software can use: extra CPUs do not speed single-threaded code, and a
GPU helps only when the method and data benefit. Turn repeated manual notebook
runs into a workflow before expanding to a large cohort.

## 5. Keep, share and reuse the result

Keep code, input identities, parameters, environments, reference versions,
quality checks and outputs together. Use notebook templates for reusable code,
evidence snapshots for saved notebook records, and workflow run records for
repeatable execution. A saved snapshot or analysis reference is not proof of
reproduction.

Use [data sharing](../reference/data-sharing.md) for selected results and
[Class 17](../course/class-17-data-lifecycle.md) for retention and archiving.
When the team needs a maintained application, see
[Class 11: Shiny](../course/class-11-shiny.md),
[Class 12: notebook to service](../course/class-12-notebook-to-service.md) and
[Class 8: project vhosts](../course/class-08-vhosts.md).

## Optional command-line route

SSH, [VS Code](../getting-started/vscode.md) and
[direct Slurm](../course/class-05-slurm.md) are useful for development and
specialized workflows. They are optional skills for browser users. The manual
Jupyter tunnel instructions in Class 9 cover users who choose to manage their
own bounded session.
