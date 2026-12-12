# Motion

Related: [ui-craft.md](ui-craft.md), [accessibility.md](accessibility.md), [anti-slop-audit.md](anti-slop-audit.md). Applied: [auth background layer and animation spec](../projects/lucracalda/auth-v4-review.md), [keyframes](../projects/lucracalda/keyframes.css).

Source keys: **EMIL** = [skills/emil-design-eng/SKILL.md](../skills/design/emil-design-eng/SKILL.md); **EMIL-PERF** = [sources/emil-kowalski-skills/performance-cheatsheet.md](../sources/emil-kowalski-skills/performance-cheatsheet.md); **ANTI** = [skills/design-anti-slop-and-craft/SKILL.md](../skills/design/design-anti-slop-and-craft/SKILL.md); **NOTES** = [sources/design-tools/NOTES.md](../sources/design-tools/NOTES.md) (Hairline's ten rules, MIT); **TASTE** = [taste-skill motion.md](../sources/new-short-insiderforce/taste-skill/references/motion.md); **IMP** = [Impeccable animate.md](../sources/new-short-insiderforce/impeccable/reference/animate.md); **GSAP** = [skills/gsap-motion/SKILL.md](../skills/animations/gsap-motion/SKILL.md) (marketing / sequenced JS motion, MIT); **IMG2THREE** = [skills/img2threejs/NOTES.md](../skills/animations/img2threejs/NOTES.md) (reference image → procedural Three.js, Apache-2.0); **REFS** = [sources/design-tools/reference-sites.md](../sources/design-tools/reference-sites.md).

### MOT-1 Ask first: should it animate at all? By frequency: 100+/day none, tens/day remove…

Ask first: should it animate at all? By frequency: 100+/day none, tens/day remove or reduce, occasional standard, rare/first-time may delight. Never animate keyboard-initiated actions.

_Source:_ EMIL "Animation Decision Framework" 1

### MOT-2 Every animation needs a purpose: spatial consistency, state indication,…

Every animation needs a purpose: spatial consistency, state indication, explanation, feedback, preventing jarring change. "It looks cool" on a frequent surface is not one.

_Source:_ EMIL framework 2; IMP animate.md intro ("decoration without purpose is animation debt")

### MOT-3 Easing: entering/exiting = ease-out

Easing: entering/exiting = ease-out; moving on screen = ease-in-out; hover/color = ease; constant motion = linear. Use custom curves (`cubic-bezier(0.23,1,0.32,1)`), never ease-in on UI.

_Source:_ EMIL framework 3

### MOT-4 Durations: press 100-160ms, tooltips 125-200ms, dropdowns 150-250ms,…

Durations: press 100-160ms, tooltips 125-200ms, dropdowns 150-250ms, modals/drawers 200-500ms; UI stays under 300ms. Exit faster than enter.

_Source:_ EMIL framework 4, "Review Checklist"

### MOT-5 Springs only for drag with momentum, interruptible gestures and decorative…

Springs only for drag with momentum, interruptible gestures and decorative "alive" elements; keep bounce 0.1-0.3 (`duration: 0.5, bounce: 0.2`).

_Source:_ EMIL "Spring Animations"

### MOT-6 Two clocks: about 700ms ease-out for a discrete choice

Two clocks: about 700ms ease-out for a discrete choice; a spring only for a continuous, moving target. Nothing linear without a reason.

_Source:_ NOTES (Hairline rule 8); ANTI §5

### MOT-7 Animate only transform and opacity

Animate only `transform` and `opacity`; never width, height, top, left, padding, margin; never `transition: all`. Keep motion smooth, 24 fps or better; below that it looks choppy, which is one more reason to stay on `transform`/`opacity` (compositor) and to check on a low-end phone.

_Source:_ EMIL "Performance Rules"; ANTI §4; [videos/charles-liu-M4wg2qUXmu8.md](../videos/charles-liu-M4wg2qUXmu8.md) (tip 3)

### MOT-8 Use CSS transitions (not keyframes) for interruptible, rapidly triggered UI

Use CSS transitions (not keyframes) for interruptible, rapidly triggered UI; CSS animations beat JS under load; WAAPI for programmatic CSS animation.

_Source:_ EMIL "Use CSS transitions over keyframes", "CSS animations beat JS under load"

### MOT-9 At most one entrance per screen: short fade-and-rise (opacity 0 to 1, translateY…

At most one entrance per screen: short fade-and-rise (opacity 0 to 1, translateY 8px to 0, 300ms ease-out) with stagger 30-80ms, non-uniform (0/50/90/120/150). Never block interaction during stagger.

_Source:_ EMIL "Stagger Animations"; ANTI §4

### MOT-10 Stagger by distance from the point of contact, not by list index

Stagger by distance from the point of contact, not by list index.

_Source:_ NOTES (Hairline rule 2)

### MOT-11 Loops sleep when settled, offscreen, or while the person types

Loops sleep when settled, offscreen, or while the person types; no private `requestAnimationFrame` loop that never stops.

_Source:_ ANTI §4; NOTES (Hairline rule 7)

### MOT-12 Decorative springy or mouse-tracking motion is acceptable only because it is…

Decorative springy or mouse-tracking motion is acceptable only because it is decorative; never on functional data (a bank graph).

_Source:_ EMIL "Spring-based mouse interactions"

### MOT-13 Asymmetric timing: slow where the user is deciding (hold-to-delete 2s linear),…

Asymmetric timing: slow where the user is deciding (hold-to-delete 2s linear), fast where the system responds (200ms ease-out release).

_Source:_ EMIL "Asymmetric enter/exit timing"

### MOT-14 clip-path: inset() is an animation tool: reveals, hold-to-delete, tab colour…

`clip-path: inset()` is an animation tool: reveals, hold-to-delete, tab colour transitions, comparison sliders.

_Source:_ EMIL "clip-path for Animation"

### MOT-15 Match motion to the product's personality: playful can bounce

Match motion to the product's personality: playful can bounce; a professional dashboard is crisp.

_Source:_ EMIL "Cohesion matters"

### MOT-16 One authored motion moment beats repeated section reveals

One authored motion moment beats repeated section reveals; scrolling should move nothing except a deliberately dealt moment; each motion is named with a purpose in the plan and cut if it has none. Content must read whole at rest.

_Source:_ IMP animate.md "Visitor mode"; TASTE "The rule: every page moves, in three places" (adapted: for a mobile app keep only the idea of purpose + one moment)

### MOT-17 Debug in slow motion (2-5x) and frame by frame

Debug in slow motion (2-5x) and frame by frame; test touch interactions on real devices.

_Source:_ EMIL "Debugging Animations"

### MOT-18 Keep pointer-following isometric figures (Hairline) off a mobile product UI

Keep pointer-following isometric figures (Hairline) off a mobile product UI; clamp reach, one highlight at a time, designed rest state.

_Source:_ ANTI §5; NOTES (Hairline rules 3-5)

### MOT-19 Touch devices: gate hover motion behind @media (hover: hover) and (pointer: fine)

Touch devices: gate hover motion behind `@media (hover: hover) and (pointer: fine)`.

_Source:_ EMIL "Touch device hover states"

### MOT-20 Background ornament (notebook ruling, watermark pattern, hand-drawn circle) must…

Background ornament (notebook ruling, watermark pattern, hand-drawn circle) must come from her world, stay under about 6% behind fields, pause while typing, and never change text contrast.

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md) (visual layer); [skills/rian-dutra-design/SKILL.md](../skills/design/rian-dutra-design/SKILL.md) 9

