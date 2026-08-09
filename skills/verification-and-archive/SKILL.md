---
name: verification-and-archive
description: Use when an implementation step, experiment, project phase, or changed plan needs acceptance evidence, failure classification, current-state consolidation, or recoverable archival.
---

# Verification and Archive

Close a project phase with observable evidence and one understandable current state. Verification decides whether the acceptance bar was met; archival keeps history from obscuring the current truth.

## When to use

Use after meaningful execution steps, experiments, phase completion, changed requirements, replaced plans, or when active notes and logs are becoming difficult to navigate.

Do not use to certify work from file existence, a generated answer, or one unrelated happy-path command.

## Read before closing

Read the latest user confirmation, the artifact for the selected level, step evidence, and the working-tree or runtime state. For L0, use the task context and final-response closeout fields; do not require `project.md`. For L1, read the accepted short checklist. For L2/L3, read the current `project.md` and any explicit derived views as read-only snapshots. If a derived view conflicts with `project.md`, use `project.md` before judging completion.

## Acceptance result

For L0, report the result directly using `Result`, `Acceptance`, `Evidence`, and `Known limitations`. For L1, update the existing checklist or `task.md` with the result and evidence. For L2/L3, update the `Acceptance and Evidence` section in the current `project.md` using this shape:

```markdown
### Acceptance result

- Status: pass / partial / fail
- Evidence:
- Known limitations:
- Remaining work:
```

Evidence must point to an observable check such as a test result, metric, representative comparison, schema check, file check, visual inspection, or execution output. State which acceptance scenario each piece of evidence supports.

If the user or an external consumer explicitly requests a standalone closeout for L2/L3, generate a clearly labeled read-only view from `project.md` at the requested destination. For L0/L1, render the closeout from the final response or the accepted checklist. Never use a view as the editable acceptance record.

## Failure classification

Classify before proposing a fix using the canonical taxonomy in [sop-format.md](../adaptive-project-lifecycle/references/sop-format.md):

1. `input/data`
2. `model capability`
3. `prompt/schema`
4. `stage responsibility`
5. `workflow logic`
6. `metric/acceptance definition`
7. `tool/dependency/environment`
8. `incomplete evidence`

Classify the earliest layer supported by the evidence. Record contributing classes when more than one layer is involved.

If evidence changes an assumption, return to `project-design` or `project-planning` instead of masking the change with a patch.

## Archive gate

Run the gate for L2/L3 when a phase completes, the execution queue or approach is replaced, a major requirement changes, or active artifacts exceed the project level budget. Do not archive every L0/L1 task; retain a short artifact only when it has historical reuse value.

1. Identify the current goal, decision, execution queue, result, evidence, and open questions.
2. Consolidate current truth in `project.md`; do not maintain parallel active project documents.
3. Move replaced views, rejected decisions, historical run logs, and temporary notes to `archive/YYYY-MM-DD-milestone/`.
4. Write `summary.md` with the milestone goal, final decision, evidence, rejected options, and downstream impact.
5. Update `project.md` with the archive link and next action.
6. Check links and confirm a new agent can understand the current state without reading the full archive.

Archive is a recoverable move. Do not permanently delete user content as part of the default closeout.

## Promotion check

At close, state whether the experience is a candidate for a reusable SOP, reference, or Skill. Suggest `creating-skills` only when the pattern is stable, repeatable, evidence-backed, and useful across projects. Never create or replace a Skill automatically.

## Closeout report

Report:

```text
Result: <what changed>
Acceptance: pass / partial / fail
Evidence: <where the proof is>
Known gaps: <what remains uncertain>
Changed assets: <files or systems>
Next action: <owner and action, or none>
Promotion candidate: yes / no / not yet
```

Keep task progress separate from verification quality when a task artifact exists:

```text
Task status: done
Verification: pass
```

## Common mistakes

- claiming completion because code or a plan exists;
- treating one successful sample as a complete acceptance result;
- leaving a derived view beside `project.md` and treating both as active truth;
- deleting history instead of moving it to a recoverable archive;
- copying the full conversation into project files;
- creating a new Skill before the pattern has repeated.

## Quick check

The phase is closed only when the acceptance status is explicit, evidence is inspectable, limitations are visible, the current state has one source of truth, and historical material is clearly separated.
