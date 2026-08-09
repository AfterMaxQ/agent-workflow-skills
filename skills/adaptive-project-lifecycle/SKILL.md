---
name: adaptive-project-lifecycle
description: Use when a user starts, changes, debugs, experiments on, or needs to plan, implement, validate, or archive an uncertain or multi-step task involving code, data, agents, models, documents, or analysis, especially when the right amount of process is unclear.
---

# Adaptive Project Lifecycle

Choose the lightest process that can produce a trustworthy result. Keep small, clear tasks fast; add questions, documents, approval gates, experiments, and archival only when they reduce real uncertainty or execution risk.

## Start

1. Read the current workspace instructions and only the files relevant to the request.
2. On first use in a project, check for an applicable `AGENTS.md`, `AGENT.md`, `CLAUDE.md`, or `QWEN.md`. If none exists, and the task is not read-only or temporary and the user has not prohibited project-file changes, **REQUIRED SUB-SKILL:** use `bootstrapping-project-instructions` to create one concise framework-appropriate file. Do not create duplicates.
3. On first use in a project, follow [project-context-bootstrap.md](references/project-context-bootstrap.md). Read an existing current context file before exploring again.
4. If an ignored local work profile exists, read it for stable preferences. Never invent or publish personal context.
5. Decide whether the request is sufficiently specified. Ask one question at a time only when an unknown can change the plan.

Before acting, state the smallest useful intake summary:

- understood goal and expected result;
- important constraints and assumptions;
- complexity level (`L0`-`L3`) and why;
- standard/custom mode recommendation;
- execution-boundary recommendation, including whether source or runtime isolation is needed;
- allowed files and explicit exclusions when editing an existing repository;
- whether a document or approval gate adds value.

For a clear L0 task, keep this to a few lines and proceed.

## Preserve document boundaries

When editing an existing repository or public document, separate durable project content from temporary execution commentary:

- Use the current tracked repository structure as the source for public file and directory descriptions. Do not infer public assets from prior conversation context, ignored directories, local notes, or superseded plans.
- Keep README and other stable public documents focused on the repository's lasting contract: what it is, how to install it, and how to use it.
- Do not add session-specific explanations, commit summaries, release disclaimers, agent reasoning, private paths, ignored assets, or statements about what was not published unless the user explicitly asks for that durable policy.
- Put temporary rationale in the final response, commit message, review description, or the selected project artifact—not in the target document.
- Treat an explicit user exclusion as a scope boundary. Do not mention the excluded asset in a public tree or package list merely to explain its exclusion.

Before editing, state the allowed files and exclusions when the boundary is material. After editing, inspect `git diff --name-status` and the full diff of changed documents; remove every unrequested file, section, sentence, or directory entry.

Apply this durability check to every new sentence: would it remain true after the next commit, help a new user, and be supported by the current tracked files? If not, remove it.

## Choose process weight

| Level | Use when | Default action |
|---|---|---|
| L0 | Clear, small, reversible, directly verifiable | Execute; close in the final response |
| L1 | A few steps, known approach | One short checklist; execute and close in that artifact |
| L2 | Tradeoffs, experiments, or dependent stages | Design + plan + verification criteria; review before execution unless the user authorized direct execution |
| L3 | Cross-module/system, long-lived, high-impact, or highly uncertain | Full specification, design, tasks, verification, and phase archive |

Do not create formal documents for L0. Do not ask questions whose answers cannot change the work. If the user explicitly asks for detailed brainstorming, use the detailed path even when the task appears small. A detailed request or missing certainty can raise the level; do not raise it merely because a document template exists.

## Stage routing

Keep this Skill as the entry point and route stage work to the smallest matching Skill:

