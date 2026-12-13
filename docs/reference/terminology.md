# RCC terminology

Use this reference when an RCC name is unfamiliar. Start with
[Your first 15 minutes](../getting-started/index.md) for the account → project →
Files → Analysis journey, or [RCC services](../concepts/rcc-services.md) to
choose an interface.

| RCC term | Plain-language meaning |
|---|---|
| Your account | Your personal badge. Use your own identity so actions remain attributable; recover the same account if a sign-in device is lost. |
| Your primary group | Your main organizational affiliation, such as a clinic, institute, or working group. This is distinct from the Unix groups shown by `id`. |
| A project | A shared research workspace for a named, approved team, purpose, data owner, and lifecycle. People from different primary groups can belong to the same project. |
| Project membership | Permission to use the project's approved data and services. Organizational affiliation alone does not grant it. |
| Project type | Regular or Controlled Data. Controlled Data uses a separate protected analysis and reviewed output-release boundary. |
| RCC Home | The browser starting point for finding services and continuing your work. |
| My RCC / Admin | Your account and project management surface. The actions shown depend on your role and permissions. |
| Files | The browser interface for approved project upload, browsing, input selection, and result download. Browser-only use does not require an SSH key. |
| Analysis: Notebook | An interactive Python/R environment backed by a scheduled session. Save useful work to the project and end the session when finished. |
| Analysis: Workflow | A repeatable analysis run with explicit inputs, parameters, outputs, and provenance. You can return to the result without keeping the browser tab open. |
| Home storage | `/homes/<user>/`: personal settings and small private working files. It is different from the RCC Home website. |
| Groups storage | Authorized areas under `/groups/<group>/` for organizational documents and shared resources. Directory permissions decide access. |
| Project storage | `/projects/<project>/`: bulk research inputs, shared analysis, and durable results. Its recovery and retention arrangements belong to the project. |
| Job-local scratch | Temporary storage such as `/local` inside a compute job. Copy required results back to the project before the job ends. |
| Remote Files | Native Home and Groups access from an enrolled Mac using a separate personal SMB credential. Ordinary project storage is not published through these shares. |
| Mac backup | An additional encrypted Time Machine destination when enabled. It is separate from Home/Groups access and from project archival. |
| A project Samba share | A Windows-compatible network folder configured for an approved Lab-network instrument or acquisition computer to deliver data to its project. |
| Managed Nextflow | The pinned `rcc-nextflow` launcher keeps the workflow controller on an RCC shell host or allocation-backed interactive node while Slurm runs each task on a worker. Reviewed workflows can also run through RCC Analysis. |
| A project vhost | An approved website or application for one project, with the appropriate identity and membership checks. |
| Gitea | RCC source control for code, workflow source, documentation, tests, and approved software artifacts. Repository permissions are separate from data membership. |
| Managed DataLad | Versioned dataset state and large-file content for projects with the service enabled. Version history does not itself create a backup, archive, or sharing permission. |
| Coscine | An eligible destination for a reviewed retained dataset. The RCC archive flow verifies the deposited copy and records acceptance before a separate RCC retention decision. |
| Usage | Approximate capacity and storage reporting for authorized administrators and approvers, not billing or an entitlement system. |

For membership and sharing, read [Users, groups, and projects](users-groups-projects.md).
For the different credentials, read [How RCC authentication fits together](authentication-lifecycle.md).
