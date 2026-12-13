# Account access, SSH, and VS Code reference

Use this reference when you need command-line access, local VS Code Remote
SSH, direct Slurm work, or scripted transfers. For a first browser result,
start with [RCC Expedition Light](../getting-started/index.md): account,
project, Files, and RCC Analysis. Browser-only work does not require an SSH
key or this client setup.

For a new workstation, the shorter
[macOS](../getting-started/macos.md) and
[Windows 11](../getting-started/windows.md) checklists reach the same SSH
configuration with fewer branches. [Class 1](../course/class-01-safe-access.md)
explains credentials and host verification, and the
[jump-host and shell-host page](../concepts/jump-shell-compute.md) explains why
the configuration contains two hosts even though you type one destination.

Use **VS Code with Remote - SSH** for writing code, editing configuration,
using Git, reading logs, and preparing analyses. Keep data transfers on the
appropriate Files or native transfer route and computation in Slurm. Opening
a remote VS Code window does not create a compute allocation.

## Request an RCC account

Follow [Request and activate an RCC account](../getting-started/account-enrollment.md)
to request your personal account with your institutional email and
affiliation. Complete the sign-in setup offered by RCC, then use My RCC to
review your account and project membership. Register a **public** SSH key only
if you need the command-line route; never upload the private key.

If enrollment or recovery fails, contact your RCC approver or the team in the
**IKIM Cluster channel on Mattermost**. Use the same account rather than
requesting a duplicate, and keep activation codes and credentials out of the
support message.

Every researcher uses an individual account. Project membership replaces
shared accounts and shared credentials. Your organizational **primary group**
records where you belong; it is distinct from the Unix groups shown by `id`.
Project membership grants the approved collaboration access, including across
organizations. See [Users, groups, and projects](users-groups-projects.md).

## Create an SSH key

Where a compatible FIDO2 authenticator is available, prefer a hardware-backed key. Its private material remains on the authenticator and normally requires user presence:

```bash
ssh-keygen -t ed25519-sk -f ~/.ssh/id_rcc
```

Otherwise, create the dedicated software-backed Ed25519 key described below. Do not copy either type of private credential between computers.

### macOS and Linux

Create a dedicated Ed25519 key and protect it with a strong passphrase:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/id_rcc
```

This creates two files:

- `~/.ssh/id_rcc` is the private key. Keep it on your workstation and never
  send or paste it anywhere.
- `~/.ssh/id_rcc.pub` is the public key. This is the file RCC registers.

Show the public key when you need to copy it:

```bash
cat ~/.ssh/id_rcc.pub
```

### Windows

Current Windows releases provide the OpenSSH client as an optional feature.
Open PowerShell and check it first:

```powershell
ssh -V
ssh-keygen -t ed25519 -f "$HOME\.ssh\id_rcc"
```

If `ssh` is unavailable, install the Microsoft OpenSSH Client optional feature
using the official Windows instructions. The private and public files are
normally stored under `C:\Users\<username>\.ssh\`.

## Configure the approved RCC target

Use the current host block supplied through a trusted institutional channel.
`{{ ssh_gateway_alias }}` is the forwarding gateway and
`{{ ssh_target_alias }}` is the normal user destination. A safe client
configuration has this shape:

```sshconfig
Host {{ ssh_gateway_alias }}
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

Use `{{ ssh_target_alias }}` for normal login and VS Code. The node patterns
are for a node assigned by an active Slurm interactive allocation, not for
selecting arbitrary compute capacity. The `{{ ssh_gateway_alias }}` account is
forwarding-only and will not provide an interactive shell. Do not use
`ssh {{ ssh_gateway_alias }}` as a login test or try to start a second SSH
connection there; `ProxyJump` uses it automatically.

Do not copy an old hostname from a colleague, disable host-key checking or
enable agent forwarding merely to make a connection work. Verify the published
RCC host identity through an independent institutional channel.

Inspect the effective configuration without connecting:

```bash
ssh -G {{ ssh_target_alias }}
```

Then use the bounded readiness test from Class 1. For manual diagnostics, one
verbose connection attempt is usually enough:

```bash
ssh -v {{ ssh_target_alias }}
```

Remove key material, usernames, local paths, and tokens before sharing a debug
log with support.

Do not approve an unexpected SSH identity warning and do not delete host
records merely to make the warning disappear. Close the client, compare the
configuration and host identity with the current RCC instructions, and contact
RCC support if they do not match.

## Use VS Code Remote SSH for development

1. Install Visual Studio Code and Microsoft's **Remote - SSH** extension.
2. Confirm terminal SSH works first.
3. Open **Remote Explorer** and select the approved RCC alias from the SSH targets.
4. Open only the project or source directory you need.
5. Keep data, environment, cache, and generated-result directories out of
   workspace-wide search.

Use VS Code for the work it does well:

- edit Python, R, shell, Snakemake, configuration, and documentation files;
- review Git changes before committing them;
- use the integrated terminal for navigation, small checks, and Slurm commands;
- inspect job logs and small result summaries; and
- work with a narrowly scoped project folder.

Do not use the editor terminal for sustained analysis on the submission host.
Do not drag large datasets through the file explorer, and do not open a home,
group, or whole project storage root merely to browse it.

### Find the controls shown in ClusterDocs

