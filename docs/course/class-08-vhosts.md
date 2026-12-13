# Class 8: protected project applications

<section class="course-video-hero" id="watch-first">
  <p class="course-video-kicker">Recommended starting point · 3 min video</p>
  <h2>Watch the class first</h2>
  <p>Protected project websites, responsibilities, safe data access, and the approval path. Use the written guidance below for the application types, request steps and browser-isolation requirements, alongside the video and local exercise.</p>
  <video controls preload="metadata" playsinline poster="../../assets/video-posters/class8.png" src="{{ media_base_url }}/RCC_Onboarding_Class_8_Video_Enhanced.mp4?v=2319f71d">
    <track kind="captions" srclang="en" label="English captions" src="../../assets/captions/RCC_Onboarding_Class_8_Captions.vtt" default>
    Your browser does not support embedded video.
  </video>
</section>

A project application gives authorized users a browser interface to a reviewed
research tool. RCC handles sign-in and the protected route; the project team
owns the application, its data access and its maintenance. The request service
uses the term **vhost**, but registered applications use a path such as
`https://rcc.ikim.uk-essen.de/apps/<name>/`.

For data exploration and repeatable computation, first consider
[Analysis Notebook and Workflow](../analysis/rcc-analysis.md). Request a project
application when the team needs a maintained dashboard, form, search interface
or controlled upload workflow.

## Learning outcomes

By the end of this class, you can:

- choose a suitable application pattern;
- explain the project and browser access boundaries;
- prepare an application request with a named owner and data scope;
- distinguish request approval from deployment;
- use the copyable application example for local development; and
- explain when computation belongs in Slurm rather than a web request.

## What is in scope

Project applications serve identified users with a defined research purpose.
They may display curated reports, search approved database views, collect
bounded forms or accept uploads into a controlled staging area.

Every application belongs to one project and has an accountable owner. Users
sign in with their own RCC identity and need the relevant project access.
A browser address does not itself grant access to data or make a service public.

## Supported application patterns

| Pattern | Appropriate use | Required data boundary |
| --- | --- | --- |
| **Active read-only application** | Dashboard, database search or curated results | Read-only access to the named views or files |
| **Active application with controlled writes** | Forms or research annotations | Limited writes with an attributable change record |
| **Controlled upload application** | Project-specific intake | Dedicated quarantine/staging, validation and explicit promotion |

The request form calls these security recipes **read-only**, **standard forms**
and **upload-quarantine**. The selected recipe controls permitted requests and
upload limits. Describe the actual application behavior and data flow so the
reviewer can choose the right boundary.

### Static information sites and reports

The project-application service does not offer static directory publication or
anonymous hosting. Use [result sharing](../reference/data-sharing.md) for a
selected report or curated result package. Discuss a separate approved
publication route when the requirement is a public information site. Never
make `/projects`, `/groups` or a home directory a web root.

## What is not in scope

A project application is not a general-purpose machine, shell, unrestricted
public host, whole-project file browser or database administration interface.
It does not replace Slurm, project membership, data classification or a named
service owner. The request route does not permit patient-identifiable data,
credentials, secrets or raw protected research data.

A web request returns promptly. Expensive analysis, conversions and many-sample
work run through an approved Workflow and Slurm; the application presents
progress and completed results. Application deployment alone does not validate
scientific results or authorize clinical use.

## Browser access and application compatibility

Registered `/apps/<name>/` routes use RCC sign-in and project authorization.
Follow the central sign-in and any additional verification requested for your
connection. The backend receives authenticated identity only through the
protected RCC gateway and remains unavailable as a direct user endpoint.

Applications on the shared RCC browser origin use the **sandboxed** tier. The
browser isolates their scripts from RCC pages. They cannot rely on their own
cookies or local storage, or on authenticated JavaScript requests behaving as
in an unrestricted application.

