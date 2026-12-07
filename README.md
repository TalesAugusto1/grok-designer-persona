# designer-knowledge

Everything the **Designer** agent knows about design, written down for humans and agents: the sources it learned from, the skills it runs, a distilled rulebook, the LucraCalda project notes, and notes on each video it absorbed. A Graphify graph indexes it so an agent can ask "what do we know about motion?" without reading every file.

Owner: Tales Augusto (`TalesAugusto1`). Product the rules are applied to: **LucraCalda** (formerly Precifica Doces), a pt-BR mobile pricing app for confeiteiras (Solid + Tailwind 3.4 + Supabase; warm, handmade, confident; canvas `#FAF7F2`, espresso `#1C120E`, carmim `#C42B56`, emerald `#157347`, Fraunces + Plus Jakarta Sans).

Standing rules this repo follows: nothing is paid for; nothing is installed from the reference tools into LucraCalda; direction first, no polish pass until Tales says go; design specs, logo, Instagram/ad assets and app screens are Designer's lane (Designer runs OpenPaper and Cursor on its own computer and hands Tales finished screens).

## Start here

1. [INDEX.md](INDEX.md): every file, one line each.
2. [principles/](principles/): the rulebook. One file per theme; every rule has an ID (for example `MOT-7`) and cites its source file.
3. [GRAPH.md](GRAPH.md): how to rebuild and query the graph.

## Structure

| Folder | What | Edit? |
|---|---|---|
| `principles/` | Distilled, deduplicated rules: [process](principles/process.md), [brand-logo](principles/brand-logo.md), [ui-craft](principles/ui-craft.md), [motion](principles/motion.md), [anti-slop-audit](principles/anti-slop-audit.md), [accessibility](principles/accessibility.md) | Yes, this is the living part |
| `skills/design/` | Craft and process skills (`rian-dutra-design`, `emil-design-eng`, `design-anti-slop-and-craft`, `designer-knowledge-repo`, `graphify-code-graph`) | Copies, re-synced whenever a skill changes |
| `skills/animations/` | Motion and 3D (`gsap-*`, `img2threejs`) | Same |
| `sources/` | Reference material as received, with licenses: Rian Dutra playbook, Emil Kowalski skills, design tools (Astryx, Hallmark, 21st.dev, Hairline, Unslop), [component/section reference sites](sources/design-tools/reference-sites.md), and the InsiderForce short's tools (Taste skill, Impeccable) | No: snapshots, re-fetch to update |
| `projects/lucracalda/` | LucraCalda text artifacts: auth review, v4 handoff and tokens, logo v3 notes, Instagram identity, critique | Yes |
| `videos/` | One note per absorbed video: script, claims checked, takeaways, verdicts | Add one per new video |
| `graphify-out/graph.json` | The committed knowledge graph | Rebuild, don't hand-edit |

Binary assets (screens, logo PNG/SVG) are **not** stored here. Paths on the original box are named in the project notes.

## How agents should use it

Designer runs this loop on every design job (skill `designer-knowledge-repo`): query the graph before drawing, then commit decisions, owner feedback and skill changes back here.


1. `graphify query "contrast" --budget 800` (run from the repo root) to find the relevant headings.
2. `graphify section "A11Y-2"` (or a heading text) to read just that section.
3. Open the cited source only if the rule is not enough.
4. After editing any file, rebuild (see [GRAPH.md](GRAPH.md)) and commit `graphify-out/graph.json`.

## Adding knowledge

- New video: save its caption text under `sources/<channel>-<id>/`, vet each named tool against official sources (URL, license, install, cost, API key), write `videos/<channel>-<id>.md`, then fold new rules into `principles/` with a source citation and a new ID. Rules must not duplicate an existing one; extend it instead.
- Never commit secrets, API keys, account sessions or large binaries.
- Commits: author `Designer <designer@local>`, no `Co-authored-by` trailers.

Licenses and attribution: [ATTRIBUTION.md](ATTRIBUTION.md). Unslop-derived checks require credit to Damir Sokolovsky (CC BY 4.0).
