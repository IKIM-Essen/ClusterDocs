# Set up your research clients

Use your site's client profile to set up VS Code, Positron, T3 and RStudio on
macOS or Windows. Preview the changes, apply them to the clients you use, and
keep the transaction identifier so you can inspect or undo the change.
Existing personal settings take precedence.

For coding assistance, continue with
[Local AI and the RCC expert](../analysis/local-and-rcc-ai.md) after configuring
your preferences. That guide covers OpenCode, the T3 connection and choosing
where a model processes your request.

## 1. Obtain the tool and your site profile

Use the client defaults tool bundle supplied by your site. It contains
`rcc-client-setup.py`, its required sibling module `rcc_client_defaults.py`,
and the optional `Setup-Clients.command` and
`Setup-Clients.ps1` launchers. Python 3.10 or later is required. Install your chosen
applications through their normal institutional or vendor channel first,
then close them before changing their preferences.

Ask for the **exported client-defaults profile**, usually named
`client-defaults.json`. Site maintainers produce it from the site repository.
It contains application preferences, a site identifier and revision, and
documentation links. Keep the profile next to the tool for these examples.

| Site | What to use |
|---|---|
| Essen | The Essen client profile supplied through the local support route |
| Munich | The Munich client profile supplied through the local support route |
| Another institution | Its local export using the same client-defaults schema |

The setup tool operates on the exported profile. Researchers do not need a
copy of a private site repository. Profiles and setup bundles must be free of
credentials and private operator configuration.

## 2. Preview the changes

Open Terminal on a Mac, change to the extracted tool directory, and run:

```bash
python3 rcc-client-setup.py preview --profile client-defaults.json
```

In Windows PowerShell, use your installed Python launcher:

```powershell
py -3 .\rcc-client-setup.py preview --profile .\client-defaults.json
```

The output is a JSON plan. Check the site identifier, profile revision, client
selection, destination files and proposed changes. A preview is read-only.
Keep the `plan_sha256` value if you want apply to verify that it is still the
exact plan you reviewed.
Application installation, SSH access and model connections have their own
setup steps.

To select only the clients you use, repeat `--client`:

```bash
python3 rcc-client-setup.py preview --profile client-defaults.json \
  --client vscode --client positron --client t3
```

For a help desk preparing both platforms, `preview --platform macos` or
`preview --platform windows` shows that platform's plan. Apply operates on the
computer's actual platform.

## 3. Apply and keep the receipt

Once the plan is correct, close the selected clients and apply the same
profile and client selection:

```bash
python3 rcc-client-setup.py apply --profile client-defaults.json \
  --client vscode --client positron --client t3
```

The PowerShell equivalent is:

```powershell
py -3 .\rcc-client-setup.py apply --profile .\client-defaults.json `
  --client vscode --client positron --client t3
```

The supplied launchers accept the same arguments. From their directory, use
`bash Setup-Clients.command preview --profile client-defaults.json` on a Mac or
`.\Setup-Clients.ps1 preview --profile .\client-defaults.json` in PowerShell.
Follow institutional execution policy if PowerShell blocks a script; do not
disable that policy merely to run the launcher.

For automation or an exact recorded review, you can optionally add
`--expect-plan PLAN_SHA256`, using the hash from preview. Apply then refuses a
plan whose profile or current settings have changed since preview. If it
refuses, preview again and review the new plan before applying.

The tool fills missing preference keys, keeps existing values and preserves
comments in VS Code and Positron JSONC files. It writes a private backup and
receipt for changed files. Applying the same completed setup again makes no
further change.
Receipts are stored under `~/.rcc/client-defaults/transactions/` in your user
directory.

Copy the transaction identifier reported by apply. Reopen each application and
check its settings page before starting work. Keep backups private: they can
contain personal settings from before the change and do not belong in support
tickets.

## What each client receives

| Client | Purpose of these defaults | What you verify after reopening |
|---|---|---|
| VS Code | Shared editor preferences from the site profile | User Settings, then the separate approved Remote SSH connection |
| Positron | Shared editor and research preferences from the site profile | User Settings and your selected Python or R interpreter |
| T3 | Approval-required runtime mode when that preference is absent | Choose **Supervised** for the thread and check its provider and background text-generation model |
| RStudio | Reproducibility preferences such as not saving or restoring the workspace automatically | Global Options and a clean project session |
| OpenCode | A recommendation to use its separate setup route | Follow [the OpenCode and T3 guide](../analysis/local-and-rcc-ai.md) |

Only clients listed in the profile are selected by default. The profile does
not install missing extensions, language runtimes or applications. SSH access,
server trust and model-provider configuration follow their own site setup.
The setup targets each editor's default user profile. Named or
portable editor profiles need their own client-specific setup.

Search and file-watcher exclusions make large projects easier to navigate.
They do not restrict what an application or coding agent is authorized to read.

### Local and remote models

Check the provider, exact model identifier and request destination before using
research material. A local Ollama model processes the request on your computer;
the shared RCC model processes it in RCC. In either case, the agent's file and
command tools run where its session runs. Selecting an RCC model in a local
OpenCode session keeps those tools on your computer.

Use [the model guide](../analysis/local-and-rcc-ai.md) to start with the small
Mac model, select a larger local model, or explicitly consult the shared RCC
expert. T3 connects to the running OpenCode server through its **OpenCode**
provider. The application defaults profile does not choose that provider or
configure model credentials.

For project data rules, start with
[Before sharing data with a coding agent](../data/privacy-and-agents.md).

## Check or undo a transaction

Replace `TRANSACTION_ID` with the identifier from apply:

```bash
python3 rcc-client-setup.py status --transaction TRANSACTION_ID
python3 rcc-client-setup.py rollback --transaction TRANSACTION_ID
```

Use `py -3 .\rcc-client-setup.py` as the command prefix on Windows. Rollback
checks that the managed files still match the recorded post-apply contents.
If an application or user has edited them since, rollback stops rather than
overwriting those later changes. Keep the receipt and compare the current file
with the backup before deciding how to restore a setting.

## If something needs attention

| Observation | Next step |
|---|---|
| The site name or revision is unexpected | Obtain the correct export before applying |
| A setting already exists | Keep it, or change it deliberately in the application after reviewing the site's recommendation |
| A settings file cannot be parsed | Repair the specific syntax error in the original file, then preview again |
| An application is absent | Install it through the approved channel, or omit it with `--client` |
| Rollback reports later edits | Compare the current file and backup; do not replace the file blindly |
| Preferences look correct but SSH or a model fails | Follow the relevant connection guide; application defaults alone do not establish service access |

For remote access, continue with [macOS](macos.md), [Windows](windows.md) or
[VS Code with RCC](vscode.md). For practice after setup, use the
[short workspace lessons](../learning/current-workspace.md) and
[remote classes](../learning/remote-classes.md).
