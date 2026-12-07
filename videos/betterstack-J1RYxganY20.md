# Better Stack: "Impeccable Kills AI Design Slop"

- URL: https://www.youtube.com/shorts/J1RYxganY20
- Channel: Better Stack (@betterstack). Uploaded 2026-10-10, 88 s. Absorbed 2026-12-06.
- Raw material: [captions](../sources/betterstack-J1RYxganY20/transcript.en.txt), [raw SRT](../sources/betterstack-J1RYxganY20/transcript.en-orig.srt), [source folder](../sources/betterstack-J1RYxganY20/README.md). YouTube description was empty. Auto-captions only; this note does not claim the video was watched.
- Related earlier note: [insiderforce-0JZtdAtJiyk.md](insiderforce-0JZtdAtJiyk.md) already absorbed Impeccable as a checklist, reference only, not installed. This short is a later recap (Oct 2026) of the same tool. New value is the rebound warning, not a second install decision.

## Script (auto-captions, lightly tidied)

ASR corrections in brackets: Inter, common purple-to-blue, SaaS, Bolder, Tailwind.

> This free tool makes Claude and Cursor much better at design. Let me explain. If you ask an AI agent for a front end, it reaches for the same thing every single time. You get the [Inter] font for everything, [common] purple to blue gradients, and cards nested inside cards. That's because every model was trained on the exact same [SaaS] templates. But you can steer models away from all of this with a tool called Impeccable. Before every UI edit, your agent reads a list of patterns to avoid. Then a detector checks the result against 61 deterministic rules and sends the problems back to your agents. The creator of jQuery UI actually made Impeccable, and it's built directly into the GitHub Copilot app as well. So, let's go through some examples. Audit checks your page's accessibility, performance, and responsive layouts. [Bolder] makes a boring design louder, and Quieter turns it down. Or you can also point the detector at any website to list the obvious AI slop. But fixing one AI look could just create another. One Hacker News commenter said, "Its example design swapped the [Tailwind] startup look for the serif fonts on parchment look." So now the new detector flags cream backgrounds and big italic serif headlines as well. Impeccable has really focused on exploring different art styles, which really help with moving away from all that AI slop you usually get when one-shotting Claude or Codex. Of course, it's still not perfect, and you need multiple rounds of iteration before the improvement from the base models is obvious. It's free and installs with one NPX command. And if you want to stay up to date with AI tools like this, then subscribe to Better Stack.

## Claims checked (official docs, GitHub API, npm registry, Cursor plugin catalog, 2026-12-06)

Nothing was installed, signed into, or paid for. Detector was not run.