### MOT-21 Landing micro-motion spec: a table per element, one exception for the authored moment

Spec landing motion as a table (element, trigger, property, duration, easing, stagger, reduced-motion fallback). UI feedback stays ≤300 ms ease-out with no bounce: press scale .97 at about 160 ms, hover 150–220 ms, reveals 12–16 px at 240–280 ms fired once. Shadows animate a pseudo-element's opacity. Only the authored moment (e.g. a count-up of the hero value with tabular figures, about 700 ms) may run longer. Reduced motion shows the final state, keeps opacity-only feedback and turns press scale into a colour change. Gate hover with MOT-19 and run GSAP inside `gsap.matchMedia()`.

_Source:_ [landing-pricing-v3](../projects/lucracalda/landing-pricing-v3.md); extends [MOT-16](motion.md), [MOT-10](motion.md), [MOT-19](motion.md)

### MOT-22 "Melt" illustration: animate the shape's length, melt first, idle only after

For a sauce/calda drip or any liquid-like illustration, animate each drip's length instead of scaling it (scaling stretches the round tip and the stroke). Split the compound path into a field fill, edge strokes that skip each drip mouth, and one fill + outline stroke per drip, so every drip can grow independently without breaking the ink line; rebuild the round tip from a length proxy each frame. Sequence: drips start short and melt to full length slowly (2.5–4 s per drip, sine.inOut, staggered with a little seeded random variance for an organic feel), triggered once by ScrollTrigger when about 30% in view (`top 70%`). The subtle ooze loop (100% ↔ 105–108%, 4–6 s yoyo) starts only on each drip's melt completion. Reduced motion: full length, static. Chain narrative moments that share a viewport (the arrow waits for the receipt to finish) instead of letting them fire together.

