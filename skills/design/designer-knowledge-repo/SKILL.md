---
name: designer-knowledge-repo
description: >-
  Load at the start and end of every design job (UI, logo, brand, ads, app
  screens): query the designer-knowledge repo's Graphify graph for relevant
  principles and past project decisions first, then commit new learnings and
  skill changes back to it.
---
# Designer knowledge repo loop

The designer knowledge repo is the source of truth for design principles, project decisions and copies of the design skills.

- **Repo:** `TalesAugusto1/grok-designer-persona`, branch `main` (also cloned as `designer-knowledge` in some agent boxes).
- **Local roots (pick the one that exists):** `G:\Coding\Tales\grok-designer-persona`, or `/workspace/repos/TalesAugusto1/designer-knowledge`.
- Main is protected; the owner allowed admin-bypass direct pushes for agent updates.

## Before drawing (with rian-dutra-design, emil-design-eng, design-anti-slop-and-craft)
1. `cd` to the local root above and run `git pull --ff-only`.
2. Run `graphify query "<topic of the job>" --budget 800` from that root, using 2–3 queries such as the screen type, motion, color, or the project name. Prefer `--seed principles/` or `--seed projects/<project>/` when a word is ambiguous.
3. Read only the matching sections with `graphify section "<ID or heading>"`. Open `projects/<project>/` notes (especially `owner-feedback.md`) for past decisions and product facts.
4. Apply the rules you found. Cite rule IDs (for example `UI-28`, `MOT-7`) in specs and notes when they drove a decision.

## After the job, or after owner feedback
1. Record durable decisions and owner feedback (likes, dislikes, rejected directions) in `projects/<project>/`. If feedback states a reusable craft rule, promote it into `principles/` with a source and a new ID in the same session ([PRO-20](../../../principles/process.md)). Extend existing rules instead of duplicating them. Keep pricing, payments and flags in project notes ([PRO-21](../../../principles/process.md)).
2. If any design skill changed, re-copy it into `skills/design/` or `skills/animations/` from the agent's skill store (path varies by box).
3. Rebuild the graph (see `GRAPH.md`): `graphify update .` then `graphify cluster-only . --no-label`. After editing `.graphifyignore`, use `graphify update . --force`.
4. Commit as `Designer <designer@local>` with no Co-authored-by trailer, and push when allowed.
5. Never commit secrets, sessions or large binaries.
