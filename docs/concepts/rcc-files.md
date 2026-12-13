# RCC Files: browser data entry and result retrieval

Use RCC Files to upload, browse, select, and download data in your authorized
projects. It is the usual first and last stop of a browser analysis: choose an
input in **Files**, analyze it in **RCC Analysis**, then return to the project's
saved results in **Files**.

Files exposes the project data approved for this service. It is not a browser
for arbitrary paths on login, storage, or worker hosts. Project membership and
data-release rules apply to every transfer.

## Upload an input or find a result

1. Open **Files** from RCC Home and sign in with your RCC identity.
2. Check the selected project. If you have several eligible projects, choose
   the one that owns the data.
3. Open the agreed project folder. Use **Upload** for new inputs, or select
   an existing input for analysis. Avoid overwriting authoritative raw data.
4. Wait for the transfer to finish and check the destination. For a substantial
   dataset, verify file counts, bytes, and checksums or the accepted transfer
   report before treating the copy as complete.
5. Open **RCC Analysis** for the same project. After analysis, follow the run's
   result location or return to that folder in Files.
6. Download only the files whose project rules allow them to leave RCC.

A browser-only user does not need an SSH key or a separate Files password.
Native SFTP or automated transfers use their separately documented credential
and endpoint; see [Storage and transfer](../reference/storage-transfer.md).

## Which projects appear?

Ordinary Files shows the **Files-enabled Regular projects in which your RCC
account is currently a member**. Your organizational primary group does not
limit you to one project.

A project can be absent because Files is not enabled for it, membership has
changed, its project directory is unavailable, or it is a Controlled Data
project with a different data-handling path.

If a project is missing:

1. Check that you signed in with the expected RCC account.
2. Check your project membership in My RCC with the project owner.
3. Refresh the service after an approved membership change; if the project
   remains absent, ask RCC support to check access and project publication.

Do not use another person's account, broaden Unix permissions, or copy data
into an unrelated project to work around missing access. A visible project
name also does not grant permission to every restricted folder inside it.

The durable project location is `/projects/<project>/`. Normal browser work
uses the project selector rather than typing the cluster path.

## Browser Files, native transfers, and Remote Files

| Need | Use |
|---|---|
| Interactive project upload, browsing, or download | **Files** in the browser |
| Large, recurring, server-to-server, or scripted transfer | The approved SFTP or managed transfer route for that source and project |
| Finder access to personal and organizational working files | **Remote Files** for an enrolled Mac: Home and authorized Groups areas |
| Bulk research inputs and durable analysis results | Project storage and project transfer services |

An SFTP transfer session is not an interactive shell. Remote Files does not
publish ordinary project storage through its Home or Groups shares; do not
move datasets into those areas merely to make them appear in Finder.

## From Files into Analysis

Choose **Notebook** to explore an input interactively or **Workflow** to run a
repeatable analysis. Confirm the project and input again before starting.
A shortcut from Files carries context; Analysis still checks current project
and workflow permissions.

Save notebooks, declared outputs, logs, and provenance to the project. A file
left only in temporary session or job-local storage is not a durable result.
See [RCC Analysis](../analysis/rcc-analysis.md).

## Transfer verification and recovery

For research datasets, record the completed source, expected file count and
bytes, and a checksum manifest or validated transfer report. Compare the
received copy with that evidence. An upload finishing or a folder appearing
does not establish that the dataset is complete.

If a transfer fails, keep the source. Check whether the destination contains
partial files before retrying or resuming through the supported route. Avoid
starting duplicate transfers to the same destination. Report recurring failures
or unexpectedly poor throughput with the time, file count, total size, and
sanitized error text; include a request reference if one is shown.

Do not delete the source until the destination has been verified and the
responsible person has accepted the handoff. A transfer is not automatically
a backup, an archive, or permission to release data.

## External access and Controlled Data projects

Reaching Files from outside a local network still requires an authorized RCC
identity. It does not create a public share or authorize disclosure to an
external recipient.

Controlled Data projects keep protected data behind a separate execution and
reviewed output-release boundary. Ordinary Files and ordinary Analysis
Notebook sessions are not that boundary. Use the project's assigned deposit,
analysis, and release procedure; see
[Regular and Controlled Data projects](project-types.md).

Before sharing or downloading governed data, confirm the recipient, approved
purpose, data class, and transfer route. Read
[How to share data safely](../reference/data-sharing.md).
