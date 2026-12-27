---
name: build
description: Implement a scoped feature or fix end to end, test the requested behavior, and review the result. Use for execution of a concrete request or an approved plan.
---

# Build and verify

1. Read the project's instructions, relevant plan and working tree. Identify the requested outcome, existing user edits, and the smallest testable slice. Resolve material ambiguity before changing behavior.
2. Trace the affected path. Reproduce a reported bug before fixing it when feasible. Use `diagnose-bug` for a difficult failure and `lean-change` for a focused implementation. Preserve unrelated work.
3. Use `verify-behavior` to check acceptance examples and boundary cases. Run the relevant tests and project checks. When possible, demonstrate that a regression check fails before and passes after the fix.
4. Use `review-change` to inspect the final diff for regressions and missing cases. Correct issues and rerun affected checks. Continue through all requested slices.
5. Summarize the behavior change, actual verification and remaining gaps. Update an existing task record when useful. Use `prepare-pr` for requested PR material. Only publish or deploy when authorized.
