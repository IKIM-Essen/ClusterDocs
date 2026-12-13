# RCC Guardians and AI-assisted support

RCC uses automation to reduce repetitive support and operations work while
keeping consequential actions bounded.

## Getting help

Contact the RCC team in the **IKIM Cluster channel on Mattermost**. Do not post
credentials, private keys, restricted sample information, or other sensitive
project data there.

## Coding agent

Use the RCC Assistant for explanations, documentation, common Slurm
states/errors, supported environment/container problems, and transfer or
storage guidance. It can help prepare project requests and collect useful,
sanitized evidence for escalation.

Start with your goal, the selected project, and the error or run reference.
Use a small non-sensitive example when possible, and review any proposed
command or code before running it. An assistant's answer does not itself
approve access, data release, or a scientific method.

It can also help convert sanitized shell scripts or command collections into a
dry-run-capable Snakemake or Nextflow workflow with explicit inputs, outputs,
resources, tests, and a pinned Apptainer runtime. Start with the
[safe conversion handoff](../paths/from-shell-scripts.md#7-ask-for-conversion-help-with-a-safe-handoff).
Scientific method, parameters, reference data, and interpretation remain the
project team's responsibility.

## Guardians

Guardians observe scheduler, service, hardware, storage, and policy state.
Observation and action remain separate.

## Constrained actors

A Guardian does not receive unrestricted root simply because it can diagnose a
problem. Supported remediation uses named operations such as:

```text
drain node with reason
restart approved service
prepare archive plan
```

rather than arbitrary shell access.

## Escalation is valid

Success includes safe resolution, a useful explanation, preparation of a
guarded request, or correct recognition that a human operator is required.

For project actions, Guardians use the same authority model as users and
delegated proxies.

Keep credentials, private keys, authenticator secrets, and recovery codes out
of support conversations. Share project data only through the approved support
process and only when its data policy permits that exact disclosure.

If a request fails, retain its reference and the existing data. The assistant
or support team can explain the recorded outcome or route it to the authorized
owner; do not retry through a different identity or bypass an approval.
