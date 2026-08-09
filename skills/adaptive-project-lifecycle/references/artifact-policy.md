# Artifact and archive policy

Use project artifacts to preserve current truth and verification evidence, not to record every conversation. Keep one editable source for a project and create additional documents only when they have an independent reader, lifecycle, or external format requirement.

## Artifact levels

| Level | Active material |
|---|---|
| L0 | No formal project file unless the task itself produces an output artifact |
| L1 | One short `task.md` or checklist when a few steps need tracking |
| L2 | One editable `project.md`; optional `runs/` for raw experiment evidence |
| L3 | One editable `project.md`; optional `runs/`, milestone summaries, and recoverable archive |

L0 closes in the final response with `Result`, `Acceptance`, `Evidence`, and `Known limitations`; it normally has no archive. L1 closes in its one checklist or `task.md`; archive it only when the result has historical reuse value. L2/L3 use the project closeout and archive gates below.

Do not create active editable copies beside `project.md`. Do not create multiple active versions of the same project artifact. Put rejected or superseded material in the archive only when it is worth retaining.

## Single source and views

For L2/L3 work, resolve the file in this order:

1. use `project.md` at the current project root when it exists;
2. in a shared workspace with a designated `projects/` directory, use or create `projects/<project-id>/project.md`;
3. otherwise identify and report the project root before creating `project.md`;
4. if multiple plausible candidates exist, stop with a source-of-truth conflict.

`project.md` is the only editable source of project truth. It contains, as needed:

- current state, goal, scope, constraints, and open questions;
- `Requirements` (the spec view);
- `Design Decisions` (the design view);
- `Execution Queue` (the plan view);
- `Acceptance and Evidence` (the verification view);
- links to raw evidence and archived milestones.

Spec, design, plan, and verification are section names or read-only views, not default editable filenames. If a separate document is required for a review or external handoff, generate it under `views/` or the explicitly requested destination and mark it:

```markdown
> Derived read-only view from `project.md`.
> Apply changes to `project.md`, then regenerate this view.
```

Never treat a generated view as a second source of truth.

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
├── views/                 # optional generated read-only views
└── archive/               # recoverable historical material
```

Keep `project.md` bounded: preserve current truth, the active decision, the next executable action, acceptance status, and links to evidence. Do not paste the full conversation or large raw outputs into it.

The layout above is illustrative. A dedicated project workspace may keep `project.md` at its root; use the resolution order above when both forms are possible.

## Change-impact rule

When a requirement, decision, task, or acceptance condition changes:

1. update the item in `project.md`;
2. follow its explicit links when IDs are enabled, or inspect the affected sections when they are not;
3. update downstream content that is now known to be wrong;
4. mark uncertain downstream items `needs-review` instead of silently redesigning them;
5. stop execution when the change affects scope, interfaces, architecture, or the acceptance bar.

Do not edit a derived view directly and do not mechanically rewrite every section after every wording change.

## Archive gate

Run it for L2/L3 after completion, a phase change, a replaced approach, a major requirement change, or when active evidence exceeds the level budget. Do not invoke it for every L0/L1 task; use the closeout rules above unless the user needs historical retention.

1. Identify the current goal, decisions, active tasks, result, evidence, and open questions.
2. Consolidate current truth into `project.md`; do not maintain parallel active project documents.
3. Move superseded views, rejected decisions, old run logs, and temporary notes to `archive/YYYY-MM-DD-milestone/`.
4. Write `summary.md` with the milestone goal, final decision, evidence, rejected options, and downstream impact.
5. Update `project.md` with the archive link and current next step.
6. Check links and confirm a new agent can understand the current state without reading the full archive.

Archive means a recoverable move. Do not permanently delete user content as part of the default archive gate.

## Privacy

Keep personal work profiles, private project data, internal URLs, credentials, and raw business artifacts outside a public Skill repository. In this repository, `projects/`, `runs/`, `data/`, and `artifacts/` are intentionally ignored runtime material. Version a project record in the actual project repository when it needs to be tracked.
