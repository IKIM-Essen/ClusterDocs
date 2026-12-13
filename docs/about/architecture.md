# RCC architecture and responsibilities

RCC connects user interfaces, project permissions, scheduled computing,
research storage, and managed services. Each part has a defined responsibility
so that a convenient interface does not silently change who may access data
or operate infrastructure.

## Follow one analysis through RCC

Consider a seqdata study release: an approved export is available to a named
project, a researcher explores it, and a workflow produces a retained result.
The same project context follows the work through these layers.

| Layer | Responsibility | What it means for the researcher |
|---|---|---|
| Account and project | Identify the person, membership, role, approved purpose, and enabled services | Signing in identifies you; the selected project determines access |
| Files and Analysis | Present approved data, notebook sessions, workflow requests, and results | Choose the project and scientific task without selecting a physical worker |
| Scheduled compute | Run bounded work through Slurm and record its execution | A browser session and an SSH shell do not provide unlimited compute |
| Research storage | Keep durable inputs, results, and provenance in the project; provide temporary job-local work where appropriate | Save required outputs to the project before an allocation ends |
| Managed services | Provide approved project applications, source control, dataset services, and transfers | Each service retains its own relevant permissions and operating requirements |
| Operations and recovery | Maintain infrastructure, observe service state, and carry out authorized repairs | Use the recorded run or request reference to resolve a failure |

For the detailed user journey, read [RCC Analysis](../analysis/rcc-analysis.md)
and [the seqdata walkthrough](../analysis/seqdata.md).

## Project work and infrastructure administration are separate

A researcher or coding agent can prepare code, choose approved inputs, submit
supported work, and inspect its outcome within the account's permissions.
Those actions do not grant control over identity systems, scheduler policy,
network rules, storage backends, credentials, or service placement.

Project leads can delegate specific actions to authorized proxies. A proxy
receives that scope, including any limits and required approvals, rather than
general administration. See [Projects and supported actions](../concepts/projects-and-capabilities.md)
and [Delegated governance](../concepts/delegated-governance.md).

A project application must also retain the project boundary. Its own code or
user interface cannot grant membership, turn a browser session into an API
credential, or expose a raw storage tree. Developer requirements are described
in [Developer resources](developer-resources.md).

## Storage follows the work's purpose

Home stores personal settings and small private work. Groups stores authorized
organizational documents and common resources. Projects stores bulk research
inputs, shared analysis, and durable results. Job-local storage supports
temporary computation and cannot hold the only useful copy of a result.

These locations are not interchangeable backup or archive guarantees. A team
checks the recovery and retention arrangements for its project, verifies data
transfers, and records acceptance of a retained deposit before a separate
cleanup decision. See [Storage and transfer](../reference/storage-transfer.md)
and [RCC project to Coscine](../data/rcc-project-to-coscine.md).

## Project type changes the data-handling route

Regular projects use their approved ordinary services. Controlled Data
projects use a separate protected execution and reviewed output-release
boundary. Ordinary Files, notebook, SSH, or DataLad access does not create that
protected boundary. Choose the assigned route for the project's recorded type;
see [Project types](../concepts/project-types.md).

## Execution evidence and scientific evidence

A run record can identify the inputs, software, parameters, execution outcome,
and produced artifacts. It helps explain what the system did. Scientific
review determines whether the method and evidence support the conclusion.

In seqdata, for example, retaining a frozen reference collection and a callable
region makes a genomic comparison interpretable. A successful comparison still
needs suitable sampling, epidemiological context, and an appropriate analysis
design before it supports a claim about transmission or source.
