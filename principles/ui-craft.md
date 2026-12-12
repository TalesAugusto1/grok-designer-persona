# UI craft

Related: [motion.md](motion.md), [accessibility.md](accessibility.md), [anti-slop-audit.md](anti-slop-audit.md), [process.md](process.md). Applied: [auth review](../projects/lucracalda/auth-v4-review.md), [v4 handoff](../projects/lucracalda/HANDOFF.md), [owner feedback](../projects/lucracalda/owner-feedback.md).

Source keys: **EMIL** = [skills/emil-design-eng/SKILL.md](../skills/design/emil-design-eng/SKILL.md); **EMIL-UI** = [sources/emil-kowalski-skills/ui-cheatsheet.md](../sources/emil-kowalski-skills/ui-cheatsheet.md); **ANTI** = [skills/design-anti-slop-and-craft/SKILL.md](../skills/design/design-anti-slop-and-craft/SKILL.md); **RIAN** = [skills/rian-dutra-design/SKILL.md](../skills/design/rian-dutra-design/SKILL.md); **IMP** = [Impeccable references](../sources/new-short-insiderforce/impeccable/reference/); **OWNER** = [owner-feedback.md](../projects/lucracalda/owner-feedback.md).

### UI-1 Taste is trained: study why the best interfaces feel good

Taste is trained: study why the best interfaces feel good; unseen details compound; beauty is leverage.

_Source:_ EMIL "Core Philosophy"

### UI-2 Quiet chrome, one rich moment

Quiet chrome, one rich moment. Navigation, fields and buttons stay quiet; color and craft live in 1-2 content moments.

_Source:_ ANTI §3

### UI-3 Tokens only: color and type through the product's tokens

Tokens only: color and type through the product's tokens; borders are hairlines (about 6-10% of darkest ink).

_Source:_ ANTI §3

### UI-4 Spacing on a 4px grid

Spacing on a 4px grid; same row height and gap in a list; space inside a group is tighter than between groups.

_Source:_ ANTI §3

### UI-5 At most two type families

At most two type families; sentence case; no negative tracking on small text; numbers use `tabular-nums` and one format. Apply tabular figures to every number that changes in place (counters, count-ups, live totals, timers), so digits keep their width and the layout doesn't jiggle. Small text is never set in a thin weight (300 or lighter): thin strokes vanish at small sizes.

_Source:_ ANTI §3; [videos/kobi-explains-GYfdEJm8BWY.md](../videos/kobi-explains-GYfdEJm8BWY.md) (tip 3); [videos/charles-liu-M4wg2qUXmu8.md](../videos/charles-liu-M4wg2qUXmu8.md) (tip 13)

### UI-6 Every control has rest, hover, press, focus, disabled and loading states

Every control has rest, hover, press, focus, disabled and loading states; loading never jumps layout (button keeps its width); `:focus-visible` is instant. A money or irreversible action (Assinar Pro, save, send) locks on the first tap and ignores repeats until the request settles; the server must also treat a repeated request as the same one (idempotency key), because a disabled button alone doesn't stop a double charge.

_Source:_ ANTI §3; EMIL "Buttons must feel responsive"; [videos/kobi-explains-GYfdEJm8BWY.md](../videos/kobi-explains-GYfdEJm8BWY.md) (tip 1)

### UI-7 Buttons: transform: scale(0.97) on :active, about 160ms

Buttons: `transform: scale(0.97)` on `:active`, about 160ms. Any pressable element, scale 0.95-0.98.

_Source:_ EMIL "Buttons must feel responsive"

### UI-8 Copy is honest and specific

Copy is honest and specific; headlines could not be swapped onto another product; no "supercharge / seamless / unlock / magic"; never invent metrics, testimonials or counts.

_Source:_ ANTI §3

### UI-9 Hit targets at least 44px, tested against the rest pose

Hit targets at least 44px, tested against the rest pose.

_Source:_ ANTI §3

### UI-10 Review UI code in a markdown table with Before / After / Why columns, one row per…

