# How RCC authentication fits together

RCC uses one human identity across several access methods. The credentials are
not interchangeable, and **an RCC account does not imply that every user needs
an SSH credential**.

The useful mental model is:

```text
RCC account
   |
   +--> web sign-in / SSO
   |      -> sign-in method offered by RCC
   |      -> Files
   |      -> My RCC
   |      -> RCC Analysis Notebook/Workflow
   |
   +--> account step-up / recovery
   |      -> portal passkey or YubiKey, authenticator code, recovery codes
   |
   +--> optional SSH / SFTP capability
   |      -> SSH public key registered to your RCC account
   |
   +--> optional Remote Files
          -> enrolled device + separate personal Samba password
```

Never share any of these credentials with another person. Project access is
managed by membership, not by sharing an account.

## 1. Activate your individual RCC account

The account-activation process establishes your RCC username and the initial
credentials required by the current enrollment flow. Follow the activation
instructions supplied by RCC rather than an old screenshot or a colleague's
saved procedure.

After activation, the same human identity is used by RCC web services, project
membership, Slurm attribution, Files, and optional SSH even though those
surfaces may use different authentication mechanisms.

A browser-first user may stop here: if their work is fully supported through
Files and RCC Analysis, there is no reason to create an SSH key merely because
the account exists.

## 2. Web sign-in is shared across RCC services

RCC web services use the RCC sign-in boundary. Follow the sign-in methods
shown there for your account. A successful sign-in establishes your RCC
identity for Files, account/project management, and other authorized RCC
applications. A separate Samba/SMB password is not a browser sign-in method.

RCC Analysis Notebook and Workflow modes use this browser identity plus
server-side project authorization. They do not require a browser
user to possess a Slurm signing key or SSH private key.

This is **single sign-on**, not shared authorization. After sign-in, each service
still checks whether your identity may access the requested project or action.

Signing into one RCC website does not add you to a project or grant administrator
rights.

## 3. Sign-in passkeys belong to the RCC sign-in service

A passkey or hardware security key registered for **SSO sign-in** is intended to
sign you into RCC web services through the common sign-in portal.

Manage these credentials at the RCC sign-in portal's credential/settings page
when that option is available.

A sign-in passkey can therefore be present even if another RCC page says that no
**portal passkey** is registered. The two credentials may belong to different
relying-party stores and serve different purposes.

## 4. Portal passkeys / YubiKeys are for sensitive account actions

RCC account management may also keep a separate portal-local passkey or YubiKey
for step-up confirmation and recovery-related actions.

This credential is not necessarily the same WebAuthn credential used for SSO.
Use the labels on the account security page to distinguish sign-in credentials
from step-up or recovery credentials.

If you see both sections, read the labels before adding or deleting anything.
Removing a portal-local step-up credential and removing your SSO sign-in
passkey are different actions.

## 5. Authenticator codes are a second factor

RCC may use an authenticator application code as an enrolled second factor.
Treat the seed/QR setup as secret. Do not photograph or distribute it to another
person.

If the current account-security page offers replacement, follow the guarded
replacement procedure rather than enrolling a second person's device on your
account.

## 6. Recovery codes are emergency credentials

Recovery codes are individual, single-use emergency credentials. Store them
away from the computer/session they protect, preferably in a secure offline
location appropriate to your work environment.

Do not place recovery codes in:

- a project repository;
- a shared lab wiki;
- a shell-history command;
- a public or project-readable file; or
- a prompt to an external AI/coding service.

A used recovery code is no longer available for a future recovery.

## 7. SSH keys are a separate access mechanism

SSH does not normally reuse your browser passkey. It uses an SSH public/private
key pair registered to your RCC account.

Register an SSH public key when you need command-line access, VS Code Remote
SSH, direct Slurm use, public-key SFTP, or an automation capability that
explicitly requires it. Browser-only Files and RCC Analysis users do not need
SSH credentials.

Only the **public** key is registered with RCC. The private key remains on your
computer or compatible hardware authenticator.

For a FIDO-backed SSH key, the authenticator protects the SSH private material;
this is still conceptually different from a browser/WebAuthn passkey even when
the same physical YubiKey is involved.

Follow [Class 1: safe access](../course/class-01-safe-access.md) and
[Access, SSH, and VS Code](access-ssh-vscode.md) when you actually need SSH.

## 8. Remote Files uses a separate device and SMB credential

Remote Files combines an enrolled device with your personal Samba/SMB password.
Manage that password through the account controls offered by My RCC. It is
separate from browser sign-in and SSH, and it does not grant access beyond the
Home and Groups permissions assigned to your account.

Your Mac can store the SMB password in Keychain for reconnecting. Sensitive
account or device changes can still require fresh browser authentication.
Do not share a personal SMB password or use it for an instrument's shared
device account.

The **Time Machine encryption password** is another credential: it protects
the backup itself. Keep it recoverable away from the Mac. Changing an SMB
password does not recover a lost backup encryption password.

Report a lost or untrusted enrolled device and revoke its Remote Files access.
If revocation is pending or fails, contact RCC; do not assume the device has
lost access until the revocation is confirmed. See
[Mac files and encrypted RCC backups](../data/macos-rcc-backup.md).

## 9. One physical security key can contain different credentials

A YubiKey or similar authenticator can participate in several protocols. For
example, one device might hold:

- a WebAuthn credential for RCC SSO;
- a different WebAuthn credential for portal step-up/recovery; and
- an OpenSSH `*-sk` key used for SSH.

The physical device is the same; the credentials and relying parties are not.
Do not delete one entry merely because another entry on the same hardware works.

## 10. Sign-out and session expiry are normal security boundaries

Web sessions expire and sensitive actions may require a fresh step-up even when
you are still generally signed into RCC. An RCC Analysis Notebook reconnect may
similarly require fresh browser authentication while the underlying Slurm-backed
interactive session still exists.

This separation prevents an old browser tab from becoming indefinite authority.

## If you lose a credential

Use the documented RCC recovery route. Do not solve the problem by:

- borrowing another person's account;
- registering a shared lab credential;
- sending a private key or recovery code to support by ordinary email; or
- disabling host/authentication checks.

If the normal self-recovery methods are unavailable, follow the current
identity-verification and approver/support procedure.

## Quick reference

| Need | Credential / surface |
|---|---|
| Sign into RCC websites | The sign-in method offered by RCC for your account |
| Browser Files / Analysis Notebook / Workflow | web identity + project authorization; **no SSH key required** |
| Confirm a sensitive account action | step-up factor requested by the account portal |
| Emergency account recovery | recovery code or approved recovery procedure |
| SSH / VS Code Remote SSH / public-key SFTP | your registered SSH public key + local private key |
| Remote Files in Finder | Enrolled device + your separate personal Samba/SMB password |
| Read an encrypted Time Machine backup | The backup encryption password |
| Project access | **not a credential** — project membership / delegated role |
| Administrator capability | **not a credential** — separately authorized role/capability |

Authentication proves who you are. Authorization still decides what that
identity may do.
