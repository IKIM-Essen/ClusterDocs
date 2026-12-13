# Set up RCC on a Mac

Choose the tools that fit your work. Use RCC in the browser for project files
and analysis, a local editor for development, or OpenCode for coding assistance.

| I want to… | Start here |
|---|---|
| Open project data and start an analysis | [RCC Files](../concepts/rcc-files.md) and [RCC Analysis](../analysis/rcc-analysis.md) in the browser |
| Set up VS Code, Positron, T3 or RStudio preferences | [Client defaults](client-setup.md) |
| Edit remote code and use a terminal | The SSH checklist below, then [VS Code](vscode.md) |
| Run a small model on this Mac or consult the RCC expert | [Local AI and the RCC expert](../analysis/local-and-rcc-ai.md) |

The SSH checklist uses Terminal and the OpenSSH client included with macOS.
Have your RCC account, registered public key and site connection instructions
ready.

For application preferences, use the separate
[client defaults setup](client-setup.md). It previews the settings for VS Code,
Positron, T3 and RStudio before applying them. Complete the SSH steps below for
remote access; client preferences alone do not establish an RCC connection.

## 1. Check the built-in SSH client

Open **Terminal** from Applications → Utilities, then run:

```bash
ssh -V
```

A line beginning with `OpenSSH` means the client is ready. Keep macOS patched;
do not replace the system client merely because another tutorial uses a
different package manager.

## 2. Create one RCC key

If you do not already have a dedicated RCC key, run:

```bash
mkdir -p ~/.ssh
chmod 700 ~/.ssh
ssh-keygen -t ed25519 -f ~/.ssh/id_rcc
```

Use a strong passphrase. `~/.ssh/id_rcc` is private and stays on this Mac.
`~/.ssh/id_rcc.pub` is public and is the only key file you register with RCC.

Display the public key when the account form asks for it:

```bash
cat ~/.ssh/id_rcc.pub
```

## 3. Add the approved RCC configuration

Open the SSH configuration in the simple terminal editor:

```bash
nano ~/.ssh/config
```

Paste this configuration and replace `YOUR_RCC_USERNAME` with your RCC
username. `login.ikim.uk-essen.de` is the RCC jump host; it only forwards your
connection to the shell host:

```sshconfig
Host {{ ssh_gateway_alias }} login.ikim.uk-essen.de
    HostName login.ikim.uk-essen.de
    User YOUR_RCC_USERNAME
    IdentityFile ~/.ssh/id_rcc
    IdentitiesOnly yes
    ForwardAgent no

Host {{ ssh_target_alias }} c? c?? c??? d?? g?-? g?-??
    HostName %h.ikim.uk-essen.de
    User YOUR_RCC_USERNAME
    IdentityFile ~/.ssh/id_rcc
    IdentitiesOnly yes
    ProxyJump {{ ssh_gateway_alias }}
    ForwardAgent no
```

Replace only the values identified by the approved RCC instructions. Save in
`nano` with Control-O, Return, then exit with Control-X. Protect the file:

```bash
chmod 600 ~/.ssh/config ~/.ssh/id_rcc
```

The first block describes the jump host. The second describes the shell host
you actually use. You do not log into the jump host; `ProxyJump` forwards the
connection automatically.

The stable service model is `login.ikim.uk-essen.de` as the forwarding-only
public doorway and `shellhost` (`shellhost.ikim.uk-essen.de`) as the ordinary
shell and SSH file-transfer endpoint. The login tier is not a `/homes`,
`/groups`, or `/projects` endpoint.

To see that distinction without relying on aliases, a file copy looks like:

```bash
scp -J YOUR_RCC_USERNAME@login.ikim.uk-essen.de YOUR_RCC_USERNAME@shellhost.ikim.uk-essen.de:/groups/<group>/demo.test1 .
```

Here `login.ikim.uk-essen.de` supplies only the jump path; `shellhost:` is the
remote data endpoint. SFTP and rsync use the same separation.

## 4. Check, then connect once

Inspect the effective settings without connecting:

```bash
ssh -G {{ ssh_target_alias }}
```

Verify the approved server identity through the institutional instructions,
then make one connection attempt:

```bash
ssh {{ ssh_target_alias }}
```

Stop if SSH reports an unexpected host-key change. Do not delete all
`known_hosts` entries or disable host-key checking.

## 5. Add VS Code only after Terminal works

VS Code with Microsoft's Remote - SSH extension provides an editor, terminal
and Git tools for remote development. Follow the dedicated
[VS Code with RCC](vscode.md) section and select `{{ ssh_target_alias }}` as the
destination. VS Code uses the same configuration and cannot repair an SSH
connection that fails in Terminal.

Use the shell host to edit code, use Git, submit jobs, inspect logs, and access
authorized shared files. Submit computation through Slurm.

## Use OpenCode or T3 for coding assistance

On an Apple Silicon Mac, the RCC OpenCode kit starts a small local Ollama model
and opens the **RCC local workspace** in your browser. The M3 MacBook Air
starter is intended for short explanations and small edits. Larger Macs can
use a more capable installed local model. The same setup can consult your
site's shared RCC model explicitly for a harder question.

Follow [Local AI and the RCC expert](../analysis/local-and-rcc-ai.md) for the
installer, model checks, `/rcc-expert` and the T3 provider handoff. T3 connects
to the existing OpenCode process; it does not need a second model server.
For the expert consultation, use OpenCode's native console.

A local OpenCode session keeps its file and command tools on the Mac even
when its model runs in RCC. For protected research data, use the authorized
RCC project session described in the
[coding-agent data guide](../data/privacy-and-agents.md).

## If you want the guided course

Download and extract [RCC Expedition](../rcc-expedition.md), then open
`START HERE.html`. Choose **Open the course now**; installing a Desktop
shortcut is optional.

Continue with [your first 15 minutes](index.md) or the
[full access reference](../reference/access-ssh-vscode.md).
