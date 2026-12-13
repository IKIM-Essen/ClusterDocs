# From an exploratory analysis to a reproducible result

## Scene 1: Choose a small practice dataset

Begin with a question and a small invented or openly licensed dataset. For
this lesson, imagine a table of read counts across water samples. Keep it
small enough to inspect every row. Record the source, the meaning of each
column, the units and the input version. The exercise should help you reason
about the analysis before a larger dataset or a cluster job makes mistakes
harder to see.

## Scene 2: Explore in a notebook or script

Check labels, missing values and units before making a plot. Choose the
project's Python or R environment deliberately, and keep it consistent with
your code. A notebook is useful for exploration, but hidden state can make a
result difficult to repeat. Restart the session and rerun the analysis from
the beginning. Save the code and environment information with the result.

## Scene 3: Turn repeated steps into a workflow

Once you understand the analysis, move repeated steps into a script or
workflow. Describe the inputs, dependencies and outputs. Snakemake and
Nextflow each provide a way to make those relationships explicit. Choose the
one your project supports, run a small test, and inspect its logs and result.
The official remote classes teach the general tools; the RCC classes explain
the site-specific execution path and its current release status.

## Scene 4: Use the right compute and storage

On RCC, submit computation through Slurm and keep durable outputs in approved
project storage. Use the documented resource and temporary-storage practices
for your workload. The planned browser journey connects Files, Analysis and
Files again. Until your site releases it, use the SSH and Slurm path described
in the course. A diagram of a future service is not an invitation to rely on
it before it is available.

## Scene 5: Make the result reviewable

Give a colleague the exact input version, code, environment, command or
workflow and expected output. Ask whether they can reproduce the small
practice result from a clean session. Then decide how the workflow should
scale, and what scientific checks the larger analysis needs. Use the genomics
and metagenomics resources for the concepts behind your question, and keep
project data within its approved environment.
