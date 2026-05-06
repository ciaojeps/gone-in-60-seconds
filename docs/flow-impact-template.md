# Flow Impact Template

Use this template when asking an agent or developer to prepare an AI-assisted pull request.

## Before Coding

```markdown
Expected flow impact:
- Entry point:
- Runtime path:
- State/data touched:
- Expected risk:
- Planned verification:
```

## After Coding

```markdown
Flow Impact Summary:
- What changed:
- Where in the flow:
- Risk:
- Verification:
- Rollback:
```

## Pull Request Body

```markdown
## What changed

Describe the concrete behavior, structure, contract, or data handling that changed.

## Where in the flow

Name the endpoint, request path, job, event, component path, module, command, or data flow affected.

## Risk

Name likely failure modes, edge cases, affected users/systems, and why the risk is bounded or not bounded.

## Verification

List commands, tests, manual checks, logs, screenshots, or reasoning used to verify the changed behavior.

## Rollback

State the smallest practical revert, flag flip, deploy rollback, mitigation, or data repair.
```

## Reviewer Prompt

```markdown
Can you confirm or correct this Flow Impact Summary?

1. What changed?
2. Where does it sit in the runtime flow?
3. What could break?
4. How was it verified?
5. How can it be rolled back?
```

If the answer is missing, vague, or inconsistent with the diff, mark the PR as `comprehension-risk`.
