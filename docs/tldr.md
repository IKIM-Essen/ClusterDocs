# RCC in brief

RCC is a shared research workspace for data, scientific software, scheduled
compute and AI-assisted work. The project keeps the people, permissions,
inputs, analysis and results together.

## Start in the browser

Sign in through **My RCC**, select an authorised project, open **Files** and
choose a notebook or workflow in **Analysis**. You do not need a terminal for
this path. Your account is personal; project membership is the way to work
with colleagues.

| You want to… | Start here |
|---|---|
| Create or recover your account | [Account enrollment](getting-started/account-enrollment.md) |
| Find data, upload an input or download a result | [RCC Files](concepts/rcc-files.md) |
| Explore data in Python, R or JupyterLab | [RCC Analysis](analysis/rcc-analysis.md) |
| Repeat a Snakemake or Nextflow pipeline | [Workflows](reference/software-workflows.md) |
| Bring a notebook from a paper, course or Git repository | [External notebooks](analysis/external-notebooks.md) |
| Use OpenCode, T3 or a local model | [Local AI and the RCC expert](analysis/local-and-rcc-ai.md) |
| Work in a local editor or terminal | [Client setup](getting-started/client-setup.md) and [SSH reference](reference/access-ssh-vscode.md) |
| Share research data or a result | [Sharing data](reference/data-sharing.md) |
| Transfer an instrument run | [Instrument data options](data/instrument-data-options.md) |
| Retain a completed dataset | [Archive in Coscine](data/rcc-project-to-coscine.md) |

## Accounts, groups and projects

An organisational primary group describes your affiliation. Unix file
ownership and supplementary memberships are implementation details of access;
do not infer collaboration rights from the single primary-group value printed
by a shell. Your project records its owner, members, purpose and data rules.

Use the project's membership controls to add a collaborator. External
collaborators use their own approved identities. Do not copy data into a
colleague's account to work around missing membership.

Read [users, groups and projects](reference/users-groups-projects.md) for the
complete model and [authentication](reference/authentication-lifecycle.md) for
sign-in, credentials and recovery. Follow the authentication options shown by
your RCC site; an SSH key and a browser credential serve different purposes.

## Put data in the right place

| Location | Use it for | Keep in mind |
|---|---|---|
| `/homes/<user>` | Personal settings and small personal work | Do not keep the only copy of team research here |
| `/groups/<group>` | Authorised group collaboration | Group access and lifecycle differ from a project |
| `/projects/<project>` | Shared datasets, workflow definitions, durable results and research records | This is the normal home for substantial team research |
| Job-local temporary storage | High-I/O intermediate work and disposable caches | Collect required results before the job ends; it is not an archive |
| Coscine | A selected archive with metadata, checksums and verified transfer | Archive acceptance and RCC cleanup are separate decisions |

Files and compute refer to the same authorised project data. Downloading a
small output to inspect it is different from synchronising an entire research
dataset to a laptop. Use a managed transfer or a bounded transfer to the shell
host for large inputs. The jump host is the connection gateway, not a bulk
data destination.

[Storage and transfer](reference/storage-transfer.md) explains the supported
routes, file permissions, small-file workloads and result collection.

## Use notebooks to explore and workflows to repeat

Notebook sessions run on allocated compute and can be reconnected to. Save
notebooks and useful results in durable project storage, and stop the session
when finished. Closing a browser tab does not necessarily stop the allocation.

A workflow records its code version, inputs, parameters, software environment
and outputs. Use a project catalogue workflow for a recurring analysis, or
prepare your own Snakemake or Nextflow workflow. Scientific parameters such as
the input cohort or reference database are distinct from the execution
settings used by the scheduler.

For imported code, inspect the source and declared dependencies before running
it. Preparing an environment and registering a kernel are explicit steps;
uploading a ZIP does not make every dependency or graphical feature available.
Use [the external-notebook guide](analysis/external-notebooks.md) when following
an existing tutorial or paper.

## Let RCC schedule computation

Browser tools arrange scheduled execution for you. Advanced users can use
`sbatch` for unattended batch work and `srun` for an attended allocation. Keep
substantial computation off the login and shell hosts.

Start small, measure memory, CPU, GPU and I/O needs, then scale. Use `cpu_short`
for work up to two hours and a suitable regular partition for longer bounded
jobs. Shared and opportunistic capacity can wait or be reclaimed; keep long
work restartable and preserve checkpoints where appropriate.

See [practical Slurm jobs](course/class-05-slurm.md),
[shared compute](reference/how-shared-compute-works.md) and
[efficient local I/O](course/class-14-efficient-io.md).

## Keep AI's three locations clear

| Question | Why it matters |
|---|---|
| Where does the model run? | A local model uses your machine; an RCC endpoint performs inference on RCC resources |
| Where do tools run? | A coding client can execute local tools; an authorised RCC tool can act in its own project context |
| Where is the data? | Only the selected prompt, context or explicitly transferred files reach another component |

A local client can ask a larger RCC model for help without turning the laptop
into a GPU worker. Model requests, job submission and file transfer are
different operations. MCP is an interface for exposing tools and resources;
it does not pool GPU memory or automatically grant project access.

Use the [local and RCC AI guide](analysis/local-and-rcc-ai.md) for OpenCode,
T3, local models and the RCC expert. Check model and tool scope before using
real data. An AI-generated script still needs inspection, a small test and
scientific validation.

## Keep the science traceable

The [seqdata example](analysis/seqdata.md) follows wastewater and freshwater
observations through analysis alongside environmental and clinical isolates.
KLEM is the hospital's downstream WWTP; Dinslaken is a separate catchment.
Composite influent, grab wastewater and freshwater samples need distinct
metadata and interpretation.

Record missing measurements as missing. Preserve denominators, assay panels,
sampling method, time precision, reference versions and quality-control
decisions. A resistance-gene annotation is not automatically phenotypic
resistance. Genomic similarity or a shared time trend does not establish a
transmission route or a patient diagnosis.

## Transfer, publish and archive with the project

Registered instruments and acquisition computers use approved transfer routes,
including project-scoped Samba shares or a supported vendor export. The lab
network provides specific service paths; it is not general access to every
RCC host. See [the instrument guide](course/class-16-wet-lab-data-workflows.md).

A protected application needs a named project owner, a reviewed runtime and
an appropriate access boundary. A running notebook or development server is
not a published service. Follow [project applications](course/class-08-vhosts.md)
when colleagues need a browser interface.

For an archive, select the files deliberately, record provenance and checksums,
transfer to the approved Coscine resource and verify receipt. Keep the RCC copy
until the archive and retention decision are complete. A backup, a shared
folder and a research archive solve different problems.

## Ask for help with a small, useful diagnostic

Use the [troubleshooting guide](reference/troubleshooting.md) and
[RCC support](support/guardians-and-ai-assistant.md). Include the task, selected
project where appropriate, job ID or support code, and a sanitised error.
Do not post credentials, patient identifiers or unrestricted research logs.

Before transferring biomedical data, confirm that the project's approved
governance covers RCC and the intended use. Keep direct identifiers and
re-identification keys outside RCC. The
[biomedical-data admission guide](security/rcc-biomedical-data-admission.md)
sets out the practical decision path.