_Source:_ [landing-pricing-v4-gumroad](../projects/lucracalda/landing-pricing-v4-gumroad.md); extends [MOT-21](motion.md)

### MOT-23 Idle/ambient loops: small but meaningful, after the entrance, paused when unseen

When a screen should not sit fully static, add a few ambient loops that belong to the object (a phone floating, a tag swinging from its string, paper fluttering, brigadeiros bobbing one at a time, a highlight stepping down a list). Keep them low amplitude (≤2° rotation, ≤8px travel) with periods of 3–8s, and give each element its own period and phase (seeded) so nothing pulses in sync. Start each loop only after that element's entrance finishes, and never let it fight the entrance on the same property. Put all loops under one manager that plays a loop only when it is armed, its element is in view, and the tab is visible. Use transform and opacity only. Reduced motion: no idle loops. Don't add new UI (e.g. typing dots) just to have something move.

_Source:_ [landing-pricing-v4-gumroad](../projects/lucracalda/landing-pricing-v4-gumroad.md); extends [MOT-22](motion.md), [MOT-11](motion.md)

### MOT-24 Shared-element view transitions between related screens

When a person opens an item from a list (recipe row → recipe page, plan card → checkout), a short View Transition that morphs the shared element (title, price, thumbnail) keeps the place in context instead of a hard cut. Keep it short (≤300 ms, ease-out) and morph only the shared element, not the whole page. It is progressive enhancement: browsers without support just cut. Turn it off under `prefers-reduced-motion`. Don't add it to frequent navigation ([MOT-1](motion.md)).

_Source:_ [videos/kobi-explains-GYfdEJm8BWY.md](../videos/kobi-explains-GYfdEJm8BWY.md) (tip 4); extends [MOT-2](motion.md), [MOT-21](motion.md)

### MOT-25 Name the micro-transition; pick from a catalogue that fits the product

AI tools and generic prompts rarely add crafted micro-transitions unless asked by name. When specifying motion, name the transition and the detail that makes it read well, for example: number pop-in with staggered digits; text state swap with a soft blur; icon swap with scale and blur; success check or checkbox check drawing itself; error shake with a smaller last shake; input clear with a dissolve; skeleton loader that reveals with a blurred cross-fade; dropdown that grows from its trigger; toast that leaves faster than it arrives. Choose only what fits the product: for LucraCalda, calm feedback on price, save, error and loading; skip gooey, decorative shimmer, confetti on frequent actions, and 3D tilt inside the app. Hover-only effects stay pointer-gated ([MOT-19](motion.md)), and frequency rules still apply ([MOT-1](motion.md)).

_Source:_ [videos/charles-liu-_RPqazVE9H0.md](../videos/charles-liu-_RPqazVE9H0.md); extends [MOT-2](motion.md)
