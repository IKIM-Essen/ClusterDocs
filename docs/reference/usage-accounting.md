# RCC Usage reporting

RCC Usage is an **approximate, read-only capacity and storage-governance view**
for authorized RCC administrators and approvers. Use it to understand trends
and resource pressure, then discuss the findings with the project or group
responsible for the work.

It is **not**:

- a billing system;
- a project entitlement system;
- an automatic punishment/quota engine; or
- proof that a particular user caused a storage or scheduler incident.

Open **Usage** in RCC Admin when your role permits it. If the page or expected
scope is missing, ask RCC to check your access. A missing or stale value is not
zero usage. Check the collection time and report missing data; do not create
an unofficial recursive scan across shared project storage.

## What the Usage page shows

The reporting windows are:

- last 7 days;
- last 30 days;
- last 365 days.

Compute and storage are deliberately shown as related but different kinds of
resource pressure.

## Compute: capacity, use, and waiting demand

Compute reporting separates CPU and GPU capacity. The goal is to understand
whether capacity is being used, left idle, or has eligible work waiting for it.

A key distinction is **waiting demand**. Work that is eligible but waiting for a
resource should not be counted as ordinary idle capacity merely because it has
not started yet.

Usage is aggregated for cooperative planning rather than exposing a raw job
ledger as a public leaderboard.

## Storage: current size and growth

Storage reporting can show separate views for:

- homes/users;
- primary groups; and
- projects.

The selected time window provides a growth comparison in addition to current
size. Inode/file-count pressure can matter as much as bytes: millions of small
files may harm shared-storage performance even when the total number of bytes is
moderate.

## Metadata-pressure signals are approximate

RCC deliberately avoids solving a metadata problem by recursively scanning every
file on shared storage.

Instead, bounded sampling can identify large candidate areas and estimate when a
directory contains an unusually large number of entries. A value shown as
approximately a threshold can mean “at least this many”; it is a pressure signal,
not an exact forensic count.

Discuss these aggregate pressure signals without collecting or sharing
ordinary user filenames or research contents.

## “Top consumer” does not mean “wrongdoer”

A project can be large for a valid scientific reason. A user can consume many
CPU/GPU hours because their approved research genuinely requires it.

Usage reporting is therefore a starting point for questions such as:

- Is this growth expected?
- Is an old intermediate tree safe to remove?
- Is a workflow creating too many tiny files?
- Is the group likely to need more storage in the next months?
- Is a workload waiting because the requested resource class is scarce?

Do not turn approximate usage ranking into an automatic misconduct or funding
decision.

## Capacity denominators can be imperfect

Several RCC namespaces may ultimately share a backend. If RCC cannot determine a
meaningful independent capacity denominator for one view, interpret its share
of tracked usage as a proportion, not a claim about independently available
free space.

For example, separate `/groups` and `/projects` namespace roots do not imply
two independent physical storage pools.

## What users/project leads should take from Usage

If RCC contacts a group about usage, useful responses include:

- confirming whether the growth is expected;
- identifying retained data that can be archived or deleted according to the
  project retention plan;
- changing an inefficient workflow that creates excessive temporary files;
- planning storage funding/capacity before a hard ceiling is reached; and
- agreeing on a migration/archive schedule rather than performing emergency
  cleanup.

A usage discussion does not change the project's data-governance obligations:
files should not be deleted merely to improve a chart when the project requires
them to be retained.

## Privacy boundary

Usage reporting uses aggregates to support operations without requiring
research contents. The dashboard does not
need filenames, patient information, or raw research records to show aggregate
bytes, inodes, capacity, or waiting demand.

## Relationship to RCC Analysis

RCC Analysis may use privacy-minimized historical utilization evidence to improve
future execution recommendations. That is a separate purpose from the RCC Admin
Usage dashboard, but both follow the same principle: **measure enough to improve
operations without turning raw research/job detail into a new authority source.**

See [RCC Analysis](../analysis/rcc-analysis.md) for the user-facing workflow
optimization model.
