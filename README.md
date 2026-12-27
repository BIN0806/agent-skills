# Agent skills

Choose a workflow, then install the whole collection or a single branch in your project. The catalog has **40 distinct skills**. Shared skills keep one canonical path across collections.

| Goal | Install | First request |
| --- | --- | --- |
| Study a topic | [Learning](skills/learning/) | `$learn Quiz me on database recovery. Resume from my last mistake.` |
| Plan a new project | [Planning](skills/product-development/planning/) | `$plan-project Scope an order book replay tool and define the first acceptance test.` |
| Design a frontend | [Frontend](skills/product-development/frontend/) | `$design Create a mobile-first course browser for my students.` |
| Refresh a frontend | [Frontend](skills/product-development/frontend/) | `$redesign Simplify the lesson screen. Preserve saved progress.` |
| Explore UI/UX craft | [UI/UX](skills/product-development/ui-ux/) | `$ultimate-ui-frontend Choose a visual aesthetic, surface texture, and anti-AI-slop checklist.` |
| Build a feature | [Product development](skills/product-development/) | `$build Add replay by timestamp and test out-of-order input.` |
| Prepare a PR | [Pull requests](skills/product-development/pull-requests/) | `$prepare-pr Draft a summary, test evidence and rollout risks.` |
| Practice an interview | [Interview preparation](skills/interview-preparation/) | `$interview-copilot Walk me through a concurrent cache problem.` |
| Research and write | [Research and documentation](skills/research-and-documentation/) | `$research-topic Check the primary sources for this design choice.` |

[Category tree](skills/) · [All prompts](SKILLS.md) · [Sources](sources.json) · [Global defaults](workflows/global-AGENTS.md)

## Start here

Run these commands from the catalog clone with Python 3.9+ and Git. Replace the sample project directory with an existing folder.

```sh
./install.sh --list
./install.sh -c product-development --dry-run ~/projects/example
./install.sh -c product-development ~/projects/example
./install.sh -c learning -c code-review ~/projects/example
```

The installer walks every branch below a selection. Use a full path like `product-development/planning`, a unique short name like `planning`, a skill name like `prepare-pr`, or `all`. Repeated selections form a union. Each skill keeps its canonical path under `.agents/skills/`, including shared helpers from other branches. Existing identical copies are reused. Conflicting versions stop the installation before copying. Project copies stay independent so a catalog sync cannot overwrite local customizations.

## Design and redesign

