# RCC account setup patterns

These optional patterns can make an interactive shell, prompt, Conda setup, or
Shiny development job easier to use. Apply only the pieces that fit your work;
these are configuration patterns, not an installer or downloadable setup
bundle. Browser-only Files and Analysis work does not require them.

## Choose a component

| Component | What it adds | Best fit |
|---|---|---|
| Shell | Convenient access to the documented Slurm commands while preserving project file-creation permissions | People who regularly submit jobs |
| Prompt | RCC context and the current Slurm job ID without expensive repository scans | Interactive SSH and VS Code terminals |
| Conda | Explicit node-local environment and package-cache paths with a versioned environment declaration | Python, machine learning, and AI development |
| Shiny | A minimal app, reproducible R environment, and bounded Slurm job | R application development |

## Apply patterns deliberately

Keep optional configuration under `${XDG_CONFIG_HOME:-$HOME/.config}/rcc` and
review it before sourcing it from a shell startup file. Test one change in one
interactive shell first, and preserve any existing configuration. If your team
needs a shared setup, maintain it in the project's reviewed source repository
rather than copying an unversioned bundle between accounts.

## Activation remains a user decision

Do not let an account-setup script change `.bashrc`, `.bash_profile`, or another
startup file without an explicit review. Read the proposed files, test them in
one shell, and add only the source lines you want.

For a custom prompt, avoid Git scans, recursive searches, automatic Conda
activation, and network calls every time it is displayed. Keep startup quick
and predictable. Do not install a global `umask` override that prevents the
project's intended sharing; follow its agreed permissions and defaults.

Create and activate environments deliberately using the
[software and workflow guidance](software-workflows.md). Keep the environment
declaration or lock file in the project's source repository. Use an immutable
Apptainer runtime for repeated deployment where appropriate.

## Shiny safety boundary

Follow [Class 11: Shiny](../course/class-11-shiny.md) for a bounded development
job through Slurm. Specify CPU, memory, and time limits, and listen only on
`127.0.0.1`; use an SSH tunnel based on the [access guide](access-ssh-vscode.md). A development tunnel is not
a published service. Follow the governed publication route before sharing an
application with other users.

Treat these patterns as starting points, not centrally enforced configuration.
Re-check current storage, partition, and software guidance before adopting them.
