# SOP and project document formats

Use the smallest format that makes the work repeatable and verifiable. A format is a contract for current work, not a reason to create another file.

## Short task format

Use for L1 work when a few steps need tracking:

```markdown
# Task

## Goal
## Selected approach
## Steps
- [ ] Action -> expected output -> check
## Acceptance check
## Result and evidence
```

## Unified project format

Use one editable `project.md` for L2/L3 work. Populate only the sections justified by the current stage:

```markdown
# Project or change name

## Current State
- Stage:
- Mode: standard / customized
- Status:
- Current decision:
- Next action:
- Blocker:

## Goal and Scope
### Goal
### Non-goals
### Constraints and assumptions

## Execution Boundary
- Source isolation: current workspace / branch / worktree
- Runtime isolation: none / separate output / separate namespace / separate environment
- Baseline: commit, tag, or frozen snapshot
- Allowed changes:
- Rollback:
- Cleanup:

## Requirements
### Requirement title
- Source:
- Statement:
- Priority:
- Acceptance:
- Status:

## Design Decisions
### Decision title
- Related requirements:
- Decision:
- Reason:
- Alternatives:
- Risks:
- Status:

## Execution Queue
### Task title
- Depends on:
- Input:
- Action:
- Output:
- Verification:
- If it fails:
- Done when:
- Status:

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

The `Requirements`, `Design Decisions`, and `Execution Queue` sections are the requirements, design, and execution views. Do not create separate project documents by default.

## Optional traceability mode

Enable IDs only when a change can affect multiple downstream stages, an interface, an acceptance metric, multiple owners, or a high-impact decision. Use stable references such as:

```text
REQ-001 -> DEC-002 -> TASK-004 -> ACC-001
```

Without that predicate, use plain section headings. Do not add identifiers only for appearance.

When a linked item changes, update `project.md`, inspect downstream references, and mark uncertain dependents `needs-review`. Do not silently invent a new design or execute against a stale task.

## Derived view format

Generate a separate view only when the user or an external consumer needs one:

```markdown
> Derived read-only view from `project.md`.
> Source state: <revision or date>
> Apply changes to `project.md`, then regenerate this view.
```

Views use the destination and naming convention required by the requesting consumer. They are snapshots, not editable project state.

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

Do not call a task complete because a plan or generated view exists. Point to observable evidence.
