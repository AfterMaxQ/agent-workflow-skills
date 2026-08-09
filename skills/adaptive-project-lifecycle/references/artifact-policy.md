# Artifact and archive policy

Use project artifacts to preserve current truth and verification evidence, not to record every conversation.

## Artifact levels

| Level | Active material |
|---|---|
| L0 | No formal project file unless the task itself produces an output artifact |
| L1 | One short `task.md` or checklist |
| L2 | `project.md`, `design.md`, `plan.md`, and `verification.md` as needed |
| L3 | `project.md`, `spec.md`, `design.md`, `plan.md`, `verification.md`, and phase summaries |

Do not create multiple active versions such as `plan-v2.md` or `final-final.md`. Keep one current file per purpose. Put rejected or superseded material in the archive.

## Current project layout

```text
projects/<project-id>/
├── project.md
├── spec.md              # only when requirements need formalization
├── design.md            # only when tradeoffs need recording
├── plan.md
├── verification.md
├── runs/                # only for multi-run experiments
└── archive/
```

`project.md` is the current state source: goal, scope, chosen approach, current status, next action, and links to evidence. Do not duplicate the whole history there.

## Archive gate

Run it after completion, a phase change, a replaced plan, a major requirement change, or when active files/logs exceed the level budget.

1. Identify the current goal, decisions, plan, result, evidence, and open questions.
2. Merge current truth into the active files.
3. Move superseded plans, rejected designs, old run logs, and temporary notes to `archive/YYYY-MM-DD-milestone/`.
4. Write `summary.md` with the milestone goal, final decision, evidence, rejected options, and downstream impact.
5. Update `project.md` with the archive link and current next step.
6. Check links and confirm a new agent can understand the current state without reading the full archive.

Archive means a recoverable move. Do not permanently delete user content as part of the default archive gate.

## Privacy

Keep personal work profiles, private project data, internal URLs, credentials, and raw business artifacts outside a public Skill repository. Use ignored local files for local context.
