# What RCC is

The **Research Compute Cluster (RCC)** at University Hospital Essen provides a
shared environment for research data, analysis, software, and computing.
Researchers work through individual accounts and approved projects, using
browser tools or the command line according to the task.

A project connects the people allowed to work together with the data, methods,
results, services, and retention decisions for one approved research purpose.
That connection remains in place when the analysis moves from a small notebook
to a repeatable workflow or when collaborators join or leave.

## From a research question to a retained result

The normal starting path is to sign in, choose the project, find an input in
**Files**, and use **RCC Analysis** for a notebook or workflow. Scheduled
compute performs the analysis, and useful outputs return to the project.
Local VS Code and SSH support development and direct scheduler work when
needed. See [RCC services](../concepts/rcc-services.md).

RCC helps a team keep the input dataset, code, software versions, parameters,
and result records together. These records make an analysis easier to inspect
and repeat. The research team remains responsible for the study design,
scientific assumptions, interpretation, and permitted use of the data.

## A concrete example: seqdata

The [seqdata research walkthrough](../analysis/seqdata.md) follows wastewater
and freshwater sequencing evidence alongside environmental and clinical
isolates. A team starts from an authorized, frozen study export, checks what
each measurement represents, explores a bounded question, and retains a
versioned analysis with its tables, figures, and provenance.

This example connects laboratory evidence, bioinformatics, computing, and
collaboration. It also shows why the boundaries matter: a sequence annotation,
a genomic comparison, a measured susceptibility result, and a clinical episode
answer different questions. A completed workflow alone does not establish a
clinical or epidemiological conclusion.

## Explore RCC's role

| Your question | Read |
|---|---|
| How do accounts, projects, compute, and data fit together? | [Architecture and responsibilities](architecture.md) |
| How does this support biomedical work? | [Biomedical research with RCC](biomedical-research.md) |
| What does shared institutional provision contribute? | [Institutional value and accountability](institutional-value.md) |
| How should a paper credit RCC? | [Citing and acknowledging RCC](citing-rcc.md) |
| How should a project or coding agent build for RCC? | [Developer resources](developer-resources.md) |

For practical first steps, use [Your first 15 minutes](../getting-started/index.md).
For data eligibility, use the
[biomedical-data admission guide](../security/rcc-biomedical-data-admission.md)
before transfer or analysis.
