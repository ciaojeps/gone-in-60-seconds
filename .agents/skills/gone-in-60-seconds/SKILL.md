---
name: gone-in-60-seconds
description: Use this skill for AI-authored or AI-assisted pull requests, PR readiness, merge preparation, review prep, or any coding task where the developer should prove they understand what changed before merge. It enforces a fast flow-impact and comprehension checkpoint without replacing code review.
---

# Gone in 60 Seconds

AI writes the code. The human proves understanding.

This skill adds a 60-second comprehension checkpoint before a pull request is treated as ready. It does not replace code review, tests, security review, or domain ownership.

## Trigger Conditions

Use this skill when:

- implementing code that may become a PR
- summarizing, preparing, or updating a PR
- an AI agent created or materially reshaped the diff
- the user asks for merge readiness, review readiness, risk, rollback, verification, or flow impact
- the change touches runtime behavior, data flow, auth, billing, persistence, deploys, background jobs, integrations, permissions, or error handling

## Workflow

### 1. Before Coding

State the expected flow impact before editing:

```markdown
Expected flow impact:
- Entry point:
- Runtime path:
- State/data touched:
- Expected risk:
- Planned verification:
```

Keep this short. Use specific files, functions, endpoints, jobs, events, components, or commands when known.

### 2. During Coding

Track whether the implementation matches the expected flow impact. If the change reaches a different part of the system than expected, call that out.

### 3. After Coding

Generate a Flow Impact Summary:

```markdown
Flow Impact Summary:
- What changed:
- Where in the flow:
- Risk:
- Verification:
- Rollback:
```

Each answer must be concrete enough for a reviewer to form a mental model without rereading the entire diff first.

### 4. Before PR Completion

Ask the human/developer to confirm or correct:

1. What changed?
2. Where does it sit in the runtime flow?
3. What could break?
4. How was it verified?
5. How can it be rolled back?

If the human cannot answer, or the answers are vague, inconsistent, or missing, mark the PR as `comprehension-risk`.

## Output Format

When preparing a PR body, use these sections:

```markdown
## What changed

## Where in the flow

## Risk

## Verification

## Rollback
```

## Vague Answer Filter

Do not accept these as sufficient:

- "updated logic"
- "changed code"
- "normal flow"
- "standard risk"
- "low risk"
- "tested"
- "works locally"
- "revert"
- "N/A"

Replace them with concrete statements about behavior, runtime path, affected state, failure modes, checks performed, and rollback steps.

## Comprehension-Risk Criteria

Mark `comprehension-risk` when:

- any required section is missing
- the flow location is not named
- risk does not match the changed surface
- verification does not exercise the changed behavior
- rollback is not actionable
- the developer cannot confirm or correct the summary

Say plainly what is missing. Do not claim the skill proves safety or correctness.
