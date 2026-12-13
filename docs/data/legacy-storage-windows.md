# Windows: recognize an existing SSHFS setup

This optional historical reference helps you recognize or replace an existing
SSHFS setup. The saved commands and screenshots below describe that older
mounting method.

For current project access, use [RCC Files](../concepts/rcc-files.md) in the
browser or the supported methods in
[Storage and transfer](../reference/storage-transfer.md). For terminal and
editor access, follow the [Windows setup checklist](../getting-started/windows.md).

Instrument Samba shares and Ardia exports have their own project and device
setup. Use [Instrument-data transfer paths](instrument-data-options.md) to
choose that route; a desktop SSHFS mount is a different connection.

This type of setup used WinFsp, SSHFS-Win, SSHFS-Win Manager, an SSH tunnel,
and optionally Windows Task Scheduler.

The host names `login.ikim.uk-essen.de` and `shellhost` are still current, but
do not copy the rest of an old setup: replace the `ikim` alias, the `id_ikim`
key, and the SSHFS tunnel on local port `6666` with the current
[Windows configuration](../getting-started/windows.md).

## SSH settings you may find on an existing computer

Location:

```text
C:\Users\<WINDOWS-USERNAME>\.ssh\config
```

Pattern:

```sshconfig
Host ikim
    HostName login.ikim.uk-essen.de
    User <RCC-USERNAME>
    IdentityFile ~/.ssh/id_ikim

Host shellhost
    HostName shellhost.ikim.uk-essen.de
    User <RCC-USERNAME>
    IdentityFile ~/.ssh/id_ikim
    ProxyJump ikim
```

Do not reuse this unchanged. Obtain the current RCC configuration and key
instructions from [Account access, SSH, and VS Code](../reference/access-ssh-vscode.md).

## Tunnel command you may find

```powershell
Start-Process ssh -WindowStyle Hidden `
  -ArgumentList "-fN", "-L", `
  "6666:shellhost.ikim.uk-essen.de:22", "shellhost"
```

The SSHFS-Win Manager connection used the forwarded local port.

## How this setup was installed

1. Install a supported WinFsp release.
2. Install a compatible SSHFS-Win release.
3. Install SSHFS-Win Manager.
4. Configure and test SSH.
5. Add the SSHFS connection.
6. Optionally use Task Scheduler to start the tunnel.
7. Test with a small non-sensitive file.

The setup may refer to `/homes/<username>/`, `/groups/<group>/`, or
`/project/<project>/`. Confirm your project path with RCC before transferring
data.

### Recognize the installed software

> **Do not copy values from these screenshots.** They help you recognize an
> existing installation. For a new connection, use the software versions,
> server name, path, and port supplied by RCC.

The WinFsp installer selected the core filesystem component rather than the
developer components:

![WinFsp installer with the Core component selected and developer components disabled](../assets/WinFSP_download.png)

The SSHFS-Win Manager example used a local forwarded connection and a group
path. Do not copy its localhost port, key path, remote path, or automatic-start
choice into a new setup:

![SSHFS-Win Manager basic and advanced connection screens from an existing setup](../assets/sshfs_win_manager.png)

The former optional automation used Windows Task Scheduler. These screenshots
are retained so an existing task can be recognized and removed or migrated:

![Historical Windows Task Scheduler General tab for the background SSH task](../assets/sshfs_win_manager_details1.png)

![Historical Windows Task Scheduler network-event trigger for the background SSH task](../assets/sshfs_win_manager_details2.png)

![Historical Windows Task Scheduler Conditions tab limiting the task to an available network connection](../assets/sshfs_win_manager_conditions.png)

![Historical Windows Task Scheduler Settings tab for the background SSH task](../assets/sshfs_win_manager_settings.png)

Do not create an unattended background tunnel merely because it appears in the
walkthrough. Before changing or recreating it, ask RCC to confirm the server
name, host identity, credential handling, need for automatic mounting, and safe
stop behavior.

## Appropriate use

Use the mount to inspect a report, edit a small text file, copy a sample sheet,
or browse completed results.

Do not use it for complete sequencing runs, live Nanopore output, Ardia exports,
large microscopy datasets, analysis, or hundreds of thousands of files.

Use [RCC Files](../concepts/rcc-files.md) for ordinary browser transfers, or the
documented SFTP, server-to-server transfer or facility-managed ingestion route
for the source and dataset.

Return to [Choosing an instrument-data transfer path](instrument-data-options.md)
before selecting a current transfer method.
