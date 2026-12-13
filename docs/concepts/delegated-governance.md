# Delegated governance and project proxies

Institutional or project leads remain accountable, but they do not need to
perform every routine RCC action personally.

## Delegation is not administrator access

Selected proxies can receive named project capabilities such as:

- onboarding and offboarding members;
- membership approval;
- compute or storage requests;
- database or service requests;
- lifecycle notifications;
- archive preparation; and
- restore requests.

A proxy does not thereby receive general LDAP, Slurm, storage, or root
administration.

## Use your delegated role

Use My RCC to select the project and the action assigned to your role. Confirm
the affected people, data, service, or retention request before submitting it.
RCC checks the request against the delegation and any additional approval
requirements.

Delegation is scoped to a project or organization and can include a validity
period, limits, and additional approvals. If an expected action is absent or
refused, check the project, scope, and expiry with the lead. Do not borrow the
lead's credentials or perform the change through a broader access route.

Keep the request reference and check its final result. Submission, approval,
and successful completion are different states; tell affected users only what
the recorded outcome confirms.

## Guardian route

A Guardian or coding agent uses the **same** capability and authority model:

```text
lead or proxy
  -> Guardian interprets request
      -> same RCC capability
          -> same authorization
              -> same constrained executor
```

Automation does not create new authority.

The action record identifies the accountable lead, requesting person or
agent, requested capability, approval decision, and execution result. When a
proxy changes role or leaves, the lead reviews or removes that delegation
separately from ordinary project membership.
