# Class 1: safe access to RCC

> **New to RCC?** Start with [RCC Expedition Light](../getting-started/index.md)
> for your first browser result: account, project, Files, and RCC Analysis.
> Browser-only work does not require SSH, VS Code, or the command-line exercises
> in this class.
>
> Use this class when your work needs a terminal, local VS Code Remote SSH, or
> direct Slurm commands. [RCC Expedition](../rcc-expedition.md) offers optional,
> self-contained training in workstation security, SSH/Linux, the
> research/clinical network boundary, Slurm, storage, and reproducible
> workflows. The course is **datensparsam** and does not report learner progress
> to RCC.

Before configuring SSH, activate your own account, request the appropriate
project membership, and read the one-page explanation of the
[jump host, shell host, and Slurm workers](../concepts/jump-shell-compute.md).

<section class="course-video-hero" id="watch-first">
  <p class="course-video-kicker">Recommended starting point · 8 min video</p>
  <h2>Watch the class first</h2>
  <p>Safe access, VS Code, file transfer, and your first Slurm job. Watch the complete lesson, then use the written page below for copyable commands, exercises, and reference details.</p>
  <video controls preload="metadata" playsinline poster="../../assets/video-posters/part1.png" src="{{ media_base_url }}/RCC_Onboarding_Part_1_Video_Enhanced.mp4?v=a536afc0">
    <track kind="captions" srclang="en" label="English captions" src="../../assets/captions/RCC_Onboarding_Part_1_Captions.vtt" default>
    Your browser does not support embedded video.
  </video>
</section>

## Learning objectives

By the end of this class you can:

- explain the difference between your SSH private key and the server host key;
- explain why an RCC browser passkey and an SSH key are different credentials;
- verify that an SSH client is installed;
- identify a suitable RCC public key without displaying the private key;
- validate the RCC SSH configuration before connecting;
- make one controlled login test;
- use local VS Code and the Remote - SSH extension for code development and
  analysis preparation;
- open a narrowly scoped remote project and configure safe search exclusions;
- transfer a file with `scp` or `sftp` to the shell host without sharing an account.

## Security model in plain language

Your **private key stays on your computer**. RCC receives only the public key.
The server's **digital identity** lets your computer verify that it reached an
approved RCC service. Use the host-verification information in the current RCC
instructions. A changed identity is not fixed by disabling checking; stop and
confirm it through an independent institutional channel.

Do not email private keys, copy a colleague's key, register one key for several human accounts, or share a browser session. When a colleague needs access, add their own account to the project.

### Browser sign-in and SSH are separate credentials

Your RCC username is one human identity, but RCC can authenticate that identity
in different ways:

- **web services** use the sign-in methods offered by RCC for your account;
  follow that page's credential and authenticator instructions;
- **SSH and VS Code Remote SSH** use your registered SSH public key;
- **account recovery or sensitive account actions** may use separate step-up or
  recovery credentials.

A YubiKey can hold more than one kind of credential. A browser/WebAuthn passkey
and an OpenSSH `*-sk` key are not the same credential merely because they are on
the same physical key.

Read [How RCC authentication fits together](../reference/authentication-lifecycle.md)
before adding, replacing, or deleting passkeys, YubiKey credentials, recovery
codes, or SSH keys.

## First-time client setup

Create a dedicated Ed25519 key protected by a strong passphrase.

If you have a compatible FIDO2 hardware authenticator, prefer `ssh-keygen -t ed25519-sk -f ~/.ssh/id_rcc`. The private material remains on the authenticator and normally requires your physical presence.

