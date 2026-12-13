# Interactive Python, R, Jupyter and Shiny examples

Start with [RCC Analysis](../analysis/rcc-analysis.md): choose project data in
Files, open a Notebook with a compatible registered Python or R kernel, and
save results in the project. Use Workflow for repeated or unattended work.

The course examples use synthetic data. You can upload the notebooks and their
supporting files to a project for browser exploration, or use the supplied
Slurm scripts for command-line practice.

## Included examples

| Directory | Purpose |
| --- | --- |
| `examples/interactive-workflows/notebooks` | Synthetic Python and R notebooks with sampled distributions, Bray–Curtis PCoA and waterfall visuals |
| `examples/interactive-workflows/python` | Python batch analysis with a Conda environment declaration |
| `examples/interactive-workflows/r` | R batch analysis with a Conda environment declaration |
| `examples/interactive-workflows/jupyter` | Optional manually managed JupyterLab allocation and loopback SSH tunnel |
| `examples/interactive-workflows/shiny` | Shiny development allocation and loopback SSH tunnel |

## Use the notebooks in the browser

1. Copy the notebook and any required sibling modules or data into a new
   project folder in Files.
2. Open **Analysis → Notebook → Open notebook**, then **Open JupyterLab**.
3. Select a registered kernel containing the notebook's required packages.
4. Inspect the cells, run a small example and save its notebook, table and figure.
5. Restart the kernel and rerun from the beginning, then stop the session.

Use [external notebooks and software](../analysis/external-notebooks.md) if the
source needs a prepared environment or interactive graphics. A course
`environment.yml` is a dependency declaration; it does not install packages in
the browser session or fix every transitive version. Retain the resolved lock
and selected environment for reproducible work.

## Use the command-line examples

The Python and R batch scripts use `cpu_short` for short jobs. Jupyter and
Shiny use bounded `interactive` allocations for attended work. Follow
[Class 9](../course/class-09-python-notebooks.md) for the manual Jupyter tunnel
and [Class 11](../course/class-11-shiny.md) for Shiny development. Keep loopback
listeners and tokens enabled and stop the jobs when finished.

Maintain project applications through the
[governed vhost process](../course/class-08-vhosts.md). A development tunnel
ends with its job and is not the team's maintained service.

## Keep useful results

Save final outputs in the project and keep source, parameters, package locks
and input identities with them. Use local scratch for temporary computation
and retain the state required for workflow resume. Convert repeated notebook
steps into a declared Workflow before scaling across a cohort.
