# Research Objects, RO-Crate and FAIR data

A Research Object is a portable, versioned record of selected research work.
Use one when a publication, dataset release, collaborator handoff, archive or
project closure needs a self-describing package of data and provenance.
It is optional; every exploratory notebook does not need its own crate.

The RCC project remains the live institutional workspace. A project can
produce several Research Objects, each tied to a particular cohort, workflow
run or release. Updating the project must not silently change a published
research record.

## What to preserve

Begin with the completed result in **Analysis** and **Files**. Select the
material needed to understand and reproduce that result, subject to project
permissions and the intended recipient.

| Part of the record | Include or reference |
| --- | --- |
| Scientific question and method | Purpose, input/output definitions, parameters and interpretation limits |
| Data identity | Exact input selection, checksums or stable identifiers, exclusions and missingness |
| Software and execution | Source revision, workflow, environment/container identity, reference/database versions and run records |
| Results | Tables, figures, reports, quality checks and links between derived and source objects |
| Responsibility | Authors, responsible project, method owner and relevant citations |
| Reuse and access | Licenses, access conditions, retention and contact information |

Retain unsuccessful or inconclusive results when they are part of the study's
interpretation. For [seqdata](../analysis/seqdata.md), preserve measurement
states, reference snapshots, callable evidence and hypothesis status along with
the figures. A package that contains only the positive findings is not a
complete record of that analysis.

## RO-Crate

RO-Crate provides structured metadata describing the package, its files and
related entities such as people and organizations. Its metadata can also refer
to external resources instead of containing every file. The
[RO-Crate specification](https://www.researchobject.org/ro-crate/specification/1.1/structure.html)
describes the package structure and external references; follow the version
and profile declared by the producing workflow.

When a workflow supplies an RO-Crate, retain its metadata with the intended
result files. Check that identifiers and links resolve for the intended reader,
that the files match the recorded identities, and that the metadata describes
the exact retained run. Do not edit the scientific record merely to make a
later result appear equivalent to the original.

A README and ordinary manifests remain useful for human readers. RO-Crate adds
a structured representation; it does not replace clear Methods, output
validation or an observed reproduction.

## Different records answer different questions

| Record | What it preserves | What it does not establish |
| --- | --- | --- |
| Saved notebook | Code, text and saved outputs | That all cells ran in order or with the currently selected kernel |
| Notebook template/evidence snapshot | A fixed saved notebook and recorded environment selection | An independently verified execution |
| Analysis reference | Metadata pointing to a completed run | The data, software or Methods themselves |
| Workflow run record | Recorded inputs, method, settings and execution outputs | Scientific or clinical validity by itself |
| Research Object/RO-Crate | A selected portable research record with provenance and access conditions | Permission to read protected payloads or proof of result equivalence |

Use [RCC Analysis](../analysis/rcc-analysis.md) for run and snapshot guidance.
When checking reproduction, compare the actual outputs with the expected
result using the method's stated criteria, and retain that comparison.

## Thin crates for protected data

A crate can describe protected data through identifiers, provenance and access
conditions while the bytes remain in their approved location. This is often
more appropriate than copying a large or restricted dataset into every
collaborator's package.

Receiving the crate does not authorize access to referenced data. Apply the
same recipient, project and purpose checks as for any other handoff. Review the
metadata too: sample labels, paths, free text and small-cell summaries can
contain sensitive information even when the data files are absent.

## FAIR does not mean public

FAIR stands for Findable, Accessible, Interoperable and Reusable. The
[FAIR Guiding Principles](https://www.nature.com/articles/sdata201618)
explicitly allow authentication and authorization where needed.

For an RCC release, make the identifiers, metadata, access route, formats,
provenance and reuse conditions clear to the intended audience. Protected data
can remain behind project authorization and purpose restrictions. Neither a
FAIR label nor a license on metadata grants permission to release the
underlying data.

## Prepare a handoff

1. Identify the exact result or study release and the recipient/purpose.
2. Select the necessary files and references. Keep private data in its approved
   location when only metadata may be shared.
3. Retain the producing workflow's crate metadata, manifests, Methods, licenses
   and quality-check records.
4. Check file identities and links, and review both payload and metadata for
   the recipient's permitted access.
5. Save the frozen release and the handoff decision in the project. Make a new
   version for a correction rather than silently replacing the old record.

Use [data sharing](../reference/data-sharing.md) for access and recipient
checks and [the data lifecycle](../course/class-17-data-lifecycle.md) for
retention decisions.

## Coscine archive handoff

Use [the RCC-to-Coscine archive flow](rcc-project-to-coscine.md) when Coscine is
the approved preservation destination. Map the project's metadata and
provenance to the selected Coscine metadata profile, retain the archive
manifest, and verify transferred files and access before accepting the archive.

RO-Crate may accompany the handoff; RCC archiving does not depend on it. A
metadata-only crate cannot establish that the Coscine resource contains the
protected bytes it references. Confirm whether the selected resource retains
data, metadata or links, and record the location of the authoritative copy.
Archive approval and any RCC cleanup decision remain separate.
