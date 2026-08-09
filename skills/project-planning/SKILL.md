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

Read the current project state and the latest applicable requirements/design content. Treat them as the source of truth in this order:

1. latest user confirmation;
2. current `project.md`;
3. explicit derived views, only as snapshots to inspect;
4. existing verification evidence;
5. temporary inference.

If these conflict, stop and report the conflict. Do not silently choose a side.

## Required output

For L2/L3 work, update the `Execution Queue` and related `Acceptance and Evidence` sections in the current `project.md`. Use the required-section matrix and state contract in [sop-format.md](../adaptive-project-lifecycle/references/sop-format.md). Do not create or maintain a parallel active project document beside `project.md`.

Each queue item must use this contract:

```markdown
### Task title

- Related decisions:
- Depends on:
- Input:
- Action:
- Output:
- Verification:
- If it fails:
- Done when:
- Estimated AI execution time:
- Task status: todo / doing / blocked / needs-review / done
- Verification status: pending / pass / partial / fail
```

The `Execution Queue` is the execution view. If the user or an external consumer explicitly requests a standalone view, generate a clearly labeled read-only snapshot from `project.md`. Apply any requested change to `project.md` first.

For L1 work, keep using one short checklist with the short-task format, including the execution-boundary fields when the task mutates source or runtime state. Do not create `project.md` only to satisfy this Skill.

## Step rules

- Make each task in `project.md` one independently inspectable action.
- Put the exact input and expected output in every task.
- Define the check before handing the task to `inline-project-execution`.
- State dependencies and whether a task can run in parallel.
- Include representative examples, fixtures, commands, schemas, or file paths when known.
- Replace placeholders with a concrete action or an explicit open question.
- Keep implementation details subordinate to the accepted design in `project.md`; do not redesign silently.
- Split work longer than a few days into milestones with independent evidence.
- Set a task to `done` only when its verification is `pass`, or when the user explicitly accepts `partial` with limitations recorded. Use `blocked` for missing prerequisites and `needs-review` for changed scope, design, interface, schema, or acceptance.

## Handoff to execution

The plan is ready only when the executor can start the first incomplete task without asking what it means. `inline-project-execution` must be able to read the current step, its preconditions, expected output, verification, and failure behavior from `project.md`.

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
