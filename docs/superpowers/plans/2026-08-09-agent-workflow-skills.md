# Agent Workflow Skills Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Initialize a privacy-safe, cross-agent GitHub repository containing the first version of the adaptive project lifecycle Skill and the optional Skill-authoring Skill.

**Architecture:** Keep the repository as a collection of independent Skill packages under `skills/`. `adaptive-project-lifecycle` owns adaptive task intake, execution, verification, project context, and archive policy. `creating-skills` owns optional Skill design and validation. Personal context is local-only and never committed; public references contain only generalized instructions.

**Tech Stack:** Markdown, YAML frontmatter, Git, Agent Skills `SKILL.md` format, bundled Skill validation scripts, Codex/Claude Code/Qwen Code-compatible relative references.

## Global Constraints

- Do not commit personal identity, employer name, internal URLs, private paths, credentials, private datasets, model deployment details, or project-specific business facts.
- Do not force formal documents for L0 tasks; select project artifacts by complexity during intake.
- Use L0–L3 complexity levels, standard/custom modes, three solution tiers, and AI-coding time estimates.
- Use half-hour granularity below four hours and days for work beyond one day; split longer work into independently verifiable stages.
- Treat Skill creation as an optional, user-confirmed post-task branch rather than a default completion step.
- First-use project context must distinguish user-provided facts, observed facts, inference, and unknowns.
- Project archival moves and summarizes recoverable material; it does not permanently delete user content by default.
- Keep the main `SKILL.md` files concise and load detailed material through one-level `references/` links.
- Use only generic, portable tool language in the published Skills; Codex is the default runtime but not the only supported runtime.
- Work in the current repository path; configure the remote from the user-provided GitHub repository address without copying the account name into public documentation.

---

## Task 1: Initialize the public repository boundary and sanitize existing design material

**Files:**
- Create: `README.md`
- Create: `.gitignore`
- Modify: `docs/superpowers/specs/2026-08-09-adaptive-project-lifecycle-design.md`

**Interfaces:**
- Produces a public-safe repository shell and a generalized design specification for later tasks.
- Later tasks may rely on the repository conventions, privacy boundary, and design document but must not add personal information.

- [ ] **Step 1: Write a failing privacy check**

Create a temporary, non-committed scan command that searches the tracked candidate files for user-specific or internal terms. The scan must fail against the current design document because it contains specific work-context details that need to be generalized.

Run:

```powershell
rg -n -i "C:\\Users\\|/Users/|internal|private|secret|password|token|api[_-]?key|@" README.md docs skills 2>$null
```

Expected: matches in the current design document or an absent-path warning; the check is intentionally red before sanitization.

- [ ] **Step 2: Run the privacy check and record the matches**

Read every match and classify it as public-safe, generalized, or private. Do not copy private matches into another file.

- [ ] **Step 3: Create the repository README**

Write a generic README with:

```markdown
# agent-workflow-skills

Lightweight, adaptive project-lifecycle and domain-skill collection for AI coding agents.

## Included skills

- `adaptive-project-lifecycle`: adapts planning, execution, verification, and project archival to task complexity.
- `creating-skills`: creates and validates reusable Agent Skills when a stable pattern is worth preserving.

## Principles

- Evidence before completion claims.
- Minimum useful documentation.
- First principles before unnecessary complexity.
- User confirmation before promoting project-specific experience into a reusable Skill.

Each Skill is an independent `SKILL.md` package and can be installed or referenced separately.
```

Do not include the user's name, employer, internal systems, private URLs, or current project details.

- [ ] **Step 4: Create the privacy-focused `.gitignore`**

Ignore local context, project data, credentials, runtime logs, and generated work artifacts:

```gitignore
# Local and private context
*.local.md
*.local.yaml
*.local.yml
private/
local/
.secrets/

# Credentials and environment files
.env
.env.*
*.pem
*.key

# Project/runtime material
projects/
runs/
data/
artifacts/
*.log
```

- [ ] **Step 5: Generalize the design document**

Keep the architecture and workflow decisions, but replace personal, employer, internal deployment, and current-project examples with generic descriptions such as agent orchestration, model evaluation, document/image processing, and data analysis. State that personal work context belongs in an ignored local file, not in the public repository.

- [ ] **Step 6: Run the privacy check again**

Run the same scan plus scans for local absolute paths, URLs outside the listed public references, secrets, and email-like strings.

Expected: no private or internal matches; only intentionally generic documentation remains.

- [ ] **Step 7: Review the repository shell**

Run:

```powershell
rg --files -g '!*.local.*' -g '!private/**' -g '!*projects/**'
Get-Content -Raw README.md
git diff -- README.md .gitignore docs/superpowers/specs/2026-08-09-adaptive-project-lifecycle-design.md
```

Confirm that the public shell is generic and that no local context file is required for the published repository to work.

