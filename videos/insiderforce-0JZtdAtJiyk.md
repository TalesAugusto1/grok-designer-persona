# InsiderForce: "Top 3 Claude Code Skills for Non-Designers"

- URL: https://youtube.com/shorts/0JZtdAtJiyk
- Channel: InsiderForce. Uploaded 2026-05-25, 61 s. Absorbed 2026-12-06.
- Raw material: [captions](../sources/new-short-insiderforce/captions/transcript.en.txt), [source folder](../sources/new-short-insiderforce/README.md).
- Note on the source: the short ends in a lead-magnet ("Comment HUMAN and I'll send you the ebook", about making AI copy sound human). That part is engagement bait and was ignored; only the three skills were verified.

## Script (auto-captions, lightly tidied)

> Three Claude Code skills that make you look like a designer overnight. First, **taste skill**. AI interfaces all have the same fonts, same gradients, same "a machine made this" energy. Taste skill fixes the root cause: it gives Claude an actual aesthetic opinion, so what comes out looks like a human designer touched it. Second, **Emil Kowalski's motion skill**. Static UIs feel flat because nothing moves, nothing responds. One command and Claude starts adding real motion, intentional easing, animations that make sense, interfaces that feel alive. Third, **Impeccable**. 20 commands covering typography, color, spacing and layout. A complete design system handed to Claude at once. Run `/polish` before you ship and Claude sweeps your entire UI, tightening every loose detail automatically.

## Claims checked (GitHub API and official docs, 2026-12-06)

| Claim | Finding |
|---|---|
| "Taste skill" gives Claude an aesthetic opinion | Real: [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill), MIT, about 126k stars, v2.5.1 (single skill `design-taste-frontend`). It is aimed at **company/marketing websites** (figma.com or x.ai level), deals a palette, font pair and hero layout, and runs a browser checker and finish gate. |
| Emil Kowalski's motion skill | Real: [emilkowalski/skills](https://github.com/emilkowalski/skills), MIT, about 63k stars. It is a collection (animate, choreograph, review-animations, gestures, etc.), not one skill. Already absorbed in Designer's `emil-design-eng`. |
| Impeccable has "20 commands" | Real but outdated: [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (Paul Bakaus), Apache-2.0, about 123k stars, v4.13.1 now has **24 commands** under one skill: `/impeccable <command>` (critique, audit, polish, harden, animate, typeset, layout, clarify, onboard, distill...). The video's `/polish` is now `/impeccable polish`. |

## Tool facts

| | Taste skill | Impeccable |
|---|---|---|
| What it is | Agent skill that builds distinctive company sites; assets, scripts, references; checker + gate | One agent skill with 24 design commands, a PRODUCT.md/DESIGN.md context, a 62-rule deterministic slop detector, motion/finish reviewer sub-agents |
| Install (not run) | `npx skills add Leonxlnx/taste-skill`, or `/plugin marketplace add Leonxlnx/taste-skill` | `npx impeccable install`, or `/plugin marketplace add pbakaus/impeccable`, or manual copy |
| Cost / API key | Free, MIT. No API key. Node 22+ and Chrome/Edge/Chromium; ffmpeg optional | Free, Apache-2.0. No account, no API key. Anonymous telemetry on by default (opt out: `npx impeccable telemetry off`, `DO_NOT_TRACK=1`); downloads an engine binary on first use |
| Notes | Rules assume marketing pages (1440x900, one section per screen, hero entrance); photographs and shaders policy | Needs Node for `npx`; hooks are offered at install (decline); `live` mode needs a browser |

## Takeaways worth keeping (folded into [../principles/](../principles/))

1. **Give the tool an opinion before it draws** (Taste, Impeccable `shape`/`init`): record product, audience and character first. Same idea as Rian's briefing and Unslop's five-line direction. See [process.md](../principles/process.md) PRO-8.
2. **Review modes** (Impeccable): operate/read surfaces get precision and restraint, persuade/experience surfaces get ambition. LucraCalda's core screens are "operate"; the landing and Instagram assets are "persuade". [ui-craft.md](../principles/ui-craft.md) UI-23.
3. **Polish is refinement, not redesign; triage by severity** (Impeccable polish): functional defects, then missing states, then drift, then visual. [process.md](../principles/process.md) PRO-10, PRO-11.
4. **Craft floor of bans** (Impeccable): identical card grids, hero-metric template, eyebrow labels, gradient text, decorative glass, side-stripe borders, glyph icons, system display faces. [anti-slop-audit.md](../principles/anti-slop-audit.md) ANT-3 to ANT-7.
5. **Motion has a purpose and one authored moment** (Impeccable animate, Taste motion): decoration without purpose is animation debt; content reads whole at rest and under reduced motion. [motion.md](../principles/motion.md) MOT-2, MOT-16; [accessibility.md](../principles/accessibility.md) A11Y-11.
6. **Verify the rendered result at shipped sizes**; a detector result is evidence of defects, not proof of quality. [anti-slop-audit.md](../principles/anti-slop-audit.md) ANT-12.

## Verdicts for LucraCalda (Solid + Tailwind 3.4 + Supabase; warm/handmade; canvas #FAF7F2, espresso #1C120E, carmim #C42B56, Fraunces + Plus Jakarta Sans)

| Tool | Verdict | Why |
|---|---|---|
| Taste skill | **Reference only; do not install.** | Built for marketing websites, deals its own palette/fonts/heroes (would overwrite the chosen brand). Useful only for the Instagram/landing "moment" thinking and the idea of a finish gate. |
| Emil Kowalski skills | **Already adopted.** | In use as `emil-design-eng`; the other 20 sub-skills live in [sources/emil-kowalski-skills/skills](../sources/emil-kowalski-skills/skills/) (choreograph, review-animations, fix-layout-shift, gestures, mobile-native are the most relevant for a mobile app). |
| Impeccable | **Adopt the ideas as a checklist; do not install yet.** | Best match of the three (audit/critique/polish/harden/onboard/clarify map to our review work; Apache-2.0, free, no key). Install is optional later and needs Tales's OK because of the hook offer, telemetry and downloaded binary; it also edits a project's files, and Tales and Cursor own the OpenPaper screens. |

No money was spent and nothing was installed or run from these repos.
