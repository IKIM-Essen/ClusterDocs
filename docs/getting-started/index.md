# RCC Expedition Light: your first 15 minutes

Start in your browser: sign in, choose the project that owns the work, use Files
to select an input, and open RCC Analysis. You do not need an SSH key or cluster
commands for this first result.

Need an account first? Follow
[Request and activate an RCC account](account-enrollment.md). Each researcher
uses an individual account; the project owner or authorized approver grants
project membership separately.

## 1. Sign in and choose your project

Open the [RCC home page](https://rcc.ikim.uk-essen.de/) and sign in. Use **My RCC**
to check your account and project membership, then select the project for your
work. With one eligible project, RCC can use it directly; with several, check
the selected project before uploading data or starting analysis.

If the expected project or action is missing, ask the project owner or RCC
support to check membership and the services enabled for that project. Do not
use another project just because it is visible.

## 2. Open Files and choose a small input

Open **Files** for the selected project. Choose an existing approved input or
upload a small, non-sensitive example to the project's agreed input location.
Check the destination, filename, and completed transfer before proceeding.

Files presents the projects and folders your account may use. It does not
expose every server path or grant access to other projects. For substantial
research-data transfers, follow the verification steps in
[Storage and transfer](../reference/storage-transfer.md).

## 3. Choose Notebook or Workflow in RCC Analysis

| What you want to do | Choose |
|---|---|
| Explore data, write Python or R, inspect a table, or make a figure | **Notebook** |
| Run a reviewed, repeatable analysis over one or many inputs | **Workflow** |

For a notebook, open the project session, select the input, and save your
notebook and useful output to the project. RCC provides the scheduled compute
session; you do not need to choose a physical worker or create an SSH tunnel.

For a workflow, select an available workflow, choose the approved input and
parameters, review the run request, and submit it. Follow the run's progress
and result links. You can return to a submitted workflow without keeping the
browser tab open.

Read [RCC Analysis](../analysis/rcc-analysis.md) for session controls, workflow
results, and recovery after a failed run.

## 4. Find and check the result

Return to **Files** and the result location in the same project. Open a small
output to check it, and keep the notebook or workflow run information needed
to reproduce it. Download only data whose project rules allow it to leave RCC.

End an interactive notebook session when you finish. Closing its browser tab
is not the same as releasing its compute allocation.

You have completed the first-use path when you can identify the project,
find its input, run a small analysis, and locate the saved result again.

## Where your work belongs

| What you have | Where it belongs |
|---|---|
| Personal settings and small private working files | `/homes/<user>/` |
| Organizational documents and small shared group resources | An approved area under `/groups/<group>/` |
| Bulk research inputs, shared analysis, and durable results | `/projects/<project>/` |
| Temporary, high-I/O files for one job | Job-local `/local` or the supplied temporary directory |

Files and RCC Analysis present authorized projects directly; browser users do
not need to type these cluster paths. The paths help when discussing storage
with your team or using the command line.

Your **primary group** records your organizational affiliation. A **project**
records the approved research purpose, team, data, services, and lifecycle.
Add collaborators to the project rather than changing their primary group.

A durable storage location is not automatically a backup or archive. Check the
project's retention and recovery arrangements, and keep source data until a
transfer has been verified and accepted.

## Add SSH and VS Code when your work needs them

Use the command-line path for workflow development, direct Slurm work, local
VS Code Remote SSH, or automation that requires it.

| Computer | Follow this checklist |
|---|---|
| Current macOS | [Set up RCC on a Mac](macos.md) |
| Windows 11 | [Set up RCC on Windows](windows.md) |

Both checklists use the SSH client supplied by the operating system. Once
terminal access works, follow [Use VS Code with RCC](vscode.md).

The connection crosses a forwarding-only jump host to the shell host. Prepare
and control work on the shell host; Slurm allocations perform the computation.
Normally you type `ssh {{ ssh_target_alias }}` and your approved `ProxyJump`
configuration handles the gateway. Read the
[jump-host and shell-host explanation](../concepts/jump-shell-compute.md)
for the complete model.

## Turn exploration into reliable analysis

Save useful work as code and explicit inputs, outputs, parameters, and runtime
versions. Move repeated, long-running, many-sample, or unattended work into a
workflow. Keep interactive sessions modest, and request larger resources when
measurements show that the analysis needs them.

Continue with [RCC services](../concepts/rcc-services.md) to choose the right
surface, or [Convert scripts into a repeatable workflow](../paths/from-shell-scripts.md)
when you already have analysis commands. [RCC Expedition](../rcc-expedition.md)
is optional deeper training. Returning IKIM cluster users should also read
[what changed](what-changed.md).
