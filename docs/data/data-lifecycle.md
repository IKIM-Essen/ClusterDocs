# The RCC data lifecycle

RCC treats data movement and storage as part of the project rather than as
unrelated copies.

```text
instrument / facility / collaborator
        -> governed ingest
        -> active project data
        -> scheduled analysis
        <-> approved managed transfer
        -> publication / archive
        -> restore when needed
        -> governed disposition
```

## Lab VLAN

Where direct research-instrument integration is configured, RCC uses the
dedicated campus **Lab VLAN**. It is an acquisition path, not a way to turn
instrument-control computers into general compute nodes or unrestricted storage
clients.

Instrument integration should define project destination, completion detection,
retry/resume, counts, checksums or equivalent verification, ownership,
monitoring, and retention.

## Active data and scratch

Durable research inputs and results belong under the approved project.
Personal configuration and small private work belong in Home; organizational
documents and small shared resources belong in authorized Groups areas.
Node-local `/local` is temporary job-local work where documented. Return
required results and provenance to the project before the job ends.

Working storage, backup, and archive serve different purposes. Confirm the
recovery and retention arrangements for the exact project; a mounted folder
or synchronized copy alone is not proof of a recoverable backup.

## Managed transfer and Globus

Large or restartable transfers should use a managed transfer route. Globus is
part of the transfer plane where enabled.

Transfer does not remove project ownership, data classification, endpoint
policy, verification, or provenance.

## Archive

Archive is a project lifecycle transition, not "move old files somewhere."

A useful state model is:

```text
planned -> validated -> transferring -> verified -> archived
```

Finalization requires verification and acceptance of the deposited copy.

## Coscine

Coscine is an archive target for eligible datasets using the reviewed
[RCC-to-Coscine flow](rcc-project-to-coscine.md). Select a resource whose data
storage, metadata, access, allocation, and retention match the project.
Verify the deposited copy and record acceptance before applying the archive
state or deciding what to retain on RCC. Archive acceptance does not itself
authorize deleting the RCC source.

## Research Objects are optional

An archive does not require every project or workflow to create an RO-Crate.
Research Objects are used when they add value for publication, important
workflow checkpoints, handoff, preservation, or project closure.

See [Research Objects and FAIR data](research-objects-fair.md).