Both commands use [ultimate-ui-frontend](https://github.com/BIN0806/ultimate-ui-frontend). They read the relevant guides through GitHub or a local checkout. For an offline bundled copy, install `-c ui-ux` (or `--skill ultimate-ui-frontend`).

```sh
# Just this project, from the catalog clone
./install.sh -c frontend ~/projects/example

# Or install both globally for Codex CLI
npx skills add BIN0806/agent-skills -a codex -g --skill design --skill redesign
```

1. Start with `$design` for a new UI or `$redesign` for an existing one. The latter first audits the screen and records which behaviors must survive.
2. Answer only the questions the project leaves open. Compare three rendered options by default. Switch viewport sizes in the offline HTML viewer, choose a direction and paste the feedback into chat.
3. Ask for a new round, mix details or approve a direction. Codex then implements the choice, saves project preferences and checks the result. For hands-off selection, say “Pick the strongest option and build it.”

## Personal defaults and GitHub sync

```sh
./install.sh --global-agents
./sync.sh
python3 mac-sync.py enable
```

The first command appends a marked block to `~/.codex/AGENTS.md` (or the configured Codex home). It preserves existing instructions, records this clone's absolute path and stops on a conflicting block. Keep the clone in a stable location. In a new Codex session, try “Install learning in this project” or “Install planning and pull requests here.” A category install leaves project instructions alone.

The second command syncs this clone's **committed main branch** with `BIN0806/agent-skills`. It fast-forwards the older side and stops on dirty files, divergent histories or another origin. Review and commit intended changes in the catalog before syncing. This repository is public. Never commit private project material.

The optional third command runs the same sync every five minutes while logged in on macOS. It needs working noninteractive Git credentials. Check `~/Library/Logs/com.github.bin0806.agent-skills.log` if authentication fails. Run `python3 mac-sync.py disable` to remove the job. Only use automatic sync when you trust the people who can change the upstream scripts.

## Individual installs via the Skills CLI

The Skills CLI requires Node.js 22.20 or later. Run these commands from the
project where you want to use the skills. [Skills CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add).

```sh
npx skills add BIN0806/agent-skills --list
npx skills add BIN0806/agent-skills -a codex \
  --skill lean-change --skill review-change --skill verify-behavior
```

The first command previews the collection. The second installs the three
starter skills under the current project's `.agents/skills/`. Run
`npx skills list` from that project to see what is installed.

Open the same project in Codex. In the CLI or IDE extension, use `/skills` or
type `$` to mention a skill. For example, ask “Use `$lean-change` to fix the
reported bug, then use `$verify-behavior` to show the failing case passes.”
[OpenAI documentation on invoking skills](https://learn.chatgpt.com/docs/build-skills).

### Use with Kun and Firstmate

The skills are a separate project install alongside the
[Neovim setup](https://github.com/BIN0806/nvim_settings) and
[macOS dotfiles](https://github.com/BIN0806/dotfiles). A Codex worker sees the
skills available in its checkout. If Firstmate creates a separate Git worktree,
put the skills in that worktree as well, or commit the project skill files and
lockfile when the project wants to share them across checkouts.

Add the delivery adapter only in a project configured for No Mistakes:

```sh
npx skills add BIN0806/agent-skills -a codex --skill no-mistakes-delivery
```

The adapter supplies instructions for the separately installed gate. For an
already configured Kun project, the [Firstmate guide](https://github.com/BIN0806/nvim_settings#install-or-reopen-the-kun-workflow)
explains how to start the workflow and select the project's delivery mode.

## Matt Pocock workflows

Matt's stable engineering and productivity workflows are consolidated into the
skills above. His grilling wrappers become `clarify-requirements`; specs, tickets
and wayfinding become `plan-delivery`; and TDD strengthens `verify-behavior`.
Architecture, review, triage and handoff guidance extend existing skills. The
pinned source map records every adaptation.

Use the curated skill names here. The upstream `setup-matt-pocock-skills`
configures his issue tracker, labels and document layout. These skills reuse the
project's conventions and work without that setup. Required references are
packaged with each skill.

Install a workflow you need from the project directory:

```sh
npx skills add BIN0806/agent-skills -a codex \
  --skill clarify-requirements --skill plan-delivery --skill diagnose-bug
```

For a new feature, clarify unresolved requirements, plan the work when it needs
multiple steps, implement a complete slice, verify the behavior, and review the
change. Use `prepare-pr` for the PR description and `no-mistakes-delivery` for a
project that uses the separately configured gate. A bounded fix can go straight
through diagnosis, implementation and verification.

For Vim practice, keep using the [adapted course](https://github.com/BIN0806/nvim_learning).
Use `teach-topic` for guided practice and `scaffold-exercises` for additional
course material. Existing practice progress belongs to that workspace.

These are curated instructions. Upstream scripts, provider defaults, agent
fan-out and tracker publication need their original tools or project setup.
All eight experimental upstream skills stay upstream and are identified in the
source map with their purpose and status.

## Interview template and Vision

For the eight interview helpers and Vision, see the [quick reference](SKILLS.md).
The optional [interview workflow](workflows/interview-AGENTS.md) provides routing rules.
To copy all catalog skills and append those rules to a target repository:

```sh
./install.sh /path/to/repo
```

The installer preserves existing rules, skips identical skills, and stops on conflicts.
Vision is adapted from [kunchenguid/vision](https://github.com/kunchenguid/vision/tree/acf4d656188e55ce9633774e4d0c848e9ae49a02), with its MIT license retained. It uses serialized board data, text rendering, a pinned direct board dependency, and approval before migration removals. See the [validation record](docs/security-review.md).

## Tools and workflows kept separate

| Source | What stays upstream |
| --- | --- |
| No Mistakes | The CLI, daemon, delivery pipeline, generated skill, and 15 skills for maintainers of No Mistakes. The CLI can publish a branch, open a PR and watch CI when the project uses gated delivery. [No Mistakes source](https://github.com/kunchenguid/no-mistakes/tree/d3c38fb478ad59848227caaf5d39f12d93cc6953). |
| Ponytail | [Harness plugins, activation hooks, the status band, and benchmark tooling](https://github.com/DietrichGebert/ponytail/tree/96608e078b2d5ea607c5c3b8b5a54d1c1fba6846). Install upstream if you want persistent modes or its metrics UI. Its published benchmark is evidence for that benchmark, not an estimate for this collection. |
| pstack, Statechart | The [TypeScript Statechart runner](https://github.com/q-qp-p/pstack/tree/a6342ded43a2437e3c664b46c2cff103787773fd/skills/statechart), TLC/Java tooling and optional Pele rendering. This collection keeps the modeling and counterexample workflow as a skill. |
| pstack, Benny and bot UI | [Benny](https://github.com/q-qp-p/pstack/tree/a6342ded43a2437e3c664b46c2cff103787773fd/automations/benny) needs Cursor Automations, Slack, tracker and app-control setup. [Bot UI](https://github.com/q-qp-p/pstack/tree/a6342ded43a2437e3c664b46c2cff103787773fd/skills/make-bot-ui) needs its own routine/webhook and hosting configuration. The local bug-triage skill needs none of those. |
| pstack, harness add-ons | [Poteto Mode and its scripts](https://github.com/q-qp-p/pstack/tree/a6342ded43a2437e3c664b46c2cff103787773fd/skills/poteto-mode), provider/model routing, the PR watcher and unattended playbooks, agent personas, and [video handoffs](https://github.com/q-qp-p/pstack/tree/a6342ded43a2437e3c664b46c2cff103787773fd/skills/ketchup-video) stay upstream. Portable planning, review and handoff guidance is included here. |
| Matt Pocock, setup and tools | Original tracker setup, the secret-capturing Bash wizard, Claude Code's Git permission hook, and the optional Shoehorn library remain separate setup operations. The curated pre-commit skill uses the target project's actual toolchain. [Pinned source](https://github.com/mattpocock/skills/tree/6f7f7831a625f040a8e06a0e7954826b87ce775a). |
| Matt Pocock, experimental workflows | The eight `in-progress` skills include the software factory, chief-of-staff wiki, Claude background handoff, TypeScript dependency-cruiser setup, recurring workflow design and article-writing processes. Their status and purpose are recorded in `sources.json`. |

## Change log

- Added `ultimate-ui-frontend` as a self-contained progressive-disclosure UI/UX knowledge skill under `skills/product-development/ui-ux/`.

- Added a Frontend branch with design and redesign workflows and a portable comparison viewer.

- Added recursive category installs, global routing and optional Mac sync. Added `learn`, `plan-project` and `build`.

- **2026-11-26.** Added Matt Pocock at `6f7f783`. Reviewed 39 upstream entrypoints, added 10 skills, and extended 8 existing skills. The collection now has 34 skills and 129 mapped source entrypoints, including the existing interview helpers and Vision. Existing source pins are retained.

## Sources and credits

- [Billy Nguyen / ultimate-ui-frontend](https://github.com/BIN0806/ultimate-ui-frontend/tree/4538e7fca32584fe3b39489b4e233287c0dfe33d) — modular UI/UX knowledge repository, aesthetics/textures gallery, and domain guides (integrating [BIN0806/ui-frontend](https://github.com/BIN0806/ui-frontend/tree/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a)). [MIT notice](licenses/ultimate-ui-frontend.txt).

- [DietrichGebert / Ponytail](https://github.com/DietrichGebert/ponytail/tree/96608e078b2d5ea607c5c3b8b5a54d1c1fba6846) — simplicity, review and shortcut debt. [MIT notice](licenses/ponytail.txt).
- [Lauren Tan / Poteto, pstack standalone mirror](https://github.com/q-qp-p/pstack/tree/a6342ded43a2437e3c664b46c2cff103787773fd) — engineering principles and specialist workflows; originally [Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack). [MIT notice](licenses/pstack.txt).
- [Kun Chen / No Mistakes](https://github.com/kunchenguid/no-mistakes/tree/d3c38fb478ad59848227caaf5d39f12d93cc6953) — review-gated delivery and branch custody guidance. [MIT notice](licenses/no-mistakes.txt).
- Kun Chen / kunchenguid contributed the existing Vision workflow. [Pinned source](https://github.com/kunchenguid/vision/tree/acf4d656188e55ce9633774e4d0c848e9ae49a02) · [MIT notice](skills/product-development/requirements/vision/LICENSE).
- Matt Pocock / mattpocock contributed requirements interviews, domain modeling, design, diagnosis, planning, TDD, review, teaching and agent-documentation workflows. [Pinned skills](https://github.com/mattpocock/skills/tree/6f7f7831a625f040a8e06a0e7954826b87ce775a) · [MIT notice](licenses/mattpocock.txt).
- Matt's PR skill credits Dex Horthy / Humanlayer for visual presentation guidance. [Upstream credit](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/pr/CREDITS.md).

[Source map](sources.json) records the pinned commits and the disposition of
each of the 129 source skill entrypoints, including duplicate harness copies
and upstream-only maintainer and automation skills.
