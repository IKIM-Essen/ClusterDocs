# RCC Nextflow class example

Run this bounded example through the managed `rcc-nextflow` launcher.
Use an RCC shellhost or allocation-backed interactive node. The controller
must not run on an SSH gateway or inside an ordinary compute batch job.
[Class 7](../../../course/class-07-nextflow.md) explains the controller,
Slurm tasks, persistent work state and resume requirements.

From the chosen controller session:

```bash
export RCC_PROJECT_ROOT=/projects/MY_PROJECT
mkdir -p "$RCC_PROJECT_ROOT/analyses/nextflow-class"
cd "$RCC_PROJECT_ROOT/analyses/nextflow-class"

# Copy main.nf and run-rcc-nextflow.sh here, then:
./run-rcc-nextflow.sh \
  run main.nf \
  -with-trace trace.tsv \
  -with-report report.html \
  -with-timeline timeline.html

./run-rcc-nextflow.sh run main.nf -resume
```

This directory is intentionally small and uses synthetic text only.
`run-rcc-nextflow.sh` uses `flock` to refuse a second controller in the same
analysis directory and writes each Nextflow controller log below `logs/`.

`resources.config.example` demonstrates the intended boundary for user tuning:
adjust individual task resources after measuring a pilot, but do not replace the
RCC Slurm, scheduler, work-directory, or Apptainer configuration.
