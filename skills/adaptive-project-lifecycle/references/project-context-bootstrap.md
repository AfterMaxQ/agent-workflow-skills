# First-use project context bootstrap

Run this only when the project has no current context, the user asks for a refresh, or the workspace has materially changed.

## Inspect

Read only the minimum relevant surface:

1. Workspace instructions and project documentation.
2. Root and major subdirectories.
3. Manifests, configuration, entry points, scripts, and tests.
4. Relevant examples or sample data.
5. Version-control status and recent history when available.

Do not scan every large dataset, image, generated file, log, or dependency cache by default. First find indexes, manifests, samples, and processing entry points.

## Write current context

Create or update the local project context only when it adds value. Keep it short:

```markdown
# Project context

## Goal and current phase
## Scope and non-goals
## Structure and entry points
## Tools and constraints
## Current status and next action
## Open questions
## Sources and confidence
## Last refreshed
```

For each important statement, label it as:

- user-provided;
- observed in project files;
- inferred;
- unknown or needing confirmation.

Never turn an inference into a fact. If the user statement conflicts with a file, list the conflict and ask only when it changes the plan.

## Refresh

Update the current context in place after a meaningful project change. Archive a prior snapshot only when it records a material phase change. Do not create a new context file for every session.

If the workspace is empty or not a repository, state what was not found and use the user's current description as the initial source.
