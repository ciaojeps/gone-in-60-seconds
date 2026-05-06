# GitHub Copilot Repository Instructions

Follow Gone in 60 Seconds for AI-assisted pull requests.

## Core Rule

AI may help write the code. The developer must prove understanding before merge.

Do not treat this as a replacement for code review, tests, security review, or domain review.

## When Assisting With Code

Before making or suggesting a change that may become a PR, include the expected flow impact:

```markdown
Expected flow impact:
- Entry point:
- Runtime path:
- State/data touched:
- Expected risk:
- Planned verification:
```

After making or suggesting a change, include a Flow Impact Summary:

```markdown
Flow Impact Summary:
- What changed:
- Where in the flow:
- Risk:
- Verification:
- Rollback:
```

## When Assisting With PRs

Use these required PR sections:

```markdown
## What changed

## Where in the flow

## Risk

## Verification

## Rollback
```

Reject vague filler such as "updated logic", "low risk", "tested", "works locally", "revert", or "N/A". Ask for concrete behavior, flow location, failure modes, verification commands, and rollback steps.

If the required answers are missing, vague, or inconsistent, label the PR as `comprehension-risk` in the summary.
