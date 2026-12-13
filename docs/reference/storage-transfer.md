# Storage and transfer

Choose storage by lifecycle and access pattern, not only by free capacity.

> **Related learning:** [Class 1](../course/class-01-safe-access.md) introduces
> safe access and transfer, [Class 3](../course/class-03-performance.md) explains local
> staging, and [Class 13](../course/class-13-biomedical-data-privacy.md) covers
> the biomedical-data admission decision.

> **Need to give someone access?** Use [How to share data safely](data-sharing.md)
> to choose project-group access, a bounded handoff, or an approved external
> sharing route before selecting a transfer command.

For the distinction between primary-group storage and cross-group project
storage, see [Users, groups, and projects](users-groups-projects.md).

## Storage decision table

| Purpose | Location or service | Rule |
|---|---|---|
| Personal configuration and small private working files | `/homes/<user>/` | Keep bulk research data and durable team results in a project |
| Bulk research inputs, shared analysis, and durable results | `/projects/<project>/` | Shared among approved project members, including members from different primary groups |
| Organizational documents and small shared group resources | An approved area under `/groups/<group>/` | Access follows the area's group permissions; research datasets belong in a project |
| High-I/O intermediates during a job | job-local scratch | Not backed up; copy required results back |
| Reusable software environment | approved local Conda path or immutable container | Do not run metadata-heavy environments from shared storage |
| Browser project upload and download | RCC Files | Check the selected project and verify completed transfers |
| Finder access to Home and Groups | RCC Remote Files | Enrolled Mac and separate SMB credential; ordinary project storage is not published here |
| Retained dataset | Approved archive or repository, including the RCC-to-Coscine flow | Requires metadata, verification, acceptance, and a separate RCC retention decision |

## Research data belongs to a project, not a home directory

Never use a user's home directory as the authoritative destination for
instrument output, shared research inputs, or durable results. The approved
project area connects data to project ownership, membership, governance,
retention, and archival decisions. A personal account cannot substitute for
that project context, particularly when a user changes role or leaves.

Home storage is also the wrong performance boundary for large or recurring
ingestion. Large datasets and many-small-file trees exhaust shared home
capacity and create filesystem metadata load. Put durable data in the project, stage
active high-I/O computation to job-local storage, and copy validated results
back to the project.

For the complete path from instrument acquisition to a retained Coscine
archive, follow [Class 17](../course/class-17-data-lifecycle.md).

Project and group directories may be mounted on demand and may not be globally
listable. Use the full path supplied for your project rather than probing for
other names.

## Storage, backup, and archive are separate

Home, Groups, and Projects are working storage with different purposes. A
mounted folder, synchronized copy, successful upload, or durable project path
is not by itself proof of a recoverable backup. Check the recovery and
retention arrangements for the exact data and project with its owner or RCC.
Job-local scratch is temporary and is not backed up.

[Remote Files and Mac backup](../data/macos-rcc-backup.md) provide separate
Home/Groups access and an optional encrypted Time Machine destination. That
Mac backup does not replace project storage or the project's archive plan.

For an archive, preserve a deliberate, documented dataset and verify the
receiving copy. Keep the RCC source until the archive owner accepts it and a
separate retention or cleanup decision is recorded. See
[RCC project to Coscine](../data/rcc-project-to-coscine.md).

## Stage work inside a Slurm job

The supported pattern is durable input, local computation, durable result:

```bash
#!/usr/bin/env bash
#SBATCH --partition=cpu_short
#SBATCH --cpus-per-task=2
#SBATCH --mem=4G
#SBATCH --time=00:30:00

set -euo pipefail
scratch="${SLURM_TMPDIR:-/local/work/$USER/slurm-job-$SLURM_JOB_ID}"
mkdir -p "$scratch/input" "$scratch/output"
cp --reflink=auto --archive "$SLURM_SUBMIT_DIR/data/input.tsv" "$scratch/input/"
srun my-analysis "$scratch/input/input.tsv" "$scratch/output/result.tsv"
cp --archive "$scratch/output/result.tsv" "$SLURM_SUBMIT_DIR/results/"
```

Use the job-local path provided by RCC when available. Never assume local files
survive job completion, reboot, maintenance, or cleanup.

## Pick a transfer method

- Use [**RCC Files**](../concepts/rcc-files.md) for ordinary interactive project
  upload and download. Browser users do not need an SSH key.
- Use `scp`, `sftp`, or `rsync` to a **shell host** (`{{ ssh_target_alias }}`),
  routed through `login.ikim.uk-essen.de` with SSH `ProxyJump`. The jump host
  only forwards the connection; it is never the transfer endpoint and stores no
  files.
- For a large tree of small files, create one archive before transfer to reduce
  metadata operations, then verify it with a checksum.
- For large, recurring, or server-to-server transfers, use the approved managed
  transfer route for the source and destination. Contact RCC when a recurring
  or unusually large workload needs transfer planning.
