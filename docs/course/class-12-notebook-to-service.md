# Class 12: From notebooks to governed project services

<section class="course-video-hero" id="watch-first">
  <p class="course-video-kicker">Recommended starting point · 2 min video</p>
  <h2>Watch the class first</h2>
  <p>Choosing between notebooks, workflows, and services, with clear boundaries and review preparation. Watch the complete lesson, then use the written page below for copyable commands, exercises, and reference details.</p>
  <video controls preload="metadata" playsinline poster="../../assets/video-posters/class12.png" src="{{ media_base_url }}/RCC_Onboarding_Class_12_Video_Enhanced.mp4?v=157f9f39">
    <track kind="captions" srclang="en" label="English captions" src="../../assets/captions/RCC_Onboarding_Class_12_Captions.vtt" default>
    Your browser does not support embedded video.
  </video>
</section>

This includes model-backed research services. A trained model, embedding index,
or AI inference endpoint inherits the governance of its source data and requires
the same reviewable service boundary as any other protected project application.

This class helps you decide when a notebook should remain a notebook, when a Shiny or Python web app is appropriate, and when computation should move into a Slurm workflow.

## Learning goals

After this class, you can:

- choose between notebook, batch job, Shiny app, Python web app, and vhost;
- separate interactive presentation from expensive computation;
- package a small service for review;
- write a minimal release note for project users;
- avoid patterns that leak data or overload shared infrastructure.

## Decision guide

| Need | Best pattern |
|---|---|
| Explore data and make notes | **Analysis → Notebook** |
| Repeat an analysis reliably | **Analysis → Workflow**, or an authored Snakemake/Nextflow workflow |
| Let a small team adjust parameters interactively | A reviewed application behind the project-vhost gateway |
| Share static instructions or reports | An approved result-sharing or publication route; the `/apps/` service does not host static directories |
| Provide a dashboard against approved data | An active read-only vhost with curated inputs |
| Process large uploads | An upload-capable vhost plus a reviewed Slurm workflow |

A notebook method often needs only a repeatable workflow. Use
[notebook-to-workflow preparation](../analysis/external-notebooks.md#turn-a-notebook-into-a-workflow)
when the team needs reliable reruns. Choose a service when users need a
maintained interface, with an owner, access rules and a support lifecycle.

## Service boundary

A governed web app should be a presentation and coordination layer. It may read approved data, collect small forms, start reviewed workflows, or display curated results. It should not perform long-running analysis inside the web request.

A good pattern is:

1. The web app validates input.
2. The app writes a small request record.
3. A Slurm workflow performs the heavy computation.
4. The app displays completed results.
5. Logs and receipts keep the action attributable to a named user.

## Prepare the project-vhost request

Before asking for a vhost, prepare:

- project name and project lead;
- who may access the application;
- whether it is read-only, uses forms/writes, or accepts uploads;
- its browser interaction requirements and whether the shared-origin sandbox
  fits them;
- the deployment source and version;
- data sources and whether they contain sensitive content;
- resource expectations;
- support contact and review date.

## Completion gate

Use the vhost request checklist from Class 8 and add one architectural sentence:

> Heavy computation runs through Slurm. The web app only handles authentication,
> parameter collection, status display and curated result access.

If that sentence is false, redesign the application before requesting a vhost.

## Self-check questions

1. What is the risk of doing large computation inside a web request?
2. Why should project access be granted through group membership instead of account sharing?
3. How does a vhost differ from a tunnelled notebook or Shiny session?
4. What evidence should be available after a user uploads or downloads data?
