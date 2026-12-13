# RCC project to Coscine archive flow

Use this flow to deposit a stable, approved dataset from an RCC project into
an eligible Coscine resource. The project lead submits the archive request;
a separately authorized RCC approver reviews it before transfer. Coscine
storage, access, allocation, and retention must match the dataset's approved
purpose.

A project with managed DataLad may optionally bind the proposed archive set to
an immutable DataLad dataset revision before the archive handoff. DataLad does
not itself authorize or perform Coscine publication. See
[Managed DataLad on RCC](datalad-managed-service.md).

## Archive handoff

```text
instrument or facility produces authoritative data
  -> approved RCC project receives and verifies the data
  -> job-local workspace supports active analysis
  -> validated results return to the RCC project
  -> optional DataLad dataset state is frozen/recorded when the project uses it
  -> RCC project owner proposes a frozen archive set
  -> governance and destination eligibility reviewed
  -> files frozen; metadata, manifest, and checksums prepared
  -> Coscine project and suitable resource confirmed
  -> RCC-supported transfer is authorised and run
  -> destination file count, bytes, checksums, metadata, and access verified
  -> project owner and archive owner record acceptance
  -> Coscine archive state applied when appropriate
  -> RCC retention or cleanup decision executed separately
```

## 1. Request and scope

Open the project's archive request in My RCC. If the action is not available
to your role, ask the project owner or authorized proxy to prepare it. Keep the
source dataset unchanged while the request is reviewed.

The project owner supplies:

- RCC project identifier and responsible principal investigator;
- scientific purpose and reason for archiving;
- data-protection and governance classification;
- approximate bytes, file count, and largest files;
- requested retention period;
- proposed Coscine project and resource type;
- required metadata profile and intended users; and
- any publication, funder, consent, contract, or repository obligations.

The source must be the approved RCC project area. Do not use a user's home
directory as an ingestion target, archive staging area, or substitute project
boundary.

Do not include credentials, direct identifiers, re-identification keys, or
research data in the request.

## 2. Eligibility decision

Before transfer, the responsible governance and service owners confirm:

- the data is permitted in both RCC and the selected Coscine resource;
- the resource stores the actual data when data archival is required, rather
  than metadata or links alone;
- its protection level and access model match the project;
- allocation and retention are sufficient;
- RCC and Coscine membership are correct and attributable, including the
  required Coscine Project Owner role; and
- the proposed archive does not conflict with another required repository or
  records-retention process.

No decision should be inferred from technical connectivity alone.

## 3. Freeze and describe the archive set

Create a read-only or otherwise controlled candidate set. Record a manifest,
checksums, file count, total bytes, formats, provenance, software dependencies,
ownership, access class, and retention basis.

If the project uses DataLad, record the exact dataset identity/revision that
corresponds to the candidate archive set. That revision is provenance evidence;
it does not replace the archive manifest, governance decision, or destination
verification.

Exclude caches, job-local scratch, failed-run output, secrets, and undocumented
duplicates. Preserve enough code, parameters, environment information, and
documentation to interpret validated results.

## 4. Submit, approve, and transfer

Review the source set, metadata, destination, and requested retention. Submit
the request for the separate RCC approval. Keep the request and transfer
reference so that progress, failures, and acceptance remain tied to this
specific deposit.

After approval, follow the transfer state in the supported RCC archive flow.
It records transfer events and supports recovery through the managed queue.
Do not start a parallel manual copy or place Coscine tokens in scripts,
notebooks, metadata, or support messages.

Approval applies to the reviewed dataset and metadata. If the source set or
important metadata changes, revise the request and obtain the required review
before continuing. Do not treat a changed dataset as the same approved archive.

If a transfer stalls or fails, preserve the RCC source and report the transfer
reference and sanitized error. Resume through the supported flow so that
already transferred content and verification remain attributable.

## 5. Verify and accept

Compare source and destination using:

- file count and total bytes;
- per-file or package checksums;
- a manifest diff;
- metadata completeness;
- representative format-open tests; and
- an access test performed by an authorised project member.

Record the transfer identifier, time, source snapshot, destination project and
resource, verification result, exceptions, and the people accepting
responsibility for the archive. Keep the manifest, checksums, metadata, and
transfer report with the project's provenance records.

## 6. Archive state and RCC disposition

Applying Coscine's archive state and cleaning RCC are separate decisions.
An archive state is not a promise of indefinite retention, a public-release
approval, or proof that the selected resource stores the data rather than
metadata and links.
Follow the current official
[Coscine archiving documentation](https://docs.coscine.de/en/resources/archiving/)
for the selected resource.

Keep the RCC source until destination verification, acceptance, archive status,
and the RCC retention decision are all recorded. Then execute only the approved
RCC action: retain, reduce, move, or delete. Record the result and the location
of the remaining authoritative copy.

## Failure rule

If eligibility, transfer, verification, access, or acceptance fails, preserve
the RCC source and stop. Record the failure and resume only through the
supported flow.

Continue with [Class 17: manage the research data lifecycle](../course/class-17-data-lifecycle.md)
for the complete lifecycle exercise.
