# Learn your RCC workspace

Start with a small, reproducible task. These short lessons connect your local
tools, your RCC project and the compute that runs your analysis. Each lesson
has a practical outcome and a longer class to continue with.

## 1. Meet your research workspace

**Outcome:** explain where your code, data and computation belong.

Your computer runs the editor and connection clients. RCC project storage
holds the approved shared research material. Compute workers run bounded jobs
through Slurm. A project defines the collaboration boundary; the site and the
project determine access and supported services.

Start in Files to find a practice input, choose Analysis to prepare and run the
work, then return to Files to inspect the result. Use a notebook for exploration
or OpenCode for coding assistance. Your browser is the interface; the selected
RCC session supplies the execution environment.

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
storage. The browser journey is Files → Analysis → Files. You can also prepare
the same reproducible work through SSH and your chosen editor.

**Try it:** describe a result that can be regenerated from a clean environment.
List the exact inputs, software versions, command or workflow and expected
output. Give a colleague enough information to repeat the practice example.

Continue with [Class 2: reproducible workflows](../course/class-02-workflows.md),
[Class 6: Snakemake](../course/class-06-snakemake.md),
[Class 7: Nextflow](../course/class-07-nextflow.md) and the
[genomics and metagenomics tutorials](remote-classes.md).

## 4. Choose a coding client and an approved model

**Outcome:** identify the model destination, tool location and allowed data.

An editor preference is not a model connection. VS Code, Positron, T3 and
OpenCode have different provider and runtime controls. Follow
[Local AI and the RCC expert](../analysis/local-and-rcc-ai.md) to start the
small model on an M3 MacBook Air, use a larger installed model on a larger Mac,
or explicitly consult the shared RCC expert. T3 connects to the same local
OpenCode process through its OpenCode provider.

Check the provider, exact model identifier and request destination. Then check
where the agent's file and command tools run. A local session stays on the
computer when its model runs in RCC. Use an authorized RCC project session
when protected files must remain in RCC.

Review generated code, run a small synthetic test and then plan any RCC job.
Keep approval-required execution where the client supports it and the site
profile recommends it. Select a different model deliberately; changing an
application preference does not move a running conversation between servers.

**Try it:** ask the local model to calculate the mean of an invented three-row
table. Check the answer yourself. In the native OpenCode console, use
`/rcc-expert` to ask the configured RCC expert to review the calculation.
Explain which context went to RCC and why this did not move local file tools
there. Then review [the coding-agent data guide](../data/privacy-and-agents.md).

Continue with [Class 18](../course/class-18-coding-agents.md) and
[Coding agents and MCP](../concepts/agents-and-mcp.md).

## 5. Check sources and tools

**Outcome:** use evidence without expanding the task's data access.

Ask the RCC Assistant for the documented way to perform a task and open the
cited guidance. For a job question, compare its read-only job information with
the relevant log and resource request. For a public scientific question, use
the configured web tools with public search terms and the Assistant's explicit
web-egress consent.

A document tool can extract one selected page for an authorized project. Check
the numbers and units against the source before using them. MCP connects such
tools and context; it does not select a model or confer project membership.

**Try it:** ask for a cited explanation of a failed synthetic job. Identify
which facts came from the log, which came from documentation and which are
suggested next steps. Keep any real project details inside RCC.

## Watch, read and practise

The [video and lesson guide](videos.md) links the written exercises and official
video resources. The [remote learning catalogue](remote-classes.md) connects these short
lessons to longer official tutorials. The existing
[eighteen-class RCC course](../course/index.md) remains the detailed path.
