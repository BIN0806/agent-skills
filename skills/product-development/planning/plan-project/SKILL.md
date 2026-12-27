---
name: plan-project
description: Turn a project idea or substantial change into an actionable plan with explicit scope, design decisions, acceptance tests and a first milestone. Use for planning before implementation.
---

# Plan a project

1. Read the project instructions, current behavior, open decisions and any approved vision. Restate the user's outcome in one sentence. Reuse settled decisions.
2. Use `clarify-requirements` to question assumptions that change scope, risk or acceptance. Resolve what you can from the repository. Mark remaining assumptions explicitly.
3. For architectural choices, compare the smallest feasible options on the same criteria. Use `design-change` for interfaces, `model-domain` for conflicting terms or `prototype-design` for a requested experiment.
4. Use `plan-delivery` to outline independently testable milestones. Include scope, exclusions, constraints, acceptance examples, actual dependencies and risks. Put the smallest end-to-end outcome first. Identify what would invalidate the design.
5. For a persistent plan, update the project's existing plan or use `PLAN.md` if needed. End with a concrete first task and how to verify it. A request for a plan alone stops here. Keep issues, publication and implementation within the user's request.
