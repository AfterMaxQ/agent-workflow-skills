---
name: project-planning
description: Use when an accepted design, requirement, or experiment needs to become an ordered implementation plan with explicit inputs, outputs, dependencies, checkpoints, and acceptance evidence.
---

# Project Planning

Convert a confirmed design into steps another agent can execute without guessing. The plan is a handoff contract, not a second design document.

## When to use

Use after `project-design` has produced a selected approach, after a user explicitly requests an implementation plan, or for L1 work that needs a short checklist.

Do not use to resolve an undecided architecture. Return to `project-design` when a missing decision changes scope, interfaces, or acceptance.

## Read before planning

Read the current project state and the latest applicable design/specification. Treat them as the source of truth in this order:

1. latest user confirmation;
2. current `project.md`;
3. accepted `design.md` and `spec.md`;
4. existing verification evidence;
5. temporary inference.

If these conflict, stop and report the conflict. Do not silently choose a side.

## Required output

Create or update one current `plan.md` in the active project area. Do not create `plan-v2.md` or `final-final.md`.

```markdown
# Project or change name - Implementation Plan

## Goal
## Selected approach
## Global constraints
## Current inputs and dependencies
## Acceptance evidence

### Task 1: Action name

- Files or systems:
- Depends on:
- Input:
- Action:
- Output:
- Verification:
- If it fails:
- Done when:
- Estimated AI execution time:

## Execution order and checkpoints
## Stop or return conditions
```

## Step rules

- Make each task one independently inspectable action.
- Put the exact input and expected output in every task.
- Define the check before handing the task to `inline-project-execution`.
- State dependencies and whether a task can run in parallel.
- Include representative examples, fixtures, commands, schemas, or file paths when known.
- Replace placeholders with a concrete action or an explicit open question.
- Keep implementation details subordinate to the accepted design; do not redesign silently.
- Split work longer than a few days into milestones with independent evidence.

## Handoff to execution

The plan is ready only when the executor can start Task 1 without asking what the task means. `inline-project-execution` must be able to read the current step, its preconditions, expected output, verification, and failure behavior from this file.

For every task, define a stop condition for changed assumptions, missing inputs, conflicting documents, or an acceptance check that cannot be run. A blocked task is not a failed implementation; record the reason and return to the appropriate design or requirements decision.

## Common mistakes

- writing vague tasks such as "implement the above";
- hiding design decisions inside a task;
- listing tests without expected evidence;
- assuming files, interfaces, or fixtures that were never inspected;
- making every task sequential when some are independent;
- allowing the executor to continue after the plan no longer matches the design.

## Quick check

Another agent should be able to execute the first step, know what success looks like, and know exactly when to stop without reading the full conversation.
