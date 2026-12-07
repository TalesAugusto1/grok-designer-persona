# UI craft

Related: [motion.md](motion.md), [accessibility.md](accessibility.md), [anti-slop-audit.md](anti-slop-audit.md), [process.md](process.md). Applied: [auth review](../projects/lucracalda/auth-v4-review.md), [v4 handoff](../projects/lucracalda/HANDOFF.md).

Source keys: **EMIL** = [skills/emil-design-eng/SKILL.md](../skills/design/emil-design-eng/SKILL.md); **EMIL-UI** = [sources/emil-kowalski-skills/ui-cheatsheet.md](../sources/emil-kowalski-skills/ui-cheatsheet.md); **ANTI** = [skills/design-anti-slop-and-craft/SKILL.md](../skills/design/design-anti-slop-and-craft/SKILL.md); **RIAN** = [skills/rian-dutra-design/SKILL.md](../skills/design/rian-dutra-design/SKILL.md); **IMP** = [Impeccable references](../sources/new-short-insiderforce/impeccable/reference/).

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

At most two type families; sentence case; no negative tracking on small text; numbers use `tabular-nums` and one format.

_Source:_ ANTI §3

### UI-6 Every control has rest, hover, press, focus, disabled and loading states

Every control has rest, hover, press, focus, disabled and loading states; loading never jumps layout (button keeps its width); `:focus-visible` is instant.

_Source:_ ANTI §3; EMIL "Buttons must feel responsive"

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

### UI-18 Fewer steps: offer "Continuar com Google" first

Fewer steps: offer "Continuar com Google" first; ask for business data after sign-up, where it is used.

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md); RIAN "Fewer choices, fewer steps"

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
