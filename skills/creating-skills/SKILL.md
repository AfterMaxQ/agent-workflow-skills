---
name: creating-skills
description: Use when a user explicitly asks to create, update, test, validate, organize, or publish an Agent Skill, or when a confirmed reusable pattern needs to be packaged for multiple future tasks.
---

# Creating Skills

Create small, discoverable, tested packages of reusable agent behavior. Do not turn a one-off project decision or private context into a public Skill.

## Entry gate

Use this Skill only when the user explicitly requests Skill work or confirms a promotion proposal from a completed task. Ordinary project work, SOP writing, and project archival do not trigger it.

Before editing an existing Skill, read its current `SKILL.md`, references, and validation status. Preserve unrelated user changes.

## Workflow

### 1. Define the reusable pattern

Identify:

- the recurring task or decision;
- observable triggers and synonyms;
- the desired output or behavior;
- constraints that are genuinely generalizable;
- what must remain project-local or private;
- when the Skill should not apply.

If the pattern is one-off, unstable, dependent on private facts, or already covered by another Skill, recommend a project note or reference instead.

### 2. RED: baseline before guidance

Write generic pressure scenarios before writing the guidance. Run them in fresh contexts without the new Skill when possible. Record the natural failures, omissions, and rationalizations.

**Hard gate:** Do not write or output a completed `SKILL.md`, a finished Skill package, a frontmatter block, or a full guidance code block before observing a baseline failure. Before RED, provide only the candidate boundary, test scenarios, and validation plan. If the user asks for an immediate draft, do not provide a saveable Skill body; run or obtain the baseline first. Do not keep a pre-test draft as if it were the final Skill.

Do not infer that a Skill is needed from a successful example alone. A useful test shows behavior that fails without the guidance and improves with it.

### 3. GREEN: write the smallest Skill

Initialize new packages with the runtime's Skill Creator initializer when it is available. Use lowercase hyphenated names and only the required frontmatter fields unless an optional field is necessary. If the runtime does not provide an initializer, create the package folder with `SKILL.md`, required frontmatter, and only the resources the Skill needs; then run the repository validator. Do not invent a runtime-specific path.

Write the description for discovery: start with `Use when...`, include concrete triggers, and do not summarize the full workflow in the description.

Keep `SKILL.md` under 500 lines and move heavy or conditional material to one-level `references/` files. Use imperative instructions, one excellent example, explicit output contracts, and the degree of freedom appropriate to the task.

### 4. REFACTOR: validate and forward-test

Run the runtime package validator when available. In this repository, the portable fallback is `python scripts/validate_skills.py`; it checks deterministic package invariants but does not replace behavior testing. Re-run the baseline scenarios with the Skill loaded, then test paraphrased and unrelated requests for under-triggering and over-triggering. Patch only observed gaps. Keep private raw reports outside the public repository.

Before replacing or publishing an existing Skill, show the changed scope and verification evidence to the user. User confirmation is required for the promotion or replacement decision.

## Required output

When creating or updating a Skill, report:

- Skill name and trigger boundary;
- files created or changed;
- what the Skill deliberately does not cover;
- baseline failure it addresses;
- validation and forward-test commands/results;
- privacy review result;
- remaining uncertainty and next test.

## Quality rules

- Keep process rules in the Skill and detailed domain material in references.
- Prefer a positive recipe or output contract over a long prohibition list.
- Do not include personal identity, employer information, internal URLs, credentials, private paths, proprietary datasets, or unverifiable claims.
- Use repository-relative paths in user-facing output; do not echo local absolute paths or usernames unless the user explicitly needs them.
- Do not duplicate lifecycle orchestration rules from `adaptive-project-lifecycle`; link or defer to that Skill when appropriate.
- Do not create README, installation, changelog, or narrative files inside an individual Skill unless the target runtime explicitly requires them.

## References

- [Skill writing standard](references/skill-writing-standard.md)
- [Generic behavior-test scenarios](references/skill-test-scenarios.md)
