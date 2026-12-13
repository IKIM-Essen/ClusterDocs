# Troubleshooting

Start with the smallest read-only check that can distinguish likely causes.
Do not create retry loops, broad scans, or synthetic load while diagnosing a
shared service.

Start with the service and project where the problem occurred. Preserve the
input and any useful saved results. For help, provide the request or run
reference, the time, the failed step, and sanitized error text. Keep passwords,
activation links, recovery codes, private keys, and restricted data out of
support messages.

## Account activation or browser sign-in fails

Use the sign-in and recovery options offered by RCC for your existing account.
If an activation link is expired or already used, ask your approver for a
replacement. If you may already have an account, recover it rather than
submitting another request. Do not borrow another person's browser session.

Follow [Account enrollment](../getting-started/account-enrollment.md) or
[Authentication and recovery](authentication-lifecycle.md). If a notification
and the RCC page disagree, ask your approver to check the recorded account
state; an email alone is not activation or approval.

## A project or action is missing

Check the signed-in account and selected project, then confirm current
membership and the enabled service with the project owner. An approved
membership change may need a refreshed browser session or new SSH session.
If access remains absent, ask RCC support to check it. Do not use an unrelated
project, shared account, or wider file permissions to work around the problem.

Controlled Data projects use their separate protected access and release
route; they do not appear as ordinary transferable project data in Files.

## A browser transfer fails

Keep the source and check whether Files shows a partial destination or a
resumable transfer. Resume or retry through the supported route; do not start
competing uploads to the same location. Verify counts, bytes, and checksums or
the accepted transfer report before the handoff is accepted.

For repeated failures, report the transfer reference if shown, file count,
total bytes, time, and sanitized error. See
[Files](../concepts/rcc-files.md) and [Storage and transfer](storage-transfer.md).

## An Analysis notebook disconnects

Sign in again if requested and reopen the existing session in RCC Analysis.
Check its state before starting another session. Browser authentication can
expire while an allocation still exists; reconnecting and starting a new
allocation are different actions.

If the session has ended, reopen notebooks and results saved to the project.
Job-local or temporary session files are not guaranteed to survive. When
finished, end the session through Analysis; closing its tab does not release
the allocation. See [RCC Analysis](../analysis/rcc-analysis.md).

## An Analysis workflow is waiting or failed

Open the existing run's details and read its state, reported reason, and logs.
Ordinary queueing is not a reason to submit duplicate runs. For a failed run,
check the input, parameters, and application error before changing resources
or resubmitting. Preserve the run reference and existing outputs so that any
retry remains attributable.

## Remote Files or Mac backup fails

Check the enrolled device, RCC connection, current personal SMB credential,
and permissions for the exact Home or Groups directory. A working mount is
not proof of a successful Time Machine backup. Keep existing backup copies,
check the last successful backup, and report a failed restore or stale backup.
Do not delete a backup bundle to repair it. Follow
[Mac files and encrypted RCC backups](../data/macos-rcc-backup.md).

## Advanced command-line diagnostics

The following checks are for users who chose SSH or direct Slurm work. They
are not prerequisites for browser access. Use one bounded check, read its
result, and stop if the identity, project, or service is uncertain.

## SSH does not connect

1. Run the local readiness gate without `--live`.
2. Confirm the public alias and fingerprint through a trusted channel.
3. Make one bounded verbose attempt.
4. Redact sensitive values before sharing the output with support.

Never disable host-key checking or borrow another person's key.

## A Slurm job is pending

```bash
squeue -j <jobid> -o '%.18i %.2t %.10M %.6D %R'
scontrol show job <jobid>
```

The reason may be ordinary capacity, a dependency, an unavailable resource, or
an impossible request. Reduce resources only when the program can genuinely run
with less; do not repeatedly resubmit.

## A job failed

```bash
sacct -j <jobid> --format=JobID,State,Elapsed,ReqMem,MaxRSS,ExitCode
tail -n 100 logs/<job-name>-<jobid>.out
```

- `OUT_OF_MEMORY`: measure peak memory, then request an evidence-based amount or
  process the data in chunks.
- `TIMEOUT`: checkpoint or request a realistic upper bound.
- non-zero exit code: inspect the application log before changing resources.
- missing file after staging: use `SLURM_SUBMIT_DIR` and absolute paths, and copy
  final outputs back before exit.

## Too many open files

Inspect the current soft and hard limits:

```bash
ulimit -Sn
ulimit -Hn
```

If the workflow legitimately needs more descriptors, raise only the soft limit
for that job, without exceeding the hard limit:

```bash
ulimit -Sn 4096
srun python analysis.py
```

First check whether the program is leaking handles or opening thousands of
files unnecessarily.

## Shared-file permissions

Inspect ownership and every directory component:

```bash
namei -l /projects/<project>/path/to/file
getfacl /projects/<project>/path/to/file
```

Check the account and project membership as well as the path. After an
approved membership change, reconnect once so the session has the updated
groups. If access still fails, ask the project owner or RCC to review the
specific directory.

Do not use recursive permission changes, broaden a home directory, or grant
access to everyone as a repair. Large metadata changes can be expensive and
can expose data. [How to share data safely](data-sharing.md) explains approved
group ownership and setgid for a deliberately configured shared directory.

## Conda environment creation is slow

```bash
printf '%s\n' "$CONDA_ENVS_PATH" "$CONDA_PKGS_DIRS"
```

Both should use the approved node-local RCC paths. Build environments inside a
worker allocation, not on the login host or shared storage.

## VS Code search consumes resources

Remote full-text search can traverse datasets, environments, package trees, and
generated results. Add them to `.gitignore` or `.ignore`, or configure
`search.exclude`. Open the smallest useful project directory rather than a home,
group, or project root.

## GPU memory remains occupied

Inside your allocation:

```bash
nvidia-smi
fuser -v /dev/nvidia<N>
```

Save work and terminate your own application cleanly first. If a process you
own remains, use `kill <pid>`, wait, and recheck. Use `kill -KILL` only as a last
resort on your own process. If memory remains without a process you can see,
record the job ID and GPU index and contact RCC support; do not attempt
administrator commands or reset the device.

## An advanced SSH tunnel cannot reach Jupyter or Shiny

These checks apply to a manually started, tunneled development service. For
managed browser notebooks, use the Analysis session checks above.

- Confirm the Slurm job is running.
- Use the worker and port printed by that job, not a value from an older run.
- Confirm the service listens on `127.0.0.1`, not `0.0.0.0`.
- Keep the SSH tunnel terminal open.
- Stop the job with `scancel <jobid>` when finished.
