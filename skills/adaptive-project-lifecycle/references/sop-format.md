# SOP and project document formats

Use the smallest format that makes the work repeatable and verifiable. This file is the canonical format and state contract for the lifecycle Skills.

## Artifact by complexity

| Level | Active artifact | Closeout | Archive rule |
| --- | --- | --- | --- |
| L0 | No formal project file | Final response: `Result`, `Acceptance`, `Evidence`, `Known limitations` | Usually no archive |
| L1 | One short `task.md` or checklist | Update that same artifact and report the evidence | Archive only when the task has historical reuse value |
| L2 | One editable `project.md` | Update `Acceptance and Evidence` and current state | Use the archive gate at meaningful phase or project closeout |
| L3 | One editable `project.md`, with optional milestone evidence | Update current state, milestone evidence, and archive links | Use recoverable milestone archives |

Do not create `project.md` only to satisfy a Skill. L0 and L1 stay lightweight unless the user explicitly asks for a formal project record or the work grows into L2/L3.

## Short task format

Use for L1 work when a few steps need tracking:

```markdown
# Task

## Goal
## Selected approach

## Execution Boundary
- Source isolation: current workspace / branch / worktree / not applicable
- Runtime isolation: none / separate output / separate namespace / separate environment / not applicable
- Baseline: commit, tag, frozen snapshot, or not applicable
- Allowed changes:
- Rollback:
- Cleanup:

## Steps
- [ ] Action -> expected output -> check

## Acceptance check
## Result and evidence
- Status: pass / partial / fail
- Evidence:
- Known limitations:
- Remaining work:
```

For read-only L1 work, set the boundary fields to `not applicable` instead of inventing isolation work.

## Project location and source of truth

For L2/L3 work, resolve the project file in this order:

1. If the current project root already has `project.md`, use it.
2. If the workspace is a shared workspace with a designated `projects/` directory, use or create `projects/<project-id>/project.md`.
3. If neither location is established, identify the project root from repository structure and create `project.md` there only after reporting the location.
4. If multiple plausible `project.md` files exist, stop with a source-of-truth conflict until the user resolves it.

The public Skill repository is not a default home for private project records. Its ignored `projects/`, `runs/`, `data/`, and `artifacts/` directories are runtime material; version a project record in the actual project repository when that project needs it tracked.

For L2/L3, `project.md` is the only editable source of project truth. Requirements, design decisions, execution tasks, and acceptance evidence are sections in that file. `spec`, `design`, `plan`, and verification are views or section names, not default editable files.

## Required sections for `project.md`

Populate the canonical template below. The condition column determines whether a section is required; do not add empty sections only for appearance.

| Section | L2/L3 rule |
| --- | --- |
| `Current State` | Required |
| `Goal and Scope` | Required |
| `Requirements` | Required |
| `Design Decisions` | Required |
| `Execution Queue` | Required before implementation |
| `Acceptance and Evidence` | Required |
| `First-Principles Check` | Required for every L2/L3 project |
| `Options` | Required when material alternatives exist; otherwise omit |
| `Risks and Rollback` | Required when changing existing behavior, writing to external systems, or touching production-adjacent resources |
| `Execution Boundary` | Required for mutating work or external writes; for read-only work record `not applicable` |
| `Open Questions` | Required while unresolved questions remain; omit when empty |
| `Milestone History` / `Archive Links` | Add only after a milestone or archive exists |

