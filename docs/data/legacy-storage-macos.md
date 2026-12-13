# macOS: recognize an existing SSHFS setup

This optional historical reference helps you recognize or replace an existing
SSHFS setup. The saved commands and screenshots below describe that older
mounting method.

For current project access, use [RCC Files](../concepts/rcc-files.md) in the
browser or the supported methods in
[Storage and transfer](../reference/storage-transfer.md). For Finder access to
Home and Groups and an optional encrypted Time Machine destination, follow
[Remote Files and Mac backup](macos-rcc-backup.md).

For terminal and editor access, use the
[macOS setup checklist](../getting-started/macos.md). Instrument Samba shares
and Ardia exports have their own project and device setup; follow
[Instrument-data transfer paths](instrument-data-options.md).

This type of setup used macFUSE, SSHFS, a jump-host SSH configuration, a local
mount directory, and optionally ConnectMeNow.

The host names `login.ikim.uk-essen.de` and `shellhost` are still current, but
do not copy the rest of an old setup: replace the `ikim` alias, the `id_ikim`
key, and the SSHFS mount with the current
[macOS configuration](../getting-started/macos.md).

## SSH settings you may find on an existing Mac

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

Use [Account access, SSH, and VS Code](../reference/access-ssh-vscode.md) for
the current RCC configuration and key policy.

## Mount command you may find

An existing setup may include this SSH test:

```bash
ssh shellhost
```

Its mount-point command:

```bash
mkdir -p "$HOME/remote"
```

Its saved home-path mount:

```bash
sshfs <RCC-USERNAME>@shellhost:/homes/<RCC-USERNAME> \
  "$HOME/remote" \
  -odefer_permissions,volname=HOMES-DIR
```

Its unmount commands:

```bash
diskutil unmount force "$HOME/remote"
rmdir "$HOME/remote"
```

Current macFUSE and SSHFS versions may use different security and unmount
procedures.

## ConnectMeNow settings you may find

- share type: SSHFS;
- server: `shellhost`;
- path: `/homes/<username>`;
- ping before mount: disabled;
- mount options similar to:

```text
-o follow_symlinks,defer_permissions,volname=homes-dir
```

This is retained so existing Mac configurations can be understood and migrated.

### Recognize the ConnectMeNow setup

> **Do not copy values from these screenshots.** They help you recognize an
> existing installation. For a new connection, use the server name, project
> path, and mount settings supplied by RCC.

The share screen selected SSHFS and pointed ConnectMeNow at the former server
alias:

![Historical ConnectMeNow share details showing SSHFS and the former shellhost alias](../assets/ConnectMeNow-share-setup.png)

The advanced screen configured command-line mount options and disabled ping
before mount:

![Historical ConnectMeNow advanced options showing network-change mounting and SSHFS mount options](../assets/ConnectMeNow-advanced-setup.png)

After configuration, ConnectMeNow appeared as a small network-drive icon in the
macOS menu bar:

![Historical ConnectMeNow menu-bar network-drive icon](../assets/ConnectMeNow-icon.png)

For a new setup, use the current RCC alias, a project directory rather than an
authoritative research dataset in home storage, and manual mount/unmount tests
before considering automation.

## Appropriate use

Use the mount to inspect a report, edit a small sample sheet, copy a small
configuration file, or browse completed results.

Do not use it for complete Illumina runs, active Nanopore output, Ardia data,
tiled microscopy acquisitions, analysis, or high-volume random I/O.

Before troubleshooting SSHFS, verify the current RCC SSH path. Never include
private keys, passwords, or patient-related filenames in support requests.

Return to [Choosing an instrument-data transfer path](instrument-data-options.md)
before selecting a current transfer method.

For the native SMB service and backup recovery path, use
[Remote Files and Mac backup](macos-rcc-backup.md). Those services have their
own enrollment, credential and recovery instructions.
