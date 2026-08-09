# Adaptive Agent Workflow Skills - Design Specification

- Date: 2026-08-09
- Status: approved design, public-safe edition
- Primary runtime: Codex; portable to Claude Code, Qwen Code, and other agents that support `SKILL.md`

## 1. Problem

Agent-assisted work can include orchestration, model evaluation, document and image processing, data workflows, and analysis. The recurring risk is not the absence of one technical recipe; it is inconsistent task framing, solution selection, experimentation, verification, and knowledge capture.

The system must support both quick implementation tasks and uncertain multi-stage projects. It must keep the useful discipline of design-first workflows without turning every small task into a large documentation exercise.

## 2. Goals

The system should:

1. Explore the project context on first use and create a source-marked initial background.
2. Classify work as L0-L3 based on complexity, uncertainty, dependencies, and impact.
3. Recommend standard or custom execution mode.
4. Offer minimum experiment, balanced, and complex solution tiers.
5. Estimate delivery in AI-coding time: half-hours for short work, hours for sub-day work, and days for longer work.
6. Run a compact first-principles check for L2/L3 work or when requested.
7. Decide whether a task needs no document, a short plan, a design plus plan, or a full project specification.
8. Execute available checks and experiments, then verify with evidence.
9. Compact and archive project material when a phase ends or active files grow too large.
10. Suggest, but never automatically create, a reusable Skill from a completed task.
11. Keep each Skill portable and independently installable.

## 3. Non-goals

- No all-purpose mega-Skill containing every domain method.
- No mandatory full documentation for L0 work.
- No automatic Skill creation after ordinary tasks.
- No permanent retention of every conversation, draft, or run log in active context.
- No database, web dashboard, or heavy project-management dependency in the first release.
- No personal, employer-specific, internal-system, credential, or proprietary project facts in the public repository.

## 4. Architecture

```text
skills/
├── adaptive-project-lifecycle/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/
│       ├── artifact-policy.md
│       ├── sop-format.md
│       ├── project-context-bootstrap.md
│       └── user-work-profile.example.md
└── creating-skills/
    ├── SKILL.md
    ├── agents/openai.yaml
    └── references/
        ├── skill-writing-standard.md
        └── skill-test-scenarios.md
```

### 4.1 Adaptive project lifecycle

The core Skill owns task intake, context bootstrap, complexity selection, mode selection, solution comparison, first-principles checks, execution, verification, and project archival. It does not contain specialized industry or model recipes.

### 4.2 Creating Skills

The optional meta-Skill is used only when the user asks to create, update, test, validate, or organize a Skill. It checks whether a pattern is stable and reusable, then guides baseline testing, minimal authoring, validation, and forward testing.

### 4.3 Personal context

The repository contains only a generic `user-work-profile.example.md`. A real user may copy it to an ignored `user-work-profile.local.md`; the core Skill reads it only when present. Personal context and project context remain separate.

## 5. Adaptive lifecycle

```text
Task request
  -> first-use context bootstrap
  -> information sufficiency check
  -> L0-L3 complexity decision
  -> standard/custom mode recommendation
  -> document and approval decision
  -> three-tier solution comparison
  -> first-principles check
  -> execution and evidence collection
  -> verification and iteration
  -> archive gate
  -> optional knowledge-promotion suggestion
```

### 5.1 Context bootstrap

On first use, inspect the project root, project instructions, manifests, configuration, entry points, tests, scripts, relevant documents, and version-control state when available. Do not scan all large datasets, images, or logs by default.

The initial `project.md` distinguishes:

- user-provided facts;
- observed project facts;
- agent inferences;
- unknowns requiring confirmation.

Current user statements take precedence over stale project material and inference. Conflicts are listed explicitly rather than silently overwritten.

### 5.2 Complexity levels

| Level | Signal | Default artifact |
|---|---|---|
| L0 | Clear, small, reversible, directly verifiable | No formal document; execute and report evidence |
| L1 | A few steps, known approach | Short plan or checklist |
| L2 | Tradeoffs, experiments, or multi-stage flow | Design, plan, and verification criteria |
| L3 | Cross-module, long-lived, high-impact, or high-uncertainty work | Full specification, design, tasks, verification, and phase archive |

### 5.3 Solution tiers

Every tiered comparison states effort, first evidence, minimum runnable result, acceptance-level result, quality expectation, risks, fit, and upgrade path.

- Minimum experiment: fastest proof of a key hypothesis; not a production commitment.
- Balanced: main scenarios, basic evaluation, and reasonable maintainability.
- Complex: complete decomposition, evaluation, error handling, observability, and long-term maintenance.

If work would take more than a few days, split it into milestones that each produce independently verifiable evidence.

### 5.4 First-principles check

For L2/L3 work, ask briefly:

- What business result actually matters?
- Which steps are necessary, and which are historical habit?
- Does each node or stage have one clear responsibility?
- Can a smaller experiment test the central assumption first?
- Is each stage output the real input needed by the next stage?
- Can the acceptance test locate failure at the data, model, prompt, workflow, or metric layer?

## 6. Project assets and archival

Use the smallest active set that preserves current truth:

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

L0 creates no formal project folder. L1 may use one task file. L2 normally keeps `project.md`, `design.md`, `plan.md`, and `verification.md`. L3 may add `spec.md` and detailed task material.

An archive gate runs after completion, phase changes, major plan changes, or active-file thresholds. It consolidates current truth, moves superseded material to `archive/YYYY-MM-DD-milestone/`, writes a summary, refreshes links, and checks that a new agent can understand the current state without reading the full history. Archive is a recoverable move; permanent deletion is not the default.

## 7. Verification and promotion

The completion claim must be backed by observable evidence: tests, metrics, sample comparisons, file checks, or execution output. Generated code or a completed plan alone is not completion evidence.

At the end of a task, the core Skill may suggest updating a project document, adding a reusable SOP, adding a reference, or creating a Skill. It must not create or replace a Skill without user confirmation.

## 8. Portability

Use the standard `name` and `description` frontmatter, lowercase hyphenated names, relative one-level references, and generic tool language. Do not require optional fields or Codex-only commands for the core workflow. Codex is the default runtime, but other compatible agents may fall back to the same text workflow.

## 9. Public references

- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx
- https://openspec.dev/
- https://github.com/obra/superpowers
- https://www.atlassian.com/software/confluence/templates/sop
- https://docs.aws.amazon.com/IDR/latest/userguide/idr-workloads-dev-runbook.html
