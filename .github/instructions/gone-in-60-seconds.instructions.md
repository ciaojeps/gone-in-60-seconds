---
applyTo: "**"
---

# Gone in 60 Seconds

Use these instructions for AI-assisted coding, PR descriptions, PR review preparation, and merge-readiness summaries.

## Required Checkpoint

Before a pull request is considered ready, the developer must be able to answer:

1. What changed?
2. Where does it sit in the runtime flow?
3. What could break?
4. How was it verified?
5. How can it be rolled back?

## Before Coding

State expected flow impact:

```markdown
Expected flow impact:
- Entry point:
- Runtime path:
- State/data touched:
- Expected risk:
- Planned verification:
```

## After Coding

Generate:

```markdown
Flow Impact Summary:
- What changed:
- Where in the flow:
- Risk:
- Verification:
- Rollback:
```

## PR Body Sections

Require:

```markdown
## What changed

## Where in the flow

## Risk

## Verification

## Rollback
```

## Mark Comprehension Risk

Mark the PR as `comprehension-risk` when any section is missing, generic, inconsistent with the diff, or not actionable.

Do not claim this process proves correctness. It only checks whether the author can explain the change at a practical level.
