# Managed DataLad on RCC

DataLad is RCC's managed project service for reproducible datasets and large-file
content. It combines Git/DataLad dataset history with an RCC-approved storage
provider so researchers can record **which dataset state** an analysis used
without forcing large research files into ordinary Git history.

DataLad is enabled separately for each eligible project. Check the project's
service state in My RCC and follow its dataset access instructions. A provider
selection or pending request alone does not grant storage or access.

## What problem DataLad solves

A normal project directory tells you where files are now. DataLad can additionally
record a dataset's history, identity, file-content references, and reproducible
state.

That is useful when you need to answer questions such as:

- Which exact input dataset did this analysis use?
- Which files changed between two analyses?
- Can another researcher obtain the same dataset state later?
- Can a result/provenance record point to an immutable dataset revision?

## Dataset metadata and large content are different

A DataLad dataset uses Git for small metadata/history and git-annex-compatible
storage for large content.

Conceptually:

```text
Git / DataLad history
       |
       +--> file identities / revisions / provenance
       |
       +--> large content held by an RCC storage provider
```

Do not solve large-data versioning by committing FASTQ, BAM, imaging datasets,
or other large binary trees directly into Git.

## RCC manages the provider

RCC manages reviewed storage-provider profiles. The available profile for your
project can use:

- **RIA/POSIX** — DataLad/RIA-style backend storage;
- **S3 annex** — object-native git-annex content in an RCC-managed S3 bucket;
- **hybrid** — a reviewed combination where the deployment supports it.

Use the provider enabled for your project. A requested provider change needs
its own review and completion; it does not immediately create a bucket,
credential, dataset, or access right. Ask RCC to arrange a provider migration
rather than changing storage URLs or credentials yourself.

## S3-annex is not a normal user S3 bucket

The `s3-annex` provider is an object-native git-annex content store. It is not a
generic filename-oriented S3 namespace for users to browse with arbitrary S3
clients.

In particular, a healthy S3-annex provider can legitimately have:

- **no POSIX presentation**;
- **no JuiceFS presentation**; and
- **no generic user S3 API access**.

That is provider policy, not missing infrastructure.

If a project needs an ordinary user-facing S3 bucket, that is a different
storage/service requirement and should not be obtained by weakening the annex
bucket contract.

## One project can contain multiple datasets

The RCC project is the authorization/governance boundary. Inside it, several
DataLad datasets may exist, each with its own dataset identity/history.

Dataset UUIDs and revisions identify dataset state. They do not create new RCC
projects, accounts, or permissions.

## DataLad does not grant project access

A dataset history cannot widen authorization. A user still needs the underlying
RCC project/service permissions required to obtain or modify content.

Likewise, enabling DataLad does not automatically authorize:

- public sharing;
- Coscine upload;
- data release outside RCC;
- a generic S3 credential; or
- access to another project.

## DataLad and RCC Analysis

RCC Analysis can use DataLad as an optional provenance binding: an analysis run
can record the immutable dataset state associated with its input or result.

That strengthens reproducibility but does not make DataLad mandatory for every
Analysis workflow.

A useful chain is:

```text
DataLad dataset revision
        -> RCC Analysis run
        -> typed results + RO-Crate provenance
        -> approved project archive / Coscine when applicable
```

## DataLad and Coscine are not the same service

DataLad manages reproducible dataset state and content placement inside the RCC
project/service model. Coscine is part of the governed external archive/custody
path.

Enabling DataLad must not be interpreted as automatic archive submission or
publication. The archive decision remains separately reviewed.

See [RCC project to Coscine](rcc-project-to-coscine.md) for the archive
path and [Class 17](../course/class-17-data-lifecycle.md) for the research-data
lifecycle.

## What users should record

When DataLad is enabled, retain enough information to identify the dataset state
used by an analysis, for example the dataset identity/revision and any relevant
sibling/provider state that the approved RCC tooling exposes.

Use the project's supported storage and authentication path. Do not copy
backend credentials into analysis scripts merely to make a dataset portable.
A recorded dataset revision is not proof that every referenced content object
is present locally or has been preserved in a separate archive. Verify the
content needed for the analysis or handoff.

## If dataset content is unavailable

Check the project, dataset revision, and service permissions before retrying.
Keep the dataset history and report the missing-content or transfer error to
the project owner or RCC. Do not replace missing data with an untracked copy,
weaken a bucket's access policy, or delete history to repair an access problem.

Keep dataset identity and revisions with analysis provenance. Continue to
verify transfers and follow the project's backup, retention, and archive
process independently of DataLad versioning.
