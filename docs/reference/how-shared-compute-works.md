# How shared compute works

For browser work, choose your data and method in
[RCC Analysis](../analysis/rcc-analysis.md); RCC selects the reviewed resource
plan. Command-line users submit to the normal CPU, GPU, short or interactive
partition described in the [Slurm reference](slurm.md). Slurm finds suitable
capacity. Ordinary jobs do not need a special sharing option or manually
selected fair-share account.

Some compute resources were contributed by individual research groups. RCC
protects those groups' access while allowing other researchers to use spare
capacity for suitable restartable work.

## What this means for you

- **Running ordinary research jobs?** Use the normal shared partition. Nothing
  else changes for you.
- **Your group contributed compute resources?** Use the owner submission path
  shown for your RCC account. Your eligible work receives priority on the
  capacity your group contributed.
- **Your job is short and safe to restart?** You may use spare group-owned
  capacity when the borrowing option is shown for your account.
- **Working interactively?** Use a bounded interactive allocation. RCC may use
  otherwise idle interactive capacity for short batch work while retaining
  CPU and memory headroom for attended sessions.

Short CPU-only jobs with an explicit time limit of at most two hours may also
be placed automatically on accepted spare interactive or GPU capacity. Users
never select the hidden partitions or protected QOS names. See
[Opportunistic capacity](opportunistic-capacity.md) for eligibility and the
restart-safe job pattern.

Borrowed work can be stopped and returned to the queue when the owner needs the
capacity. It starts again from the beginning unless the application has a
working checkpoint. Do not use borrowed capacity for work that cannot tolerate
that interruption.

## Which option should I use?

| What are you doing? | Use | What to expect |
|---|---|---|
| Normal CPU or GPU analysis | Shared CPU or GPU partition | Normal queue priority and fair-share |
| Work for a group that contributed hardware | Owner path supplied for the account | Priority on that group's contributed capacity |
| Short, restartable batch work | `group_borrow`, when available to the account | The job may be requeued |
| Eligible job with an explicit limit of two hours or less | Normal submission; Slurm may use an idle contributed pool | Not preempted for later owner demand |
| Shell, notebook, or debugging session | `interactive` | Stay present and release it when finished |

If you are unsure, use the normal shared partition. Choose borrowed capacity
only when you understand how your application behaves after interruption.

## Is my job suitable for spare capacity?

Before borrowing capacity, answer yes to all of these questions:

1. Can the job start again without corrupting or duplicating results?
2. Are authoritative inputs and completed outputs on durable storage?
3. Does the job use atomic outputs, unique job directories, or checkpoints?
4. Is the job explicitly time-limited and submitted with `--requeue`?

Good candidates include short workflow steps, independent array elements,
compilation, validation, and stateless transformations. Databases, instrument
control, real-time services, and non-restartable calculations are not suitable.

## Technical policy details

RCC combines institutionally shared compute resources with group-contributed
resources. The scheduler protects the contributing group's access without
leaving useful hardware idle.

All names below are fictional examples. `group-alpha`, `compute-alpha-01`, and
the example users do not identify real RCC groups, people, or machines.

> A contributing group owns a reclaimable compute entitlement, not an idle
> machine.

When an owning group has work, its eligible jobs receive priority on the
resources it contributed. When the owner does not need those resources, other
RCC users may run short, restartable jobs there. These borrowed jobs may be
requeued when owner demand appears.

### Shared capacity

Most RCC resources are shared by all authorized projects. Jobs in normal CPU,
GPU, short, and interactive partitions follow ordinary queue priority and
fair-share. Owning hardware elsewhere does not allow a group to displace jobs
on community-funded shared resources.

Example:

```bash
sbatch --partition=cpu_nodes analysis.sbatch
```

### Owner capacity

A fictional `group-alpha` might have a dedicated owner partition associated
with nodes such as `compute-alpha-01`. Only the owning Slurm account and its
approved child projects can use that owner path. The scheduler assigns the
owner QOS automatically; users do not select protected QOS names manually.

