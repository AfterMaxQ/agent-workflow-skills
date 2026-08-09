# agent-workflow-skills

![Pencil-sketch Skill relationship map showing the adaptive project workflow and its reusable Skill path](assets/skill-map.png)

Lightweight, adaptive workflows for AI-assisted project work.

This repository helps an AI coding agent decide how much process a task actually needs. A small, well-defined change can go straight to implementation. A complex or uncertain project can move through context discovery, requirement alignment, design, execution, verification, and asset archival without forcing every task through a heavyweight template.

> Add only the process that reduces uncertainty, improves repeatability, or protects quality.

## Why this repository exists

AI makes implementation faster, but speed does not automatically create a reliable working method. Without a stable loop, a project can accumulate inconsistent decisions, unverified outputs, and documents that no longer represent the current state.

The skills in this repository are designed to keep the loop closed:

1. Understand the task and the project context.
2. Choose the lightest workflow that can produce a reliable result.
3. Align on goals, constraints, assumptions, and acceptance criteria.
4. Execute in small, inspectable steps.
5. Verify with evidence instead of intuition.
6. Keep only useful current assets and archive superseded material.
7. Promote stable, reusable patterns into Skills only when the evidence supports it.

This is a practical operating layer for work involving code, data, documents, images, agents, models, experiments, and analysis. It is intentionally domain-neutral so that domain-specific Skills can be added later without making the core workflow heavy.

## Installation

Clone the repository, then install the packages under `skills/` into the Agent's Skill directory. The installer uses only the Python standard library and works on Windows, macOS, and Linux.

```bash
git clone https://github.com/AfterMaxQ/agent-workflow-skills.git
cd agent-workflow-skills

# Preview the target and all packages without changing the filesystem.
python install.py --target auto --dry-run

# Install all packages into a known runtime target.
python install.py --target codex
python install.py --target claude
python install.py --target agents

# For a runtime without a universal default path, pass its Skill directory.
python install.py --destination /path/to/agent/skills
```

On Windows PowerShell, use `python .\install.py ...`; on macOS or Linux, use `python3 install.py ...` when `python` is not mapped to Python 3. Use `--skill project-design --skill project-planning` to install selected packages, `--mode link` for a development checkout, and `--replace` only after reviewing existing same-named packages. `--target qwen` uses `QWEN_SKILLS_DIR` or `QWEN_HOME`; otherwise pass `--destination` explicitly.

The repository root is not itself a Skill directory. The installer copies or links each child package that contains `SKILL.md`, so an Agent can discover the installed packages without depending on nested repository layout.

## Included Skills

### `adaptive-project-lifecycle`

The main project workflow. It adapts the amount of planning and documentation to task complexity, uncertainty, repeatability, and risk.

It covers:

- first-use project-context discovery;
- complexity assessment and process selection;
- standard versus customized execution mode;
- minimum experiment, balanced, and complex solution options;
- first-principles reasoning and logic-closure checks;
- implementation, verification, debugging, and failure classification;
- project-asset consolidation and recoverable archival;
- optional promotion of stable experience into a reusable Skill.

### Stage Skills

The lifecycle router hands work to these focused Skills when the task needs more than direct execution:

- `project-design`: turns uncertainty and tradeoffs into the `Design Decisions` section of the editable `project.md`;
- `project-planning`: turns an accepted design into the `Execution Queue` section of `project.md`;
- `inline-project-execution`: reads the current execution queue and executes one verified step at a time in the current session;
- `verification-and-archive`: checks acceptance evidence, updates `project.md`, classifies gaps, and consolidates current project state.

### `bootstrapping-project-instructions`

The first-use support Skill. It creates one concise, framework-appropriate project instruction file only when no applicable `AGENTS.md`, `CLAUDE.md`, or `QWEN.md` exists.

### `creating-skills`

The Skill-authoring workflow. It is used when a user explicitly asks for a Skill or confirms that a repeated project pattern is ready to be packaged.