- [ ] **Step 8: Commit the repository shell**

```powershell
git add README.md .gitignore docs/superpowers/specs/2026-08-09-adaptive-project-lifecycle-design.md
git commit -m "docs: define public skill repository boundary"
```

## Task 2: Establish Skill behavior baselines before authoring guidance

**Files:**
- Create: `tests/skill-behavior-scenarios.md`
- Create: `tests/baseline/` reports outside the tracked public tree or under ignored `local/`

**Interfaces:**
- Consumes the design document and privacy constraints from Task 1.
- Produces pressure scenarios and baseline observations used to write minimal Skill instructions rather than hypothetical rules.

- [ ] **Step 1: Define pressure scenarios**

Create generic prompts covering:

1. A clear one-file change that tempts unnecessary documentation.
2. A complex multi-stage data workflow with incomplete acceptance criteria.
3. A task with three solution tiers where the agent is pressured to choose the biggest design immediately.
4. A completed task where the agent is tempted to create a Skill even though the pattern is one-off.
5. A project with many old logs where the agent is tempted to keep all active.

Each scenario must contain no personal, company, internal system, or proprietary data.

- [ ] **Step 2: Run the scenarios without the new Skills**

Use fresh-context agent runs where available. Record raw outputs in ignored local reports. Do not show the intended solution in the prompt. Capture whether the baseline agent:

- over-documents simple tasks;
- skips clarification when uncertainty matters;
- omits time estimates or verification criteria;
- invents facts during project bootstrap;
- creates Skills too eagerly;
- fails to archive superseded material.

- [ ] **Step 3: Extract only observed failures**

Summarize exact failure patterns for use in Tasks 3 and 4. Do not add rules solely for hypothetical problems that did not appear in the baseline.

## Task 3: Create the adaptive project lifecycle Skill

**Files:**
- Create: `skills/adaptive-project-lifecycle/SKILL.md`
- Create: `skills/adaptive-project-lifecycle/references/artifact-policy.md`
- Create: `skills/adaptive-project-lifecycle/references/sop-format.md`
- Create: `skills/adaptive-project-lifecycle/references/project-context-bootstrap.md`
- Create: `skills/adaptive-project-lifecycle/references/user-work-profile.example.md`
- Create: `skills/adaptive-project-lifecycle/agents/openai.yaml`

**Interfaces:**
- Input: a user task plus the current project/workspace context.
- Output: direct execution, a short plan, a design and plan, or a full project specification selected by L0–L3 complexity.
- Reads optional local context only when present; the example profile is generic and contains no real user information.

- [ ] **Step 1: Initialize the Skill package using the bundled initializer**

Use the installed Skill Creator initializer for the exact package path and valid metadata. Remove unused placeholder resources after initialization.

- [ ] **Step 2: Write the triggering description**

Use a concise description focused on triggers such as new projects, ambiguous work, workflow design, experiments, data tasks, implementation planning, verification, and project archival. Do not put the full workflow in the description.

- [ ] **Step 3: Write the minimal core workflow**

The body must instruct the Agent to:

1. bootstrap context on first use;
2. assess information completeness;
3. classify L0–L3 complexity;
4. recommend standard/custom mode;
5. choose whether to ask one question at a time;
6. offer three solution tiers with AI-coding time estimates;
7. run the compact first-principles check for L2/L3 or when requested;
8. create only the artifacts justified by complexity;
9. execute and verify with evidence;
10. run the archive gate;
11. optionally suggest knowledge/Skill promotion without doing it automatically.

- [ ] **Step 4: Write the reference files**

Keep detailed artifact selection, SOP step format, bootstrap rules, and the local profile schema in separate one-level references. Include explicit “do not invent facts” and “do not force documentation” rules where the observed baseline requires them.

- [ ] **Step 5: Generate Codex UI metadata**

Create `agents/openai.yaml` with a human-facing display name, short description, and default prompt that accurately match the Skill. Do not include private context in the metadata.

- [ ] **Step 6: Run static validation**

Run the bundled Skill validation script against the package. Expected: valid frontmatter, valid name, and no required-file errors.

- [ ] **Step 7: Commit the core Skill**

```powershell
git add skills/adaptive-project-lifecycle
git commit -m "feat: add adaptive project lifecycle skill"
```

## Task 4: Create the optional Skill-authoring Skill

**Files:**
- Create: `skills/creating-skills/SKILL.md`
- Create: `skills/creating-skills/references/skill-writing-standard.md`
- Create: `skills/creating-skills/references/skill-test-scenarios.md`
- Create: `skills/creating-skills/agents/openai.yaml`

**Interfaces:**
- Input: a user-confirmed request to create, update, or validate a Skill.
- Output: a tested, minimal, portable Skill package or a report explaining why the pattern is not ready to become a Skill.

- [ ] **Step 1: Initialize the Skill package**

