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

Read the latest user confirmation, current `project.md`, accepted `spec.md` and `design.md` when present, `plan.md`, step evidence, and the working-tree or runtime state. If the plan changed during execution, reconcile it before judging completion.

## Acceptance result

Create or update one current `verification.md` using this shape:

```markdown
## Acceptance result

- Status: pass / partial / fail
- Evidence:
- Known limitations:
- Remaining work:
```

Evidence must point to an observable check such as a test result, metric, representative comparison, schema check, file check, visual inspection, or execution output. State which acceptance scenario each piece of evidence supports.

## Failure classification

Classify before proposing a fix:

- input or data quality;
- model capability;
- prompt or schema;
- node or stage responsibility;
- workflow logic;
- metric or acceptance definition;
- tool, dependency, or environment;
- incomplete evidence.

If evidence changes an assumption, return to `project-design` or `project-planning` instead of masking the change with a patch.

## Archive gate

Run the gate when a task or phase completes, a plan is replaced, a major requirement changes, or active artifacts exceed the project level budget.

1. Identify the current goal, decision, plan, result, evidence, and open questions.
2. Merge current truth into `project.md` and the active design, plan, or verification files.
3. Move superseded plans, rejected designs, old run logs, and temporary notes to `archive/YYYY-MM-DD-milestone/`.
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

## Common mistakes

- claiming completion because code or a plan exists;
- treating one successful sample as a complete acceptance result;
- leaving an old plan beside the current plan without a status;
- deleting history instead of moving it to a recoverable archive;
- copying the full conversation into project files;
- creating a new Skill before the pattern has repeated.

## Quick check

The phase is closed only when the acceptance status is explicit, evidence is inspectable, limitations are visible, the current state has one source of truth, and historical material is clearly separated.
