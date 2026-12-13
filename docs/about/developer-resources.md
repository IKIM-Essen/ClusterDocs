# Developer resources for RCC projects

Build project code against RCC's documented interfaces and versioned capability
contracts. This applies to analysis repositories, client applications, managed
project applications, and work prepared with a coding agent.

Describe what the project needs: its scientific purpose, inputs and outputs,
software, resource expectations, data handling, and service requirements.
RCC assigns infrastructure and grants the relevant access through its approved
project and operating processes.

## Start with the published contracts

The RCC developer bundle contains the following resources. Read the contract
and versioned catalog together; a manifest or catalog entry is a description
of a supported request, not a grant of access to every project.

| Resource | Use it for |
|---|---|
| [Cluster integration guide](https://rcc.ikim.uk-essen.de/developers/cluster-integration.md) | Shell-host, Slurm, storage, software, transfer, and service responsibilities |
| [Cluster capability catalog](https://rcc.ikim.uk-essen.de/developers/cluster-capabilities.yml) | Logical interfaces and declared resource requirements |
| [Application and Agent Contract](https://rcc.ikim.uk-essen.de/developers/application-agent-contract.md) | Component classes, capability requests, and project/agent boundaries |
| [Application capabilities](https://rcc.ikim.uk-essen.de/developers/contracts/rcc/v1/capabilities.yml) and [component classes](https://rcc.ikim.uk-essen.de/developers/contracts/rcc/v1/component-classes.yml) | Compatible requests under the versioned contract |
| [Application manifest schema](https://rcc.ikim.uk-essen.de/developers/rcc-application-agent-manifest.schema.json) and [batch example](https://rcc.ikim.uk-essen.de/developers/contracts/rcc/v1/examples/slurm-batch.yml) | Prepare a versioned `rcc-app.yml` declaration |
| [Project handoff](https://rcc.ikim.uk-essen.de/developers/project-cluster-handoff.yml) and [handoff schema](https://rcc.ikim.uk-essen.de/developers/project-cluster-handoff.schema.json) | Record non-secret ownership, data, software, resource, and recovery requirements |
| [Managed application and database guide](https://rcc.ikim.uk-essen.de/developers/project-vhost-dbhost-integration.md) | Prepare an approved protected project application and any application-local database requirement |
| [Contract checker](https://rcc.ikim.uk-essen.de/developers/rcc-contract.py) | Validate the manifest and check the repository using the commands in the contract |

## What belongs in the project repository

Keep source code, workflow definitions, dependency locks, container build
information, tests, documentation, and the non-secret project handoff in source
control. Record dataset and reference identities without committing restricted
research data or credentials.

Use shared project storage for durable inputs, outputs, and workflow resume
state. Use job-local scratch only for temporary work, with explicit copying and
verification of required results before the job ends. An installed environment
on one worker is not a portable software definition.

The [software-development path](../paths/software-development.md) covers the
practical repository and workflow steps. The [seqdata walkthrough](../analysis/seqdata.md)
shows why a scientific workflow also needs explicit observation units,
measurement states, reference versions, and interpretation limits.

## What a client or coding agent may do

A project client or agent can prepare code and request the capabilities
available to the account and project. It should use logical interfaces,
explicit project context, and the versions declared in the contract.

If a required capability is absent from the application catalog, record it in
`unmet_requirements` with the reason and request the appropriate RCC review.
Do not fill the gap by inventing an endpoint, credential, network route,
privileged helper, or alternative scheduler.

For an external coding session, use only data or programming context approved
for that destination. A field name, schema, filename, or source identifier can
itself reveal private information. A safe example or released programming
projection does not authorize access to the underlying protected dataset.
See [RCC coding agents](../concepts/agents-and-mcp.md) and
[coding agents and data](../data/privacy-and-agents.md).

## What remains an RCC operating responsibility

RCC controls identity and project policy, scheduler configuration, physical
placement, storage backends, network access, certificates, and protected
credential delivery. Keep unresolved operator inputs unresolved in the
handoff; do not substitute a guessed hostname or copy infrastructure
configuration into a project repository.

For a protected application, use the managed application contract for trusted
RCC identity, project authorization, the assigned browser path, private
backend access, and any approved application-local database. Do not create a
second RCC login or expose a raw project filesystem through the application.
A recurring analysis can remain a scheduled workflow when it does not need a
persistent application.

## Report exactly what was tested

The published checker can establish that source inputs satisfy the selected
contract checks. It does not establish scientific correctness, effective
runtime permissions, successful cluster execution, or deployment approval.
The manifest's `deployment_authorized: false` is a declaration of that boundary,
not a switch for the project to enable deployment.

Keep test commands, outcomes, and limitations with the handoff. Distinguish
synthetic or local tests from an authorized RCC run, and a prepared application
from a service that operations has deployed and accepted. For scientific
work, retain the review of assumptions and results alongside the execution
evidence.
