# Biomedical research with RCC

RCC supports teams that need to connect laboratory or clinical research data
with analysis methods, shared computing, and an identifiable result. A project
can include laboratory scientists, clinicians, bioinformaticians, and other
approved collaborators without sharing personal accounts.

Start with the approved purpose and data classification, then identify the
input dataset, question, observation unit, and people responsible for the
analysis. Use the [biomedical-data admission guide](../security/rcc-biomedical-data-admission.md)
before transferring data. Direct identifiers and re-identification keys remain
in their approved controlled systems.

## Example: environmental and clinical sequencing evidence

The [seqdata walkthrough](../analysis/seqdata.md) is a central example of this
research process. It examines wastewater and freshwater metagenomes alongside
cultured environmental and clinical isolates. The systems have related but
distinct roles:

| System | Role in the study |
|---|---|
| **SeqLab** | Laboratory workflow, sample receipt, and laboratory identifiers |
| **seqdata** | Sequencing processing, scientific catalogues, reference collections, and comparison evidence |
| **RCC Files and Analysis** | Authorized project data, notebooks, workflow execution, and durable result records |

A sample name or seqdata label does not grant RCC project access. Work with an
export admitted to the project, retain its explicit source links, and use only
the clinical context permitted for the analysis.

A useful starting question might be whether two sampling sites differ in a
specified gene measurement over comparable intervals, or whether an isolate
reference has distinguishable metagenomic read support. State exactly what is
being compared before choosing a chart or statistical method.

## Keep the evidence layers distinct

| Evidence | What it describes | What needs additional evidence |
|---|---|---|
| Taxonomic assignment | Sequence or assay support at a stated resolution | A specific isolate, viable organism, or infection |
| Gene annotation | A sequence match under a named method and database | Functional resistance, its carrier, or measured phenotype |
| Genomic comparison | Relatedness under stated reference, quality, coverage, and callability conditions | Transmission, direction of acquisition, or source attribution |
| Susceptibility test | A measured organism–drug result under a named method and interpretation version | A complete explanation of every resistance mechanism |
| Clinical episode | A clinically classified event with the relevant context and denominator | A status inferred only from culture positivity or sequence detection |

Preserve missing, excluded, unmeasured, and insufficient-evidence states. They
are not interchangeable with a measured negative. Keep units and denominators:
read counts, relative abundance, concentration, and flow-derived load are
different measurements.

Technical replicates and repeated sequencing records can describe the same
biological observation. Sampling intervals, collection methods, processing
batches, and missingness affect how comparisons should be interpreted. The
seqdata walkthrough explains these checks and links the versioned scientific
specification.

## Move from exploration to a repeatable study release

1. Select one complete, identified study export in the authorized project.
2. Inspect sample selection, assay versions, quality, reference membership,
   measurement scales, and missingness.
3. Explore a bounded question in **Analysis → Notebook**, saving the code and
   useful outputs to the project.
4. Run the registered, versioned method in **Analysis → Workflow** with explicit
   inputs and scientific parameters.
5. Review the result tables, figures, evidence status, and interpretation limits.
6. Retain the input identity, code and environment versions, parameters,
   checksums, and result records together.

A method can correctly report that a question is not testable with the supplied
evidence. Preserve that finding rather than replacing missing information
with an assumed date, episode, susceptibility result, or sampling relationship.

## Research output and clinical use

Reproducible execution makes an analysis inspectable; it does not validate a
biomarker, establish diagnostic performance, or make a clinical recommendation.
The scientific team reviews biological calibration, study design, uncertainty,
and any proposed application separately.

Retrospective mapping of a later isolate against historical environmental data
can support an investigation. It does not show that the same signal could have
provided an early warning at the earlier time. A prospective evaluation must
restrict each analysis to information available at its cutoff and assess later
outcomes with appropriate baselines, false-alert measures, and operating costs.

No patient result or study finding is asserted by this example. For practice,
use the synthetic teaching material supplied for the project. For a real study,
follow its approved data, analysis, sharing, and retention decisions.
