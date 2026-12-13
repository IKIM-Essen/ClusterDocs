# seqdata: from water and isolate evidence to a reproducible study

Use seqdata with RCC Analysis to investigate wastewater and freshwater
metagenomes alongside cultured environmental and clinical isolates. Start with
an authorized study release, inspect what each assay measured, run a versioned
analysis, and retain the resulting tables, figures and provenance in the
project.

This walkthrough uses generic study labels and illustrative questions. It
contains no patient data, private sample identifiers or study findings. For
first practice, use a synthetic teaching dataset supplied for your project.

## What the three systems do

| System | Use it for |
| --- | --- |
| **SeqLab** | Laboratory workflow, sample receipt and laboratory identifiers |
| **seqdata** | Sequencing processing, scientific catalogues, reference collections and comparison evidence |
| **RCC Files and Analysis** | Authorized project data, notebooks, workflow execution and durable results |

Keep the source identifiers and explicit links between these systems. A
seqdata project label or a sample name does not grant RCC project access. Work
only with an export admitted to the project and with clinical context permitted
for the analysis. Keep identifying records and re-identification keys in their
approved controlled systems.

## 1. Define the question and its observation unit

Write down the question before choosing a chart or model. Examples include:

- Do two wastewater catchments differ in a specified gene-annotation or
  taxonomic measurement over comparable collection intervals?
- Does an isolate reference have distinguishable metagenomic read support at
  an environmental site, given coverage and alternative references?
- Does a freshwater lineage recur at the same outlet, and how does its genomic
  comparison with available clinical isolates behave?
- Do qualified genomic resistance calls agree with corresponding measured
  antimicrobial-susceptibility results?

State the observation unit: biological sample, isolate, sampling interval,
patient episode or qualified lineage/context group. Sequencing runs and
technical replicates can be repeated measurements of the same unit. Counting
all processing rows as independent samples exaggerates the evidence.

For a generic study with hospital wastewater draining to **Plant A**, **Plant B**
is a separate comparison catchment. It is not automatically an unexposed
control. Hospital and home freshwater samples form distinct environmental
streams; a home sampling location alone does not establish a patient or
wastewater-catchment link.

Record the actual topology and collection method. Nested drains cannot be
summed as independent contributions. A grab sample and a 24-hour composite
have different sampling windows. Unknown collection methods remain unknown;
a calendar week is not an exact specimen date.

## 2. Open the frozen inputs in Files

Select the study's authorized RCC project and open the retained export in
**Files**. Use one complete, identified release rather than mixing tables from
several current web views.

Check that the bundle provides the records needed by your question:

| Evidence | What to retain and inspect |
| --- | --- |
| Sampling and cohort | Stable sample IDs, source matrix, site/outlet, collection interval and precision, selected universe, exclusions and missingness |
| Sequencing and assay | Run IDs, method and database versions, processing batch, measurement scale/denominator and controls |
| Genomes and references | Isolate/MAG/reference identity, source, quality checks, frozen reference membership and content digest |
| Comparison evidence | Observations, thresholds/ruleset, coverage, callable region, distances, ambiguity and contributing artifacts |
| Resistance evidence | Gene/allele/context annotations and host-linkage evidence; linked AST method and interpretation version when available |
| Clinical context | Permitted pseudonymous episode links, clinical classification, repeated-isolate rule, relevant dates and denominators |

Missing evidence limits the question that can be answered. Do not manufacture
an episode label, susceptibility result, drainage edge or collection date from
an identifier. Where a bundle includes optional sample annotations, retain
their origin and distinguish supplied annotations from directly observed
measurements.

## 3. Understand the evidence before comparing it

Each layer answers a different question:

| Layer | What it can support | What it does not establish by itself |
| --- | --- | --- |
| **Taxon** | Reads or an assay signal assigned at a stated taxonomic resolution | A particular isolate lineage, a viable organism or infection |
| **Gene** | A candidate sequence annotation under a stated method | Functional resistance, its carrier, a complete operon or measured phenotype |
| **MAG** | An assembled and quality-assessed genome recovered from a metagenome | Absence of the organism when no MAG is recovered |
| **Lineage or genomic context** | Qualified reference-bound comparison with sufficient discriminating evidence | Transmission, direction of acquisition or source attribution |
| **Phenotype** | Measured susceptibility interpreted for an organism–drug pair and a named standard/version | Every genomic mechanism or a patient's clinical episode |
| **Episode** | A clinically defined infection, screening/colonization or other classified event | A status inferred solely from a positive culture |

A shared gene name across samples is not proof of the same plasmid, host or
lineage. Taxonomic reads and resistance annotations in the same sample are
co-occurrence until there is evidence linking them. Leave an unknown carrier
unknown.

Read support can remain useful when no target MAG is recovered. Conversely,
insufficient coverage or ambiguity among close references can prevent a lineage
call even when reads support a species. Inspect the callable region and
alternative-reference evidence before interpreting a small genomic distance.
There is no universal SNP threshold that establishes transmission for every
organism and assay.

### Preserve measurement states

Keep the method's original `pass`, `fail` and `no_data` evidence states, with
its thresholds and reasons. For descriptive tables also distinguish measured
zero, not measured, missing source file, not queried, below an assay limit and
excluded. A missing table or unqueried species is not a negative observation.

Counts, relative abundance, calibrated concentration and flow-derived load are
different measurements. Preserve units and denominators. Do not turn assigned
read counts into copies per litre or combine unrelated targets into a single
pathogen-burden score. Threshold sensitivity is useful, but a chosen read
cutoff is not a validated detection limit.

