# Notebook sessions and interfaces

Use **RCC Analysis → Notebook** for interactive work in JupyterLab. RCC creates
a bounded Slurm allocation and connects your browser to it. “Workbench” is the
name of the underlying session machinery; you do not need a separate Workbench
account or product to open a notebook.

For the complete user procedure, start with
[RCC Analysis: notebooks and workflows](../analysis/rcc-analysis.md).

## What belongs to a session

A Notebook session belongs to you and one authorized RCC project. JupyterLab,
its kernels, subprocesses and terminal run inside the same allocation. Your
project files are shared according to project permissions; the live session is
yours. Share saved work through project files or finished notebook snapshots
rather than sharing an account or session connection.

| Interface | Use it for |
| --- | --- |
| **Notebook** page | Open, reopen and stop your session; discover tutorials and finished notebooks |
| JupyterLab file browser | Open notebooks and project files |
| Jupyter kernel selector | Choose a registered Python or R environment that matches the analysis |
| Jupyter terminal | Advanced commands within the same bounded session |
| **Workflow** | Repeatable, unattended or many-sample analysis |
| Local editor over SSH | Full IDE development using the separately configured SSH access route |

## Saved files and live state

You can leave the Notebook page and reopen a running session. Saving a notebook
preserves its file; it does not preserve every live variable or background
process. Stop, expiry or reclamation ends that live state. Save durable outputs
in the project before the session ends, and use a template or evidence snapshot
when you need a fixed record.

RCC shows the session's resources and time limit under **About notebook
resources**. Stop idle work with **Stop notebook**. Use Workflow when a task
becomes long-running, unattended, repeated or important for others to rerun.

## Software and network access

The Notebook environment is network-isolated. Prepare external code,
dependencies, reference data and models before running them. Registered
scientific kernels carry their own software; the notebook server's environment
is separate. Imported code remains code you need to inspect before execution.

The terminal uses the same identity, project permissions, resources and network
boundary as notebook cells. It does not provide a second login route or
additional access. Opening a terminal cannot make an unavailable package,
network service or graphical application available.

Read [external notebooks and software](../analysis/external-notebooks.md) for
package preparation, graphics, tutorials and reusable notebook workflows.

## The access boundary

RCC checks current project membership when opening a session and connecting to
it. Jupyter does not expose a public worker port or require you to copy its
private token. Project permissions, isolated execution and the authenticated
browser connection govern access around Jupyter.

Notebook code executes with your authority. Review imported source, keep
credentials out of notebooks, and do not assume that hiding a terminal makes
unreviewed code safe. A browser link or copied notebook does not grant access
to another project's data.

## Other supported interfaces

Use [VS Code over SSH](../getting-started/vscode.md) when you need a full local
IDE. Use [Class 9](../course/class-09-python-notebooks.md) for a manually managed
Jupyter session and tunnel, or [Class 5](../course/class-05-slurm.md) for direct
Slurm. These interfaces retain the same project access, resource and result
storage responsibilities.
