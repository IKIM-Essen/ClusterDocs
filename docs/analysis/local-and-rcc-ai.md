# Local AI and the RCC expert

Use a small local model for short explanations and modest code changes. Use a
larger local model when your computer has enough memory, or ask the shared RCC
expert for a more demanding review. OpenCode provides the coding workspace;
T3 can connect to the same local OpenCode session.

Start with public code or an invented example. For protected project data, use
an authorized [RCC Analysis session](rcc-analysis.md) so the files and code stay
in the project's RCC environment. The
[data guide](../data/privacy-and-agents.md) explains what may enter a model
request.

## Choose where each part runs

A model generates suggestions. The coding client reads files, proposes edits
and runs tools. These are separate activities:

| Your setup | Where the model processes the request | Where file and command tools run | Project data access |
|---|---|---|---|
| OpenCode on your Mac with its local model | On your Mac, through Ollama | On your Mac | Files available to that local session |
| The same Mac session consulting the RCC expert | In RCC for the explicit expert request | Ordinary project tools remain on your Mac; the native expert consultation has no tools | The context sent in that request; no automatic RCC project mount |
| OpenCode in RCC Analysis | At the model destination selected for the session | In the RCC session and its allocated environment | The project's authorized session paths |
| An external coding service | At the external provider | According to that provider and client | Only public, synthetic or specifically authorized material |

Connecting to an RCC model does not move a local checkout, start a Slurm job
or grant access to another project. Model access and permission to process a
dataset are separate. See [agents and MCP](../concepts/agents-and-mcp.md) for
the tool and project boundary.

## Start OpenCode on an Apple Silicon Mac

Use the RCC OpenCode kit supplied by your site. The Mac kit requires Apple
Silicon, macOS 14 or later and Python 3.9 or later. Its installer provides the
OpenCode and Ollama runtimes when you request them. On a managed computer,
follow your institution's software installation route.

Open Terminal in the extracted kit directory. Select an existing project
directory containing public code or an invented practice task, then run:

```bash
bash install-opencode-macos.sh \
  --install-deps \
  --download-model \
  --project "/absolute/path/to/your/project"
```

Run this as your normal user. `--install-deps` requests missing runtimes;
`--download-model` permits model preparation. Omit those options when the
required runtimes and selected model are already installed. An ordinary
subsequent start does not download weights.

The starter is `qwen3:0.6b`, with an 8,192-token context. Setup can prepare a
dedicated Ollama alias to supply that context. Use the actual model identifier
reported by `doctor`, rather than assuming an alias name:

```bash
"$HOME/.local/bin/rcc-opencode" doctor
```