Review UI code in a markdown table with Before / After / Why columns, one row per issue.

_Source:_ EMIL "Review Format (Required)"

### UI-11 Never animate from scale(0)

Never animate from `scale(0)`; start from 0.9-0.95 with opacity. Popovers scale from their trigger; modals stay centered.

_Source:_ EMIL "Never animate from scale(0)", "origin-aware"

### UI-12 Use blur (under 20px) to mask a crossfade that feels off

Use blur (under 20px) to mask a crossfade that feels off.

_Source:_ EMIL "Use blur to mask imperfect transitions"

### UI-13 Tooltips: delay on first hover, instant on adjacent ones

Tooltips: delay on first hover, instant on adjacent ones.

_Source:_ EMIL "Tooltips"

### UI-14 Gestures: dismiss by velocity (> about 0.11) not only distance

Gestures: dismiss by velocity (> about 0.11) not only distance; damp at boundaries; pointer capture while dragging; ignore extra touch points.

_Source:_ EMIL "Gesture and Drag Interactions"

### UI-15 Show password rules as a live checklist that ticks off while typing, not an error…

Show password rules as a live checklist that ticks off while typing, not an error after submit (applied in LucraCalda auth).

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md)

### UI-16 Set input types and autocomplete attributes so password managers and the phone…

Set input types and autocomplete attributes so password managers and the phone keyboard help (`type=email`, `autocomplete=current-password` / `new-password`, `enterkeyhint`).

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md)

### UI-17 Keep the primary action pinned above the keyboard on mobile forms

Keep the primary action pinned above the keyboard on mobile forms; during loading only the button changes.

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md)

### UI-18 Fewer steps: prefer one-tap social sign-in when it ships

Fewer steps: prefer a one-tap social path when the product ships it; ask for business data after sign-up, where it is used. **LucraCalda launch:** hide Google sign-in (button and divider off Login and Cadastro) until Tales or Money Maker re-enable it.

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md); RIAN "Fewer choices, fewer steps"; OWNER 2026-12-06 22:43

### UI-19 Design the whole flow, not only the happy screens: new-password and expired-link…

Design the whole flow, not only the happy screens: new-password and expired-link states must exist.

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md)

### UI-20 Design user, system and agentic states separately

Design user, system and agentic states separately; 16px minimum for mobile inputs.

_Source:_ [Astryx design specs](../sources/design-tools/astryx/docs/) summarised in [design-tools NOTES](../sources/design-tools/NOTES.md) §1

### UI-21 Polish the whole path: neighbouring mental models, terminology, states, content…

Polish the whole path: neighbouring mental models, terminology, states, content lengths and input methods users really meet. Do not perfect one corner while the rest is below the bar.

_Source:_ IMP polish.md §2-4

### UI-22 Fix drift at the narrowest correct level: missing token, one-off implementation,…

Fix drift at the narrowest correct level: missing token, one-off implementation, conceptual mismatch or local defect.

_Source:_ IMP polish.md §1

### UI-23 Choose the review mode by surface: operate/read surfaces get precision and restraint

Choose the review mode by surface: operate/read surfaces get precision and restraint; persuade/experience surfaces get bold distinct work. A pricing app's core screens are "operate".

_Source:_ IMP [mode-operate.md](../sources/new-short-insiderforce/impeccable/reference/mode-operate.md), [mode-persuade.md](../sources/new-short-insiderforce/impeccable/reference/mode-persuade.md)

### UI-24 Steer volume on the one rich moment: bolder when a screen feels empty, quieter when…

Steer volume on the one rich moment: bolder when a screen feels empty (more density, color or texture in the authored layer); quieter when it feels loud (reduce chrome and competing accents first). Do not restyle the whole product to make a single screen louder or softer. On LucraCalda, landing and paywall may carry more color; login, cadastro and recovery keep quiet fields, with the icon wall and veil as their one moment.

_Source:_ IMP bolder.md / quieter.md; [videos/betterstack-J1RYxganY20.md](../videos/betterstack-J1RYxganY20.md); extends [UI-2](ui-craft.md), [UI-23](ui-craft.md)

