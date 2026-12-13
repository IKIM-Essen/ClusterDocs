# RCC Analysis: notebooks and workflows

Use **RCC Analysis** to explore project data in a notebook or run a repeatable
scientific workflow. Start in **Files**, select or upload your project inputs,
open **Analysis**, and return to Files for the saved results.

[Open RCC Analysis](https://rcc.ikim.uk-essen.de/analysis/)
or open **Files** from [RCC Home](https://rcc.ikim.uk-essen.de/).

## Choose how to work

| Your task | Start here | What you keep |
| --- | --- | --- |
| Inspect data, calculate summaries, make figures or try an idea | **Notebook** | Notebook, code, figures and tables saved in the project |
| Repeat an analysis across samples, run unattended or produce a result others can reproduce | **Workflow** | A separate run with recorded inputs, workflow revision, settings and outputs |
| Bring an existing notebook, Python module or tutorial | [External notebooks and software](external-notebooks.md) | The complete source package and its compatible environment |
| Compare wastewater, freshwater and isolate evidence | [seqdata research walkthrough](seqdata.md) | A frozen study release with explicit evidence and interpretation limits |
| Develop a workflow with direct scheduler control | [Snakemake](../course/class-06-snakemake.md) or [Nextflow](../course/class-07-nextflow.md) | Versioned workflow code, run state and provenance |

Browser work requires an RCC account, browser sign-in and membership of an
eligible project. SSH is optional for this route. You do not need to choose a
worker, open a tunnel, copy a Jupyter token or enter scheduler settings.

## 1. Start with the right project

Open **Files** and select the project that owns the data and results. Upload the
required inputs into a clearly named project folder, keeping accompanying
metadata and sample sheets together. Use the project's approved transfer route
for instrument output and large datasets; see
[storage and transfer](../reference/storage-transfer.md).

Open **Analysis** for that project. RCC uses your eligible project automatically
when there is only one; otherwise choose it from the project list. A project
link carries context, while your current membership determines access.

Files and Analysis share the project access model. Ordinary Files exposes
eligible Regular projects; a missing project or dataset is not a request to
copy the data into another project. Check the selected project, membership and
data classification with the project owner. Controlled Data uses its approved
access route.

## 2. Explore in Notebook

1. In **Analysis → Notebook**, confirm the project and choose **Open notebook**.
2. Wait for the session to be ready, then choose **Open JupyterLab**.
3. Open an existing `.ipynb` in the project or create a notebook with an
   available Python or R kernel. Keep the notebook's helper modules and small
   input files in their original relative locations.
4. Inspect the code and inputs before running cells. Work with a small subset
   first, then check memory use and runtime before increasing the workload.
5. Save the notebook and any figures or tables in the project. Reopen them from
   Files to check that you have saved the files you need.
6. Choose **Stop notebook** when finished.

Your session has bounded resources and a time limit shown under **About
notebook resources**. You can reopen a running session after leaving the page.
Stopping or expiry ends the live processes and in-memory state; saved project
files remain. Save before the limit and do not treat an open browser tab as a
durable record.

### Packages, kernels and graphics

Select a registered kernel whose software matches the notebook. The notebook
server and the scientific Python or R environment are separate: a package
available in one kernel need not be available in another.

Notebook computation runs without internet access. Obtain data, models and
dependencies through the approved preparation route **before** running the
analysis. An upstream `pip install`, `install.packages()`, download cell or
cloud API call needs preparation or adaptation. Keep requirements and lock
files with your source; do not install into the managed runtime.

Standard static plots and supported interactive graphics use Jupyter output.
Interactive charts also need their browser assets in the prepared environment.
A Python import alone does not establish that a widget, desktop window or GPU
application is supported. See [external notebooks and software](external-notebooks.md)
for the import steps, graphics options and compatibility limits.

### Save a reusable or finished notebook

Saving the `.ipynb` keeps your working file. For a fixed project record, use
**Finished notebooks → How to save a finished notebook** on the Notebook page:

- **Template** keeps the code with outputs cleared for reuse.
- **Evidence** retains the saved notebook and a readable results page.

Save the notebook in JupyterLab first, then follow the displayed command in a
terminal in that same session. Snapshots are shared with the project. Review
code, outputs and metadata for restricted content before creating one.

A snapshot records the saved source and selected kernel environment. It does
not establish which environment ran earlier cells, whether outputs were edited,
or that the analysis has been independently reproduced. Restart the kernel and
run the notebook from beginning to end when checking reproducibility, and use
a workflow for repeatable project results.

Sharing a finished notebook beyond the project uses **Request publication** and
the project-lead review described on the Notebook page. Publication makes it
readable by other signed-in RCC users; it does not grant access to its original
project inputs. See [data sharing](../reference/data-sharing.md).

## 3. Run a Workflow

1. Open **Analysis** and select the project.
2. Choose a prepared project workflow, or use **Start with your data** to find
   a workflow compatible with the selected inputs. **Find another workflow**
   and **Browse global catalogue** help you discover alternatives.
3. Select the input dataset or prepared sample sheet. If files are present in
   Files but absent from the data list, use **Make other project files
   available** and follow the instructions for the dataset description.
4. Continue to scientific settings. Review the exact workflow revision,
   input selection, scientific parameters, expected outputs and relevant
   warnings. Choose the method and parameters that answer your question.
5. Choose **Run analysis**. RCC selects the reviewed execution plan and runs
   the work through Slurm.
6. Follow the run in **Your analyses**. On completion, inspect the result
   summary and open the results in Files.

Workflow labels such as approved, supported or recommended help you choose an
appropriate method and support route. They do not establish clinical validity
or change who may access the data. A workflow found in the global catalogue
still needs to be available for your project and compatible with its inputs.

If the method you need is missing, choose **Add a workflow**. You can provide a
published workflow, **My commands or script**, or **A notebook**. Preparation
produces information and source for review; a new method becomes runnable
after it is added to the project. Keep the scientific inputs, outputs and
parameters explicit. See [from shell commands to a workflow](../paths/from-shell-scripts.md)
and [preparing a notebook for Analysis](external-notebooks.md#turn-a-notebook-into-a-workflow).

## 4. Follow progress and recover carefully

| Status | What to do |
| --- | --- |
| **Preparing** | RCC is preparing the run; keep this run rather than submitting it again |
| **Waiting for compute** | The request is queued; waiting does not mean the analysis has failed |
| **Running** | Return to this run to follow progress; the browser can be closed |
| **Finishing results** | Wait for result collection and the final state |
| **Complete** | Inspect the declared outputs and scientific quality checks |
| **Stopped** | Treat partial files as incomplete until reviewed |
| **Needs attention** | Read the message and use **Copy details for RCC support** if help is needed |

Use **Stop analysis** when you need to end a run and wait for confirmation.
After a browser connection error, reopen **Your analyses** and check the
original run before trying again. An uncertain page response is not evidence
that the job was never submitted.

### Repeat, compare and resume

Use **Use these settings** on a completed run to prepare another analysis.
Review the inputs, method and parameters again before submitting. The new run
has its own identity and results; it does not overwrite the previous run.
**Compare saved settings** compares the recorded scientific settings of two
selected analyses. Matching settings alone do not prove matching input bytes,
environments or results.

Resuming an interrupted workflow is different from starting another run. A
resume can reuse valid completed tasks only while its required workflow state,
inputs and software remain available. Follow the workflow's recovery guidance;
command-line users can consult [Snakemake recovery](../course/class-06-snakemake.md)
and [Nextflow resume](../course/class-07-nextflow.md). Do not delete work state
or start duplicate controllers to recover a run.

## 5. Keep results and provenance together

Workflow outputs live in a new project run folder. Its filesystem location is
`/projects/<project>/rcc-analysis/<run-id>/`; browser users can use the result
links without typing this path. Preserve the result bundle, source revision,
input identities, scientific parameters, software/environment versions,
reference databases, logs and quality checks required by the method.

Use **Save analysis reference** for reference metadata about a completed run.
That reference is separate from the data, software, Methods and an observed
reproduction. Keep the full research record when preparing a paper or archive.

For a notebook, save both the explanation and the code that produces its
figures. For a workflow, inspect the actual outputs and method-specific checks;
successful execution does not establish a scientific conclusion. Retain
excluded samples, missing observations and unsuccessful analyses when they are
needed to interpret the study.

Continue with [the data analysis learning path](../paths/data-analysis.md),
[the seqdata walkthrough](seqdata.md) and
[the research data lifecycle](../course/class-17-data-lifecycle.md).

## Advanced interfaces

Direct [Slurm](../course/class-05-slurm.md), managed
[Snakemake](../course/class-06-snakemake.md), managed
[Nextflow](../course/class-07-nextflow.md) and
[local VS Code over SSH](../getting-started/vscode.md) remain available for
workflow developers and users who need them. They use the same project
permissions and durable storage. The browser route handles routine resource
selection; advanced requests should reflect measured CPU, memory, GPU and I/O
needs. See [efficient I/O](../course/class-14-efficient-io.md).