On macOS or Linux:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/id_rcc
```

On Windows PowerShell:

```powershell
ssh-keygen -t ed25519 -f "$HOME\.ssh\id_rcc"
```

Register only `id_rcc.pub` through the approved RCC account workflow. The file
without `.pub` is the private key and stays on your computer.

Use the current SSH configuration supplied through an approved RCC channel.
Do not reconstruct it from an old screenshot or a colleague's saved settings.
Its safe shape includes both the gateway and the destination:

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

Use `{{ ssh_target_alias }}` for normal login. The additional node patterns
support a node assigned by an active Slurm interactive allocation; they do not
permit work outside Slurm. The `{{ ssh_gateway_alias }}` account is
forwarding-only and will not provide an interactive shell. Do not test it with
`ssh {{ ssh_gateway_alias }}`; `ProxyJump` uses it automatically when you
connect to the destination.

Inspect the effective configuration without connecting:

```bash
ssh -G {{ ssh_target_alias }}
```

## Gate 1A: local readiness

### macOS or Linux

```bash
bash exercises/readiness/rcc-readiness.sh
```

### Windows PowerShell

```powershell
powershell -ExecutionPolicy Bypass -File exercises/readiness/Test-RccReadiness.ps1
```

The gate checks software and configuration. It does not contact RCC unless you explicitly add `--live` or `-Live`.

## Gate 1B: one bounded SSH test

First verify the published RCC host identity through an independent
institutional channel. Then run exactly one attempt:

```bash
bash exercises/readiness/rcc-readiness.sh --live
```

The test uses strict host-key checking, disables password prompts, permits one connection attempt, and times out quickly. Stop after repeated failures and use the troubleshooting page rather than creating a retry loop.

## Gate 1C: VS Code

The same readiness script checks whether VS Code and the Microsoft Remote - SSH extension are present. Terminal SSH must work before VS Code is tested.

For command-line development, VS Code provides an editor, terminal, and Git
interface after the connection test passes. Open the code repository or smallest useful project subdirectory,
not an entire home, group, or project-storage tree. VS Code does not create a
Slurm allocation: use its terminal to submit and inspect jobs, not to run a
sustained analysis directly.

Before searching, exclude data, results, environments, package trees, and
workflow caches. Review extensions and Workspace Trust because remote
extensions and repository tasks can run with your RCC account's permissions.
The [VS Code reference](../reference/access-ssh-vscode.md#customize-vs-code-without-creating-performance-problems)
contains copyable settings and the restored ClusterDocs performance advice.

## Web data transfer

Use [RCC Files](../concepts/rcc-files.md) for ordinary browser project upload
and download. Sign in with your individual RCC account, check the selected
project and destination, and verify the completed transfer. Follow an extra
authentication prompt when RCC requests it. No SSH key is required for this
browser route.

For command-line transfers, use `scp`, `sftp`, or `rsync` to the shell host.
The jump host only forwards the connection and stores no research files.
Read [Storage and transfer](../reference/storage-transfer.md) for the commands,
checksums, and recovery after a partial transfer. Project membership and
permission to release data apply in both interfaces.

> **Reference companion:** Use [Account access, SSH, and VS Code](../reference/access-ssh-vscode.md)
> for account-request details, diagnostics, Remote SSH, and light SSHFS mounts.
> Use [Storage and transfer](../reference/storage-transfer.md) for larger data
> movement, archives, checksums, and object-storage boundaries.

## Knowledge check

<details><summary>Why is accepting every changed host key unsafe?</summary>

It removes the check that distinguishes the intended server from an unexpected
system. Stop and verify the current identity through an independent
institutional channel.
</details>

<details><summary>What should I do when RCC reports an identity change?</summary>

Do not approve the warning or delete `known_hosts` entries. Close VS Code,
compare the configuration and host identity with the current RCC instructions,
and contact RCC support if they do not match.
</details>

<details><summary>Can two researchers use the same SSH key?</summary>

No. Each human account should have individually attributable credentials. Project access is granted through membership, not credential sharing.
</details>

<details><summary>Is my RCC browser passkey the same as my SSH key?</summary>

No. They can live on the same physical authenticator, but WebAuthn/passkey
credentials and OpenSSH keys are separate credentials used by different
protocols.
</details>

## Completion gate

For this optional SSH and VS Code class:

- The local readiness gate reports SSH and configuration as ready.
- A single live test succeeds.
- VS Code can open the same configured RCC target.
- You can explain where your private SSH key is stored without showing it.
- You can explain why web sign-in credentials, recovery credentials, and SSH
  keys are related to one RCC identity but are not interchangeable.