An application that needs those interactions requires a separately reviewed
browser origin and identity boundary. Describe those needs in the request.
Selecting **reviewed** in a form does not authorize running it without the
shared-origin restrictions. Check this compatibility when designing Shiny,
JavaScript dashboards or other interactive services; do not assume that a
successful local demo will behave identically behind the gateway.

## Division of responsibility

| RCC platform provides | Project team provides |
| --- | --- |
| Central sign-in, project authorization and protected routing | Named project lead, application owner and technical contact |
| TLS, gateway-only backend access and browser isolation | Purpose, user group and required interaction model |
| Request limits, monitoring and platform logging | Application code, tests and dependency maintenance |
| Reviewed deployment and operational checks | Curated data access, safe input handling and scientific method |
| Retirement and change process | Review date, support plan and ownership continuity |

## Request an application

A recorded **project lead** submits the request. Ordinary membership, project
proxy status or primary-group approval authority does not by itself grant
application-request authority.

1. Sign in to **My RCC**, open **Application requests**, then choose
   **Request application**.
2. Select the project and an **Application name**. RCC shows its proposed
   `/apps/<name>/` path.
3. Describe the purpose, content, data classification and intended users.
4. Identify the interaction tier and the read-only, forms or upload recipe.
   Include any need for cookies, browser storage or interactive backend calls.
5. Supply the reviewed backend service alias and approved port provided by the
   technical owner. Do not substitute a worker address or development port.
6. Confirm the application contains no prohibited data, exposes no filesystem
   tree and requests no gateway-side CGI or equivalent execution.
7. Choose **Submit request** and keep the request reference.

A different authorized RCC administrator reviews the request. Approval
records the reviewed configuration; an operator then reviews and deploys the
application through the managed deployment process. Submission or approval
alone does not make the URL live. Use the published application link after
deployment and access checks are complete.

When purpose, data access, interaction requirements or deployment version
changes, use the change process. Retire the application when its owner or
purpose ends. Keep the request and operational records with the project.

## Application contract for developers

A governed application:

- uses RCC identity without a separate local password database;
- accepts identity only through the trusted gateway and requires the expected
  project membership itself;
- supports its registered URL prefix and browser isolation;
- rejects unexpected forwarding and host information;
- uses a dedicated database identity with only the required permissions;
- returns curated records or opaque file identifiers instead of accepting
  arbitrary filesystem paths;
- keeps deployed code read-only and runtime state in separate writable areas;
- records relevant actions under the authenticated RCC username;
- gives useful errors without secrets, stack traces or internal paths; and
- sends substantial computation to a reviewed Workflow.

For uploads, use generated names, bounded size/type rules, checksums and an
explicit acceptance step. Uploaded material is neither published nor trusted
merely because transfer finished. Avoid a writable mount of the entire project.

## Local copyable example

From the course checkout:

```bash
cd exercises/vhost/protected-app
python3 -m unittest -v
python3 app.py
```

The example demonstrates gateway identity checks, project membership,
read-only queries and curated downloads by opaque identifier. Its local mode
accepts synthetic headers only from loopback. Local execution is a development
exercise; the deployed application uses RCC's protected route and reviewed
configuration.

## Common mistakes to avoid

- Sharing one account or adding a second application password system.
- Treating a request's approval as a completed deployment.
- Assuming the sandbox supports arbitrary browser cookies or backend calls.
- Publishing a storage tree or accepting arbitrary paths from the browser.
- Giving a read-only application a database-owner credential.
- Performing expensive analysis in a web request.
- Keeping a project application running without an owner or update plan.

## Completion exercise

Use synthetic data and prepare a request for one concrete application. Identify
its owner, project, data class, recipe, backend dependency, interaction needs
and review date. Run the example tests and confirm that the app refuses direct
clients and missing project membership. Explain which computation belongs in
Slurm and how its result reaches the application without exposing a project
filesystem.

Continue with [Class 11: Shiny](class-11-shiny.md) or
[Class 12: notebook to project service](class-12-notebook-to-service.md).
