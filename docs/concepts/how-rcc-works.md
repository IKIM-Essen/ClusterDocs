# How your computer, RCC and AI fit together

Your computer provides the interface. An RCC project holds the shared research
material and defines who can work with it. RCC workers run the analysis, and
the results return to project storage.

Start in [Files](rcc-files.md) to find the input, use
[Analysis](../analysis/rcc-analysis.md) to prepare and run the work, then return
to Files to inspect and share the permitted result. For code development,
[VS Code over SSH](../getting-started/vscode.md) and browser workspaces provide
other ways to work with the same project.

## Put each part in its place

| Part | Its role | Your practical check |
|---|---|---|
| Local computer | Browser, editor and connection clients; local coding tools when selected | Know which folder and model the local client uses |
| RCC project | Membership, research files, code and durable results | Select the correct project and permitted processing purpose |
| RCC session | An interactive workspace with its selected environment and authorized paths | Check the project, working directory and resource allocation |
| Slurm workers | Bounded analysis and workflow jobs | Review CPU, memory, GPU, time and output locations before a large run |
| Model service | Generates suggestions from the context sent to it | Check the provider and data rules before sending that context |

The SSH jump host forwards connections. The shell host supports editing, job
submission and log inspection. Sustained analysis runs on workers. See
[jump host, shell host and compute](jump-shell-compute.md) for the technical
details.

## Add AI where it helps

Use a local model for small coding questions and an RCC model for more capable
advice. On an M3 MacBook Air, the OpenCode starter uses a tiny local model;
larger Macs can use larger installed models. The shared RCC expert is selected
explicitly through the site's model connection.

These choices affect **where inference runs**. They do not automatically
change **where code and tools execute** or **which data the session may read**.
For example, OpenCode on a Mac can ask the RCC expert a question while its
ordinary file and command tools remain on the Mac. A browser OpenCode session
in RCC Analysis works inside its authorized RCC project environment.

[Local AI and the RCC expert](../analysis/local-and-rcc-ai.md) gives the setup
steps. [Coding agents and MCP](agents-and-mcp.md) explains the tools that can
connect an assistant to project operations.

## Choose the data route before attaching files

| Task | Use this route |
|---|---|
| Analyze protected RCC project data | Work inside the authorized RCC project session with a model and tools covered by its rules |
| Develop public code or explore an invented example locally | Use your local OpenCode, T3 or editor setup and review the selected provider |
| Get help from an off-site coding agent | Share a fully invented coding example, then review and run the returned code inside RCC |
| You cannot establish where prompts or tool results go | Keep research material out of the conversation and use an invented example |

### Work with real data inside RCC

Describe the result you need, identify the allowed input and output paths, and
ask for a small test before the full run. Keep inputs unchanged, review the
code and resource plan, then execute substantial work through Slurm. Preserve
the code, environment, commands, logs and results in the project.

Project membership permits the project work assigned to you. Model access is
an additional capability; it does not authorize sending every project file or
identifiable patient data to that model. Follow the project's specific
processing rules.

### Use synthetic data with an off-site coding agent

Off-site coding agents must not receive real or pseudonymised RCC research
data. Give the agent a tiny example whose values are invented from scratch,
plus the analysis question and expected output. Bring the code back to RCC,
inspect it, test it on the example and then run it against the real input
inside RCC.

[Class 18](../course/class-18-coding-agents.md) provides the example files and a
bounded prompt. Shuffling real rows, hashing identifiers or changing names
does not make the rest of the data synthetic. Keep real outputs, revealing
errors and screenshots inside the project unless their external use is
specifically authorized.

## Keep the result reproducible

A useful AI-assisted result includes the same evidence as any other analysis:
the input version, code, software environment, parameters, job identifiers,
logs, outputs and scientific checks. Record material model suggestions and
how you verified them. A conversation alone is not enough to reproduce the
analysis.

Continue with [your first analysis](../analysis/rcc-analysis.md),
[the software development path](../paths/software-development.md) or
[the coding-agent data guide](../data/privacy-and-agents.md).
