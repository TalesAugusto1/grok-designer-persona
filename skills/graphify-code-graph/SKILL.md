---
name: graphify-code-graph
description: >-
  Before reading code in a repo that has a Graphify graph, query the graph first
  and open only the files and lines it points to.
---
# Graphify code graph

Use the open-source `graphify` CLI on this computer (`/home/box/.local/bin/graphify`, no API key; not the paid MCP). Graphs live at `<repo>/graphify-out/graph.json`. Shared clones live under `/workspace/repos/<org>/<repo>`.

## Before reading code

1. Check the graph exists (`<repo>/graphify-out/graph.json`). If it is missing, build it (see Add a repo).
2. If the clone may be stale, `git -C <repo> pull --ff-only`. Rebuild when `built_at_commit` in `graph.json` differs from `git -C <repo> rev-parse HEAD`.
3. Query the graph first. Prefer the cheap lookups below when you already have a symbol or file name.
4. Read only the files and line ranges the graph points to. Do not walk the tree, and never read `GRAPH_REPORT.md`, `graph.html`, or `graph.json` in full.

Rebuild after a pull, from the repo root (no LLM, no API key):

```bash
graphify update .
# If graph.json is missing or the graph looks wrong:
graphify extract . --code-only
graphify cluster-only . --no-label
```

Exclude vendored, generated, and snapshot folders (`node_modules`, `temp`, `dist`, and the like) with `--exclude DIR` or a local `.graphifyignore`. Do not commit `graphify-out/` or a private ignore file; add them to `.git/info/exclude`.

## Query

Run from the repo root, or pass `--graph <repo>/graphify-out/graph.json`.

```bash
graphify def NAME
graphify callers NAME
graphify callees NAME
graphify outline FILE
graphify query "symbol or file words" --budget 800 --depth 2
graphify explain "NAME"
graphify path "A" "B"
```

`query` matches words in node labels, not full sentences. `def`, `callers`, `callees`, and `outline` only read `graph.json` and are cheaper. If `query` is truncated, lower `--depth` or raise `--budget`, then open the cited `file:line`.

## Add a repo

```bash
gh repo clone ORG/REPO /workspace/repos/ORG/REPO
printf '\ngraphify-out/\n.graphifyignore\n' >> /workspace/repos/ORG/REPO/.git/info/exclude
cd /workspace/repos/ORG/REPO
# optional: printf 'node_modules/\ntemp/\n' > .graphifyignore
graphify extract . --code-only --exclude node_modules
graphify cluster-only . --no-label
```

Do not run `graphify hook install` or `graphify cursor install` (they change the repo or inject always-on context). Do not commit or push the graph.

## When it may not save tokens

On small repos, a graph query can cost as much as reading the files. Huge generated outputs (`GRAPH_REPORT.md`, `graph.html`) will not save tokens — never read them whole. If the graph is empty or clearly wrong, fall back to targeted file reads.
