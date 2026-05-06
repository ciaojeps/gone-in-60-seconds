---
name: gone-in-60-seconds
description: A Claude-compatible skill for AI-assisted pull requests that forces a 60-second proof of understanding before merge by asking for what changed, where it sits in the runtime flow, risk, verification, and rollback.
---

# Gone in 60 Seconds

Use this skill when preparing, reviewing, or completing an AI-assisted pull request.

## Principle

AI writes the code. Human proves understanding.

This does not replace code review. It adds a short comprehension checkpoint so a reviewer gets the author's operating model, not just a generated diff.

## Before Coding

State:

```markdown
Expected flow impact:
- Entry point:
- Runtime path:
- State/data touched:
- Expected risk:
- Planned verification:
```

## After Coding

Produce:

```markdown
Flow Impact Summary:
- What changed:
- Where in the flow:
- Risk:
- Verification:
- Rollback:
```

## Before PR Completion

Ask the developer to confirm or correct:

1. What changed?
2. Where does it sit in the runtime flow?
3. What could break?
4. How was it verified?
5. How can it be rolled back?

## Required PR Sections

```markdown
## What changed

## Where in the flow

## Risk

## Verification

## Rollback
```

## Comprehension Risk

Mark `comprehension-risk` if answers are missing, vague, inconsistent, or not actionable.

Insufficient answers include:

- "updated logic"
- "low risk"
- "tested"
- "works locally"
- "revert"
- "N/A"

Prefer concrete behavior, flow location, affected state, failure modes, commands run, and rollback steps.
