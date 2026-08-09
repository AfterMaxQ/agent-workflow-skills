# Artifact and archive policy

Use project artifacts to preserve current truth and verification evidence, not to record every conversation. Keep one editable source for a project and create additional documents only when they have an independent reader, lifecycle, or external format requirement.

## Artifact levels

| Level | Active material |
|---|---|
| L0 | No formal project file unless the task itself produces an output artifact |
| L1 | One short `task.md` or checklist when a few steps need tracking |
| L2 | One editable `project.md`; optional `runs/` for raw experiment evidence |
| L3 | One editable `project.md`; optional `runs/`, milestone summaries, and recoverable archive |

Do not create active editable copies such as `spec.md`, `design.md`, `plan.md`, or `verification.md` beside `project.md`. Do not create multiple active versions such as `plan-v2.md` or `final-final.md`. Put rejected or superseded material in the archive.

## Single source and views

For L2/L3 work, `project.md` is the only editable source of project truth. It contains, as needed:

- current state, goal, scope, constraints, and open questions;
- `Requirements` (the spec view);
- `Design Decisions` (the design view);
- `Execution Queue` (the plan view);
- `Acceptance and Evidence` (the verification view);
- links to raw evidence and archived milestones.

Spec, design, plan, and verification are section names, not default filenames. If a separate document is required for a review or external handoff, generate it under `views/` or the explicitly requested destination and mark it:

```markdown
> Derived read-only view from `project.md`.
> Apply changes to `project.md`, then regenerate this view.
```

Never treat a generated view as a second source of truth. If legacy active documents already exist, consolidate their current truth into `project.md` before continuing and mark the old files as derived or archive them.

## Optional traceability

Enable stable IDs and impact analysis only when at least one of these is true:

- multiple dependent stages or executors can be affected by one change;
- the project has a material acceptance metric or interface contract;
- several reviewers or owners need to trace decisions;
- a requirement change could invalidate architecture, tasks, or evidence.

Use `REQ-*`, `DEC-*`, `TASK-*`, and `ACC-*` links only in that mode. For L0/L1 work, plain headings and a short checklist are sufficient.

## Current project layout

```text
projects/<project-id>/
├── project.md             # only editable project source for L2/L3
├── runs/                  # optional raw experiment evidence
├── views/                 # optional generated read-only spec/design/plan views
└── archive/               # recoverable historical material
```

Keep `project.md` bounded: preserve current truth, the active decision, the next executable action, acceptance status, and links to evidence. Do not paste the full conversation or large raw outputs into it.

## Change-impact rule

When a requirement, decision, task, or acceptance condition changes:

1. update the item in `project.md`;
2. follow its explicit links when IDs are enabled, or inspect the affected sections when they are not;
3. update downstream content that is now known to be wrong;
4. mark uncertain downstream items `needs-review` instead of silently redesigning them;
5. stop execution when the change affects scope, interfaces, architecture, or the acceptance bar.

Do not edit a derived view directly and do not mechanically rewrite every section after every wording change.

## Archive gate

Run it after completion, a phase change, a replaced approach, a major requirement change, or when active evidence exceeds the level budget.

1. Identify the current goal, decisions, active tasks, result, evidence, and open questions.
2. Consolidate current truth into `project.md`; do not maintain parallel active spec/design/plan/verification files.
3. Move superseded views, rejected decisions, old run logs, and temporary notes to `archive/YYYY-MM-DD-milestone/`.
4. Write `summary.md` with the milestone goal, final decision, evidence, rejected options, and downstream impact.
5. Update `project.md` with the archive link and current next step.
6. Check links and confirm a new agent can understand the current state without reading the full archive.

Archive means a recoverable move. Do not permanently delete user content as part of the default archive gate.

## Privacy

Keep personal work profiles, private project data, internal URLs, credentials, and raw business artifacts outside a public Skill repository. Use ignored local files for local context.
