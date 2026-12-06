---
name: Design anti-slop and craft
description: >-
  Use at the start of any UI, logo, or visual design review or spec: audit for
  AI-design tells, write a five-line direction and wait for go-ahead, then apply
  quiet-chrome, type, copy, state, and motion craft rules. Complements
  rian-dutra-design and emil-design-eng.
---
# Design anti-slop and craft

Load this together with `rian-dutra-design` (problem, audience, direction) and `emil-design-eng` (motion and component craft). Those stay primary. This skill is the anti-slop audit and the extra craft rules absorbed from Unslop, Hallmark Floor, Astryx design specs, and Hairline.

Source notes and original files (snapshots) live at `/home/box/agent-data/reference/design-tools/NOTES.md`. Unslop-adapted steps must credit Damir Sokolovsky, Unslop, CC BY 4.0, https://github.com/heydamir/unslop. Hairline rules are paraphrased from Lucas Marques, MIT, https://github.com/lucasmarkes/hairline.

Do not install theme packs, component catalogs, or design-system libraries into a product that already has a brand and a stack. Treat those as checklists and reference, not as palettes or code to drop in. Do not connect a paid MCP or spend credits without the owner's OK.

## 1. Audit before you change anything

Walk `design-tools/unslop/skills/unslop/references/signs.md` (and Hallmark Floor if the work is a marketing surface). List each tell and where it lives: purple-blue gradients, glow, gradient text, glass plus colored shadow, emoji-as-icon, card-in-card, default Inter/Roboto with no art direction, invented metrics, hype words, tracked small-caps labels.

If the work is already good, say so and suggest at most two or three small refinements. Do not restyle it just to be different.

## 2. Write a five-line direction and stop

1. Product — what it does, for whom.
2. Character — two or three concrete words. Ban "clean", "modern", "minimal" as the whole character.
3. World — the audience's real objects and places, not a generic metaphor.
4. Moments — the one or two places that may be visually rich.
5. Signature — one detail only this product would have.

Present the direction. Do not start a polish pass until the owner says go.

## 3. Craft rules (once you have the go-ahead)

- **Quiet chrome, one rich moment.** Color, texture and craft live in one or two content moments. Navigation, fields and buttons stay quiet. If everything is highlighted, nothing is.
- **Tokens only.** Color and type go through the product's tokens. No leftover magic values. Borders are hairlines (about 6–10% of the darkest ink), not neon.
- **Existing brand wins over generic "app grey".** If the product already has a chosen canvas, type, or greeting, keep them. A login greeting is the job of that screen; do not flatten owner-approved copy into a generic "Log in".
- **Spacing on a 4px grid.** Same row height and gap in a list. Space inside a group is tighter than space between groups.
- **Type.** At most two families. Sentence case. No italic word inside a roman heading, no negative tracking on small text. Numbers use `tabular-nums` and one format. Accent-colored text still meets 4.5:1 contrast.
- **Copy is honest and specific.** Headlines could not be swapped onto another product. No "supercharge / seamless / unlock / magic". Never invent a metric, testimonial, logo or customer count. Changes name their baseline.
- **Every control has rest, hover, press, focus, disabled and loading.** Loading must not jump the layout (button keeps its width). `:focus-visible` is instant. Hit targets stay at least 44px and are tested against the rest pose, not the in-flight pose.

## 4. Motion

Motion explains a change; it is not decoration.

- Animate only `transform` and `opacity`. Never width, height, top, left, or `transition: all`.
- Short ease-out for a discrete change; a spring only while a target is still moving. Press is `scale(0.97)` in about 160ms.
- At most one entrance per screen: a short fade-and-rise with a small stagger (about 30–60ms, non-uniform).
- Loops sleep when settled, offscreen, or while the person is typing.
- `prefers-reduced-motion` shows the end state with no travel (a short cross-fade is enough).

## 5. Figures and rare illustrated marks (Hairline)

Keep pointer-following isometric figures off a mobile product UI. If a rare marketing or empty-state drawing is asked for:

1. Hit areas are tested against the rest pose, or the hover flickers.
2. Stagger by distance from the point of contact, not by list index.
3. Clamp the reach; at maximum intensity the composition still holds and stays in frame.
4. The stroke is the only highlight: no fills, glows or shadows used as emphasis; one place is bright at a time.
5. Rest is designed; the still frame has to work as a thumbnail.
6. Construction stays honest: near solids hide far edges.
7. Loops sleep when offscreen or settled.
8. Two clocks: about 700ms ease-out for a discrete choice; a spring only for a continuous, moving target.
9. Round every corner, then draw less; inner lines stay dimmer than the silhouette.
10. No words inside the figure. Geometry carries identity; names go in a read-out outside the drawing.
