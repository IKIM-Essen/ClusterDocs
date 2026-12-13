# Python, R, Shiny, and Jupyter on the RCC

Start with [RCC Analysis](../analysis/rcc-analysis.md) for a browser notebook
or registered workflow. Select the project and data in Files, run the analysis,
and retrieve saved results in the same project.

This page is the advanced command-line companion for Python, R, manually
managed Jupyter and Shiny development. All computation runs through Slurm;
SSH gateways do not run scientific jobs.

Short Python and R batch examples use `cpu_short` and must request no more than
two hours. The `interactive` partition is for attended exploration and bounded
Jupyter or Shiny development, not detached or overnight runners. Submit
long-running analysis with `sbatch` on regular compute and make it restartable.

## Browser notebooks

Open **Analysis → Notebook → Open notebook**, then **Open JupyterLab**. Select
a compatible registered Python or R kernel. Keep imported notebooks and local
modules together, and save results in project storage.

Prepare missing packages and browser graphics assets before entering the
network-isolated session. The environment-creation commands below apply to the
advanced command-line route, not to installing into a running browser notebook.
See [external notebooks and software](../analysis/external-notebooks.md).

## Storage and environment rules

Use these locations consistently:

| Purpose | Location | Notes |
|---|---|---|
| Source code, notebooks, small configuration | project or home storage | Keep under version control where possible. |
| Input and final output | project storage | Prefer compressed, sequential formats. |
| Conda environments | `/local/work/$USER/conda/envs` | Node-local; retain a lock to rebuild on another worker. |
| Conda package cache | `/local/work/$USER/conda/pkgs` | Temporary, node-local package cache. |
| Job scratch | `/local/work/$USER/slurm-job-$SLURM_JOB_ID` | Created by the Slurm prolog and removed when the job ends. |
| Direct Apptainer cache | `/local/work/$USER/apptainercache` | Node-local; managed Nextflow has its own documented shared image-cache contract. |

Keep active software and high-I/O intermediates local to the job where the
execution contract permits. Node-local environments exist only on the worker
where they were prepared. Job scratch ends with the job; other `/local` content
is also temporary and is cleaned after seven days. Retain declarations, locks
and durable outputs in project storage.

## Python batch analysis

Copy the example directory and create its environment from a worker allocation:

```bash
cp -a examples/interactive-workflows/python my-python-analysis
cd my-python-analysis
srun --partition=interactive --pty --cpus-per-task=2 --mem=4G --time=00:30:00 bash
mamba env create -f environment.yml -n rcc-python-example
conda activate rcc-python-example
python analysis.py
exit
```

Submit the same analysis as a batch job:

```bash
sbatch python.sbatch
```

The batch script stages inputs into node-local scratch and copies only final results back to the submission directory.

## R batch analysis

The R batch example declares its interpreter and packages in a Conda
environment. Retain a resolved lock for an exact reproducible package set:

```bash
cp -a examples/interactive-workflows/r my-r-analysis
cd my-r-analysis
srun --partition=interactive --pty --cpus-per-task=2 --mem=6G --time=00:45:00 bash
mamba env create -f environment.yml -n rcc-r-example
conda activate rcc-r-example
Rscript analysis.R
exit
sbatch r.sbatch
```

For larger projects, commit `environment.yml` and optionally an `renv.lock`. Do not use a shared-storage `renv/library` as the active library during computation; restore it into job-local storage or use the Conda environment shown here.

## Optional: JupyterLab through Slurm and SSH

For a manually managed session, Jupyter runs inside a Slurm allocation and
listens only on loopback. The supplied launcher is:

```bash
cp -a examples/interactive-workflows/jupyter my-notebooks
cd my-notebooks
sbatch jupyter.sbatch
```

The job output reports the assigned worker node, port, and tunnel command. On your workstation, create the tunnel through the RCC SSH entry point using the exact worker and port shown in the log:

```bash
ssh -N -L 8888:127.0.0.1:<PORT> \
  -J <RCC-SSH-ENTRY> <USERNAME>@<WORKER>
```

Then open `http://127.0.0.1:8888` and paste the token printed in `jupyter-<jobid>.out`.

Security requirements:

- Jupyter binds to `127.0.0.1`, never `0.0.0.0`.
- Do not disable the token.
- Do not expose notebook ports through the firewall.
- Stop the job when finished: `scancel <jobid>`.
- Notebook kernels consume the CPU, RAM, GPU, and time requested in the Slurm script.

The example environment includes Python and an R kernel. Add packages to `environment.yml`, rebuild the environment, and keep notebooks separate from large input data.

## Shiny development and project services

Shiny applications also run inside a Slurm allocation and bind only to loopback:

```bash
cp -a examples/interactive-workflows/shiny my-shiny-app
cd my-shiny-app
sbatch shiny.sbatch
```

Read `shiny-<jobid>.out`, then create the tunnel reported there:

```bash
ssh -N -L 3838:127.0.0.1:<PORT> \
  -J <RCC-SSH-ENTRY> <USERNAME>@<WORKER>
```

Open `http://127.0.0.1:3838` locally. This pattern is intended for development, demonstrations, and bounded research sessions. It is not a production web-hosting service. Publish a maintained or multi-user Shiny application through the
[project-vhost route](../course/class-08-vhosts.md), with authentication, project
authorization, resource limits, logging and a defined deployment lifecycle.

## GPU notebooks and Python jobs

Request a GPU only when the code uses it:

```bash
#SBATCH --partition=gpu_nodes
#SBATCH --gres=gpu:1
```

Inside the allocation, first verify visibility:

```bash
nvidia-smi
```

Then verify the framework itself, for example:

```bash
python -c 'import torch; print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))'
```

Use a CUDA-enabled environment or a reviewed Apptainer image whose userspace CUDA libraries are compatible with the RCC driver. The host NVIDIA driver remains managed and tested by RCC operations.

## Resource selection

Start conservatively and measure:

- `--cpus-per-task`: threads the process can actually use.
- `--mem`: total RAM for the job.
- `--time`: realistic upper bound.
- `--gres=gpu:1`: only for GPU-enabled work.

Within Python use `psutil`, `/usr/bin/time -v`, or application profilers. Within R use `profvis`, `Rprof()`, and `peakRAM`. Slurm accounting can be inspected after completion with:

```bash
sacct -j <jobid> --format=JobID,State,Elapsed,AllocCPUS,ReqMem,MaxRSS,ExitCode
```

## Common failures

**Environment creation is slow or causes heavy metadata I/O**
Confirm `CONDA_ENVS_PATH` points to `/local/work/$USER/conda/envs` and
`CONDA_PKGS_DIRS` to `/local/work/$USER/conda/pkgs`. Prepare the environment through
the approved software route and use local storage for the active package tree.

**The manually tunnelled browser cannot reach Jupyter or Shiny**
Confirm the job is running, use the worker and port from the job log, and keep the SSH tunnel process open.

**The application starts on the login node**
Cancel it and submit through Slurm. Long-running Python, R, Jupyter, and Shiny processes are not permitted on login nodes.

**The job cannot find files after staging**
Use absolute paths or derive the submission directory from `SLURM_SUBMIT_DIR`. Copy final outputs back before the job exits.
