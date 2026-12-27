# Skills quick reference

Use this page to choose a skill, open its instructions, and copy an invocation. The catalog contains 40 skills, including Matt Pocock's adapted workflows and the self-contained `ultimate-ui-frontend` UI/UX knowledge base. Each link below opens its complete entrypoint.

## Find and invoke a skill

- In a project with the skills installed, use `/skills` to browse or type `$` and the skill name. Start a new chat if a newly installed skill is not visible.
- Preview the published collection with `npx skills add BIN0806/agent-skills --list`.
- Install only what you need, for example `npx skills add BIN0806/agent-skills -a codex --skill vision`.
- For filesystem access, category installs keep the tree under `.agents/skills/`. Flat installs use `.agents/skills/<name>/SKILL.md` in a project or `~/.agents/skills/<name>/SKILL.md` globally.
- Read this index first; load the chosen `SKILL.md` and any linked references only when needed.

[Learning](#learning) · [Product development](#product-development) · [Interview preparation](#interview-preparation) · [Research and documentation](#research-and-documentation) · [Shared memberships](skills/)

## Learning

### Lessons

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [learn](skills/learning/lessons/learn/SKILL.md) | Resume a course and check independent mastery. | `$learn Resume my Rust practice.` |
| [teach-topic](skills/learning/lessons/teach-topic/SKILL.md) | Teach through practical exercises, feedback and retrieval. | `$teach-topic Help me practice Vim motions using this course.` |

### Practice

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [scaffold-exercises](skills/learning/practice/scaffold-exercises/SKILL.md) | Create exercises, solutions and explanations in a course's existing layout. | `$scaffold-exercises Add a practice exercise for macros.` |

## Product development

### Requirements

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [clarify-requirements](skills/product-development/requirements/clarify-requirements/SKILL.md) | Resolve design choices through questions or draft a stakeholder questionnaire. | `$clarify-requirements Stress-test this feature idea.` |
| [interrogate](skills/product-development/requirements/interrogate/SKILL.md) | Resolve decision-changing prompt ambiguities. | `$interrogate Find missing constraints in this prompt.` |
| [vision](skills/product-development/requirements/vision/SKILL.md) | Draft and stress-test project direction from history. | `$vision Create and stress-test this project’s vision.` |

### Architecture

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [blast-radius](skills/product-development/architecture/blast-radius/SKILL.md) | Find callers and state affected by a structural edit. | `$blast-radius What would this signature change affect?` |
| [design-change](skills/product-development/architecture/design-change/SKILL.md) | Choose boundaries and sequence a migration. | `$design-change Plan this API migration.` |
| [model-domain](skills/product-development/architecture/model-domain/SKILL.md) | Clarify domain terms and record consequential decisions. | `$model-domain Resolve the different meanings of account in this project.` |
| [prototype-design](skills/product-development/architecture/prototype-design/SKILL.md) | Answer one UI or logic question with a runnable demo. | `$prototype-design Let me compare these two state models interactively.` |

### Planning

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [parallel-work](skills/product-development/planning/parallel-work/SKILL.md) | Plan independent workers when delegation is authorized. | `$parallel-work Propose independent subtasks; wait for delegation approval.` |
| [plan-delivery](skills/product-development/planning/plan-delivery/SKILL.md) | Write a spec, dependency-aware tickets or a decision map. | `$plan-delivery Turn our agreed feature into small verifiable tickets.` |
| [plan-project](skills/product-development/planning/plan-project/SKILL.md) | Turn an idea into scope, decisions and acceptance tests. | `$plan-project Plan a local SQL validator.` |
| [task-handoff](skills/product-development/planning/task-handoff/SKILL.md) | Capture decisions, progress, and the next action. | `$task-handoff Summarize what is ready and what remains.` |

### Frontend

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [design](skills/product-development/frontend/design/SKILL.md) | Start a new UI and choose between rendered directions before implementation. | `$design Create a dashboard for exploring market liquidity. Show three options.` |
| [redesign](skills/product-development/frontend/redesign/SKILL.md) | Audit and refresh a working UI while protecting its behavior. | `$redesign Make this order form easier to scan. Preserve shortcuts and validation.` |

Both use [ultimate-ui-frontend](https://github.com/BIN0806/ultimate-ui-frontend). Ask for a mix like “B's layout with C's typography and a denser table.” Use `design-change` for software architecture and `prototype-design` to test a single interaction.

### UI/UX

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [ultimate-ui-frontend](skills/product-development/ui-ux/ultimate-ui-frontend/SKILL.md) | Self-contained UI/UX knowledge kit covering visual aesthetics, 22 surface textures, UX laws, motion, tokens, and anti-AI-slop checks. | `$ultimate-ui-frontend Select an aesthetic, surface texture, and QA criteria for this dashboard.` |

### Implementation

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [build](skills/product-development/implementation/build/SKILL.md) | Implement, test and review a feature. | `$build Implement the first milestone and check the edge cases.` |
| [lean-change](skills/product-development/implementation/lean-change/SKILL.md) | Make the smallest complete change. | `$lean-change Fix this bug with the smallest correct diff.` |
| [typescript-boundaries](skills/product-development/implementation/typescript-boundaries/SKILL.md) | Validate external data and model distinct states. | `$typescript-boundaries Review this API input boundary.` |
| [unslop](skills/product-development/implementation/unslop/SKILL.md) | Remove redundant code narration and wrappers. | `$unslop Polish this diff while preserving behavior.` |

### Debugging

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [diagnose-bug](skills/product-development/debugging/diagnose-bug/SKILL.md) | Investigate a hard application bug with a reproducible feedback loop. | `$diagnose-bug Find why this request intermittently saves twice.` |
| [systematic-debugging](skills/product-development/debugging/systematic-debugging/SKILL.md) | Reproduce a wrong answer or timeout and fix its cause. | `$systematic-debugging Diagnose this failing test.` |
| [trace-code](skills/product-development/debugging/trace-code/SKILL.md) | Explain behavior and history from repository evidence. | `$trace-code Explain how this code path works.` |

### Performance

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [benchmark-performance](skills/product-development/performance/benchmark-performance/SKILL.md) | Measure a fair baseline and isolate a bottleneck. | `$benchmark-performance Verify this speedup claim.` |

### Verification

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [formal-verification](skills/product-development/verification/formal-verification/SKILL.md) | Model a risky invariant or concurrency property. | `$formal-verification Check these state transitions.` |
| [verification-before-completion](skills/product-development/verification/verification-before-completion/SKILL.md) | Check relevant tests and edge cases before claiming success. | `$verification-before-completion Verify this implementation.` |
| [verify-behavior](skills/product-development/verification/verify-behavior/SKILL.md) | Prove observable behavior with focused checks. | `$verify-behavior Reproduce the bug and verify the fix.` |

### Code review

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [review-change](skills/product-development/code-review/review-change/SKILL.md) | Find concrete regressions and blast radius. | `$review-change Review the current diff.` |
| [triage-issue](skills/product-development/code-review/triage-issue/SKILL.md) | Reproduce and classify a supplied bug report. | `$triage-issue Investigate this bug report locally.` |

### Pull requests

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [prepare-pr](skills/product-development/pull-requests/prepare-pr/SKILL.md) | Explain a diff with behavior evidence and rollout risks. | `$prepare-pr Draft the PR description for this branch.` |

### Workflow

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [configure-project-checks](skills/product-development/workflow/configure-project-checks/SKILL.md) | Repair or add requested hooks and project checks. | `$configure-project-checks Wire our existing formatter into a pre-commit hook.` |
| [improve-workflow](skills/product-development/workflow/improve-workflow/SKILL.md) | Turn repeated friction into a scoped improvement. | `$improve-workflow Make this repeated step easier.` |
| [no-mistakes-delivery](skills/product-development/workflow/no-mistakes-delivery/SKILL.md) | Use a separately installed, configured No Mistakes gate. | `$no-mistakes-delivery Inspect the current gate and report the next action.` |
| [shortcut-ledger](skills/product-development/workflow/shortcut-ledger/SKILL.md) | Inspect deliberate shortcuts and upgrade triggers. | `$shortcut-ledger Inventory shortcuts in this repo.` |

## Interview preparation

### Solutions

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [interview-copilot](skills/interview-preparation/solutions/interview-copilot/SKILL.md) | Start with approach, complexity, invariant, and edge cases. | `$interview-copilot Plan this problem; code only when requested.` |
| [ponytail](skills/interview-preparation/solutions/ponytail/SKILL.md) | Keep interview implementations direct and small. | `$ponytail Implement this using standard library tools.` |

### Walkthrough

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [how](skills/interview-preparation/walkthrough/how/SKILL.md) | Trace an unfamiliar multi-file flow. | `$how Explain this request path before changing it.` |

## Research and documentation

### Documentation

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [write-technical-docs](skills/research-and-documentation/documentation/write-technical-docs/SKILL.md) | Write practical technical guides and explanations. | `$write-technical-docs Write a setup guide for this project.` |

### Research

| Skill | When to use it | Example prompt |
| --- | --- | --- |
| [research-topic](skills/research-and-documentation/research/research-topic/SKILL.md) | Investigate a question using primary sources. | `$research-topic Check which API behavior this version supports and cite the source.` |

## Common sequences

| Task | Skills |
| --- | --- |
| Interview practice | `interview-copilot` → `interrogate` → `ponytail` → `verification-before-completion` |
| Existing repository change | `trace-code` → `design-change` when needed → `lean-change` → `review-change` → `verify-behavior` |
| Idea to implementation | `clarify-requirements` → `plan-delivery` when needed → `lean-change` → `verify-behavior` → `review-change` → `prepare-pr` |
| New frontend or visual redesign | `design` or `redesign` (backed by `ultimate-ui-frontend`) → `verify-behavior` → `review-change` |
| Project direction | `vision`, then apply the approved vision during later design work |
| Wrong answer or timeout | `systematic-debugging` → `verify-behavior` |
| Difficult application bug | `diagnose-bug` → `verify-behavior` → `review-change` |
| Create learning material | `teach-topic` for the learning goal, then `scaffold-exercises` when exercises are requested |
| Ready to deliver | `review-change` → `verify-behavior` → `no-mistakes-delivery` in a configured gate project |

## Global companion skills

These companions are installed separately and are not bundled by this catalog’s installer. Availability depends on the machine.

| Skill | Purpose | Invoke / find |
| --- | --- | --- |
| tutor | Short explicit alias for Jane Street Socratic tutoring | `$tutor Teach me dynamic programming.` · `~/.agents/skills/tutor/SKILL.md` |
| [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) | Diagnostic questions, progress tracking, and spaced review | `$socratic-tutor Quiz me on graphs.` · `~/.agents/skills/socratic-tutor/SKILL.md` |
| [skill-inspector](https://github.com/NVIDIA/SkillSpector/tree/main/skills/skill-inspector) | Static security scan plus source review | `$skill-inspector Review this skill: <path or URL>` · `~/.agents/skills/skill-inspector/SKILL.md` |
| [no-mistakes](https://github.com/kunchenguid/no-mistakes) | Full delivery gate; requires its CLI and project setup | `$no-mistakes` · `~/.agents/skills/no-mistakes/SKILL.md` |

Use the short alias `tutor` or `socratic-tutor` for a teaching session. Use `save state` before leaving, then paste that state into a later tutoring chat.

## Important distinctions

- `ponytail` is the compact interview helper in this catalog; `lean-change` is the broader implementation skill.
- `how` is the compact interview walkthrough; `trace-code` also covers historical rationale and regressions.
- `interrogate` focuses on a problem's missing constraints. `clarify-requirements` supports a broader requirements interview or stakeholder questionnaire.
- `systematic-debugging` stays concise for interview solutions. `diagnose-bug` adds minimization, hypotheses and instrumentation for hard application failures.
- `teach-topic` is bundled here for practical lessons and learning workspaces. The separately installed `socratic-tutor` adds its own structured tutoring workflow.
- `no-mistakes-delivery` is a portable adapter. The full `no-mistakes` CLI is a separate tool and may publish branches or PRs when authorized.
- Vision’s direct board runtime is pinned at `lavish-axi@0.1.98`; its transitive dependencies are not audited by this catalog. See the [security review](docs/security-review.md).
- Matt's original skill names, tracker setup and beta workflows are mapped to their curated counterparts or upstream status in [sources.json](sources.json). See the [workflow guide](README.md#matt-pocock-workflows).

## Give another agent context

```text
Read SKILLS.md to find relevant skills. Read the selected skills/<collection>/<branch>/<name>/SKILL.md before working, and load references only when needed. Follow the task’s scope and the repository’s instructions. Explain which skill you selected when that helps me follow the work.
```

For an agent without repository access, attach the selected SKILL.md and its required assets or references. Merely mentioning a filename does not provide its contents.
