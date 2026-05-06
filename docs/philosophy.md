# Philosophy

Gone in 60 Seconds is built around one constraint: before a pull request is considered ready, the author should be able to explain the change in about a minute.

That explanation does not need to be elegant. It needs to be operational:

- what changed
- where the change runs
- what could break
- how it was checked
- how to back it out

## What This Is

This is a small comprehension checkpoint for AI-assisted development.

It exists because coding agents can produce a plausible diff faster than a developer can understand the system impact. The result is not always bad code. The immediate risk is often a bad handoff: reviewers are asked to inspect changes without a clear model of the intended behavior.

## What This Is Not

This is not:

- a code review replacement
- a security process
- a formal design review
- a test strategy
- a guarantee that AI-generated code is correct

It is a merge-readiness habit. If the author cannot explain the flow impact, the PR is not ready enough for normal review.

## Sharp Edges Are Intentional

The required sections are deliberately plain:

- What changed
- Where in the flow
- Risk
- Verification
- Rollback

These headings are hard to hide behind. "Low risk" is not a risk explanation. "Tested" is not verification. "Revert" may be a rollback plan for a tiny code-only change, but it is not enough when flags, deploy order, migrations, queues, or external systems are involved.

## The Human Stays Accountable

The agent can draft the Flow Impact Summary, but the human must confirm or correct it. That confirmation is the point.

The team should treat `comprehension-risk` as missing operating context, not as a personal failure. It means the change needs a clearer explanation before it can move forward.
