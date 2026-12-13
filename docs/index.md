# Your RCC research workspace

RCC brings project data, notebooks, scientific workflows and local AI into one
research environment. Start in your browser, select your project and choose the
work you want to do. Use your own editor and the command line when they help.

<section class="setup-grid" aria-label="Start with the task you need">
  <a class="setup-card" href="getting-started/index.md"><span class="setup-step">01 / START</span><strong>Open your project</strong><span>Sign in, find your data and run a small example in your first 15 minutes.</span></a>
  <a class="setup-card" href="analysis/rcc-analysis.md"><span class="setup-step">02 / ANALYSE</span><strong>Run a notebook or workflow</strong><span>Explore interactively or repeat a versioned analysis with Snakemake, Nextflow, Python or R.</span></a>
  <a class="setup-card" href="analysis/local-and-rcc-ai.md"><span class="setup-step">03 / USE AI</span><strong>Choose a local or RCC model</strong><span>Understand where inference, tools and research data run before starting an AI-assisted task.</span></a>
</section>

## From a research question to a result

1. **Choose the project.** Your membership determines the data and actions you
   can use. Check the project name before uploading or running anything.
2. **Open Files.** Find an existing dataset or transfer an approved input.
   Keep the shared project copy as the reference for your collaborators.
3. **Open Analysis.** Choose **Notebook** to explore and visualise, or
   **Workflow** to repeat, scale and record an analysis. RCC schedules the
   computation and shows its progress.
4. **Inspect the result.** Review quality-control output, warnings and scientific
   assumptions. Save results and their provenance back to the project.
5. **Share or archive deliberately.** Give colleagues project access, publish a
   reviewed result or prepare an archive in Coscine.

Read [RCC in brief](tldr.md) for the complete working model, use the
[service guide](concepts/rcc-services.md) to find a task, or look up a term in the
[RCC terminology reference](reference/terminology.md).

<section class="expedition-callout" aria-labelledby="expedition-title">
  <p class="expedition-kicker">Your first visit</p>
  <h2 id="expedition-title">Start with one small example</h2>
  <p>You can use Files and Analysis without installing SSH or an editor. The guided introduction takes you from sign-in to a result you can inspect.</p>
  <div class="expedition-actions">
    <a class="expedition-primary" href="getting-started/index.md">Start your first 15 minutes →</a>
    <a href="getting-started/account-enrollment.md">Request an account</a>
    <a href="getting-started/client-setup.md">Set up your computer</a>
  </div>
  <p class="expedition-privacy">Prefer a self-paced local exercise? <a href="rcc-expedition.md">RCC Expedition</a> keeps learning progress on your own computer.</p>
</section>

## Follow the seqdata research example

The [seqdata walkthrough](analysis/seqdata.md) connects wastewater and freshwater
time series, environmental and clinical isolates, and approved patient evidence.
It shows why research needs more than a notebook: traceable ingestion, sample
metadata, reproducible workflows, genomic comparisons, visualisation and a
record of what the evidence can support.

The example follows two distinct catchments. **KLEM is downstream of the
hospital; Dinslaken is another catchment.** WWTP influent samples are 24-hour
composites. Some hospital wastewater samples are grabs; freshwater is a
separate sample type. These distinctions stay visible throughout the analysis.
Teaching exercises use synthetic data. Shared lineages or correlated detections
are evidence to investigate, not proof of transmission or a patient diagnosis.

## Work with your existing tools

<section class="path-grid" aria-label="Choose an RCC learning path">
  <article class="path-card analysis-path">
    <span class="path-number">01</span>
    <p class="path-label">Research analysis</p>
    <h3>Bring a notebook, dataset or workflow</h3>
    <p>Use Python, R, JupyterLab, Snakemake and Nextflow with project data and managed CPU or GPU resources. Start with a small example, then scale the same recorded analysis.</p>
    <a class="path-action" href="paths/data-analysis.md">Follow the data analysis path →</a>
  </article>
  <article class="path-card development-path">
    <span class="path-number">02</span>
    <p class="path-label">Development and AI</p>
    <h3>Use the editor and model that fit the task</h3>
    <p>Configure VS Code, Positron, RStudio, OpenCode or T3 from your institution's profile. Keep code, environments and tool permissions reviewable.</p>
    <a class="path-action" href="paths/software-development.md">Follow the development path →</a>
  </article>
</section>

An external notebook starts with [source import and environment preparation](analysis/external-notebooks.md).
A small model can run on your Mac; a larger model can serve requests from RCC.
[Model selection and tool access](analysis/local-and-rcc-ai.md) are separate
choices: choosing an RCC model does not itself move your files or submit a job.

## Learn, troubleshoot and publish

- [Short workspace lessons](learning/current-workspace.md) cover common tasks.
- [The course](course/index.md) and [official tutorials](learning/remote-classes.md)
  provide guided practice for beginners and experienced researchers.
- [The day-to-day reference](reference/index.md) covers storage, access,
  scheduling, software and troubleshooting.
- [Biomedical data admission](security/rcc-biomedical-data-admission.md)
  explains the project requirements before sensitive data enters RCC.
- [Publication guidance](reference/publications-and-rcc-credit.md) explains how
  to record the methods and acknowledge RCC's contribution.
- [RCC support](support/guardians-and-ai-assistant.md) helps with access and
  technical failures. Include a job ID or support code and a sanitised error.
