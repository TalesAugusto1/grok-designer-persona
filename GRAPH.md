# Graph: how it is built and how to query it

The graph is built with the open-source `graphify` CLI (v0.9.127 at build time), **no LLM and no API key**. It is the same family of setup the teammate agent Flameo used on `AtriomCorporate/CORE-TATICS` (local CLI, `graphify-out/graph.json`, `cluster-only --no-label`, a `.graphifyignore`-style exclude, queried before reading files). The difference is explained below.

## What is indexed

| Part | How |
|---|---|
| Markdown (about 235 files) | `graphify update .` indexes `.md` **structurally and locally**: each file is a `page` node, each heading a `heading` node, linked by `contains` edges. Relative Markdown links between files become `references` edges, so the cross-links in `principles/` and `videos/` are real graph edges. |
| Code (3 small `.js`/`.cjs` helper scripts inside the Emil sources) | AST extraction: functions, imports, calls. |
| Not indexed | Prose meaning (no semantic or concept edges between ideas that never link to each other): that needs an LLM key, which we do not use. `.json`/`.css`/`LICENSE` files are skipped (`tokens.json` is flagged "potentially sensitive" by graphify and skipped; it only holds design tokens). Deep third-party trees listed in [`.graphifyignore`](.graphifyignore) (Astryx, Hallmark, Hairline, Unslop, 21st MCP, Emil skill dumps, Impeccable, Taste) stay on disk for citation but are excluded from the graph so queries hit `principles/` and `projects/` first. |

Why `update` instead of Flameo's `extract . --code-only`: `--code-only` skips every doc, so on a Markdown repo it yields only a handful of code nodes. `graphify extract .` without it needs an LLM API key. `graphify update .` is the no-cost path that still reads Markdown structure.

Every rule in `principles/` is its own `###` heading with an ID, for example `MOT-7`, so a rule is a node you can query and read directly.

## Rebuild (from the repo root)

```bash
graphify update .
graphify cluster-only . --no-label     # group nodes into communities, skip LLM naming
# After changing .graphifyignore or deleting many files:
graphify update . --force
graphify cluster-only . --no-label
```

If headings look stale after editing Markdown (old rule titles still queryable, new IDs missing), clear the local extract cache and force again:

```bash
# PowerShell
Remove-Item -Recurse -Force graphify-out\cache, graphify-out\manifest.json, graphify-out\.graphify_build.json, graphify-out\.graphify_build_state.json -ErrorAction SilentlyContinue
graphify update . --force
graphify cluster-only . --no-label
```


`graphify-out/` is git-ignored except `graph.json` (about 2 MB), which is committed so the graph travels with the repo. `graph.html`, `GRAPH_REPORT.md`, and the cache are rebuilt locally and are not committed. Do not run `graphify hook install` or `graphify cursor install`.

`graph.json` records `built_at_commit`; if it differs from `git rev-parse HEAD` after you commit, rebuild and commit again (the new graph will then name the previous commit; that is expected and harmless).

## Query

`query` matches words in node labels, not full sentences. Use short keywords.

```bash
graphify query "motion" --budget 800 --depth 2   # nodes around a topic
graphify query "contrast" --budget 800
graphify query "logo" --budget 800
graphify explain "MOT-7 Animate only transform and opacity"   # one node and its neighbours
graphify path "principles/motion.md" "skills/design/emil-design-eng/SKILL.md"   # shortest path between two nodes
graphify section "MOT-7"          # print the text of a Markdown section (use after a query)
```

If a word matches many nodes in different files (for example `motion` matches 55 headings, mostly Hallmark theme files), graphify exits 3 with an "Ambiguous" list. Start from the node you mean with `--seed`, or use a more specific word:

```bash
graphify query "motion rules" --seed principles/motion.md --budget 500 --depth 1
graphify query "contrast" --budget 600 --depth 1      # finds A11Y-1 plus the Astryx contrast spec
graphify query "logo" --budget 600 --depth 1          # finds logo-v3-NOTES.md, brand-logo.md
```

If `query` is truncated, lower `--depth` or raise `--budget`. Never read `graph.json` or `graph.html` whole.

## Limits

- Edges are structural. "Motion" in two unlinked files will not be connected by meaning. To keep the graph useful, link related rules and sources with relative Markdown links (the principles already do).
- Sources dominate node count (thousands of headings from the third-party skills); principles and projects are the small, curated core. Query results may include source headings; the `source_file` in each result tells you which part it came from.