Illustrative example:

```bash
sbatch \
  --account=group-alpha \
  --partition=group_owned_group_alpha \
  analysis.sbatch
```

The exact account and partition names available to a project are shown by RCC
account documentation and Slurm commands. The public site does not publish the
private node-to-group mapping.

### Borrowed capacity

When the borrowing partition is enabled for an account, idle group-owned CPU
resources may be used through `group_borrow`:

```bash
sbatch \
  --partition=group_borrow \
  --time=00:30:00 \
  --requeue \
  analysis.sbatch
```

Borrowed jobs must be batch jobs, must have an explicit time limit of at most
four hours, and must be safe to restart. They can be requeued before completion when an owner job needs
the same capacity.

### Contributed pools

Contributed pools provide a separate way to share group-funded hardware. Nobody selects a partition, account, or QOS for them: Slurm routes
eligible jobs automatically, and it rejects a request that names one of the
generated pool partitions.

- Members of the contributing group get higher priority on that pool, through
  the same primary-group fair-share that applies everywhere else.
- Other users' jobs may run on idle pool capacity only when they set an
  explicit time limit of at most two hours, for example `--time=01:30:00`.
- Work placed on a contributed pool is **not preempted**: once it starts, it
  runs to completion even if the owning group submits work afterwards. The
  owner's advantage is priority for the next free resources, not reclaiming
  running jobs.

This differs from `group_borrow` above, which you select yourself, allows up to
four hours, and can be requeued when the owner needs the nodes back.

### Interactive use

Interactive computation also runs through Slurm. Login services are for
editing, submission, monitoring, file inspection, and starting an allocation;
they are not unmanaged compute nodes.

Example:

```bash
salloc \
  --partition=interactive \
  --cpus-per-task=4 \
  --mem=16G \
  --time=02:00:00
```

Selected interactive nodes
may run short batch work with reduced advertised CPU and RAM and low contention
weight. The two-hour bound and retained headroom protect interactive use; this
path itself is non-preemptive.

This replaces the older user-visible `interactive_backfill` selection pattern:
eligible jobs are routed automatically and users do not name the hidden path.

These jobs are batch-only and explicitly time-limited. They should still be
restart-safe because the same submission may also be eligible for reclaimable
GPU capacity unless the user explicitly disables requeue.

### What requeue means

Requeue does not continue a process from the exact instruction where it stopped.
The job returns to the queue and starts again unless the application provides a
working checkpoint-and-restart mechanism.

A robust workflow should therefore:

1. keep authoritative input and completed output on durable project storage;
2. use node-local storage for temporary work;
3. write outputs atomically or into unique job directories;
4. record checkpoints where the application supports them;
5. detect already completed steps when it starts again;
6. avoid treating a partial file as a valid final result.

Snakemake is well suited to this pattern when rules have declared inputs and
outputs and incomplete files are handled correctly.

### Fair-share and accounting

Using a group's contributed resources does not give that group control over the
rest of the cluster. Shared-pool work remains subject to normal fair-share.
Borrowed use, owner use, preemptions, requeues, interactive wait time, and
resource utilization are accounted separately so the policy can be reviewed.

### User responsibilities

- Request realistic CPU, memory, GPU, and time limits.
- Keep jobs eligible for reclaimable capacity requeue-enabled; an explicit
  `--no-requeue` excludes automatic reclaimable GPU placement.
- Keep borrowed and backfill jobs restartable.
- Use checkpointing for long calculations.
- Do not run heavy computation outside a Slurm allocation.
- Use `sacct` after completion to compare requested and observed resources.
- Contact RCC support when a workflow cannot tolerate interruption; do not hide
  that limitation in a borrowed job.

For a retained analysis, record the resource and runtime evidence relevant
to the method. Requeue preserves scheduler intent, not application memory:
keep restart-critical state in durable storage and verify outputs before reuse.