### UI-25 Dark or coloured panels: light stroke-only icon walls, never dark silhouettes

On dark or coloured panels, use light outlines at very low opacity (LucraCalda: white at ~0.12, stroke-width ~1.5, fill none). Never dark filled silhouettes — they turn into muddy blobs and clash with paper-side outlines.

_Source:_ OWNER 2026-12-06 23:40; extends [UI-2](ui-craft.md), [UI-24](ui-craft.md)

### UI-26 One icon wall: one library, one line weight, fade out behind text

A decorative icon wall uses one icon set with one line weight. Fade or mask it so headlines and cards stay clean (radial mask transparent near content, full at the edges). Tile pitch should read as a dense pattern, not sparse stamps.

_Source:_ OWNER 2026-12-06 23:40, 21:03; extends [UI-25](ui-craft.md)

### UI-27 Veil between icon wall and content: quieter wall, icons still recognizable

When a frosted veil sits between the icon wall and content, keep icons recognizable — not obliterated. Too much opacity or blur makes the wall a mush. **LucraCalda lock:** veil ~70% with ~2px blur; icons ~20–25% larger than the first sparse pass.

_Source:_ OWNER 2026-12-06 21:21–22:07; extends [UI-24](ui-craft.md), [A11Y-3](accessibility.md)

### UI-28 Split-panel wall fade centers on the real panel edge, including corner arcs

On a split panel, center the wall fade on the actual panel edge (including rounded corners), not the panel mid-point. Coloured-side icons go to 0 at the edge; paper-side icons rise from 0 at that same edge. No icon clipped by the seam or corner radius. LucraCalda desktop cadastro: ~80 px fade each side, centered on the coloured panel's right edge.

_Source:_ OWNER 2026-12-07 00:20; extends [UI-26](ui-craft.md)

### UI-29 OpenPaper: paint walls as backgrounds on the panel and form, not artboard-absolute

In OpenPaper, paint icon walls and seam fades as backgrounds on the panel and the form. A `position:absolute` child at the artboard origin will overlap the wrong panel and break [UI-28](ui-craft.md).

_Source:_ OWNER 2026-12-07 00:20

### UI-30 Dense walking-wall pattern; never a hand-drawn circle around a title word

Auth and paper backgrounds need thicker strokes, tighter spacing and more icon variety — a dense "walking wall", not sparse scattered marks. Do not put a hand-drawn circle around a title word (rejected on LucraCalda). Screens that feel empty should push carmim, emerald, copper and their tints more boldly on the paper base rather than adding chrome.

_Source:_ OWNER 2026-12-06 21:03; extends [UI-24](ui-craft.md), [UI-26](ui-craft.md)

### UI-31 White chips on coloured heroes stay low-opacity enough for contrast

White chips and badges on coloured heroes need opacity low enough that text still clears ~4.5:1 (LucraCalda: ~10%, not 16–18%). Measure after any hero tint change; see [A11Y-1](accessibility.md) and [A11Y-2](accessibility.md).

_Source:_ OWNER 2026-12-06 22:43; extends [A11Y-1](accessibility.md)

### UI-32 Empty states: one card, one action, the dark panel shows the ghost of the result

A first-use empty state is one white card (outline icon in a tinted tile, serif headline, one sentence, one primary action, at most one quiet link). On desktop the one dark panel stays and shows the ghost of what the screen will produce ("R$ –,––", dimmed rows), so the empty state also says what the user gets. No illustration. "No results" is a different state: no ghost panel, no new primary action, only "Limpar busca". "Missing data" (settings not set) points to the screen that fixes it.

_Source:_ OWNER 2026-12-09 (Money Maker approved direction frames 24-26); extends [UI-24](ui-craft.md); see `projects/lucracalda/forms-v4.2/`

### UI-33 Forms: the save action lives in the live result; inherited values are read-only with a link

