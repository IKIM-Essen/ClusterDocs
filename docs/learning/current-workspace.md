# Learn the current RCC workspace

Start with a small, reproducible task. These short lessons connect your local
tools, your RCC project and the compute that runs your analysis. Each lesson
has a practical outcome and a longer class to continue with.

> **Current service boundary:** the released access path remains SSH, VS Code
> and Slurm. Browser Files and Analysis workflows are preparation until your
> site confirms their release. The refreshed documentation presentation is a
> source preview of the Research Workspace design, not proof of a deployed
> application interface.

## 1. Meet your research workspace

**Outcome:** explain where your code, data and computation belong.

Your computer runs the editor and connection clients. RCC project storage
holds the approved shared research material. Compute workers run bounded jobs
through Slurm. A project defines the collaboration boundary; the site and the
project determine access and supported services.

Choose one research question and one small practice dataset. Record the
question, the input version, the software environment and the intended result.
Keep the first exercise small enough to inspect completely. A notebook helps
you explore; a workflow helps you repeat the same steps reliably.

**Try it:** draw a three-column note labelled local tools, project data and
compute. Place your editor, input files, notebook, job and result in the
appropriate columns. Then check the [service map](../concepts/rcc-services.md).

Continue with [Expedition Light](../getting-started/index.md),
[the data analysis path](../paths/data-analysis.md) or
[Class 1: safe access](../course/class-01-safe-access.md).

## 2. Configure your computer with a site profile

**Outcome:** preview application defaults without losing personal preferences.

The site owns an exported profile; the common setup tool reads it on either
macOS or Windows. Select the clients you actually use. Read the plan before
apply, and retain its transaction identifier afterwards. Reopen the clients
to verify their behaviour in the native application.

**Try it:** run the preview in the
[client setup guide](../getting-started/client-setup.md). Identify the site,
profile revision, destination files and one setting the tool will preserve.
If the proposed plan is right, apply it and inspect the receipt. Explain how
you would handle a rollback refused because of later edits.

Continue with [VS Code](../getting-started/vscode.md),
[Python notebooks](../course/class-09-python-notebooks.md) or
[R analysis](../course/class-10-r-analysis.md).

## 3. Turn an exploratory analysis into a repeatable result

**Outcome:** distinguish exploration from a workflow and preserve provenance.

Use invented or openly licensed practice data. For example, start with a small
synthetic table comparing read counts across water samples. Check sample
labels, missing values and units, then make one plot. Save the code and the
environment alongside the result. Avoid copying real sample sheets into
tutorials or coding-agent conversations.

Move the repeated steps into a script or workflow once you know what the
analysis should do. Use a small test before increasing the workload. On RCC,
submit computation through Slurm and keep durable outputs in approved project
storage. The planned browser journey is Files → Analysis → Files; use the
released SSH and Slurm path until your site's browser workflow is available.

**Try it:** describe a result that can be regenerated from a clean environment.
List the exact inputs, software versions, command or workflow and expected
output. Give a colleague enough information to repeat the practice example.

Continue with [Class 2: reproducible workflows](../course/class-02-workflows.md),
[Class 6: Snakemake](../course/class-06-snakemake.md),
[Class 7: Nextflow](../course/class-07-nextflow.md) and the
[genomics and metagenomics tutorials](remote-classes.md).

## 4. Choose a coding client and an approved model

**Outcome:** identify the request destination before using an assistant.

An editor preference is not a model connection. VS Code, Positron, T3 and
OpenCode have different provider and runtime controls. Keep the provider, model
identifier and endpoint visible while you test a small invented task. A
successful response confirms that one connection works; it does not establish
that the destination is approved for every dataset.

Review generated code, run a small synthetic test and then plan any RCC job.
Keep approval-required execution where the client supports it and the site
profile recommends it. Select a different model deliberately; changing an
application preference does not move a running conversation between servers.

**Try it:** ask the configured client to calculate the mean of an invented
three-row table. Check the answer and explain where the request was processed.
Then review [the coding-agent data guide](../data/privacy-and-agents.md).

Continue with [Class 18](../course/class-18-coding-agents.md) and
[RCC-internal coding agents](../concepts/agents-and-mcp.md).

## Watch, read and practise

The [video update page](videos.md) provides the complete new scripts and review
state. The [remote learning catalogue](remote-classes.md) connects these short
lessons to longer official tutorials. The existing
[eighteen-class RCC course](../course/index.md) remains the detailed path.