This is the small starting configuration for an M3 MacBook Air. Keep its tasks
short: explain a README, suggest a small function or review one change. Model
download size is only part of the memory requirement; the context and running
applications also use memory. See
[Ollama's context guide](https://docs.ollama.com/context-length).

In the browser, choose the **RCC local workspace** session for your project.
Check the selected local model, then send a first request such as:

```text
Explain this project's README in three sentences.
Do not edit files or run commands.
```

For the first edit, use a disposable practice project and review the proposed
change. The local profile asks before edits and shell commands. It is a client
configuration, not a filesystem sandbox or permission to process protected
data on the laptop.

### Reopen, change project and stop

The installer creates a wrapper at `~/.local/bin/rcc-opencode`:

```bash
"$HOME/.local/bin/rcc-opencode" status
"$HOME/.local/bin/rcc-opencode" open
"$HOME/.local/bin/rcc-opencode" stop
```

Closing the browser leaves OpenCode running. `open` provides a fresh pairing
link; use it when an earlier link has expired. To select a different project,
stop the current console and start it with that directory:

```bash
"$HOME/.local/bin/rcc-opencode" start \
  --project "/absolute/path/to/another/project"
```

Use `stop --stop-model` to also stop the Ollama process owned by this RCC
instance. An independently started Ollama service remains under its own
lifecycle. The kit preserves existing user and project OpenCode configuration
files. Its own profile and state are separate.

## Use a larger local model on a larger Mac

More memory gives you room to try a more capable local model, but choose the
model and context together. Use a model that supports the coding client's
required tool calls and fits alongside your editor and other applications.
Test a small repository task before using a larger context or repository.

Prepare the chosen model through your normal Ollama installation, then use its
exact installed name. The [Ollama CLI guide](https://docs.ollama.com/cli) explains
model listing and management. Replace `YOUR_INSTALLED_MODEL` below:

```bash
"$HOME/.local/bin/rcc-opencode" stop
"$HOME/.local/bin/rcc-opencode" setup \
  --local-url http://127.0.0.1:11434/v1 \
  --local-model "YOUR_INSTALLED_MODEL" \
  --context-tokens 8192
"$HOME/.local/bin/rcc-opencode" doctor
"$HOME/.local/bin/rcc-opencode" start \
  --project "/absolute/path/to/your/project"
```

The loopback URL is the local Ollama service. If `doctor` reports a missing
model, unsupported capability or insufficient serving context, correct that
specific issue before starting. The client does not silently send a failed
local task to a cloud model.

## Connect the shared RCC model

Use the model URL, exact model identifier, personal client certificate, private
key and CA bundle issued through your site's model-access route. The site
profile or authenticated model discovery supplies the model identifier. A
service label such as GLM or ERGO is not a substitute for that identifier.

Each person uses their own access. Shared model serving lets colleagues use the
same service while keeping identity, usage and limits separate. Do not copy a
colleague's certificate or an automated agent's credentials into your client.

Stop OpenCode, then configure the issued values. The hostname and values below
are placeholders; replace all of them with your site's instructions:

```bash
"$HOME/.local/bin/rcc-opencode" stop
"$HOME/.local/bin/rcc-opencode" setup \
  --glm-url https://gateway.example.org/v1 \
  --glm-model "MODEL_ID_FROM_YOUR_SITE" \
  --glm-cert "/absolute/path/to/your-client.crt" \
  --glm-key "/absolute/path/to/your-client.key" \
  --glm-ca "/absolute/path/to/rcc-ca.pem"
"$HOME/.local/bin/rcc-opencode" doctor --check-glm
"$HOME/.local/bin/rcc-opencode" start \
  --project "/absolute/path/to/your/project"
```

The command names retain `--glm-` for the RCC remote-provider configuration.
Adding it preserves your configured local model and context. `doctor
--check-glm` checks the authenticated model catalogue for the exact configured
identifier. Make a short synthetic request to check the complete conversation
path before using it for work.

The native OpenCode model selector offers the configured local and RCC models.
Choosing the RCC model sends the selected conversation context to RCC;
OpenCode's ordinary project tools still run on the Mac. Choose the destination
deliberately before attaching files or changing an existing conversation's
model.

### Ask the RCC expert while keeping the main session local

Use the native OpenCode console's `/rcc-expert` command for an explicit expert
consultation:

```text
/rcc-expert Review this proposed analysis plan for missing controls.
Use the supplied synthetic example and state what information is missing.
Do not modify the workspace.
```

The configured RCC model receives the supplied task, attachments and applicable
project instructions. Review that context before sending it. The expert
returns advice with its tools disabled. The main local agent and its ordinary
edit and shell approval rules remain in place; review the advice before using
it to change code or submit a job.

This is an explicit consultation, not an automatic fallback when the small
model struggles. A model can help plan a Nextflow, Snakemake or Slurm run; an
authorized execution step still submits the work.

To remove the remote provider and continue locally:

```bash
"$HOME/.local/bin/rcc-opencode" stop
"$HOME/.local/bin/rcc-opencode" setup --disable-glm
"$HOME/.local/bin/rcc-opencode" start \
  --project "/absolute/path/to/your/project"
```

## Connect T3 to the local OpenCode session

T3 uses its built-in **OpenCode** provider to connect to the same RCC-owned
OpenCode process. Keep that process running. The OpenCode server address, the
Ollama model address and the RCC inference address serve different purposes.

1. Start the session and obtain its current connection details:

   ```bash
   "$HOME/.local/bin/rcc-opencode" start \
     --project "/absolute/path/to/your/project" --no-open
   "$HOME/.local/bin/rcc-opencode" t3
   ```

2. In **T3 Settings → Providers**, select the environment on this Mac and add
   an **OpenCode** instance named **RCC**. Use `server_url` for **Server URL**
   and `binary_path` for **Binary path** when T3 needs it.
3. Copy the native server password, then paste it into T3's **Server
   password** field:

   ```bash
   "$HOME/.local/bin/rcc-opencode" t3 --copy-password
   ```

4. Choose **Refresh provider status**, open the same absolute project directory
   and select the reported `local_model` in T3's model picker.
5. Select **Supervised** permissions for the thread. If the work must remain
   local, also select the local OpenCode model under **Settings → Threads →
   Text generation model**.

The copy command puts only the native server password on the clipboard, not
your RCC model certificate or key. Follow your normal credential-handling
practice for clipboard history and synchronization.

After an RCC OpenCode restart, rerun the handoff and update T3's server URL and
password. Both can change. A successful handoff checks the OpenCode backend;
confirm a short response inside T3 itself.

**Use the native OpenCode console for `/rcc-expert`.** T3 manages session and
child permissions itself, so its OpenCode interface does not preserve the
native expert's tool restrictions as a supported workflow. Selecting
**Supervised** in T3 does not change that boundary. Other T3 providers and
background features have their own settings; choosing a local model for one
thread does not configure them all.

The connection uses T3's OpenCode provider. Codex, Claude, Pi and generic ACP
commands are separate runtimes and do not inherit this RCC OpenCode profile.
See the [T3 OpenCode guide](https://github.com/pingdotgg/t3code/blob/v0.1.16/docs/user/providers-opencode.md)
and [permission modes](https://github.com/pingdotgg/t3code/blob/v0.1.16/docs/user/permission-modes.md)
for the application controls.

## Tools, documents and the web

The Mac starter profile does not expose MCP, plugins, web search or web fetch.
Its native RCC expert receives supplied context and has no tools. Selecting
a larger model does not add these capabilities.

Use the [RCC Assistant and project tools](../concepts/agents-and-mcp.md) for the
capabilities configured in your RCC session. Documentation retrieval,
selected-document parsing, web search and workflow execution have distinct
inputs and permissions. In particular, a web search sends a query outside the
project environment; use public search terms and retain the sources you use.

## If something needs attention

| Observation | Next step |
|---|---|
| No browser window or an expired pairing link | Run `status`, then `open` for a fresh link |
| The wrong project is active | Stop the console and start it with the intended absolute project directory |
| The local model is missing or its context is too small | Follow the specific `doctor` message and prepare or select the intended model |
| RCC authentication or TLS fails | Check the issued URL, certificate, key and CA with the owning site contact; keep TLS verification enabled |
| The configured remote model is absent | Use the identifier in the site's authenticated model catalogue |
| The service reports a capacity or usage limit | Follow its retry guidance; avoid repeated automatic retries or starting additional identities |
| T3 stops connecting after a restart | Refresh the server URL and password from the current `t3` handoff |
| A local answer is too weak for the task | Narrow the task, select a suitable larger local model, or explicitly consult the RCC expert |

Continue with [client preferences](../getting-started/client-setup.md),
[the software development path](../paths/software-development.md) or
[Class 18's synthetic-data exercise](../course/class-18-coding-agents.md).
