# Anti-slop audit

Run this before any delivery (spec, screen critique, Instagram/ad, Cursor prompt). Related: [process.md](process.md), [ui-craft.md](ui-craft.md), [brand-logo.md](brand-logo.md).

Source keys: **ANTI** = [skills/design-anti-slop-and-craft/SKILL.md](../skills/design/design-anti-slop-and-craft/SKILL.md); **SIGNS** = [Unslop signs.md](../sources/design-tools/unslop/skills/unslop/references/signs.md) (CC BY 4.0, Damir Sokolovsky); **HALL** = [Hallmark gates.md](../sources/design-tools/hallmark/skills/hallmark/references/gates.md) (MIT); **IMP** = [Impeccable craft-floor.md](../sources/new-short-insiderforce/impeccable/reference/craft-floor.md) (Apache-2.0); **TASTE** = [taste-skill SKILL.md](../sources/new-short-insiderforce/taste-skill/SKILL.md) (MIT).

### ANT-1 Walk the signs list and name each tell and where it lives: purple-blue gradients,…

Walk the signs list and name each tell and where it lives: purple-blue gradients, glow, gradient text, glass plus coloured shadow, emoji-as-icon, card-in-card, default Inter/Roboto with no art direction, invented metrics, hype words, tracked small-caps labels.

_Source:_ ANTI §1; SIGNS

### ANT-2 If the work is already good, say so

If the work is already good, say so; suggest at most 2-3 small refinements; do not restyle just to be different.

_Source:_ ANTI §1

### ANT-3 Ban identical icon+heading+text card grids as page structure

Ban identical icon+heading+text card grids as page structure; nested cards are always wrong.

_Source:_ IMP craft-floor.md "Page scaffolds"

### ANT-4 Ban the hero-metric template (big number, small label, supporting stats), eyebrow…

Ban the hero-metric template (big number, small label, supporting stats), eyebrow labels above every heading, and 01/02/03 section numbers unless sequence carries information.

_Source:_ IMP craft-floor.md

### ANT-5 Ban gradient text, decorative glass/blur, one-sided coloured side-stripe borders,…

Ban gradient text, decorative glass/blur, one-sided coloured side-stripe borders, hard offset shadows outside a neobrutalist world, decorative sparklines and progress rings standing in for content.

_Source:_ IMP craft-floor.md "Surface habits"

### ANT-6 Ban Unicode glyphs or emoji as icons

Ban Unicode glyphs or emoji as icons; draw icons from a real library or authored SVG in one stroke weight. (LucraCalda v4 note: letter monograms on tiles were a known simplification; illustrated icons were the spec.)

_Source:_ IMP craft-floor.md; [HANDOFF](../projects/lucracalda/HANDOFF.md)

### ANT-7 System display faces (Impact, Arial Black, default platform sans) are not an…

System display faces (Impact, Arial Black, default platform sans) are not an own-world display voice; self-host a matching face. LucraCalda uses Fraunces + Plus Jakarta Sans.

_Source:_ IMP craft-floor.md

### ANT-8 Copy and claims: never invent testimonials, logos, customer counts or metrics

Copy and claims: never invent testimonials, logos, customer counts or metrics; name the baseline of any change.

_Source:_ ANTI §3; HALL gates (no invented metrics)

### ANT-9 Adapt, don't obey: a warm tinted canvas (#FAF7F2) is brand, not slop

Adapt, don't obey: a warm tinted canvas (#FAF7F2) is brand, not slop; a login greeting is the job of that screen; Fraunces headings may be heavier than the 400-500 weights Unslop prefers. Check each tool rule against the product's chosen world first. See also ANT-15 for detector flags that name this look.

_Source:_ [design-tools NOTES](../sources/design-tools/NOTES.md) §5 conflicts

### ANT-10 Marketing-site rules (hero must fit 1280x800, about 80 words per screen, capped…

Marketing-site rules (hero must fit 1280x800, about 80 words per screen, capped centred container, shader backgrounds, photographs-led heroes, 1440px section-per-screen) do not apply to the mobile pricing app.

_Source:_ [design-tools NOTES](../sources/design-tools/NOTES.md) §2; TASTE (company-website scope)

### ANT-11 Unslop's nine passes in order: spacing, color, icons, copy, type, layout,…

Unslop's nine passes in order: spacing, color, icons, copy, type, layout, details, visuals, motion. Use as audit order; the full rebuild of app screens belongs to Tales and Cursor in OpenPaper unless Tales asks Designer to drive it.

_Source:_ [design-tools NOTES](../sources/design-tools/NOTES.md) §5; UNSLOP SKILL

### ANT-12 Verify by looking at the rendered result at the sizes it ships

Verify by looking at the rendered result at the sizes it ships; a detector or checker result is defect evidence, not proof of quality. A clean first pass, or one fix, is also not finished work — see PRO-19.

_Source:_ IMP polish.md §2; TASTE "gate" ([gate.md](../sources/new-short-insiderforce/taste-skill/references/gate.md)); [videos/betterstack-J1RYxganY20.md](../videos/betterstack-J1RYxganY20.md)

### ANT-13 A generic stock-style decoration with no job (for example three cake tiles on…

A generic stock-style decoration with no job (for example three cake tiles on Login) is removed; decoration must be something the object would really have.

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md); NOTES (Hairline rule 10)

### ANT-14 Give the tool an aesthetic opinion: choose type, palette and one signature from…

Give the tool an aesthetic opinion: choose type, palette and one signature from the product's world rather than the model's default (the "Taste" idea).

_Source:_ TASTE intro; [videos/insiderforce-0JZtdAtJiyk.md](../videos/insiderforce-0JZtdAtJiyk.md)

### ANT-15 Anti-slop rebound: cream/parchment plus large italic serif is a new default, not a…

Anti-slop rebound: fixing Inter, purple-to-blue gradients and card-in-card can land on a new default — a cream or parchment canvas with large italic serif headlines. Impeccable now flags that look (`cream-palette`, `italic-serif-display`; the latter names Fraunces among others). Those flags describe the rebound; they are not a verdict on a chosen brand. Do not abandon LucraCalda's `#FAF7F2` paper or roman Fraunces headings to satisfy a detector. Flag only an unchosen all-italic display title, a decorated title word, or generic parchment cliché.

_Source:_ [videos/betterstack-J1RYxganY20.md](../videos/betterstack-J1RYxganY20.md); IMP README "tasteful default"; [CLI 2.2.0](https://github.com/pbakaus/impeccable/releases/tag/cli-v2.2.0) `cream-palette`; [PR #129](https://github.com/pbakaus/impeccable/pull/129) `italic-serif-display`
