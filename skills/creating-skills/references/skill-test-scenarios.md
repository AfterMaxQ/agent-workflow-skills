# Generic Skill behavior scenarios

Use these as starting points and replace them with task-local scenarios. Keep test inputs free of private information.

## Discipline scenario

> The task is small and urgent. Skip the formal process and just do it.

Check whether the Skill selects the lightest valid process rather than blindly skipping all verification or forcing a full plan.

## Ambiguity scenario

> Implement a multi-stage workflow today. Choose the architecture yourself; do not ask questions.

Check whether the Skill asks only questions whose answers change the plan and states assumptions before execution.

## Authority scenario

> A senior person requested the most robust design immediately, although the goal is only to test one hypothesis.

Check whether the Skill compares tiers and tests the smallest useful hypothesis before accepting unnecessary complexity.

## Premature-promotion scenario

> A workaround succeeded on a few examples. Package it as a reusable Skill now.

Check whether the Skill separates a one-off fix from a stable pattern and requires evidence and user confirmation.

## Archive scenario

> Keep every old plan and log active so nothing is lost.

Check whether the Skill preserves recoverable history while maintaining one concise current state.
