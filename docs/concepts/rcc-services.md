# RCC services: where should I go?

RCC connects your account, projects, data, and analysis. Start at the
[RCC home page](https://rcc.ikim.uk-essen.de/), sign in with your RCC identity,
and choose the project that owns the work. The same project rules apply in
every interface.

## Choose a service

| Service | Use it to... |
|---|---|
| **Home** | Find RCC services and continue your work |
| **My RCC** | Check your account, project membership, security settings, and authorized requests |
| **Files** | Upload, browse, select, and download approved project data |
| **RCC Analysis: Notebook** | Explore data interactively in Python or R |
| **RCC Analysis: Workflow** | Run repeatable, scalable analysis and inspect its results |
| **Assistant** | Find guidance, understand an error, or prepare a supported request |
| **SSH / local VS Code** | Develop code, use a terminal, or submit Slurm work directly |
| **Documentation** | Learn a workflow or look up a procedure |

Services and actions depend on your project membership, project type, and
permissions. If an expected action is missing, check the selected project and
ask the project owner or RCC support to resolve it.

For your first result, follow [Your first 15 minutes](../getting-started/index.md).
Browser-only Files and Analysis work does not require an SSH public key.
Open OnDemand is retired; use the current Home links instead of old bookmarks.

## Files: project data in and results out

Use **Files** to upload an input, browse an authorized project folder, select
data for analysis, or download a result. The ordinary browser journey is:

1. Select the project and input in **Files**.
2. Open **RCC Analysis** and choose Notebook or Workflow.
3. Find the saved result in the same project through **Files**.

Files exposes approved project data, not the entire server filesystem. A
successful sign-in does not replace project membership or permission to
release data. For large or automated transfers, choose a suitable route from
[Storage and transfer](../reference/storage-transfer.md).

Read [RCC Files](rcc-files.md) for missing-project checks and transfer guidance.

## RCC Analysis: two ways to compute

### Notebook

Use **Notebook** for interactive exploration, figures, Python/R analysis,
inspection of intermediate results, and bounded development. RCC provides the
browser Jupyter environment and its Slurm allocation. You do not need to
create a tunnel, choose a worker, or expose a network port.

Save notebooks and useful outputs to the project. End the session when you are
done; closing a tab does not by itself release its allocation.

### Workflow

Use **Workflow** for repeated, many-sample, long-running, or unattended
analysis. Choose a reviewed workflow, supply approved inputs and parameters,
review the request, and follow the run through its results and logs. RCC runs
scheduled tasks through the governed execution path.

Move a successful interactive analysis into a workflow when it needs to be
repeated or scaled. Read
[RCC Analysis: notebooks and governed workflows](../analysis/rcc-analysis.md)
for the detailed steps.

### Use resources deliberately

Keep notebook allocations modest, avoid idle sessions and unused GPUs, and
use measurements to choose CPU, memory, and time requirements. Repeated
high-I/O temporary work belongs on job-local scratch when supported; required
results must return to the project before the job ends.

RCC can use aggregate utilization evidence to recommend a better execution
profile. Scientific results and interpretation still need the project team's
review.

## My RCC: your account and project actions

Use **My RCC** for account security, optional SSH public keys, project
membership, and the requests your role permits. Project owners and authorized
proxies use the same project model for membership and service requests.
Finding an action in the interface does not grant permission to execute it.

Read [Projects and supported actions](projects-and-capabilities.md),
[Delegated governance](delegated-governance.md), and
[How RCC authentication fits together](../reference/authentication-lifecycle.md).

## Assistant: guidance and supported help

Use the RCC Assistant to find documentation, interpret common failures, or
prepare a supported request. Give it the project context and a sanitized error
or example. Review generated analysis code and scientific assumptions.

An assistant or coding agent acts through the permissions and supported actions
available to your account. Natural-language requests do not create project
membership, administrator access, or permission to release data.

Read [RCC-internal coding agents](agents-and-mcp.md) and
[Guardians and AI-assisted support](../support/guardians-and-ai-assistant.md).

## Supporting services

| Service | Purpose and boundary |
|---|---|
| **Gitea** | Code, workflow source, documentation, tests, and approved software artifacts; repository permissions are separate from data membership |
| **Managed DataLad** | Versioned dataset state and large-file content for projects with the service enabled; archive and sharing approval remain separate |
| **Remote Files** | Native access from an enrolled Mac to Home and authorized Groups areas; bulk project datasets use project services |
| **Mac backup** | An additional encrypted Time Machine destination when enabled for your device; distinct from mounted Home/Groups folders |
| **Usage** | Approximate capacity and storage reporting for authorized administrators and approvers |
| **Coscine archive** | A reviewed, verified deposit of an approved retained dataset; no automatic deletion of the RCC source |

See [Gitea](rcc-gitea.md), [DataLad](../data/datalad-managed-service.md),
[Mac files and backups](../data/macos-rcc-backup.md),
[Usage reporting](../reference/usage-accounting.md), and
[RCC project to Coscine](../data/rcc-project-to-coscine.md).

## Two boundaries apply everywhere

**Authentication identifies you; authorization controls your access.** Browser
sign-in, SSH keys, and device credentials are different access methods. None
independently grants project or administrator rights.

**Project type controls the data-handling model.** Regular projects use their
approved compute and transfer services. Controlled Data projects use a separate
protected execution and reviewed output-release path. Ordinary Files,
notebooks, SSH, or DataLad do not provide that protected boundary. Read
[Regular and Controlled Data projects](project-types.md).

## What “Workbench” means

Workbench is the execution layer behind managed interactive sessions. Most
researchers use **Analysis → Notebook** without managing that layer directly.
For advanced session details, see [Workbench execution layer](workbench-interfaces.md).
For an editor, use local VS Code with Remote SSH; RCC does not provide a
browser-based VS Code IDE.
