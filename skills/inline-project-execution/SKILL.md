---
name: inline-project-execution
description: Use when an accepted plan exists and the user wants implementation in the current session, especially when each step needs preflight checks, local verification, or a safe return path for changed assumptions.
---

# Inline Project Execution

Execute the current `Execution Queue` in the current session, one inspectable step at a time. This Skill embeds plan-driven checkpoints and evidence-first behavior; it has no runtime dependency on another workflow plugin.

## When to use

Use when an accepted `Execution Queue` in `project.md` or an equivalent short checklist exists and implementation is authorized. Use for code, data, agent, model, document, and configuration work that should be traceable to a prior decision.

Do not use to invent an architecture, repair an unclear acceptance bar, or continue after the current `Execution Queue` conflicts with `Design Decisions`.

## Source of truth

Read these before changing anything:

1. latest user confirmation;
2. current `project.md` for L2/L3 work, including its `Execution Boundary` and `Execution Queue`;
3. explicit derived views, only as read-only snapshots;
4. existing verification evidence and the working-tree state.

For L1 work, read the accepted short checklist. If `project.md` and a derived view disagree, `project.md` wins. If the current project state conflicts with the user's latest confirmation, stop and report the conflict. Do not silently rewrite the design or execution queue while executing.

## Inline loop

Repeat this loop for one plan step at a time:

1. **Select:** identify the first incomplete step in `project.md`'s `Execution Queue` and restate its input, action, output, verification, failure behavior, and done condition.
2. **Preflight:** inspect the relevant files, dependencies, fixtures, commands, and current diff. Confirm the step's prerequisites exist. Before the first mutating step, and whenever the boundary changes, also:
   - check whether the current workspace is clean; inspect existing changes before touching overlapping files and never reset or overwrite them;
   - confirm the baseline commit, tag, or frozen snapshot and record it in the current project state;
   - confirm whether the selected task requires a separate branch or worktree, and verify that the chosen source isolation is active;
   - confirm experiment outputs use a separate destination and cannot overwrite baseline results;
   - determine whether the step writes to a database, cache, queue, file store, service, or other external system and verify the selected runtime isolation;
   - if any required isolation condition is not satisfied, mark the step `blocked` and stop before changing source code or writing external state.
3. **Execute:** make the smallest changes needed for this step. Keep implementation details inside the selected design and task boundary.
4. **Inspect:** read the changed files and actual command or runtime output. Check schema, types, paths, side effects, and diff scope.
5. **Verify:** run the step's stated check and preserve the smallest useful evidence.
6. **Record:** update the task status and verification status separately using the canonical state contract in [sop-format.md](../adaptive-project-lifecycle/references/sop-format.md). Record the smallest useful evidence under `Acceptance and Evidence`, and state assumptions changed during execution.
7. **Continue:** move to the next step only when the done condition is met.

Do not batch several unverified steps just because they appear related. If the user authorized direct execution, skip an unnecessary approval pause but still disclose the approach, material assumptions, and verification method.

## Stop and return conditions

- Missing input, fixture, dependency, or permission: mark the step blocked and state what is needed.
- Implementation defect contained within the current task: fix it, then re-run the step check.
- Design, interface, schema, or acceptance change: stop and return to `project-design`.
- Task ordering or missing detail in the `Execution Queue`: stop and return to `project-planning`.
- Environment or tool failure: classify it as `tool/dependency/environment`, record the exact observable error, and separate it from code correctness.
- Required source or runtime isolation is unavailable: mark the step `blocked`; do not silently fall back to the current workspace or a shared external destination.
- Evidence contradicts an assumption: update the decision before continuing.

Never hide a blocked step by substituting an unapproved fallback or by marking it complete. Do not create a parallel project document to avoid updating `project.md`.

## Checkpoint report

After each meaningful step, report:

```text
Step: <number and name>
Task status: todo / doing / blocked / needs-review / done
Verification: pending / pass / partial / fail
Changed: <files or systems>
Evidence: <command, test, metric, sample, or output>
Next: <next step or return decision>
```

Completion requires acceptance evidence linked to the current `Execution Queue` in `project.md`, not merely a changed file, generated output, or a successful command unrelated to the acceptance bar. A task may become `done` only after verification is `pass`, or after the user explicitly accepts `partial` with limitations and remaining work recorded.

## Common mistakes

- starting implementation before reading the current `Execution Queue`;
- guessing missing schemas or fixtures under time pressure;
- changing the design in the middle of a task without recording it;
- continuing after a verification failure;
- reporting only that a command ran instead of what it proved;
- committing or publishing changes that the user did not authorize.

## Quick check

Before claiming the phase is complete, confirm every selected step is pass or explicitly accepted as partial, all acceptance evidence is recorded, and any unresolved issue has a named next action.
