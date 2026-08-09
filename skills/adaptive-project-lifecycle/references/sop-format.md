# SOP and project document formats

Use the smallest format that makes the work repeatable and verifiable.

## Short task format

```markdown
# Task

## Goal
## Selected approach
## Steps
- [ ] Action -> expected output -> check
## Acceptance check
## Result and evidence
```

## Project design format

```markdown
# Project or change name

## Background
## Goal and non-goals
## Constraints and assumptions
## Complexity and mode
## Options
### Minimum experiment
### Balanced
### Complex
## Selected approach and reason
## First-principles check
## Acceptance scenarios
## Risks and rollback
## Open questions
```

## SOP step format

```markdown
### Step N: Action name

- Purpose:
- Input:
- Action:
- Output:
- Verification:
- If it fails:
- Done when:
```

Write steps as actions. Every step must have a concrete output and a check. Add a branch only when an observable condition changes the next action.

## Verification format

```markdown
## Acceptance result
- Status: pass / partial / fail
- Evidence:
- Known limitations:
- Remaining work:
```

Do not call a task complete because the plan or code exists. Point to observable evidence.
