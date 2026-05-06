# Comprehension Debt

Comprehension debt is the gap between code that has been changed and the team's understanding of how that change behaves in the system.

AI coding agents can increase this gap because they compress implementation time. A developer may receive a complete diff before they have built the mental model normally formed while writing the code by hand.

## Symptoms

Common signs:

- The PR says what files changed but not what behavior changed.
- The author cannot name the runtime path touched by the diff.
- Risk is described as "low" without naming failure modes.
- Verification lists "tested" without commands, inputs, or observed results.
- Rollback assumes revert is enough even when state, migrations, queues, or external systems are involved.
- Reviewers spend most of their time reconstructing intent from the diff.

## Why It Matters

Comprehension debt slows reviews and makes incidents harder to debug. The code may even be correct, but the handoff is weak. When the author cannot explain the flow, reviewers cannot easily separate intended behavior from accidental behavior.

## How Gone in 60 Seconds Reduces It

The skill requires a short explanation at three moments:

1. Before coding: expected flow impact.
2. After coding: Flow Impact Summary.
3. Before PR completion: human confirmation or correction.

This catches mismatches early. If the agent expected to touch a UI component but ended up changing an API authorization branch, that difference should be visible before review.

## What Counts as Better

Better answers are concrete:

- name the endpoint, job, event, component, command, or module
- describe before/after behavior
- identify affected state or data
- name realistic failure modes
- list verification commands or manual inputs
- describe rollback in deployable terms

The goal is not long documentation. The goal is enough detail for the next engineer to start review with the right mental model.