The screenshots below show where the main VS Code controls are. Interface
details can move between versions. Do not copy target names, usernames, or
server labels from a screenshot; select the RCC connection you were given.

Install Microsoft's Remote - SSH extension from the Extensions view:

![VS Code Extensions view with Microsoft's Remote - SSH extension highlighted](../assets/vs_code_ssh_remote_plugin.png)

Open Remote Explorer and select the approved target. The screenshot contains
example personal entries; do not copy them:

![VS Code Remote Explorer showing multiple SSH targets and the Remote Explorer icon](../assets/vs_code_ssh_remote_explorer.png)

After connecting, use **Open Folder** to choose only the project or source tree
needed for the task:

![VS Code remote window showing the Open Folder action and integrated terminal](../assets/vs_code_ssh_remote_folder.png)

Do not manually accept an unexpected identity warning in VS Code. Close it,
run the current RCC connection test, and contact RCC support if the warning
remains.

## Customize VS Code without creating performance problems

VS Code uses `rg` for full-text search and watches workspace files for changes.
A recursive search or watcher over shared data, Conda environments, package
trees, workflow caches, or generated results can create substantial CPU,
network, and filesystem metadata load. This was one of the most important
practical warnings in the earlier ClusterDocs.

Start by opening the smallest useful folder, usually the repository containing
your code. Put directories that should never be searched in `.gitignore` or
`.ignore`, for example:

```gitignore
.venv/
.snakemake/
data/
results/
node_modules/
```

For a large project, open **Preferences: Open Workspace Settings (JSON)** and
add reviewed workspace settings such as:

```json
{
  "search.followSymlinks": false,
  "search.useIgnoreFiles": true,
  "search.exclude": {
    "**/.venv/**": true,
    "**/.snakemake/**": true,
    "**/node_modules/**": true,
    "**/data/**": true,
    "**/results/**": true
  },
  "files.watcherExclude": {
    "**/.git/objects/**": true,
    "**/.venv/**": true,
    "**/.snakemake/**": true,
    "**/node_modules/**": true,
    "**/data/**": true,
    "**/results/**": true
  }
}
```

Adapt the names to your repository. Excluding a directory from search or file
watching does not change its permissions and does not make its contents safe to
publish. The old “exclude everything” setting is useful only as an emergency
diagnostic; a small workspace plus precise exclusions is a better default.

Use **Files: Exclude** only to reduce visual clutter. It hides matching paths
from the Explorer but does not prevent code, terminals, extensions, or other
tools from reading them.

### Extensions, workspace trust, and settings

- Install only extensions you need, check the publisher, and keep them updated.
- Notice whether an extension is installed **locally** or **in the SSH remote**.
  A remote extension can execute code and read files with your RCC account's
  permissions.
- Review an unfamiliar repository before granting Workspace Trust. Repository
  tasks, debug configurations, notebooks, and workspace settings may execute
  commands or influence tools.
- Keep passwords, tokens, private keys, patient identifiers, and internal
  service details out of `settings.json`, `.vscode/`, tasks, launch files, and
  extension configuration.
- Commit useful team settings only after review. Prefer a short
  `.vscode/extensions.json` recommendation list over automatic installation of
  a large extension collection.
- Do not enable SSH agent forwarding or bypass a host-identity warning to make
  Remote - SSH connect.

### Analysis and notebooks

Use [RCC Analysis](../analysis/rcc-analysis.md) for ordinary browser notebooks.
It manages the scheduled session and browser connection. Use VS Code when you
need its editor, debugger, Git tools, or workflow development features.

Long or data-intensive Python and R programs run through Slurm. A Jupyter
kernel also needs a bounded Slurm allocation. If you choose the advanced
manual notebook route, use the documented loopback tunnel; do not let a
notebook or interactive editor kernel run sustained work on the shell host.

For debugging, reproduce the issue with a tiny input in a short allocation.
Do not attach a debugger to another user's process or expose a debug port on a
public interface.

## End a session cleanly

Close remote editors and terminals when finished. Interactive analysis,
notebooks, and long-running commands belong in bounded Slurm jobs; they should
not depend on a laptop connection remaining open.

## Mount a small remote folder

Use [RCC Files](../concepts/rcc-files.md) for ordinary browser project
transfers, or `scp`, `sftp`, and `rsync` to the shell host for the command-line
route. [Remote Files](../data/macos-rcc-backup.md) provides native Home and
Groups access for an enrolled Mac; it does not publish ordinary project data.

SSHFS is an advanced option for light interactive access such as editing a
small document. It is not a bulk-transfer or analysis filesystem.

After installing a maintained SSHFS implementation for your operating system,
create an empty mount point and use the configured RCC alias:

```bash
mkdir -p "$HOME/rcc-project"
sshfs {{ ssh_target_alias }}:/projects/<project> "$HOME/rcc-project" \
  -o reconnect,ServerAliveInterval=15,ServerAliveCountMax=3
```

Unmount before sleeping the computer or changing networks. The exact unmount
command depends on the operating system and SSHFS package. Do not enable an
unattended automatic mount until manual mount and unmount work reliably.

Avoid opening large directory trees in Finder, Explorer, indexing services,
backup tools, antivirus scanners, or VS Code through SSHFS. Use the
[storage and transfer reference](storage-transfer.md) for larger transfers.