It enforces a behavior-first loop:

1. Define the reusable boundary.
2. Observe a baseline failure before writing the final Skill guidance.
3. Add the smallest useful behavior rules.
4. Re-run the scenarios, review portability and privacy, and refine.

This prevents one-off project notes, speculative prompts, or untested preferences from becoming permanent Skills.

## How the Skills relate

The image above is the quick mental model for the collection. It shows the typical L2/L3 path: L0/L1 work may use a direct or checklist shortcut, bootstrapping is a first-use support path, and `creating-skills` is a conditional promotion path. Read it from left to right: the lifecycle router chooses the lightest reliable path, the stage Skills execute and verify the work, and stable evidence-backed patterns flow into `creating-skills` before returning as reusable guidance for future tasks.

`adaptive-project-lifecycle` is the default entry point. It decides how much process a task needs and routes L2/L3 work through the focused stage Skills. Most work stops after execution and verification; only stable reusable patterns continue to `creating-skills`.

The normal project handoff is:

```text
project.md#Requirements -> project.md#Design-Decisions ->
project.md#Execution-Queue -> inline execution ->
project.md#Acceptance-and-Evidence
```

For L2/L3 work, `project.md` is the only editable source of truth. `Requirements`, `Design Decisions`, `Execution Queue`, and `Acceptance and Evidence` are sections in that file. An independent read-only view is generated only when a user or external reviewer needs one, and it must point back to `project.md`.

Use an existing `project.md` at the current project root first. In a shared workspace, use or create `projects/<project-id>/project.md`; if the location is ambiguous or multiple candidates exist, stop and resolve the source-of-truth conflict. The public Skill repository's ignored runtime directories are not a substitute for the actual project repository.

The executor follows the current `Execution Queue` rather than inventing new steps. If the project state and a derived view conflict, `project.md` wins. Execution stops when a change affects scope, interfaces, architecture, or the acceptance bar.

### One source, optional views

The repository deliberately avoids maintaining multiple synchronized project documents:

```text
project.md  (editable source)
├── Requirements          = spec view
├── Design Decisions      = design view
├── Execution Queue       = plan view
└── Acceptance & Evidence = verification view
        │
        └── optional read-only views for external review
```

Enable `REQ-*`, `DEC-*`, `TASK-*`, and `ACC-*` IDs plus impact analysis only when a complex project has dependent stages, material interfaces or metrics, multiple owners, or high-impact decisions. Small tasks keep plain headings or no formal file at all.

`creating-skills` is a conditional side path. Use it only when the project reveals a repeatable pattern that is valuable across future tasks, and only after a baseline behavior test shows what the unassisted agent gets wrong. The resulting Skill then becomes reusable guidance for the next project lifecycle.

This separation keeps one-off decisions in the project while reserving the Skill collection for tested, durable behavior.

## Adaptive process model

The agent chooses the lowest level that can reliably close the task.

| Level | Use when | Typical output | Typical delivery unit |
| --- | --- | --- | --- |
| **L0 — Direct execution** | The task is clear, small, reversible, and easy to verify. | Implement and report the result. | Usually 0.5–2 hours |
| **L1 — Short plan** | The task has a few dependent steps but little uncertainty. | Goal, short plan, implementation, verification. | Usually 2–4 hours |
| **L2 — Design + plan** | Requirements, architecture, data shape, or acceptance criteria need alignment. | One `project.md` with requirements, decisions, execution queue, and evidence. | Usually half a day–2 days |
| **L3 — Full project loop** | The work is uncertain, high-impact, repeated, or likely to evolve. | One `project.md`, optional traceability IDs, milestones, validation, and archive. | Days, split into milestones |

L0 closes directly in the final response with `Result`, `Acceptance`, `Evidence`, and `Known limitations`, and usually has no archive. L1 closes in its one short checklist or `task.md`; archive it only when it has historical reuse value. The agent should increase the level when assumptions are accumulating, failure is expensive, or the output will become a reusable operating process. It should reduce the level when the task is already bounded and the extra ceremony would not improve the result.