```markdown
# Project or change name

## Current State
- Stage:
- Mode: standard / customized
- Status: todo / doing / blocked / needs-review / done
- Current decision:
- Next action:
- Blocker:

## Goal and Scope
### Goal
### Non-goals
### Constraints and assumptions

## Requirements
### Requirement title
- Source:
- Statement:
- Priority:
- Acceptance:
- Status:

## Options
### Minimum experiment
- Scope:
- AI execution time:
- First useful evidence:
- Runnable result:
- Acceptance-bar time:
- Quality expectation:
- Cost:
- Main risks:
- Fit:
- Upgrade path:

### Balanced
<!-- Use the same fields. -->

### Complex
<!-- Use the same fields. -->

## Design Decisions
### Decision title
- Related requirements:
- Decision:
- Reason:
- Alternatives:
- Risks:
- Status:

## First-Principles Check
- Business result:
- Necessary stages:
- Single responsibility per stage:
- Smallest useful experiment:
- Output-to-input continuity:
- Failure localization:

## Risks and Rollback
- Risk:
- Containment:
- Rollback:
- Trigger:

## Execution Boundary
- Source isolation: current workspace / branch / worktree
- Runtime isolation: none / separate output / separate namespace / separate environment
- Baseline: commit, tag, or frozen snapshot
- Allowed changes:
- Rollback:
- Cleanup:

## Execution Queue
### Task title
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

## Acceptance and Evidence
### Acceptance scenario
- Input:
- Expected result:
- Observable check:
- Evidence:
- Status: pending / pass / partial / fail

## Open Questions
## Milestone History
## Archive Links
```

## State contract

Use two separate fields. Never use one field to mix task progress with verification quality.

### Task status

Allowed values are `todo`, `doing`, `blocked`, `needs-review`, and `done`.

- `todo -> doing` when prerequisites are available and execution starts.
- `doing -> done` only when the task's acceptance check is `pass`, or the user explicitly accepts `partial` with the limitation recorded.
- `doing -> blocked` for missing input, permission, dependency, or required isolation.
- `doing -> needs-review` when scope, design, interface, schema, or acceptance changes.
- `blocked -> todo` or `doing` only after the blocker is removed and the preflight is re-run.
- `done -> needs-review` when later evidence invalidates the result or changes a downstream condition.

### Verification status

Allowed values are `pending`, `pass`, `partial`, and `fail`.

- `fail` is a verification result, not a task status. Route to `project-design` when the approach or acceptance bar is wrong, and to `project-planning` when the task ordering or detail is wrong.
- `partial` is acceptable only with explicit limitations, remaining work, and user acceptance when closing the task.

Reports must keep these fields separate:

```text
Task status: done
Verification: pass
```

## Optional traceability mode

Enable IDs and impact analysis only when a change can affect multiple downstream stages, an interface, an acceptance metric, multiple owners, or a high-impact decision. Use stable references such as:

```text
REQ-001 -> DEC-002 -> TASK-004 -> ACC-001
```

Without that predicate, use plain headings. Do not add identifiers only for appearance. When a linked item changes, update `project.md`, inspect downstream references, and mark uncertain dependents `needs-review`.

## Derived view format

Generate a separate view only when the user or an external consumer needs one:

```markdown
> Derived read-only view from `project.md`.
> Source state: <revision or date>
> Apply changes to `project.md`, then regenerate this view.
```

Views are snapshots, not editable project state. Apply every correction to `project.md` first.

## Failure taxonomy

Use this same taxonomy in routing, execution, verification, and closeout:

1. `input/data`
2. `model capability`
3. `prompt/schema`
4. `stage responsibility`
5. `workflow logic`
6. `metric/acceptance definition`
7. `tool/dependency/environment`
8. `incomplete evidence`

Classify the earliest layer supported by the evidence. If more than one layer is involved, record the primary class and list contributing classes.

## SOP step format

```markdown
### Step N: Action name

- Purpose:
- Input:
- Action:
- Output:
- Verification:
- If it fails:
- Done when:
```

Write steps as actions. Every step must have a concrete output and a check. Add a branch only when an observable condition changes the next action.

## Verification format

Keep the result in `project.md` under `Acceptance and Evidence` unless a separate read-only verification view is explicitly requested:

```markdown
### Acceptance result
- Status: pass / partial / fail
- Evidence:
- Known limitations:
- Remaining work:
```

Do not call a task complete because a plan, generated view, changed file, or unrelated successful command exists. Point to observable evidence.