These distinctions follow the
[seqdata hypothesis specification](https://github.com/IKIM-Essen/seqdata-automation/blob/13e98ab7910240615b7256baf2c6d2479988dc63/automation/config/longitudinal_hypotheses.json)
and its required fields, observation units and interpretation limits.

## 4. Explore a bounded question in Notebook

Open **Analysis → Notebook** for the same project. Use a registered environment
with the required analysis and plotting packages. Keep exploration tied to the
frozen export and save code, parameters and outputs in a new project folder.

Begin with completeness and quality summaries:

1. Reconcile selected, measured, missing and excluded samples.
2. Inspect source categories, collection methods, time precision and technical
   controls separately.
3. Review repeated processing records before counting biological observations.
4. Display the measurement denominator and coverage alongside the result.
5. Inspect an ambiguous or insufficient-evidence example as carefully as a
   positive one.
6. Make one figure from a small subset and trace every plotted value to its
   observation table.

Use a site-by-time view for availability, a target-specific trend for an assay
measurement, and a distance/callability matrix or tree for qualified isolate
comparisons. Keep freshwater, wastewater, cultured isolates and clinical
outcomes identifiable in the display. A visually close point or branch is a
prompt to inspect evidence, not a transmission finding.

For notebook imports and graphical environments, follow
[external notebooks and software](external-notebooks.md).

## 5. Run the study analysis in Workflow

In **Analysis → Workflow**, choose the seqdata method registered for the
project. Read its description and exact release, select the frozen input
bundle, and review scientific settings and declared outputs before choosing
**Run analysis**. The displayed workflow defines which questions it computes;
availability of a study field alone does not activate a new statistical model.

The longitudinal export analysis audits the input tables and produces a
hypothesis ledger, normalized observations, descriptive contrasts and figures.
For each question, inspect whether the supplied evidence supports its stated
method. A `not_testable` result identifies a requirement that is absent or
insufficient; it is not a negative scientific finding. Preserve that status in
reports instead of dropping the question.

For a comparison across time, inspect matched sampling opportunities, missing
intervals, collection mode, sequencing effort, processing batches and temporal
dependence. Same-week pairing does not prove simultaneous collection or
independent replicates. A leave-one-interval-out sensitivity range is not a
confidence interval. Formal inference needs a defensible analysis design and
adequate metadata; descriptive output does not create a p-value or a clinical
significance claim.

Clinical association requires appropriately classified episodes and relevant
denominators, such as patient-days and testing intensity. Missing AST is
unknown, not susceptible. Repeated isolates need the study's episode rule.
Genomic similarity requires epidemiological context before stronger conclusions
about infection, acquisition or transmission are considered.

## 6. Inspect and retain the whole result

Open the completed run and its results in Files. The longitudinal analysis
retains an evidence report, observation and selection tables, site/target
summaries, paired descriptive contrasts, method/input/output hashes, an offline
HTML index and figure files. Keep the index with its linked figures when
copying the release.

Review:

- the selected cohort, exclusions and missingness;
- hypothesis status and the evidence required by each question;
- reference, database, ruleset and environment versions;
- whether figures preserve units, denominators, uncertainty and source groups;
- whether unexpected results survive the stated sensitivity checks; and
- whether someone else can identify every input and regenerate the intended
  output from the recorded method.

The exporter preserves input tables and uses a new result directory for each
release. Keep previous results when changing a reference, threshold or cohort.
Compare the recorded settings and input identities before attributing a changed
figure to biology.

### Retrospective discovery and prospective warning

Mapping an isolate genome obtained later against historical wastewater is a
valid retrospective investigation. It does not show that an early warning was
possible at the earlier date.

For prospective replay, each cutoff can use only references, results and
clinical information available then. Retain collection, processing and
availability times; fit preprocessing within the training period; evaluate on
later chronological windows. Report false alerts, missed events, calibration,
useful lead time and operating burden alongside a clinical-history baseline.
Keep such evaluation separate from exploratory figures and retrospective
hypothesis generation.

## Advanced: reproduce an authorized export from the command line

The same analysis can run from a pinned seqdata source checkout in an
appropriate allocated environment. Replace the example paths with the admitted
export and a **new** project result directory:

```bash
python3 automation/bin/longitudinal_study.py \
  --exports /projects/PROJECT/studies/STUDY/export \
  --output /projects/PROJECT/studies/STUDY/releases/RELEASE \
  --data-mode observational \
  --figures
```

The input must carry the required Git or retrieval-manifest identity; mismatched
input bytes are refused. Figure dependencies must already be prepared. Use
`--data-mode synthetic_test` only for a complete synthetic fixture; the outputs
are labelled as synthetic. Do not relabel observational data to bypass input
verification.

To regenerate figures from a retained report:

```bash
python3 automation/bin/longitudinal_figures.py \
  --report /projects/PROJECT/studies/STUDY/releases/RELEASE/report.json \
  --output /projects/PROJECT/studies/STUDY/figures/FIGURE_RELEASE
```

See the versioned
[analysis source](https://github.com/IKIM-Essen/seqdata-automation/blob/13e98ab7910240615b7256baf2c6d2479988dc63/automation/bin/longitudinal_study.py)
and [figure source](https://github.com/IKIM-Essen/seqdata-automation/blob/13e98ab7910240615b7256baf2c6d2479988dc63/automation/bin/longitudinal_figures.py)
for the exact method and options. A successful software run establishes what
the code produced; biological calibration and clinical validation remain
separate evidence.

## Share a study release

Use [project sharing](../reference/data-sharing.md) for authorized
collaborators and [the data lifecycle](../course/class-17-data-lifecycle.md)
for archival or publication. Preserve the exact released cohort, methods,
reference snapshots, tables, figures, licenses and interpretation limits.
A public teaching release uses synthetic or explicitly shareable data.
Restricted clinical links remain separate from broadly shared research
metadata and figures.