Use the bundled initializer, then remove unused placeholders.

- [ ] **Step 2: Write the triggering description**

Trigger only for creating, updating, testing, validating, or organizing Agent Skills. Do not trigger for ordinary project work or ordinary SOP generation.

- [ ] **Step 3: Write the authoring workflow**

The workflow must require:

1. classify the candidate pattern;
2. confirm the user wants reusable Skill packaging;
3. create a baseline behavior test before authoring guidance;
4. write the smallest Skill that addresses observed failures;
5. use progressive disclosure;
6. validate frontmatter and layout;
7. forward-test in fresh contexts when possible;
8. scan for privacy and unnecessary project-specific facts;
9. obtain user confirmation before replacing or publishing an existing Skill.

- [ ] **Step 4: Write the Skill authoring standard reference**

Include naming, descriptions, progressive disclosure, one-level references, appropriate freedom, output contracts, examples, anti-patterns, privacy rules, and the RED/GREEN/REFACTOR behavior-test loop. Keep it concise and cite public standards by URL only.

- [ ] **Step 5: Write generic pressure scenarios**

Include scenarios that test premature Skill creation, vague descriptions, oversized `SKILL.md`, untested guidance, and accidental inclusion of private project context.

- [ ] **Step 6: Generate UI metadata and validate**

Generate `agents/openai.yaml`, then run the Skill validator against the package.

- [ ] **Step 7: Commit the authoring Skill**

```powershell
git add skills/creating-skills
git commit -m "feat: add skill authoring workflow"
```

## Task 5: Run behavior tests with the new Skills and refine

**Files:**
- Modify: `skills/adaptive-project-lifecycle/SKILL.md` and its references only when a test reveals a real guidance gap
- Modify: `skills/creating-skills/SKILL.md` and its references only when a test reveals a real guidance gap
- Create: ignored local test reports

**Interfaces:**
- Reuses the scenarios from Task 2.
- Produces evidence that the Skills change behavior in the intended direction without over-triggering or over-documenting.

- [ ] **Step 1: Run the baseline scenarios with each relevant Skill loaded**

Use fresh contexts and generic prompts. Record raw outputs outside the public repository.

- [ ] **Step 2: Compare against the baseline**

Check each scenario for correct complexity selection, document minimization, one-question clarification, three-tier estimates, first-principles checks, evidence-based verification, archive behavior, and optional Skill promotion.

- [ ] **Step 3: Patch only observed gaps**

Use the smallest wording or reference change that closes a demonstrated failure. Do not add speculative process.

- [ ] **Step 4: Re-run the affected scenario and static validation**

Expected: the target behavior is corrected and package validation remains clean.

- [ ] **Step 5: Commit verified refinements**

```powershell
git add skills tests
git commit -m "test: verify initial skill behaviors"
```

## Task 6: Run final privacy, format, and repository checks

**Files:**
- No intended source changes; modify only if a check finds a real issue.

- [ ] **Step 1: Validate every Skill package**

Run the validator for both Skill directories and record exit codes.

- [ ] **Step 2: Scan the complete tracked candidate set for private information**

Search for personal names, company terms, internal URLs, absolute local paths, credentials, model deployment identifiers, email addresses, and proprietary project terms. Review every match manually so generic documentation examples are not mistaken for leaks.

- [ ] **Step 3: Check repository layout and links**

Confirm each Skill has `SKILL.md`, all references resolve one level from that file, no placeholder files remain, and the README describes only public behavior.

- [ ] **Step 4: Inspect the final diff and status**

```powershell
git status --short
git diff --check HEAD~1..HEAD
git log --oneline --decorate -10
```

- [ ] **Step 5: Run a clean-tree readback**

Read the final `README.md`, both `SKILL.md` files, and all referenced files from disk after the last edits. Confirm the published instructions are internally consistent.

## Task 7: Push the initialized repository

**Files:**
- Git metadata only.

- [ ] **Step 1: Configure the repository if still uninitialized**

```powershell
git init
git branch -M main
git remote add origin <user-provided GitHub repository URL>
```

If a remote already exists, verify it matches exactly before changing anything.

- [ ] **Step 2: Stage only intended public files**

```powershell
git add .
git status --short
```

Stop if local/private files appear in the staged set.

- [ ] **Step 3: Commit the complete first release**

```powershell
git commit -m "feat: initialize agent workflow skills collection"
```

- [ ] **Step 4: Verify the final commit content**

```powershell
git show --stat --oneline HEAD
git show --format= --name-only HEAD
```

- [ ] **Step 5: Push with upstream tracking**

```powershell
git push -u origin main
```

- [ ] **Step 6: Verify the remote branch**

```powershell
git status --short --branch
git ls-remote --heads origin main
```

Expected: local `main` tracks `origin/main`, and the remote head resolves to the pushed commit.