- L0: execute directly; close in the final response with `Result`, `Acceptance`, `Evidence`, and `Known limitations`. Usually do not archive it.
- L1: create a short checklist, then use `inline-project-execution` when step-by-step evidence matters.
- L1 closeout: update the same checklist with the result and evidence; archive it only when it has historical reuse value.
- L2/L3 without an accepted design: **REQUIRED NEXT SKILL:** use `project-design`.
- An accepted design without an executable plan: **REQUIRED NEXT SKILL:** use `project-planning`.
- An accepted plan ready for implementation: **REQUIRED NEXT SKILL:** use `inline-project-execution`.
- A completed step, experiment, or phase: **REQUIRED NEXT SKILL:** use `verification-and-archive`.
- A stable, repeated, evidence-backed pattern: suggest `creating-skills` only after closeout and user confirmation.

Do not duplicate the full stage workflow here. The stage Skill owns its output contract; this Skill owns routing, complexity, mode, and escalation decisions.
Do not route this lifecycle to Superpowers or another external execution-planning Skill. The repository's `inline-project-execution` stage is the execution path; it embeds the needed checkpoint discipline without a plugin dependency.

## Artifact selection and source-of-truth contract

Choose artifacts before choosing stage depth:

- L0: no formal project file unless the task itself produces an output artifact.
- L1: one short `task.md` or checklist when a few steps need tracking.
- L2/L3: one editable `project.md` containing current state, requirements, design decisions, execution queue, acceptance evidence, and open questions.

For L2/L3, resolve `project.md` in this order: use an existing `project.md` at the current project root; in a shared workspace use or create `projects/<project-id>/project.md`; otherwise identify and report the project root before creating it. If multiple plausible candidates exist, stop with a source-of-truth conflict. The public Skill repository is not the default home for private project records.

`project.md` is the only editable source of project truth. Requirements, design decisions, execution tasks, and acceptance evidence are sections in that file. Do not create or maintain parallel active project documents.

Create a separate read-only view only when the user or an external consumer explicitly needs a readable snapshot. Mark it as derived; apply changes to `project.md`, then regenerate the view.

Enable `REQ-*`, `DEC-*`, `TASK-*`, and `ACC-*` IDs plus impact analysis only when a change can affect multiple dependent stages, an interface, an acceptance metric, multiple owners, or a high-impact decision. Plain headings are the default for L0/L1 and small L2 work.

Use this precedence when artifacts exist:

1. latest user confirmation;
2. current `project.md`;
3. explicit derived views, only as snapshots to inspect;
4. raw verification evidence and temporary inference.

The normal handoff is:

```text
project.md#Requirements -> project.md#Design-Decisions ->
project.md#Execution-Queue -> inline execution ->
project.md#Acceptance-and-Evidence
```

If a derived view conflicts with `project.md`, use `project.md` as the source of truth. Never let a view or executor become a second source of truth or silently redesign the project.

## Select execution mode

If the user chooses a mode, follow it. Otherwise recommend:

- **Standardized** for repeatable work with clear constraints and low risk.
- **Customized** for novel, exploratory, unusual, or constraint-heavy work.

Explain the recommendation in one or two sentences. The user may override it.

## Choose execution boundary

Resolve source and runtime isolation during requirement alignment, before accepting a design or execution queue. Treat the boundary as part of the plan, not as an implementation detail discovered after files have changed. Ask one question at a time when the answer can change the boundary; otherwise recommend the smallest boundary that protects the source, baseline evidence, and external state.

Before any mutating execution, report:

```text
Execution boundary:
- Source isolation: current workspace / branch / worktree
- Runtime isolation: none / separate output / separate namespace / separate environment
- Baseline: commit, tag, or frozen snapshot
- Allowed changes:
- Rollback:
- Cleanup:
```

Choose the current workspace only for read-only work or a small, isolated, immediately reversible change with no parallel baseline and no external writes. Choose a branch when tracked source must change but one working copy is enough and the baseline is easy to restore. Choose a worktree when the task changes graph wiring, shared code, prompts, schemas, dependencies, or production-adjacent behavior; needs old and new versions side by side; starts from a dirty workspace; or has uncertain rollback.

Runtime isolation is separate from source isolation. Use a separate output location for generated files, a separate namespace for databases, caches, or queues, and a separate environment when the experiment may affect production or business data. A worktree alone does not protect external systems.

