---
name: project-design
description: Use when a task needs an explicit design decision, alternative comparison, acceptance scenarios, or a written design before implementation, especially for uncertain, multi-stage, or high-impact work.
---

# Project Design

Turn an uncertain task into a decision-ready design. The design is a compact contract for what will be built, why it is built that way, and how success will be recognized.

## When to use

Use for L2/L3 work, architecture or workflow changes, experiments with meaningful tradeoffs, unclear acceptance criteria, or a user request for a design/SOP before implementation.

Do not create a formal design for a clear L0 task or an unchanged design that already answers the current request.

## Required output

For L2/L3 work, create or update one current `project.md` in the resolved project location. `project.md` is the only editable source of project truth. Do not create duplicate active project documents.

Use the required-section matrix and canonical template in [sop-format.md](../adaptive-project-lifecycle/references/sop-format.md). The minimum L2/L3 contract requires `Current State`, `Goal and Scope`, `Requirements`, `Design Decisions`, `Execution Queue`, `Acceptance and Evidence`, and `First-Principles Check`. Add `Options` only when material alternatives exist; add `Risks and Rollback` for existing-behavior, external-system, or production-adjacent changes; add `Execution Boundary` for mutating work or external writes. Do not create a separate design file just to hold these sections.

For L1 work, use the short task format, including its optional execution-boundary fields, and do not create `project.md` unless the project has crossed into L2/L3.

If a user or external reviewer explicitly needs a standalone design view, generate a clearly labeled read-only snapshot from `project.md` at the requested destination and include:

```markdown
> Derived read-only view from `project.md`.
> Apply changes to `project.md`, then regenerate this view.
```

Never accept direct edits to a derived view as the current design.

## Design rules

1. Separate user-provided facts, observed facts, assumptions, and unknowns inside `project.md`.
2. State the business outcome before discussing implementation details.
3. Make non-goals explicit so the scope cannot silently expand.
4. Compare the minimum experiment, balanced, and complex options when there is a material choice; otherwise record why no material alternative exists.
5. For every option state AI execution time, first useful evidence time, runnable-result time, acceptance-bar time, quality expectation, cost, risks, fit, and upgrade path. Use `0.5h` below four hours, hours or half-days for sub-day work, and milestones for longer work.
6. Include acceptance scenarios in `project.md` that name the input, expected result, and observable check.
7. Include `Risks and Rollback` when the change can affect existing behavior, external systems, or production-adjacent resources.
8. Record source isolation, runtime isolation, baseline, allowed changes, rollback, and cleanup before handing off mutating work to planning. For read-only work, record `not applicable`.

## First-principles check

Answer briefly:

- What business result actually matters?
- Which stages are necessary, and which are historical habit?
- Does each stage have one clear responsibility?
- Can a smaller experiment test the central assumption first?
- Is each stage output the real input required by the next stage?
- Can the acceptance check locate failure using the canonical taxonomy: `input/data`, `model capability`, `prompt/schema`, `stage responsibility`, `workflow logic`, `metric/acceptance definition`, `tool/dependency/environment`, or `incomplete evidence`?

Change the selected approach when this check exposes unnecessary complexity or an untestable assumption.

## Traceability and impact

Use stable `REQ-*`, `DEC-*`, `TASK-*`, and `ACC-*` IDs only when the project has multiple dependent stages, an interface or material metric, multiple owners, or a high-impact decision. Otherwise use plain headings.

When a requirement or acceptance condition changes, update `project.md`, inspect downstream design content, and mark uncertain decisions or tasks `needs-review`. Do not mechanically rewrite every section or continue against a stale acceptance bar.

## Handoff

Before handing off to `project-planning`, ensure the selected approach, acceptance scenarios, dependencies, risks, open questions, and the next executable section of `project.md` are explicit. If an unresolved question changes the architecture or acceptance bar, stop and surface it instead of inventing an answer.

Do not implement production changes while the design is still undecided. If the user explicitly authorizes a reversible experiment, record that as the selected approach and keep the experiment boundary clear.

## Common mistakes

- Writing a solution before defining the decision it must support;
- listing options without a selection rule;
- calling a happy-path example an acceptance criterion;
- hiding assumptions in prose;
- treating more nodes, more prompts, or more infrastructure as automatic quality improvement;
- leaving unresolved placeholder decisions in the current design.

## Quick check

The design is ready for planning only when another agent can answer: what is in scope, what is out of scope, why this approach was selected, what each stage must produce, how it will be verified, and what happens when it fails.
