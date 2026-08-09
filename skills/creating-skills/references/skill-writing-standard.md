# Skill writing standard

This is a compact standard for portable Agent Skills.

## Metadata

```yaml
---
name: lowercase-hyphenated-name
description: Use when [specific observable trigger and context].
---
```

`name` should be short, verb-led when possible, and use only lowercase letters, numbers, and hyphens. `description` is the discovery surface: include concrete symptoms, task types, tools, and synonyms. Keep it about when to use the Skill; put the workflow in the body.

## Body

Keep the main file concise. Include:

1. a one- or two-sentence overview;
2. a clear entry boundary and non-use case;
3. the minimum workflow;
4. output shape or acceptance contract;
5. common mistakes only when observed;
6. direct links to conditional references.

Use imperative language and consistent terms. Match freedom to fragility:

- high freedom for context-dependent judgment;
- medium freedom for preferred patterns with parameters;
- low freedom for fragile sequences where consistency matters.

## Progressive disclosure

Keep detailed API notes, schemas, examples, and variant-specific material in one-level `references/` files. Keep long references focused and give them a table of contents. Add scripts only for deterministic, repeated work. Add assets only for files that are used in generated output.

## Behavior testing

Use a RED/GREEN/REFACTOR loop:

1. Create a pressure scenario before writing guidance.
2. Run a fresh-context baseline without the Skill and record the failure.
3. Write the smallest guidance that addresses that failure.
4. Re-run the same scenario with the Skill.
5. Test paraphrases and unrelated requests.
6. Patch only observed gaps and re-test.

Use the runtime's package validator when available. When no Skill runtime or plugin validator is available, run the repository's portable validator (`python scripts/validate_skills.py` from the repository root) and perform the scenario checks manually in a fresh context.

The baseline is a hard gate: a completed Skill body, frontmatter block, or saveable guidance code block must not be authored before the failure is observed. An immediate user request may produce a test plan or package boundary, but not a finished Skill body before RED.

For discipline Skills, include time, authority, sunk-cost, or exhaustion pressure in at least three scenarios. For shaping or reference Skills, test output shape, retrieval, and missing-information cases instead.

## Privacy and portability

Public Skills contain generalized rules, not personal profiles or company facts. Put local context in ignored local files. Use relative references. Avoid runtime-specific commands unless the Skill explicitly targets that runtime. Prefer the required `name` and `description` fields for cross-agent compatibility.

## Acceptance checklist

- Trigger description matches real requests and does not summarize the workflow.
- Main file is concise and complete enough to act on.
- References are directly linked and one level deep.
- The baseline scenario failed before the guidance existed.
- The same scenario improves with the guidance.
- Unrelated prompts do not trigger it unnecessarily.
- Privacy scan is clean.
- Package validation passes.
- Public package lists and directory trees match the current tracked repository.
- No session-specific, commit-specific, or agent-explanatory text was added to durable guidance.
- Every new rule is generalized and useful beyond the observed incident.