- Instrument Samba shares are configured for an approved project and registered
  device. Use the supplied share and credentials; see
  [Instrument-data transfer paths](../data/instrument-data-options.md).

### SSH transfer examples

For the command-line route, the important endpoint distinction is:

```text
workstation -> login.ikim.uk-essen.de -> shellhost -> /homes, /groups, /projects
              forwarding only          transfer endpoint
```

Do **not** use `login.ikim.uk-essen.de` as the source or destination of a data
copy. The login tier is the guarded transport boundary; research filesystems are
available on the shell-host tier.

The explicit `scp` form is:

```bash
scp -J YOUR_RCC_USERNAME@login.ikim.uk-essen.de YOUR_RCC_USERNAME@shellhost.ikim.uk-essen.de:/groups/<group>/demo.test1 .
```

For SFTP:

```bash
sftp -J YOUR_RCC_USERNAME@login.ikim.uk-essen.de YOUR_RCC_USERNAME@shellhost.ikim.uk-essen.de
```

For `rsync`:

```bash
rsync --archive --partial --info=progress2 \
  -e 'ssh -J YOUR_RCC_USERNAME@login.ikim.uk-essen.de' \
  ./dataset/ YOUR_RCC_USERNAME@shellhost.ikim.uk-essen.de:/projects/<project>/incoming/dataset/
```

If your approved SSH configuration already gives `shellhost` the setting
`ProxyJump login.ikim.uk-essen.de`, the shorter forms such as
`scp file {{ ssh_target_alias }}:/projects/<project>/` are equivalent. The explicit form is
shown here first so that it remains clear which machine is the jump host and
which machine actually accesses the data.

### Transfer an archive with a checksum

For an approved source tree, create the archive and checksum on the source
system before copying it. Replace the project and user placeholders in these
examples with your approved values. On macOS, use `shasum -a 256` in place of
`sha256sum` to create the checksum file.

Example with an archive and checksum:

```bash
tar -czf dataset.tar.gz dataset/
sha256sum dataset.tar.gz > dataset.tar.gz.sha256
scp -J YOUR_RCC_USERNAME@login.ikim.uk-essen.de dataset.tar.gz dataset.tar.gz.sha256 \
  YOUR_RCC_USERNAME@shellhost.ikim.uk-essen.de:/projects/<project>/incoming/
```

On RCC, verify before extracting:

```bash
ssh -J YOUR_RCC_USERNAME@login.ikim.uk-essen.de YOUR_RCC_USERNAME@shellhost.ikim.uk-essen.de
cd /projects/<project>/incoming
sha256sum -c dataset.tar.gz.sha256
tar -tzf dataset.tar.gz | sed -n '1,20p'
```

Inspect archive paths before extraction. Reject archives containing absolute
paths or unexpected `..` components.

## Verify every research-data handoff

Record the completed source, file count, total bytes, and per-file or package
checksums. Compare the received copy with that evidence, inspect representative
files, and record who accepted the handoff. A command's success or a folder's
appearance does not establish that the dataset is complete.

If a transfer fails, keep the source and identify partial destination files
before retrying or resuming. Do not run competing transfers into the same
location or delete the original to free space before verification. Ask RCC for
help when repeated failures, an unclear destination, or missing access prevent
a verified handoff.

## Unsupported transfer patterns

Do not transfer data directly to `login.ikim.uk-essen.de`, `login1`, or
`login2`. Ordinary user sessions on those hosts are forwarding-only; they are
not RCC storage endpoints and should not expose `/homes`, `/groups`, or
`/projects`.

Do not transfer project data with a raw Netcat listener. It has no built-in
authentication or encryption, can expose an unintended port, and bypasses the
reviewed RCC entry points. The old ClusterDocs Netcat recipe is intentionally
not retained.

## Object storage

Object storage does not behave like a POSIX filesystem. Applications must use
an object client or API, and data commonly needs staging to job-local storage.

Normal RCC project storage remains the JuiceFS-backed POSIX namespace under
`/projects/<project>`. A project does **not** get direct S3 merely because it
exists or because its files are ultimately stored on an S3-compatible backend.
Direct S3 is a separate capability that RCC grants explicitly to an eligible
project, with its own endpoint, authorization policy, and credential or
temporary session. Use only the access instructions issued for that capability.

A short-lived S3 session does not make S3 enforce the POSIX
ownership/mode/directory semantics of the JuiceFS namespace. Do not use the raw object namespace beneath JuiceFS as an
alternate route around the filesystem permission model.

Never place access keys in shell history, notebooks, Git, or shared
configuration files.

## Controlled and archival data

Before transfer, confirm that the project governance covers RCC and follow the
[biomedical-data admission guide](../security/rcc-biomedical-data-admission.md).
For submission to repositories such as the European Genome-phenome Archive,
follow the repository's current official submission and encryption workflow;
do not reuse historical FTP commands from the old site without validation.
