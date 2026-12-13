# Regular and Controlled Data projects

RCC has two project types. Check the type recorded for your project before
choosing how to ingest, analyze, or release its data.

- **Regular Project** uses RCC's ordinary approved project compute, storage,
  and transfer services.
- **Controlled Data Project** keeps protected data behind a separate execution
  boundary. Outputs leave that boundary only through a reviewed release.

The project type does not itself grant access. Your membership, role, enabled
services, and the project's approved purpose still determine what you may do.

## Choose the right data-handling model

A Regular project is appropriate when governance permits the normal RCC
compute and transfer model. Membership controls who can work with its data;
approved sharing rules control what may leave the project.

A Controlled Data project is for work where analysts must not directly export
protected source data. Use its assigned protected ingestion and execution
route, then request review of the exact outputs proposed for release.

| Question | Regular Project | Controlled Data Project |
|---|---|---|
| Who may work with data? | Approved project members | Approved members using the protected runtime |
| Which compute route applies? | Enabled ordinary RCC services | The project's dedicated protected execution route |
| Can ordinary Files, SFTP, SSH, or S3 export the protected data? | Only as allowed by project policy | No; ordinary routes do not expose the protected namespace |
| How do results leave? | Approved project-sharing rules | A separate review approves the exact output set |
| Who chooses protocols and network access? | RCC enforces the project service policy | RCC enforces the protected data boundary |

## Working in a Controlled Data project

1. Confirm the approved purpose, project membership, source data, and deposit
   route with the project owner.
2. Deposit data through the assigned protected ingestion path. Do not copy it
   into ordinary project storage or your home directory.
3. Run analysis through the project's approved protected execution route.
   Ordinary browser notebooks and SSH sessions are not substitutes.
4. Prepare the exact result set for release review, including the context
   reviewers need to assess it.
5. Use only the approved released output for an external handoff. If the result
   changes after approval, request a new review for the changed set.

A request or a successful analysis run is not release approval. If deposit,
analysis, or release fails, preserve the evidence in the protected project and
ask the project owner or RCC support to resolve it. Do not retry through an
ordinary file-transfer service.

## “RCC is controlled” is not a project type

RCC is a governed research-computing environment. That general description does
not mean that every project has Controlled Data protections. Biomedical data
in a Regular project remains subject to its approved governance; it does not
acquire a protected execution boundary from its content or folder name.

Ordinary RCC Analysis Notebook and Workflow, Files, DataLad, S3, and SSH retain
their ordinary project permissions. They do not create Controlled Data release
semantics. Protected data must not be copied to those services to gain a more
convenient interface.

## Changing project type

Project-type conversion requires a reviewed administrative migration. It can
change storage, execution, access, and result-release assumptions, so it is not
an ordinary project-lead setting. Contact RCC before moving data or changing
your analysis procedure.

For data-admission and sharing decisions, also read
[RCC biomedical-data admission](../security/rcc-biomedical-data-admission.md)
and [How to share data safely](../reference/data-sharing.md).
