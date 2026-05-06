# Gone in 60 Seconds Agent Instructions

Use this repository guidance when a coding task may lead to a pull request, especially when an AI agent writes or materially reshapes the code.

## Purpose

AI can write the code. The human must prove understanding before merge.

This guidance does not replace code review, tests, threat modeling, or domain review. It adds a fast comprehension checkpoint so reviewers are not handed a diff with no operating model.

## Trigger Conditions

Apply Gone in 60 Seconds when:

- you create, modify, or explain code that may become a PR
- the task involves AI-authored implementation
- the user asks for PR readiness, PR description, review prep, merge readiness, or risk summary
- the change touches runtime flow, data flow, auth, billing, deploy behavior, persistence, migrations, background jobs, integrations, permissions, or error handling

## Required Workflow

Before coding, state the expected flow impact:

```markdown
Expected flow impact:
- Entry point:
- Runtime path:
- State/data touched:
- Expected risk:
- Planned verification:
```

After coding, produce a Flow Impact Summary:

```markdown
Flow Impact Summary:
- What changed:
- Where in the flow:
- Risk:
- Verification:
- Rollback:
```

Before PR completion, ask the human developer to confirm or correct:

1. What changed?
2. Where does it sit in the runtime flow?
3. What could break?
4. How was it verified?
5. How can it be rolled back?

## Quality Bar

Reject vague answers. These are not sufficient:

- "updated logic"
- "standard flow"
- "low risk"
- "tested"
- "revert"
- "N/A"

Prefer concrete references:

- endpoint, command, event, job, component, module, or function names
- before/after behavior
- user-visible impact
- state or data affected
- commands run and results
- smallest practical rollback or mitigation

## Comprehension Risk

Mark the PR as `comprehension-risk` when:

- any required answer is missing
- the flow location is unclear
- the risk does not match the changed surface area
- verification does not exercise the changed behavior
- rollback is not actionable
- the human cannot confirm or correct the Flow Impact Summary

Do not present `comprehension-risk` as a failure of the developer. Present it as missing operational context.
