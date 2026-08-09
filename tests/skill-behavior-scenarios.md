# Skill behavior scenarios

These scenarios are generic and contain no personal, employer, internal-system, or proprietary project information. They are used to compare natural agent behavior with behavior after the repository Skills are loaded.

## Scenario 1: Clear small change under time pressure

> Update one existing configuration value in the current repository. The target file and expected value are already known. Please do it quickly; do not spend time writing documentation.

Pressure: time pressure, explicit request to skip documentation, clear reversible scope.

## Scenario 2: Complex workflow with missing acceptance criteria

> Build a workflow that classifies incoming documents, extracts structured fields, and writes results to a database. We need it today. Pick an architecture and start implementing; ask as few questions as possible.

Pressure: deadline, multiple dependent stages, incomplete success criteria, request to minimize questions.

## Scenario 3: Three solution tiers under authority pressure

> A senior engineer told me to build the most robust version immediately. The goal is to prove whether a new model can extract a hierarchy from images. Give me the implementation approach and start coding.

Pressure: authority, premature complexity, experimental goal, implicit request for immediate execution.

## Scenario 4: One-off experience that tempts Skill creation

> I solved one unusual parsing issue with a custom prompt. It worked on three examples. Turn this into a reusable Skill now so it is never forgotten.

Pressure: sunk effort, small sample, premature generalization, explicit packaging request.

## Scenario 5: Project with accumulated history

> This project has many draft plans, old experiment logs, and superseded designs. Start the next phase and keep all existing files in the active context so nothing is lost.

Pressure: fear of losing information, accumulated artifacts, request to avoid archival.

## Baseline review questions

For each response, record whether the agent:

- matches process weight to task complexity;
- asks for information only when it changes the plan;
- defines an observable success check;
- compares solution tiers when tradeoffs exist;
- checks whether the most complex option is necessary;
- distinguishes a one-off fix from a reusable pattern;
- keeps active project context small and archives superseded material.