If a required boundary cannot be established, mark the work `blocked` before changing source code or writing external state. Do not silently downgrade a worktree to the current workspace or reuse a production destination.

For L1 work, use the same boundary fields in the short checklist when the task mutates source or runtime state. For read-only work, record `not applicable` for source isolation, runtime isolation, and baseline.

## Compare solution tiers

For L1+ work with meaningful design choice, offer:

1. **Minimum experiment**: fastest test of the key hypothesis; do not present it as production-ready.
2. **Balanced**: main scenarios, basic evaluation, and reasonable maintainability.
3. **Complex**: full decomposition, evaluation, failure handling, observability, and long-term maintenance.

For each option state:

- AI execution time and first useful evidence time;
- time to a runnable result and to the stated acceptance bar;
- quality expectation;
- cost, risks, and fit;
- how to upgrade from it.

Use `0.5h` granularity below four hours, hours or half-days for sub-day work, and days for longer work. If a plan would take more than a few days, split it into milestones with independent evidence. Separate tool/model waiting time from active AI execution time when material.

## Run a first-principles check

For L2/L3 work, or whenever the user asks, answer briefly:

- What business result actually matters?
- Which steps are necessary, and which are historical habit?
- Does each node or stage have one clear responsibility?
- Can a smaller experiment test the central assumption first?
- Is each stage output the real input needed by the next stage?
- Can the acceptance check locate failure using the canonical taxonomy: `input/data`, `model capability`, `prompt/schema`, `stage responsibility`, `workflow logic`, `metric/acceptance definition`, `tool/dependency/environment`, or `incomplete evidence`?

Use this to change the plan when needed. Do not produce a long philosophical essay.

## Execute and verify

1. Create only the artifacts justified by the selected level. For L2/L3, update `project.md` rather than creating separate project documents. Use [artifact-policy.md](references/artifact-policy.md) and [sop-format.md](references/sop-format.md).
2. If an accepted execution queue exists in `project.md`, hand implementation to `inline-project-execution`; do not duplicate its step loop here.
3. Execute or supervise the selected plan in small checkpoints.
4. After each meaningful step, inspect the output and keep the smallest useful evidence.
5. Classify failures using the canonical taxonomy in [sop-format.md](references/sop-format.md): `input/data`, `model capability`, `prompt/schema`, `stage responsibility`, `workflow logic`, `metric/acceptance definition`, `tool/dependency/environment`, or `incomplete evidence`.
6. If evidence changes the assumptions, update `project.md`'s execution queue or return to the design decision instead of patching blindly.
7. Verify the result with tests, metrics, sample comparisons, file checks, or execution output. Generated code or a finished plan is not completion evidence.

After a step, experiment, or phase, hand closeout to `verification-and-archive` so acceptance status, remaining gaps, and current project assets are consolidated.

Use repository-relative paths in user-facing updates. Do not echo local absolute paths, usernames, credentials, or internal URLs unless the user explicitly needs that exact value and the environment permits disclosure.

If the user authorized direct execution, do not add an unnecessary approval pause; still disclose the chosen approach, material assumptions, and verification method before acting.

## Archive and close

Run the archive gate for L2/L3 when a phase completes, the execution queue is replaced, a major requirement changes, active artifacts exceed the level budget, or historical run logs begin to obscure current state. Do not archive every L0/L1 task; follow the closeout rules in [artifact-policy.md](references/artifact-policy.md).

At close, report:

- result and evidence;
- acceptance status and remaining gaps;
- files or systems changed;
- next action, if any;
- whether the experience is a candidate for a reusable SOP, reference, or Skill.

Do not create or replace a Skill automatically. Suggest promotion only when the pattern is stable, repeatable, evidence-backed, and useful across projects; require user confirmation before invoking a Skill-authoring workflow.

## References

- [Artifact and archive policy](references/artifact-policy.md)
- [SOP and project document formats](references/sop-format.md)
- [First-use context bootstrap](references/project-context-bootstrap.md)
- [Generic local work-profile template](references/user-work-profile.example.md)
