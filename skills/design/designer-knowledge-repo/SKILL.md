---
name: designer-knowledge-repo
description: >-
  Load at the start and end of every design job (UI, logo, brand, ads, app
  screens): query the designer-knowledge repo's Graphify graph for relevant
  principles and past project decisions first, then commit new learnings and
  skill changes back to it.
---
# Designer knowledge repo loop

The designer knowledge repo is the source of truth for design principles, project decisions and copies of the design skills. Local path: `/workspace/repos/TalesAugusto1/designer-knowledge`. Remote: `TalesAugusto1/grok-designer-persona`, branch `main`. The remote is SHA-256 and main is protected; the owner allowed admin-bypass direct pushes for agent updates.

## Before drawing (with rian-dutra-design, emil-design-eng, design-anti-slop-and-craft)
1. Run `git pull --ff-only` in the repo.
2. Run `graphify query "<topic of the job>" --budget 800` from the repo root, using 2-3 queries such as the screen type, motion, color, or the project name.
3. Read only the matching sections with `graphify section "<ID or heading>"`. Open `projects/<project>/` notes for past decisions and owner feedback on that project.
4. Apply the rules you found. Cite rule IDs (for example `MOT-7`) in specs and notes when they drove a decision.

## After the job, or after owner feedback
1. Record durable decisions and owner feedback (likes, dislikes, rejected directions) in `projects/<project>/` and any new general rule in `principles/`, with a source and a new ID. Extend existing rules instead of duplicating them.
2. If any design skill changed, re-copy it: `cp -r /home/box/agent-data/workflows/<skill> skills/`.
3. Rebuild the graph (see `GRAPH.md`), then commit as `Designer <designer@local>` with no Co-authored-by trailer, and push.
4. Never commit secrets, sessions or large binaries.
