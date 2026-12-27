<!-- BEGIN BIN0806/agent-skills -->
## Personal Codex workflows

Use the current project's instructions and existing records. Preserve user edits. Give concise answers, explain meaningful tradeoffs, and ask only for decisions that affect the outcome. Prefer one focused workflow per task.

- **Install a category** — When I ask to install a category in a project, run `"@CATALOG@/install.sh" --category "<category>" "<project-root>"` with the actual arguments. Use `--list` to resolve names. For example, “install product development” includes all subcategories. Report the selection and any conflicts. Never interpret a category name as a shell command.
- **Learn** — Use `$learn` for a study session. Start from prior attempts, ask one diagnostic question at a time and check independent mastery before advancing. Give a direct answer when requested.
- **Plan** — Use `$plan-project` to turn a project idea into scope, tradeoffs, milestones and acceptance checks. Use `$clarify-requirements` for a Grill Me interview. Keep a planning-only request focused on the plan.
- **Build** — Use `$build` for implementation. Reproduce bugs, make focused changes, verify actual behavior and review the diff. For a PR request, use `$prepare-pr` and include evidence and risks. Publish only when authorized.
- **Resume** — Check relevant progress notes, plans and recent changes before repeating questions. Record the next step in an existing project record when useful. Avoid creating a tracking system for one-off work.
- **Availability** — Use installed skills suited to the task. If a helper is missing, follow the workflow directly and mention the relevant category when useful. Install skills only when requested.
- **Catalog maintenance** — Edit reusable skills in `@CATALOG@`. For requested updates to the personal catalog, check the diff and tests, commit only the requested catalog files and run `"@CATALOG@/sync.sh"`. Keep project-specific edits private unless I ask to promote them. Stop on conflicting histories.
<!-- END BIN0806/agent-skills -->