When a form feeds a computed result (price ticket, cost per kg), put the primary save button inside that sticky result (desktop) or a sticky bottom bar with a "Ver detalhes" sheet (mobile), so the screen keeps one primary action. Values inherited from another screen (margin from Conta) show read-only with a "Mudar em {{tela}} ›" link instead of a disabled field. Optional cost rows (fixed costs) appear only when above zero.

_Source:_ OWNER 2026-12-09 (Money Maker answers 1-3); extends [UI-17](ui-craft.md)

### UI-34 Validation: inline first, summary only for two or more, never block the layout

Validate on blur and on submit. Inline error under the field (border + soft ring + icon + a message that says what to do). Show a summary banner only when two or more fields fail, with links that focus each field; focus the first invalid field. The result panel shows its incomplete state, the save button stays enabled, and while saving it keeps its width, disables fields and shows a spinner.

_Source:_ OWNER 2026-12-09; extends [UI-19](ui-craft.md), [UI-20](ui-craft.md)

### UI-35 Destructive confirms name the impact, use the dark neutral button, never the brand action colour

A delete confirm lists what depends on the item (recipes that use the ingredient) and states the real consequence as the data model implements it. The confirm button is the espresso (dark neutral) button; the brand action colour (carmim) stays reserved for the primary create/save action. Modal on desktop, bottom sheet on mobile, focus trap, Esc/scrim cancels.

_Source:_ OWNER 2026-12-09 (Money Maker answer 5); extends [UI-20](ui-craft.md)

### UI-36 One dominant moment per section, tied together by one shared thread

When the components are fine but the page "doesn't work", fix the composition, not the parts. Give each section one dominant object (a panel with a real product artefact, a single dark plan card) instead of several equal tinted blocks. Run one concrete value through the sections (LucraCalda: the R$ 3,80 brigadeiro from the ticket, to the Zap message, to the Pro price comparison) so the page reads as one argument. Repeat the same intro structure (editorial split H2/lead) across sections and give the gaps between sections a clear rhythm (96 px desktop, 64 px mobile).

_Source:_ OWNER 2026-12-10 ("components good, composition doesn't work"); [landing-pricing-v3](../projects/lucracalda/landing-pricing-v3.md); extends [UI-24](ui-craft.md), [ANT-3](anti-slop-audit.md)

### UI-37 Two-plan pricing: the recommended plan dominates, the alternative is quiet, and rows still align

Give the recommended plan more width (7/12 vs 5/12), the dark surface, the larger price, the shadow and the filled CTA. The alternative gets the canvas, a border, no shadow and an outline button. Fix the head height and the price box height (bottom-aligned) on both cards so the feature rows line up across them. Any value comparison next to the price must use honest arithmetic on a sample the page already showed.

_Source:_ [landing-pricing-v3](../projects/lucracalda/landing-pricing-v3.md); extends [ANT-8](anti-slop-audit.md)

### UI-38 Consumer marketing: organic and human over grids of boxes

For consumer and brand-led marketing sections (LucraCalda landing), avoid layouts that read as a grid of squared boxes: editorial splits, tier cards, icon tiles, card walls. Prefer one huge statement or number as the hero of the section, sentences instead of feature grids, and hand-drawn objects from the audience's world (receipt, Zap bubble, brigadeiros, whisk, piping bag) placed loosely and slightly tilted, with one consistent stroke and flat brand fills. Pricing can drop tier cards entirely: one big price, the free plan as a single sentence with its own small CTA. Never redraw a mark the owner already rejected (the circle scribble around a word). For LucraCalda this supersedes the card layout in [UI-37](ui-craft.md) on the landing; UI-37 still applies to in-app plan screens.

_Source:_ OWNER 2026-12-10 ("too much grid/squared, we need something more organic and human like"; picked Gumroad pricing; approved v4 "perfect!"); [landing-pricing-v4-gumroad](../projects/lucracalda/landing-pricing-v4-gumroad.md); extends [UI-36](ui-craft.md), [ANT-3](anti-slop-audit.md)

### UI-39 Balanced headlines, pretty paragraphs: no orphan words

