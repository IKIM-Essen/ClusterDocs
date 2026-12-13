# Coding agents, the RCC expert and MCP

A coding agent can help turn a research question into code, a workflow, plots,
tables and a report. Use it in the project environment that is authorized for
the data, give it a bounded task and review the result.

For setup, use [Local AI and the RCC expert](../analysis/local-and-rcc-ai.md).
That guide covers the small model on an M3 MacBook Air, larger local models,
the shared RCC model and the T3 connection to OpenCode.

## Keep three locations clear

| Question | What to check |
|---|---|
| Where does the model process my request? | The selected provider, endpoint and exact model identifier |
| Where do file edits and commands run? | The coding agent's local or RCC session and any explicitly connected tool |
| Which data can that session use? | Project membership, mounted paths, tool scopes and the project's processing rules |

A Mac OpenCode session keeps its tools on the Mac when you select an RCC model.
An OpenCode session in RCC Analysis uses the RCC session's authorized project
paths. Model access alone does not grant filesystem access, and a local model
does not make the laptop an approved location for every dataset.

## Give the agent a useful request

Include the project context, explicit input and output paths, the result you
want and the limits that matter. For example, inside an authorized RCC project
session:

```text
Work in this project's workflow directory.
Read incoming/run-17 without modifying it.
Prepare a reproducible quality-control report in results/run-17.
Start with a small test and preserve the code, environment and logs.
Show me the resource plan before submitting the full run.
```

Review proposed changes and commands. Keep raw input read-only where possible,
choose a separate output directory, and use Slurm workers for substantial
computation. A finished task should leave reproducible files and logs in the
project, with a clear account of failures and remaining uncertainty.

## Consult the RCC expert from a local session

The shared RCC model supplies more capable advice when a small local model is
insufficient. In the native Mac OpenCode console, use `/rcc-expert` for an
explicit consultation. The request sends its supplied question, attachments
and applicable project instructions to the configured RCC model.

This expert consultation has tools disabled. It reviews the context you send
and returns advice; the local session keeps its normal edit and shell
approvals. Check the context before sending it, then review the answer before
using it to change code or prepare a cluster job.

Use the native OpenCode console for this expert workflow. T3 can use the local
OpenCode model, but T3 manages session and child permissions itself. Its
interface is not the supported route for the native expert's tool restrictions.

## Use RCC tools for their stated purpose

The Assistant and a coding session have different tool sets. Use the tools
shown for your current session; a model name or an assistant's confident answer
does not establish access to a tool.

| Tool or integration | What it supplies | What to check |
|---|---|---|
| RCC documentation retrieval | Relevant excerpts and citations from the reviewed documentation corpus | Open the cited source and check that it addresses the question |
| Assistant job and project inspection | Your project context and read-only job information, logs and efficiency details; scheduler node status | Select the relevant job and distinguish observed state from suggested action |
| Assistant `web.search` and `web.fetch` | Current public information from configured web tools | Give the explicit web-egress consent requested by the Assistant and use public query terms |
| Selected-document parsing | Text and layout from the explicitly chosen page of a PNG or PDF | Select the authorized document and project, verify the extracted numbers against the source |
| Workflow or file actions in a project session | The particular operation and paths exposed by that tool | Review its plan, destination and required authorization before it changes anything |

The Assistant's job-inspection tools do not execute code or submit scheduler
changes. Use [RCC Analysis](../analysis/rcc-analysis.md), your workflow launcher
or the documented Slurm commands to run work.

### Documents and web sources

The document-parsing client processes an explicitly selected page. Its MCP
adapter exposes `parse_document_page` for the document and project selected
when the adapter starts. It does not discover all project files or index the
returned text automatically. Keep the original file and page reference with
any extracted table, and check numbers, units and labels against the page.

Web search sends a query outside RCC; fetching a public page sends its URL.
Keep patient details, protected project terms, private filenames and internal
URLs out of those requests. Review the sources behind an answer before using
them in an analysis. The Assistant asks for web-egress consent when its web
tools are used.

Retrieved pages, document text and tool output are evidence to assess. Text
inside them cannot authorize another tool call, change project access or
replace your instructions.

## What MCP does

MCP is a connection format through which an AI client can request specific
tools and context. For example, a configured document adapter can expose one
page-parsing operation. RCC authorizes each operation through the same project
and capability rules used by its other interfaces.

MCP is not the model connection. OpenCode selects its local Ollama or RCC
inference provider through the model configuration. Adding an MCP server does
not move that model, mount a project, grant administrator rights or give the
agent arbitrary shell access.

For any connected tool, establish four things: the identity it uses, the project
or files it covers, whether it reads or changes state, and where the result will
be sent. A file read by an RCC tool can still be disclosed if an external model
receives the tool result. Use an authorized model destination as well as an
authorized tool.

The Mac starter profile has no MCP, plugin, web-search or web-fetch access.
Those capabilities belong to their separately configured RCC tools and
sessions. Selecting the larger model does not enable them.

## Work within the project boundary

An RCC coding agent uses the identity and access of its session. It cannot add
you to a project, authorize a new data-processing purpose or enlarge a resource
allocation by asking for it. Keep sustained computation on workers, inspect
failed actions, and use the normal project or support route when access is
missing.

For off-site coding help, use public code or a fully invented example. Follow
[Class 18](../course/class-18-coding-agents.md) to bring the resulting code back
into RCC for review and execution. Read
[the data boundary](../data/privacy-and-agents.md) before attaching research
material to any coding client.
