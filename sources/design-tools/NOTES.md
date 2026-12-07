# Design tools from Nick Automates' Short — vetted notes

Researched 6 Dec 2026 (America/Sao_Paulo) for Designer / LucraCalda.

Source video: Nick Automates, "The 5 Best Free Claude Design Plugins", https://youtube.com/shorts/4IYe3bZytgs (also written up at designingforuncertainty.com, 2 Dec 2026).

Method: verified each name against GitHub and official sites. Downloaded only text (README, LICENSE, SKILL.md, rules, design docs). Did not run install scripts, npx, or any repo code. Star counts are from the GitHub API on this date; they move.

Product context this is judged against: LucraCalda, a pt-BR mobile pricing app for Brazilian confeiteiras (Solid + Tailwind 3.4 + Supabase). Brand: warm, handmade, confident. Tokens already locked (canvas #FAF7F2, espresso #1C120E, carmim #C42B56, Fraunces + Plus Jakarta Sans). Existing lenses: Emil Kowalski design-engineering (`/home/box/agent-data/reference/emil-skills/`) and Rian Dutra (`/workspace/team/design-skills/rian-dutra/PLAYBOOK.md`). Tales and Cursor own OpenPaper app screens; Designer owns specs, logo, and Instagram/ad assets. Direction first; no polish pass until Tales says go. Nobody spends money without Tales's OK.

---

## 1. Astryx

**Verdict: adopt partly** (read the design specs; do not install the component library into LucraCalda).

- **Exists?** Yes. Official repo [github.com/meta/astryx](https://github.com/meta/astryx). Docs: [astryx.atmeta.com](https://astryx.atmeta.com). npm: `@astryxdesign/core`, `@astryxdesign/cli`, `@astryxdesign/theme-*`.
- **What it is:** An open-source design system (React 19 + StyleX) plus a CLI, an agent skill, and an MCP server. 150+ components, 7 themes, page templates. Currently in beta.
- **Video claim check:** The official README says it "grew inside Meta over the last eight years" and became "the most-used and largest design system in the company — powering 13,000+ apps". That 13K figure is Meta's own claim; not independently verified here. The project is real and is published by the `meta` GitHub org under a Meta Platforms, Inc. MIT license.
- **Stars / license:** 35,225 stars on 6 Dec 2026. MIT.
- **Install (not run here):** `npm i @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex` and `@astryxdesign/cli`; then `npx @astryxdesign/cli init`. Agent plugin: `claude plugin marketplace add meta/astryx` then `claude plugin install astryx@astryx`.
- **MCP / API key:** No API key. Two servers, both free:
  - Hosted docs MCP (latest published release, read-only): HTTP `https://astryx.atmeta.com/mcp`.
  - Project-local: `npx @astryxdesign/cli mcp` (stdio), so answers match the project's installed version.
- **Cost:** Free / MIT. No key.
- **Files saved:** `astryx/README.md`, `LICENSE`, plugin `SKILL.md`, and the `docs/design/` specification set (motion, reduced-motion, typography, contrast, states, etc.). Skipped the 462 KB CLI README.

**Fit:** The library itself is a poor fit. LucraCalda is Solid, not React 19, and already has its own tokens and screens. Dropping in `@astryxdesign/core` would fight the stack and the brand. The *docs* are the useful part: motion must carry meaning; do not animate layout every frame; reduced motion still shows the state change (cross-fade on touch, instant on pointer); design user / system / agentic states separately; 16px minimum on mobile inputs; contrast and typography hierarchy. Those overlap Emil and do not replace Rian. Use them as reference, not as a second design system.

---

## 2. Hallmark

**Verdict: adopt partly** (Floor + anti-slop gates as a checklist; do not deal the 50 themes onto LucraCalda).

- **Exists?** Yes. Official repo [github.com/Nutlope/hallmark](https://github.com/Nutlope/hallmark). Site: [usehallmark.com](https://www.usehallmark.com/). Made by Hassan El Mghari / Together AI.
- **What it is:** An agent skill (v2.0.0) for Claude Code, Cursor, Codex and OpenCode. It deals one of 50 "materials" (paper, type, palette, surfaces — not a layout), builds a page from the visitor's job, then lints it in a browser with `sloplint`. Also `/hallmark redesign` and `/hallmark audit`. Custom mode drops the themes and keeps only the Floor and gates.
- **Video claim check:** "50 premium design themes" is true. "Over 40K stars" was true earlier in 2026 (reviews from late October cited ~43.8K). On 6 Dec 2026 the repo has **67,808** stars.
- **Stars / license:** 67,808. MIT (skill folder has its own MIT LICENSE too). Photo library is Wikimedia credits, not Unsplash.
- **Install (not run here):** `npx skills add nutlope/hallmark -g`. Or Claude plugin: `/plugin marketplace add nutlope/hallmark` then `/plugin install hallmark@hallmark`. Needs Node 18+. Browser lint needs puppeteer-core and Chrome; static checks still run without them.
- **API key / cost:** Skill is free. No key required. Optional `TOGETHER_API_KEY` only turns on generated images through Together AI (that would be a spend — ask Tales first).
- **Files saved:** README, LICENSE, AGENTS.md, `skills/hallmark/SKILL.md`, and the full references set including `gates.md`, `craft.md`, and all 50 theme markdown files.

**Fit:** The Floor is gold and overlaps Emil (no `transition: all`, no layout animation, `:focus-visible`, `prefers-reduced-motion`, tokens for color and type). It also overlaps Unslop and Rian (no invented metrics, no AI-generic chrome, ask for real material first). Conflicts: the 50 themes would overwrite LucraCalda's already-chosen world (caderno, carmim, Fraunces). Several Floor rules are for marketing sites (hero must fit 1280×800, ~80 words per screen, capped centered container) and do not apply to a mobile app. Hallmark itself says: never run it on an existing design unless the user names `/hallmark redesign` or `audit`. For us, treat it as a lint lens and, if a marketing site is ever designed from scratch, consider **custom** mode only — never a dealt theme.

---

## 3. 21st Dev MCP (formerly Magic MCP)

**Verdict: skip** (unless Tales later approves a key for inspiration-only use).

- **Exists?** Yes. Official setup: [21st.dev/mcp](https://21st.dev/mcp). Docs: [docs.21st.dev/mcp](https://docs.21st.dev/mcp) and [help.21st.dev/ai/mcp](https://help.21st.dev/ai/mcp). Repos: [github.com/21st-dev/magic-mcp](https://github.com/21st-dev/magic-mcp) (compatibility proxy, ISC) and [github.com/21st-dev/claude-code-plugin](https://github.com/21st-dev/claude-code-plugin) (plugin + skills, Apache-2.0).
- **What it is:** A remote MCP server plus a catalog of React / Tailwind UI components, themes and templates (docs now say 12,000+, the video said 10K+). Search, pull component code, optionally generate UI with "21st AI". The old npm package `@21st-dev/magic` is only a stdio proxy to the same HTTP server.
- **Video claim check:** The catalog and MCP are real. "10K+ components" is conservative; official docs say 12,000+. The GitHub proxy repo itself has 6,873 stars — the video was talking about the catalog size, not stars.
- **Stars / license:** magic-mcp 6,873, ISC. claude-code-plugin 29, Apache-2.0.
- **Needs an API key? Yes.** Create it at [21st.dev/mcp](https://21st.dev/mcp) or [21st.dev/settings/api-keys](https://21st.dev/settings/api-keys). Header: `x-api-key`. Env: `API_KEY_21ST` (also `TWENTY_FIRST_API_KEY`). Old Magic keys were reset.
- **MCP server URL / command:**
  - Recommended (HTTP, no local process):
    ```json
    {
      "mcpServers": {
        "21st": {
          "url": "https://21st.dev/api/mcp",
          "headers": { "x-api-key": "${API_KEY_21ST}" }
        }
      }
    }
    ```
  - Setup helper: `npx @21st-dev/cli@latest init --client cursor` (also `claude`, `vscode`, `codex`, `devin`).
  - Legacy stdio proxy: `npx -y @21st-dev/magic@latest API_KEY="..."` — official docs say do not use this for new setups.
- **Cost:** Search and metadata are free. `get_component` (code retrieval) is metered on the free tier, unlimited on paid Builder. Hosted `generate` / `iterate_generation` need 21st AI enabled and credits; a base Builder plan does not include that. Any paid retrieval or generation is a spend — do not connect or use it without Tales's OK.
- **Files saved:** magic-mcp README, LICENSE, `llms-install.md`, `skills/21st-ui/SKILL.md`; and the claude-code-plugin README, LICENSE, and seven skill files (`21st-cli-use`, `21st-ai`, `21st-design-sync`, `21st-registry`, `21st-ui-build`, `21st-ui-explore`, `21st-ui-review`).

**Fit:** The catalog is React / shadcn. LucraCalda is Solid. Drop-in components would fight the stack and the handmade brand, and would look like every other AI-assembled UI (the exact slop Unslop and Hallmark exist to catch). Skip installing the MCP. If a marketing page ever needs visual references, browse 21st.dev in a browser, do not paste components into the app.

---

## 4. Hairline

**Verdict: adopt partly** (the ten rules as motion/craft principles; do not ship the pointer figures in the app).

- **Exists?** Yes. Official repo [github.com/lucasmarkes/hairline](https://github.com/lucasmarkes/hairline). Site: [hairline.lucasmarkes.com](https://hairline.lucasmarkes.com). npm: `@lucasmarkes/hairline`. Skills: `hairline-create` and `hairline-adopt`. (A third-party Claude plugin mirror exists at `avegancafe/claude-plugin-hairline`; the canonical source is Lucas Marques's repo.)
- **What it is:** A library of isometric single-stroke line figures that react to the cursor, plus agent skills that draw a new figure against ten written rules, as one HTML file. Also a React/DOM package.
- **Video claim check:** True. The ten rules live in `skills/hairline-create/rules.md`. The skill says a figure that breaks one is not finished.
- **Stars / license:** 4,590. MIT.
- **Install (not run here):** Package: `npm i @lucasmarkes/hairline`. Skills: `npx skills add lucasmarkes/hairline`. No API key. Node is only needed to run the skill's check scripts. Optional ffmpeg for video render of a figure.
- **Cost:** Free / MIT.
- **Files saved:** README, LICENSE, both SKILL.md files, and `rules.md`, `concepts.md`, `look.md`, `source.md`. Did not download JS engines or examples.

**Fit:** The figures themselves are cursor theatre. LucraCalda is a mobile app; there is no cursor, and a floating isometric gadget would fight "warm, handmade, confident" unless Tales later asks for a rare marketing moment. The *rules* are the useful part and sit well next to Emil: hit areas must not move with the animation; stagger from the point of contact, not down a list; clamp motion so the composition holds; one highlight, not a glow; the rest state is designed, never empty; loops sleep when offscreen or settled; two clocks (long ease-out for a choice, a spring only for a moving target); never animate layout; `prefers-reduced-motion` lands immediately; nothing decorative that the object would not really have. Use those on UI motion (buttons, banners, the auth envelope, the hand-drawn circle). Do not add Hairline components to the Solid app.

---

## 5. Unslop

**Verdict: adopt** (the audit + direction + nine-pass method, as a Designer checklist; do not auto-rebuild OpenPaper screens).

- **Exists?** Yes. Official repo [github.com/heydamir/unslop](https://github.com/heydamir/unslop). Site: [heydamir.design/unslop](https://heydamir.design/unslop). Author: Damir Sokolovsky ([@heydamir](https://x.com/heydamir)).
- **What it is:** An agent skill that audits a screen for telltale AI-design signs, writes a five-line direction from the product, waits for approval, then fixes the screen in nine ordered passes (spacing → color → icons → copy → type → layout → details → visuals → motion). Optional story video. Works from code, a URL, or a screenshot. Framework-agnostic in practice (README lists Next, React, Vue, Svelte, Tailwind, HTML/CSS; Solid is not named but the method does not depend on it).
- **Video claim check:** True. The nine passes are in `skills/unslop/SKILL.md`. The signs list is in `references/signs.md`.
- **Stars / license:** 26,948. **CC BY 4.0** — use, adapt and share, including commercially, but credit Damir Sokolovsky and link back to the repo. Keep that credit in any checklist we fold into a skill.
- **Install (not run here):** `claude plugin install unslop --marketplace heydamir/unslop`. Or copy `skills/unslop` into an agent's skills folder. Snapshot/video helpers need Playwright + Chromium, and ffmpeg for story videos — do not install those on gnome-castle without asking Tales.
- **API key / cost:** Skill is free. No key. Image generation is optional and the skill says it asks before every paid generation. Story video is optional.
- **Files saved:** README, LICENSE, `SKILL.md`, and all `references/*.md` (`signs`, `tokens`, `visuals`, `effects`, `refs`, `rtl`, `cjk`).

**Fit:** This is the highest-value tool for us. It matches Rian (direction from the product's world, not a trend; wait before drawing; one memorable idea; AI-looking graphics read as low budget) and Emil (quiet chrome, press is a tiny scale-down, named transitions, no `transition-all`, tabular numbers). It also matches Tales's "show a direction first, no polish until go-ahead": Unslop itself stops after the five-line direction until the user answers.

Conflicts to keep in mind, so we adapt rather than follow blindly:

- Unslop's color pass says *app* surfaces should stay grey, with the world only in the accent and one or two moments. LucraCalda's canvas is already a warm paper (`#FAF7F2`). That is brand, not slop. Keep the tinted paper; do not "correct" it to graphite.
- Unslop prefers interface weights 400–500 and no 700–900 headings. Fraunces on titles may go heavier; that is a chosen display face, not a default Inter Black heading.
- Unslop bans greeting headlines ("Welcome back, X!"). Our auth title is "Que bom te ver de novo" by Tales's choice. For a login screen, a greeting *is* the job of the page. Do not flatten it to a generic "Entrar".
- The full nine-pass *rebuild* of app screens belongs to Tales and Cursor in OpenPaper, unless Tales asks Designer to drive it. Designer should run the *audit* and propose a direction; not silently restyle shipped screens.

---

## How Designer should use these

Do not install these plugins, MCP servers, or npm packages into LucraCalda or onto Tales's machines unless he asks. The text is already in this folder. Fold the following into Designer's working rules.

1. **Before any delivery (spec, screen critique, Instagram/ad, or a Cursor prompt), run an Unslop-style audit.** Walk `unslop/skills/unslop/references/signs.md`. List each sign and where it lives. If the screen is already good, say so and suggest at most two or three small refinements; do not change it just to be different. Credit: method from Damir Sokolovsky, Unslop, CC BY 4.0, https://github.com/heydamir/unslop.

2. **Write a five-line direction and stop, exactly as Unslop and Rian already require.** Product (what it does, for whom). Character (two or three concrete words; "clean/modern/minimal" are banned). World (caderno, confeitaria, preço no papel). Moments (the one or two places that may be rich — e.g. the circled price, the "enviamos um link" envelope). Signature (one detail only we would have — the hand-drawn carmim circle). Wait for Tales before a polish pass.

3. **Never paste a Hallmark theme or a 21st.dev component into LucraCalda.** The brand is already chosen. Hallmark's Floor and Unslop's signs are checklists, not palettes. 21st.dev stays skipped (API key + React catalog + possible spend).

4. **Astryx is a reference library, not our system.** When specifying states, motion, type on a phone, or contrast, read the matching file under `astryx/docs/design/`. Do not scaffold pages with `astryx build` or add `@astryxdesign/*`.

5. **Hairline figures stay off the product UI.** If a rare marketing or empty-state illustration is later asked for, draw it to the ten rules (single idea, rest is composed, stroke is the only highlight, no labels inside the drawing, reduced motion static). On the phone, pointer-following motion does not apply; use touch press and a one-shot entrance instead.

6. **Motion, across all three sources plus Emil, is one rule set:** motion explains a change, it is not decoration; only `transform` and `opacity` (never width, height, top, left, or `transition: all`); short ease-out for a discrete change, a spring only while a target is still moving; hit areas are tested against the rest pose, not the in-flight pose; loops sleep when settled or offscreen, and pause while she types; `prefers-reduced-motion` shows the end state with no travel (cross-fade on touch is enough); press is `scale(0.97)`; at most one entrance, a short fade-and-rise with a small stagger.

7. **Honesty:** never invent a metric, testimonial, logo, or customer count (Hallmark Floor 8, Unslop copy pass, Rian). Mock data must look plausible. pt-BR copy stays plain, with no hype words and no exclamation-mark UI.

---

## Concrete rules worth folding into a skill

Highest value, already cross-checked against Emil and Rian. Unslop items are adapted from Damir Sokolovsky, CC BY 4.0.

1. **Quiet chrome, one rich moment.** Color, texture and craft live in one or two content moments (the circled price, a real caderno texture, the envelope confirmation). Navigation, fields and buttons stay quiet. If everything is highlighted, nothing is.

2. **Tokens only; no leftover magic values.** Color and type go through the LucraCalda tokens. No purple–blue gradients, no gradient text, no glow, no glass-plus-colored-shadow, no emoji-as-icon, no card inside a card. Borders are hairlines (espresso at about 6–10% opacity), not neon.

3. **Spacing on a 4px grid; group with space.** Same row height and gap in a list; padding shared by sibling cards; space inside a group is tighter than space between groups. Kill one-off values like `mt-[13px]`.

4. **Type: sentence case, two families, tabular numbers.** No tracked small-caps labels, no italic word inside a roman heading, no negative tracking on small text. Numbers use `tabular-nums` and one format. Accent-as-text (copper, carmim) still meets 4.5:1 — we already use `#8F4F14` for copper text for this reason.

5. **Copy says what the product does.** Headlines could not be swapped onto another app. No "supercharge / seamless / unlock / magic". Changes name their baseline ("vs o mês passado"). Auth may keep "Que bom te ver de novo" because Tales chose it and the screen's job is a greeting; do not "unslop" that away.

6. **Every control has rest, hover, press, focus, disabled and loading**, and the loading state does not jump the layout (button keeps its width). `:focus-visible` is instant. Hit targets stay at least 44px and do not move out from under a finger.

Hairline's ten rules, paraphrased (Lucas Marques, MIT) for when we specify a figure or a rare animated mark:

1. Hit areas are tested against the rest (or target) pose, never the pose on screen — otherwise the hover flickers.
2. Stagger by distance from the point of contact, not by list index (about 30–60ms per step, one gesture).
3. Clamp the reach; at maximum intensity the composition still holds and stays in frame.
4. The stroke is the only highlight: no fills, glows or shadows used as emphasis; one place is bright at a time.
5. Rest is designed, never a flat empty grid; the still frame has to work as a thumbnail.
6. Construction stays honest: near solids hide far edges; no dashed guide drawn across the face it belongs to.
7. Loops sleep when offscreen or settled; no private `requestAnimationFrame` or CSS animation that never stops.
8. Two clocks: ~700ms ease-out for a discrete choice; a spring only for a continuous, moving target. Nothing linear without a reason.
9. Round every corner, then draw less; inner lines stay dimmer than the silhouette.
10. No words inside the figure. Geometry carries identity; names go in a read-out outside the drawing. Anything decorative must be something the object would really have.

---

## Reference browsing (components, sections, themes)

For the curated bookmark list (Aceternity UI, Stitch, 21st.dev, Framer Marketplace, Uiverse, Awwwards, Mobbin, Pinterest, Dribbble, Subframe), see [reference-sites.md](reference-sites.md). Use for inspiration only; stack and anti-slop rules above still apply.

For motion implementation beyond CSS: **GSAP** under `skills/animations/gsap-*` (index `skills/animations/gsap-motion/SKILL.md`). For reference-image → procedural Three.js: `skills/animations/img2threejs/`. Craft skills live under `skills/design/`.

---

## Provenance of saved files

Local copies live under `/home/box/agent-data/reference/design-tools/<slug>/`, fetched from GitHub raw `main` on 6 Dec 2026. They are snapshots; upstream may change. Licenses are stored next to the files. For Unslop (CC BY 4.0), credit Damir Sokolovsky and https://github.com/heydamir/unslop in any adapted checklist.
