# Mac files and encrypted RCC backups

RCC Remote Files gives an enrolled Mac native access to your personal Home
folder and the Groups directories your account may use. An optional encrypted
Time Machine destination provides an additional worksite backup.

These are three different uses. Home holds personal settings and small private
work; Groups holds approved organizational documents and shared resources;
Time Machine backs up the Mac. Bulk research datasets and durable analysis
results remain in project storage and use project services such as Files.
A mounted Home or Groups folder is not itself a backup of your Mac.

## Before you connect

Open **Remote Files** in My RCC and use the enrollment instructions and full
server addresses supplied there. Do not construct an address from an example
or expose SMB port 445 to the Internet.

You need your own RCC account, the strong browser authentication requested by
RCC, and an approved Mac. For Mac backup, enable FileVault and keep a way to
recover the Time Machine encryption password without that Mac.

Keep the separate encrypted backup disk at home as the full-Mac replacement
source. Retain the existing work-desktop backup disk until your RCC worksite
backup has completed its first-backup checks and recovery test.

Never put a password, enrollment key, or recovery material in a support ticket,
Git repository, screenshot, or test report.

## Connect Home and Groups in Finder

1. In **My RCC → Remote Files**, complete the device enrollment using the
   authentication requested by RCC.
2. Connect the supported Tailscale-compatible client to **RCC Headscale** with
   the issued configuration. Do not create a personal hosted Tailscale network
   or enable extra subnet routes or inbound services.
3. Set or manage your personal **Samba/SMB password** through My RCC. This is a
   separate Files credential, not your browser sign-in method or SSH key.
4. In Finder, choose **Go → Connect to Server**. Use the exact Home or Groups
   SMB address shown by RCC. Sign in with your RCC username and personal SMB
   password; Keychain can retain it for reconnecting.
5. Open only the directories your account is authorized to use. If a folder is
   missing or access is denied, check membership with its owner or RCC support.

Enrollment and sensitive device or credential changes require strong browser
authentication. Normal file access reconnects using the enrolled device and
stored SMB credential; it does not ask for a new second factor for every file.

| Destination | Use | Boundary |
|---|---|---|
| **Home** | Personal settings and small private working files | Your personal Home permissions |
| **Groups** | Approved organizational documents and common resources | Each directory's current group permissions |
| **TimeMachine** | Additional encrypted worksite backup, where enabled | Your private backup and its separate encryption password |

Remote Files does not publish ordinary `/projects` storage. Do not put project
datasets into Home or Groups merely to reach them from Finder.

## Make and verify the first RCC backup

1. Use the **TimeMachine** destination supplied for your device. If it is not
   offered, ask RCC about backup eligibility; a working Home mount does not
   imply that a backup destination has been enabled.
2. Add that destination in macOS Time Machine settings and enable
   **Encrypt Backups**. Store the encryption password in your approved recovery
   system, accessible without this Mac. It is separate from the SMB password.
3. Let the initial backup finish. Keep the existing work-desktop backup disk
   until RCC confirms that the new backup has passed its checks.
4. Run the `rcc-macos-time-machine-encryption-check` command supplied by RCC
   against the mounted backup destination and send its result file through the
   agreed support route. RCC compares it with the encrypted backup bundle on
   the exact destination. Do not include passwords in the report.
5. Complete an incremental backup, check reconnection after sleep/wake, and
   restore a selected file with RCC's guidance. Open the restored file to
   confirm that it is usable.

If encryption was missed, keep your existing backup and ask RCC to help create
a new encrypted backup. Do not delete or alter a backup bundle yourself to fix
an error. A replacement Mac has its own new-backup verification.

RCC checks client backup encryption after the first worksite backup. Backup
freshness and recovery remain separate checks: a previously verified backup
can still become stale. Network encryption, server storage encryption, and
encrypted Time Machine bundles are different protections. A completed upload
or a checked checkbox alone does not demonstrate a successful restore.

## Restore a file

Connect to RCC Remote Files and your backup destination, open Time Machine,
choose the date and file, and restore it. Open the restored file to check it.
For an important recovery, preserve the current file separately first.

Report a failed or stale backup to RCC. Include the device, last successful
backup time, and sanitized error; do not delete the bundle to “repair” it.

## Recover after a lost, replaced, or erased Mac

1. If the old Mac is lost or untrusted, contact RCC and revoke its Remote Files
   access. Check that revocation completes; a pending or failed request can
   mean access remains possible.
2. Use the **separate encrypted backup disk kept at home** for full Mac
   replacement. In Migration Assistant, select **From a Mac, Time Machine or
   startup disk**. Use that disk's encryption password. Do not depend on the
   RCC overlay during macOS Recovery or initial Setup Assistant.
3. Open representative restored files and applications, and confirm that
   FileVault is enabled.
4. Sign in to My RCC, enroll the replacement Mac, and reconnect with the
   supported client and your current personal SMB credential. Keep the lost
   or untrusted device revoked. Ask RCC whether that credential also needs
   rotation.
5. To recover an older work file from the RCC backup, connect to its
   **TimeMachine** destination and use the backup's separate encryption
   password. Keep the previous Mac's bundle until RCC approves its disposition.
6. Start a new encrypted RCC backup for the replacement Mac and complete its
   encryption, incremental-backup, and selected-file restore checks.

Apple documents [restoring a Mac with Migration Assistant](https://support.apple.com/102551).
The home disk remains the independent full-machine recovery source. Losing the
RCC Time Machine encryption password can make that additional copy unusable;
RCC cannot bypass its encryption.

## Working-group folders and missing access

Groups access follows the current permissions of each directory under
`/groups`. You may have access to more than one approved area; seeing a folder
name does not mean you can enter it. Your organizational primary group and
project memberships remain separate records.

Keep organizational documents and small common resources here when their
access boundary is appropriate. Research datasets, intermediate analysis, and
validated results belong in the relevant project. Ask the group or project
owner to arrange any required move; do not move or delete other people's data.

After an approved membership or password change, reconnect using the current
credential. If access still fails, contact RCC with the affected share and
error. Do not broaden permissions or use another person's credentials.

## When can the work-desktop backup disk be retired?

Wait until RCC confirms your initial and incremental worksite backups,
encrypted-bundle check, selected-file restore, and replacement-Mac enrollment
and recovery route. Check that backup monitoring and capacity arrangements
cover your device. A mounted share or a single successful backup is not enough.

Keep the separate encrypted home backup disk as the independent full-Mac
recovery source. RCC backup, project retention, and project archival are
separate responsibilities.
