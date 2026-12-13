# Set up RCC on Windows 11

Choose the tools that fit your work. You can use RCC Files and Analysis in a
browser, then add a local editor or terminal for development.

| I want to… | Start here |
|---|---|
| Open project data and start an analysis | [RCC Files](../concepts/rcc-files.md) and [RCC Analysis](../analysis/rcc-analysis.md) in the browser |
| Set up VS Code, Positron, T3 or RStudio preferences | [Client defaults](client-setup.md), using its PowerShell commands |
| Edit remote code and use a terminal | The SSH checklist below, then [VS Code](vscode.md) |
| Work with a coding agent near project data | OpenCode in your authorized [RCC Analysis session](../analysis/rcc-analysis.md) |

The SSH checklist uses PowerShell and the Microsoft OpenSSH Client. Have your
RCC account, registered public key and site connection instructions ready.

For application preferences, use the separate
[client defaults setup](client-setup.md), which has a PowerShell entry point
and the same preview and rollback mechanism as macOS. Complete the SSH steps
below for remote access; client preferences alone do not establish an RCC
connection.

## 1. Check the built-in SSH client

Open **PowerShell** and run:

```powershell
ssh -V
```

A line beginning with `OpenSSH` means the client is ready. If Windows says the
command is missing, install **OpenSSH Client** from Windows Optional Features,
then reopen PowerShell. You do not need WSL merely to connect to RCC.

## 2. Create one RCC key

If you do not already have a dedicated RCC key, run:

```powershell
New-Item -ItemType Directory -Force "$HOME\.ssh" | Out-Null
ssh-keygen -t ed25519 -f "$HOME\.ssh\id_rcc"
```

Use a strong passphrase. `id_rcc` is private and stays on this computer.
`id_rcc.pub` is public and is the only key file you register with RCC.

Display the public key when the account form asks for it:

```powershell
Get-Content "$HOME\.ssh\id_rcc.pub"
```

## 3. Add the approved RCC configuration

Open the SSH configuration:

```powershell
notepad "$HOME\.ssh\config"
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

Replace only the values identified by the approved RCC instructions and save
the file as `config`, without a `.txt` suffix. The first block describes the
jump host. The second describes the shell host you actually use. You do not
log into the jump host; `ProxyJump` forwards the connection automatically.

The stable service model is `login.ikim.uk-essen.de` as the forwarding-only
public doorway and `shellhost` (`shellhost.ikim.uk-essen.de`) as the ordinary
shell and SSH file-transfer endpoint. The login tier is not a `/homes`,
`/groups`, or `/projects` endpoint.

To see that distinction without relying on aliases, PowerShell can run the same
OpenSSH copy command:

```powershell
scp -J YOUR_RCC_USERNAME@login.ikim.uk-essen.de YOUR_RCC_USERNAME@shellhost.ikim.uk-essen.de:/groups/<group>/demo.test1 .
```

Here `login.ikim.uk-essen.de` supplies only the jump path; `shellhost:` is the
remote data endpoint. SFTP and rsync use the same separation when supported by
the installed client.

## 4. Check, then connect once

Inspect the effective settings without connecting:

```powershell
ssh -G {{ ssh_target_alias }}
```

Verify the approved server identity through the institutional instructions,
then make one connection attempt:

```powershell
ssh {{ ssh_target_alias }}
```

Stop if SSH reports an unexpected host-key change. Do not clear every saved
host key or disable host-key checking.

## 5. Add VS Code only after PowerShell works

VS Code with Microsoft's Remote - SSH extension provides an editor, terminal
and Git tools for remote development. Follow the dedicated
[VS Code with RCC](vscode.md) section and select `{{ ssh_target_alias }}` as the
destination. VS Code uses the same configuration and cannot repair an SSH
connection that fails in PowerShell.

Use the shell host to edit code, use Git, submit jobs, inspect logs, and access
authorized shared files. Submit computation through Slurm.

## Choose the model destination separately

Client defaults configure application preferences. A coding provider, model
connection and project data access each have their own settings. For T3,
choose **Supervised** permissions for the thread and inspect both its model
picker and background text-generation setting before attaching files.

[Local AI and the RCC expert](../analysis/local-and-rcc-ai.md) explains the
distinction between model inference, file and command tools, and project data.
Its local installer and T3 handoff commands are for the Apple Silicon Mac kit;
use your site's Windows client instructions or the RCC browser session for
your selected provider. You do not need WSL or a Mac installer to use OpenCode
in RCC Analysis.

## If you want the guided course

Download and extract [RCC Expedition](../rcc-expedition.md), then open
`START HERE.html`. Choose **Open the course now**; installing a Desktop
shortcut is optional.

Continue with [your first 15 minutes](index.md) or the
[full access reference](../reference/access-ssh-vscode.md).
