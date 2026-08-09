---
name: bootstrapping-project-instructions
description: Use when a project is first opened or initialized and no applicable project instruction file exists, or when the user asks to create or refresh project instructions.
---

# Bootstrapping Project Instructions

Create one short, framework-appropriate project instruction file when the project has no applicable instructions. Keep it general, readable, and proportional to the project.

## Choose the file

1. Inspect the project root and applicable parent directories for `AGENTS.md`, `AGENT.md`, `CLAUDE.md`, and `QWEN.md`.
2. If an applicable file exists, read it and do not create a duplicate or silently merge conflicting files.
3. If none exists, create one file at the project root:
   - Codex: `AGENTS.md`
   - Claude Code: `CLAUDE.md`
   - Qwen Code: `QWEN.md`; use `AGENTS.md` when a shared file is preferred
   - Unknown runtime: `AGENTS.md`
4. Treat `AGENT.md` as an existing compatibility file, not the default new filename. If the runtime or project root is unclear, state the assumption before creating anything.

Do not create a file for a read-only or temporary task when the user has not authorized project-file changes. Do not modify parent, global, or user-level instruction files as part of project bootstrap.

## Default contents

Use this concise English baseline, then add project-specific rules only when they are confirmed and stable:

```markdown
# Guidelines

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## Think Before Coding

- State important assumptions and surface tradeoffs.
- Ask only questions whose answers can change the plan.
- Prefer a simpler sufficient approach; do not silently choose between materially different interpretations.

## Simplicity First

- Make the smallest change that solves the request.
- Do not add speculative features, abstractions, or configuration.
- Prefer a small, verifiable experiment before a large implementation.

## Surgical Changes

- Inspect relevant files before editing and preserve unrelated user changes.
- Match the existing style; do not refactor adjacent code without a reason tied to the task.
- Remove only orphans created by the current change.

## Goal-Driven Execution

- Define an observable success check before implementation.
- Verify the actual result and report evidence, limitations, and next actions.

## Stable Files and Public Documents

- Treat README files, prompts, configuration, and tracked guidance as durable interfaces, not logs of the current session.
- Describe only the current tracked repository structure and stable behavior. Do not infer public files from conversation history, ignored directories, local notes, or superseded plans.
- Keep commit summaries, agent reasoning, review commentary, temporary exclusions, and explanations of the current edit outside target documents.
- When the user excludes an asset, omit it from public trees and package lists; enforce the boundary through file selection and ignore rules.
- Before completion, inspect the changed-file list and full diff and remove every unrequested file, section, sentence, or directory entry.

## Skills and Rules

- Do not invoke an optional project Skill only to import its procedure unless the user names it or the active workflow explicitly routes to it.
- Follow higher-priority Agent instructions and the user's direct request.
- Write general, reusable rules; do not add narrow examples or counterexamples merely to patch one failure.
- Rewrite a changed rule directly. Do not preserve obsolete rules through deprecated, previous-version, or compatibility notes.
- Apply process in proportion to task complexity; do not turn every task into a ceremony.
```

If an existing instruction file must be refreshed, rewrite the current rule in place after user confirmation. Do not append a second rule to cancel the first one. Keep private context, credentials, internal URLs, and temporary project notes out of public instruction files.