| Claim | Finding |
|---|---|
| A free tool called Impeccable steers agents off Inter, purple-to-blue gradients and card-in-card | Real: [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (site [impeccable.style](https://impeccable.style)), Apache-2.0, about 123k stars, npm `impeccable` latest 4.13.2. The README names those exact tells. The skill, CLI, hooks and detector are free, open source, and need no account and no API key ([llms.txt / Plans](https://impeccable.style/llms.txt)). |
| Before each UI edit the agent reads a denylist; a detector then checks deterministic rules and sends findings back | Real: provider hooks scan UI file edits and return findings before the agent finishes ([docs/hooks](https://impeccable.style/docs/hooks); README "Three ways to run the detector"). Optional; the installer offers the hook. |
| "61 deterministic rules" | Slightly stale. Official README and [impeccable.style](https://impeccable.style) say **62** rules, no LLM, no API key. The snapshot already on file (2026-12-06) also says 62. Rule count has moved over the year (25 → 27 → 41 → 59 → 62). |
| The creator of jQuery UI made Impeccable | Real: [Paul Bakaus](https://www.paulbakaus.com/) states he created jQuery UI (2007) and is founder of Renaissance Geek, the company behind Impeccable. |
| Built directly into the GitHub Copilot app | Mostly true, with a caveat. Official install docs: "GitHub Copilot app: Impeccable is built in. Enable it in Settings → Experimental." ([impeccable.style](https://impeccable.style) install section). Bakaus and Renaissance Geek say they partnered with GitHub to bundle it. GitHub's own [built-in skills reference](https://docs.github.com/en/enterprise-cloud@latest/copilot/reference/github-copilot-app-reference/built-in-skills) (fetched 2026-12-06) does **not** list Impeccable among GitHub-provided built-in skills, so it is bundled/experimental rather than documented as a default GitHub skill. A separate VS Code extension also exists: `renaissance-geek.impeccable`. |
| Audit checks accessibility, performance and responsive layouts | Real: `/impeccable audit` ([docs/audit](https://impeccable.style/docs/audit)). Findings are ranked P0–P3. Already noted in the InsiderForce write-up. |
| Bolder makes a boring design louder; Quieter turns it down | Real: `/impeccable bolder` and `/impeccable quieter` ([docs/bolder](https://impeccable.style/docs/bolder), [docs/quieter](https://impeccable.style/docs/quieter)). ASR heard "Boulder". |
| You can point the detector at any website | Real: `npx impeccable detect https://example.com` scans a rendered page with the machine's installed Chrome or Edge (README). We did not run this. |
| Fixing one AI look can create another; the detector now flags cream backgrounds and big italic serif headlines | Real, and the useful new claim. Official README uses a "without Impeccable" example that is itself a cream page with a thin serif and italic accent, called "the tasteful default." Release [CLI 2.2.0](https://github.com/pbakaus/impeccable/releases/tag/cli-v2.2.0) added `cream-palette` (warm off-white "claude beige" backgrounds, including Tailwind warm-light utilities). Merged PR [#129](https://github.com/pbakaus/impeccable/pull/129) added `italic-serif-display`, which flags an oversized italic serif hero and explicitly names **Fraunces** (also Recoleta, Newsreader, Playfair, Cormorant, Tiempos, …) as a primary italic `h1` / large `h2`. The short cites a Hacker News commenter about "serif fonts on parchment"; that thread was not independently located, but the detector change is documented. The site's own polish demo still labels findings "AI beige · italic serif". |
| It is still not perfect; you need multiple rounds of iteration | Consistent with the project's own docs (iterate with critique/polish/live; a clean scan is a floor, not proof of quality). Already partly covered by [ANT-12](../principles/anti-slop-audit.md). |
| Free, installs with one `npx` command | Half true. `npx impeccable install` is the documented free install (no account). First run downloads a prebuilt **engine binary** (engine-v0.1.38 as of 2026-12-06). Telemetry is on by default (opt out: `npx impeccable telemetry off`, `DO_NOT_TRACK=1`). **Impeccable Pro is paid:** $20/month, 14-day trial that asks for a card; Team is $50/seat/month; Detector Pro adds extra paid rules ([Plans](https://impeccable.style/llms.txt), [impeccable.pro](https://impeccable.pro/) waitlist page). Signing in is for Pro/Team. We do not install, sign in, or pay. |
| Cursor plugin | The Cursor plugin catalog lists **Impeccable** (plugin id `73000484`, category Design, not installed). It includes one skill named `impeccable` whose description matches `pbakaus/impeccable` (critique, audit, polish, harden, animate, and the rest). Same project, not a namesake. The catalog listing we read did not show a price; the open-source skill is free, Pro is the paid add-on. Do not install it. |

## Takeaways worth keeping (folded into [../principles/](../principles/))

Most of the tool recap was already in the InsiderForce note (audit/bolder/quieter, 62-rule detector, hooks, no-install verdict). Only genuinely new rules were added:

1. **Anti-slop rebound.** Fixing Inter / purple-to-blue / card-in-card can land on a new default: cream or parchment canvas plus large italic serif headlines. A detector flag for `cream-palette` or `italic-serif-display` describes that rebound; it is not a verdict on a chosen brand. [anti-slop-audit.md](../principles/anti-slop-audit.md) ANT-15 (extends ANT-9).
2. **Steer volume on the one rich moment.** Bolder when a screen feels empty (density, color, texture in the authored layer); quieter when it feels loud (reduce chrome and competing accents). Do not restyle the whole product. [ui-craft.md](../principles/ui-craft.md) UI-24 (extends UI-2, UI-23).
3. **Several iteration rounds.** One detector pass or one fix is not a finished design; one-shotting remains weak. [process.md](../principles/process.md) PRO-19 (extends ANT-12).

## How this applies to LucraCalda

LucraCalda's chosen world is exactly what this newer detector would flag if we treated it as law: paper canvas `#FAF7F2`, Fraunces headings, Plus Jakarta Sans UI, espresso `#1C120E`, carmim `#C42B56`, emerald `#157347`, copper `#B86B23` / copper text `#8F4F14`. Tales already locked the v4.2 auth/landing/paywall direction: Visual copy as the base, v5 deleted, denser "walking wall" of icons, no circled title word, more color, and a veil at **70% opacity with a 2px blur** so the wall stays visible but quiet. Login, cadastro, recovery, landing and subscription/paywall are in review; empty states and recipe/ingredient forms are still ahead.

Concrete checks to run on the v4.2 screens (direction pass, before polish):

1. **Do not "fix" the paper.** `#FAF7F2` stays. A `cream-palette` / "AI beige" flag would be a false positive on a chosen token, not a defect (ANT-9, ANT-15).
2. **Keep Fraunces roman.** Do not slip into an all-italic display headline, a scripty hero, or another circled/decorated title word (Tales rejected the circle). `italic-serif-display` names Fraunces; that rule applies only to unchosen italic hero type, not to roman Fraunces on a pricing app.
3. **Don't let the rebound become the new slop.** Cream + italic serif + an empty centered form is the parchment cliché. v4.2 has to stay specific: caderno/atelier wall, token color (carmim, emerald, copper) in the authored moment, greeting "Que bom te ver de novo".
4. **Veil and wall.** The 70%/2px veil must still let icon shapes read (not smear, not vanish). Decoration cannot steal contrast from type or fields (A11Y-3, MOT-20).
5. **Bolder vs quieter by surface.** Landing and paywall (persuade) may carry more color and density in one moment. Login, cadastro and recovery (operate) keep quiet fields and buttons; the wall+veil is their one rich moment, not louder chrome (UI-23, UI-24). Tales asked for less emptiness and more color: put that into the wall and token accents, not into purple-blue gradients, glass stacks, or card-in-card (ANT-1, ANT-3, ANT-5).
6. **Second pass after the direction is approved.** One audit is not enough (PRO-19). Re-check leftover generic-AI tells *and* parchment-cliché tells before a polish pass.

Install verdict is unchanged: **checklist only, do not install Impeccable or the Cursor plugin, and do not start an Impeccable Pro trial.** Hooks, a downloaded binary, default telemetry, and a paid plan that asks for a card are all reasons to wait for Tales's OK, and the screens still live in OpenPaper on Designer's computer.

## Proposed change to `design-anti-slop-and-craft` (not applied)

Do not edit the skill in this pass. Suggested addition, for a later skill sync if Tales wants it:

After the signs-list paragraph in **§1 Audit**, add:

> Also watch the anti-slop rebound: cream or parchment canvases and large italic serif headlines are a newer default after Inter / purple-gradient slop is removed. Do not "fix" a product's chosen warm paper canvas or chosen serif just because a detector flags `cream-palette` or `italic-serif-display`. On LucraCalda, `#FAF7F2` and roman Fraunces stay; flag only an unchosen all-italic display title, a circled or decorated title word, or generic parchment cliché. One audit pass is not a finished design — iterate more than once (ANT-15, PRO-19).

In **§3 Type**, extend the existing "No italic word inside a roman heading" line with: "Do not set a whole display headline in italic serif as a tasteful default."

## Verdict

Useful as a warning, not as a new tool. Impeccable was already in the repo as a checklist; this Better Stack recap is what makes the rebound explicit, and official rules (`cream-palette`, `italic-serif-display`, the latter naming Fraunces) would false-flag LucraCalda's paper canvas and serif if we obeyed them blindly. Keep the v4.2 world, run the checks above, and leave the Cursor plugin and Impeccable Pro alone.

No money was spent and nothing was installed or run from this repo or the catalog.