Headlines and short display text (up to about 4 lines) get `text-wrap: balance` so lines come out even. Paragraphs, leads and card descriptions get `text-wrap: pretty` to avoid a single word on the last line. Don't balance long body text. `balance` is safe everywhere current; `pretty` is ignored by Firefox, so treat it as an enhancement and still check headlines at mobile widths, where Fraunces draws wider than in design tools.

_Source:_ [videos/kobi-explains-GYfdEJm8BWY.md](../videos/kobi-explains-GYfdEJm8BWY.md) (tip 2)

### UI-40 Optimistic updates only for low-risk, reversible actions, with a visible rollback

For quick, low-risk, reversible changes (edit an ingredient price inline, toggle, rename, reorder), show the new state on the tap instead of waiting for the server. If the request fails, restore the previous state and say what happened next to the item, so the rollback is never silent. Don't use it for payments, deletes with consequences, or anything where a wrong "done" misleads; those wait for the server and follow [UI-6](ui-craft.md) / [UI-35](ui-craft.md). LucraCalda is on Solid 1.9, which has no built-in optimistic primitive, so this is a spec for Dev, not a one-line API.

_Source:_ [videos/kobi-explains-GYfdEJm8BWY.md](../videos/kobi-explains-GYfdEJm8BWY.md) (tip 5); extends [UI-20](ui-craft.md)

### UI-41 Review screens on a stress matrix, not one phone

Visual review of a screen covers at least: the smallest common phone (320–375 px wide, iPhone SE class), system text at 200% (Android font scale / iOS largest Dynamic Type), and the longest realistic strings (long recipe and ingredient names, R$ 1.234,56 values). Check that nothing clips, overlaps, truncates money or pushes the primary action off screen; text should wrap or reflow, never shrink below the scale. Every screenshot set for a LucraCalda PR includes these three variants alongside the default 390 px frame. Also check that the page never scrolls sideways (it otherwise wiggles on phones) and that button labels stay on one line at 320–360 px.

_Source:_ [videos/maxcarrau-tiktok-7717408281802837266.md](../videos/maxcarrau-tiktok-7717408281802837266.md); extends [UI-39](ui-craft.md); [videos/charles-liu-M4wg2qUXmu8.md](../videos/charles-liu-M4wg2qUXmu8.md) (tips 5 and 12)

### UI-42 Pre-publish polish checklist: alignment edges, hue, shadows, fades, svh, share preview

Before a screen or page is called finished, run this last pass:
- **Alignment edges:** line elements up on shared left edges; one stray edge is what looks off. Count the distinct edges in a column and merge them.
- **One hue per ramp:** all shades of a neutral or tint share the same hue; mixed cool and warm grays are a common AI tell. LucraCalda's neutrals stay warm (espresso/paper family).
- **Tint shadows on colour:** a shadow on a coloured surface takes a darker tint of that surface, not neutral gray, which looks dirty.
- **Eased fades:** a fade or gradient mask to transparent uses eased stops; a straight linear fade leaves a visible hard line.
- **Fade overlaps as a group:** overlapping elements (avatar stacks, stacked chips) fade as one group, otherwise fading each one reveals the overlaps.
- **Highlights stick out:** an active-row highlight or marker extends slightly past the text instead of pushing the text sideways.
- **Full-height sections in svh:** use `100svh` (small viewport height), not `100vh`, so mobile browser bars hiding and showing don't make the page jump.
- **Share preview:** public pages get a title, description, meta tags and a preview image, because that is what Google and shared links (WhatsApp, group chats) show.
- Also: button labels on one line and no sideways scroll ([UI-41](ui-craft.md)), no thin small text ([UI-5](ui-craft.md)), keep the focus ring ([A11Y-6](accessibility.md)), urgency in words not only red ([A11Y-9](accessibility.md)), tokens only ([UI-3](ui-craft.md)).

_Source:_ [videos/charles-liu-M4wg2qUXmu8.md](../videos/charles-liu-M4wg2qUXmu8.md) (tips 1, 2, 4, 6, 8, 9, 15, 16)