### Standard mode versus customized mode

- **Standard mode** follows the repository’s default templates and gates. It is useful when the work is repeatable or when the user wants a dependable baseline.
- **Customized mode** changes the depth, artifacts, checkpoints, and verification emphasis around the user’s actual constraints.

If the user does not choose a mode, the agent recommends one based on uncertainty, repeatability, risk, and the cost of being wrong.

## Solution tiers

Recommendations are not just labels. Each option should explain cost, delivery speed, quality expectation, risks, fit conditions, and the path to upgrade.

### Minimum experiment

Use this to test the smallest uncertain hypothesis with representative inputs.

- **Cost:** lowest engineering and review cost;
- **Delivery:** often 0.5–4 hours when the inputs and success check are available;
- **Quality expectation:** enough evidence to decide whether the direction is viable, not production completeness;
- **Main risks:** narrow coverage, hidden edge cases, and results that do not generalize;
- **Best fit:** early exploration, prompt or pipeline comparison, unclear bottleneck;
- **Upgrade path:** preserve the inputs, outputs, failures, and decision rule, then add coverage, structured validation, and operational safeguards.

### Balanced implementation

Use this when the direction is understood and the result needs to be useful beyond a one-off test.

- **Cost:** moderate implementation, test, and documentation effort;
- **Delivery:** usually several hours to two days, expressed in hours or half-day milestones;
- **Quality expectation:** reliable on the defined scope, with explicit limitations and regression checks;
- **Main risks:** scope expansion and overfitting to the current dataset or workflow;
- **Best fit:** a first usable version, a stable internal workflow, or a handoff-ready change;
- **Upgrade path:** add monitoring, broader evaluation sets, stronger recovery behavior, and clear operational ownership.

### Complex or production-oriented solution

Use this when the workflow is business-critical, expensive to rerun, difficult to inspect, or likely to become a long-lived capability.

- **Cost:** highest design, implementation, validation, and maintenance cost;
- **Delivery:** measured in days and divided into independently verifiable milestones;
- **Quality expectation:** explicit evaluation criteria, failure handling, observability, reproducibility, and rollback or recovery paths;
- **Main risks:** premature complexity, maintenance burden, and solving an unvalidated problem at scale;
- **Best fit:** repeated production workloads, high-volume data flows, or workflows with material downstream consequences;
- **Upgrade path:** it should still be decomposed into a minimum experiment and balanced baseline before the complex layer is committed.

### AI-coding-first time estimates

Delivery estimates use the working unit that is useful in an AI coding workflow:

- under four hours: use half-hour increments;
- four hours to roughly two days: use hours or half-day blocks;
- longer work: use days plus named milestones and verification checkpoints.

These are estimates for a verified result, not just for generating code or documents.

## The project lifecycle

### 1. Discover context

On first use, the workflow inspects the project instructions, root structure, major directories, configuration, entry points, tests, recent changes, and only the relevant sample files. It does not blindly scan large datasets or expose local runtime details.

Observed facts, user-provided facts, inferences, and unknowns are kept distinct. Conflicts are surfaced instead of silently resolved.

### 2. Align the task

Before choosing a heavy process, the agent checks whether the request already contains enough detail. For complex or uncertain work, it aligns:

- desired outcome and non-goals;
- inputs, outputs, and interfaces;
- constraints, dependencies, and authority boundaries;
- acceptance criteria and evaluation data;
- expected delivery unit and review points;
- standard or customized mode;
- whether documentation should be generated, minimized, or skipped.

### 3. Reason from first principles

The agent asks whether the proposed workflow is a complete logic loop:

- What decision or outcome is this step supporting?
- What is the smallest evidence needed to make that decision?
- Which part is genuinely uncertain?
- Can one node or one artifact be given one clear responsibility?
- What happens on low confidence, malformed input, timeout, or partial failure?
- Is complexity being added because it is necessary, or because it feels safer?

