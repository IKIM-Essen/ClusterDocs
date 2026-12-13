# Software development path

Use this path when your main goal is to build reproducible research software,
workflow automation, containers, protected applications, Shiny interfaces, or
model-backed services.

Use [VS Code with Remote - SSH](../getting-started/vscode.md), your team's
editor or an authorized RCC browser workspace. Open the smallest useful repository,
exclude data and generated trees from search and file watching, and submit
sustained work from the integrated terminal through Slurm.

For coding assistance, use [OpenCode or T3](../analysis/local-and-rcc-ai.md).
Start with a small local model for public code, select a more capable local
model when the computer supports it, or explicitly consult the shared RCC
expert. Keep work on protected data inside the authorized RCC project session.

## 1. Build the shared foundation

| Step | Learn | Why it matters |
|---|---|---|
| [Class 1](../course/class-01-safe-access.md) | Safe SSH and VS Code Remote SSH | Develop through an individual, verified account |
| [Class 2](../course/class-02-workflows.md) | Project structure, Git, and environments | Make changes reviewable and repeatable |
| [Class 5](../course/class-05-slurm.md) | Slurm execution patterns | Keep sustained work off login hosts |
| [Class 6](../course/class-06-snakemake.md) | Managed Snakemake | Turn dependency graphs into bounded Slurm jobs |
| [Class 7](../course/class-07-nextflow.md) | Managed Nextflow and nf-core | Run reviewed pipelines through Slurm and Apptainer |
| [Class 4](../course/class-04-containers.md) | Immutable Apptainer images | Package reviewed runtimes reproducibly |

## 2. Use source control deliberately

Read [RCC Gitea: source control inside RCC](../concepts/rcc-gitea.md) for the
stable source-control model.

The key boundaries are:

- RCC browser identity and repository ACLs are separate;
- project filesystem membership does not automatically grant repository write
  access;
- Git/OCI browser sessions do not become general machine credentials;
- credentials and research datasets do not belong in Git history; and
- users should depend on the stable RCC service identity rather than a
  transitional physical host.

Open your team's repository through the RCC Gitea service and request the
specific repository role you need. Keep datasets in their project storage and
link code to the input version and workflow result.

## 3. Choose the software shape

The optional [account setup patterns](../reference/account-starter-setups.md)
describe reviewable shell, prompt, Conda, and bounded Shiny practices.

For existing scripts or command collections, start with the
[script-to-workflow conversion guide](from-shell-scripts.md).

| Goal | Continue with |
|---|---|
| Batch analysis or dependency graph | [Class 6: Snakemake](../course/class-06-snakemake.md) |
| Reviewed Nextflow or nf-core pipeline | [Class 7: Nextflow](../course/class-07-nextflow.md) |
| Python analysis package or notebook workflow | [Class 9: Python](../course/class-09-python-notebooks.md) |
| R analysis package or report | [Class 10: R](../course/class-10-r-analysis.md) |
| Shiny application | [Class 11: Shiny](../course/class-11-shiny.md) |
| Protected project application or API | [Class 8: project applications](../course/class-08-vhosts.md) |
| Notebook or model used as a service | [Class 12: notebook to service](../course/class-12-notebook-to-service.md) |
| I/O-intensive workflow or temporary database | [Class 14: efficient local I/O](../course/class-14-efficient-io.md) |
| Storage-path or cache diagnosis | [Class 15: storage architecture](../course/class-15-storage-architecture.md) |
| Versioned large-dataset state | [Managed DataLad](../data/datalad-managed-service.md) for the project's selected datasets |

## 4. Design for review and operation

Keep configuration separate from code. Validate inputs, bound CPU, memory,
storage, request size, concurrency, and execution time. Run expensive work
through Slurm and return later for results instead of keeping a web request
open. Use read-only inputs and narrowly scoped write locations.

Record dependencies, image digests, migrations, tests, logs, health checks,
backup expectations, and an owner. Never embed credentials, patient identifiers,
internal topology, or project data in Git or container images.

## 5. Review AI-assisted changes

Give a coding agent one concrete task, the allowed paths and a test that would
demonstrate the result. Review its diff and run the project's focused checks.
Preserve the environment, commands and outputs so a colleague can repeat the
work. Use [Class 18](../course/class-18-coding-agents.md) for a synthetic example
when seeking off-site help.

Model inference, tool execution and data access are separate. A model running
in RCC does not automatically put a laptop's tools inside RCC, and MCP does
not grant arbitrary project or scheduler access. Read
[Coding agents and MCP](../concepts/agents-and-mcp.md) when connecting tools.

## 6. Publish through the governed route

Use [Class 8](../course/class-08-vhosts.md) to prepare the application contract
and request the appropriate project application or API. Name an owner, describe
the audience and data, and provide reproducible build and operational details.
Authentication, reverse proxying, TLS, logging, lifecycle management, data
protection and incident handling remain part of the RCC service boundary.