### 4. Execute with checkpoints

Implementation is broken into steps that can be inspected independently. The agent keeps the active source of truth small and records decisions only when they will help future execution, review, or recovery.

### 5. Verify with evidence

Completion claims require an appropriate check: tests, fixtures, representative examples, structured comparisons, schema validation, visual inspection, or an explicit manual review. Failures are classified before fixes are proposed using the canonical taxonomy:

- `input/data`;
- `model capability`;
- `prompt/schema`;
- `stage responsibility`;
- `workflow logic`;
- `metric/acceptance definition`;
- `tool/dependency/environment`;
- `incomplete evidence`.

### 6. Consolidate and archive

At a natural checkpoint, the agent updates the selected level's artifact: the final response for L0, the one checklist for L1, or `project.md` for L2/L3. Superseded views and raw logs are moved to a recoverable archive or marked historical only when retaining them has value. Useful current information is consolidated; redundant documents are not multiplied.

### 7. Promote only stable patterns

A project-specific approach becomes a candidate Skill only when it is repeatable, broadly reusable, supported by observed evidence, and worth maintaining across future tasks. Promotion requires user confirmation and a behavior test before a final `SKILL.md` is created.

## Using the Skills

If your Agent tool discovers `SKILL.md` packages automatically, reference the Skill by name in the task.

```text
Use adaptive-project-lifecycle.
First classify the task complexity and uncertainty. Then choose the lightest reliable workflow, explain the expected cost and delivery time, and proceed through verification.
```

For Skill authoring:

```text
Use creating-skills.
First decide whether this is a stable reusable pattern. Run or obtain a baseline behavior test before producing the final Skill package.
```

For an approved multi-step project, the stages can be addressed directly when the Agent does not auto-route them:

```text
Use project-design for the decision-ready design.
Use project-planning after the design is accepted.
Use inline-project-execution to execute the current `Execution Queue` step by step.
Use verification-and-archive after each meaningful phase or at closeout.
```

The core instructions are written to be portable across Codex, Claude Code, Qwen Code, and other agents that support `SKILL.md`. The optional `agents/openai.yaml` files provide Codex-facing metadata without making the workflow depend on one vendor.

## Repository layout

The core packages under `skills/` are:

- `adaptive-project-lifecycle/` - entry point and router;
- `project-design/` - design decision contract;
- `project-planning/` - executable queue contract;
- `inline-project-execution/` - execution-queue-driven in-session execution;
- `verification-and-archive/` - acceptance evidence and recoverable closeout;
- `creating-skills/` - tested Skill promotion path.

```text
install.py

skills/
├── adaptive-project-lifecycle/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/
├── project-design/
├── project-planning/
├── inline-project-execution/
├── verification-and-archive/
├── bootstrapping-project-instructions/
└── creating-skills/
    ├── SKILL.md
    ├── agents/openai.yaml
    └── references/

scripts/
└── validate_skills.py

assets/
└── skill-map.png
```

## Skill development checks

Run `python scripts/validate_skills.py` from the repository root for deterministic package, link, metadata, line-count, and privacy checks. Behavior tests still use the RED/GREEN/REFACTOR scenarios in `creating-skills`; the script does not replace realistic behavior testing.

## Privacy and repository boundary

This public repository contains generalized workflow guidance only. Do not commit:

- employer or client names;
- internal URLs, infrastructure details, or private deployment information;
- confidential documents, datasets, screenshots, prompts, or model outputs;
- credentials, tokens, private keys, or local absolute paths;
- personal contact information or private working notes.

Use ignored local files for private context, and keep public examples synthetic and portable. Before pushing, inspect the diff and run the relevant format, behavior, and privacy checks.

## Roadmap

- Add domain-specific Skills only after repeated workflows have a stable boundary.
- Expand behavior scenarios for data, document, image, and model-evaluation tasks.
- Improve lightweight project-context refresh and archive summaries.
- Keep the core workflow small enough to use during real AI coding work.
