# Accessibility

Related: [ui-craft.md](ui-craft.md), [motion.md](motion.md), [brand-logo.md](brand-logo.md).

Source keys: **EMIL** = [skills/emil-design-eng/SKILL.md](../skills/design/emil-design-eng/SKILL.md); **ANTI** = [skills/design-anti-slop-and-craft/SKILL.md](../skills/design/design-anti-slop-and-craft/SKILL.md); **HANDOFF** = [projects/lucracalda/HANDOFF.md](../projects/lucracalda/HANDOFF.md) §8; **NOTES** = [sources/design-tools/NOTES.md](../sources/design-tools/NOTES.md).

### A11Y-1 Text contrast at least 4.5:1 (3:1 only for 18.66px bold or larger)

Text contrast at least 4.5:1 (3:1 only for 18.66px bold or larger). Accent-coloured text also meets 4.5:1.

_Source:_ HANDOFF §8; ANTI §3

### A11Y-2 LucraCalda measured pairs: carmim on canvas 5.13, emerald on white 5.87,…

LucraCalda measured pairs: carmim on canvas 5.13, emerald on white 5.87, ink-muted on canvas 5.86. Copper `#B86B23` fails on light (3.6-3.8:1): use copper-ink `#8F4F14` (5.66:1) for copper text; plain copper only for fills, icons, large text on dark.

_Source:_ HANDOFF §8

### A11Y-3 Decorative layers (watermark, ruling) must not change text or field contrast

Decorative layers (watermark, ruling) must not change text or field contrast; re-check 4.5:1 with the layer applied.

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md)

### A11Y-4 prefers-reduced-motion: fewer and gentler, not zero

`prefers-reduced-motion`: fewer and gentler, not zero. Keep opacity and colour changes that aid comprehension, remove travel; the end state must still show (a hand-drawn circle appears already drawn).

_Source:_ EMIL "prefers-reduced-motion"; ANTI §4

### A11Y-5 Hit targets at least 44px tall, tested against the rest pose

Hit targets at least 44px tall, tested against the rest pose.

_Source:_ ANTI §3; NOTES (Astryx/Hairline)

### A11Y-6 :focus-visible is instant and visible on every control

`:focus-visible` is instant and visible on every control.

_Source:_ ANTI §3

### A11Y-7 Mobile inputs at least 16px (also stops iOS zoom)

Mobile inputs at least 16px (also stops iOS zoom); correct `type`, `inputmode`, `autocomplete`, `autocapitalize`, `enterkeyhint`.

_Source:_ NOTES §1 (Astryx); [auth review](../projects/lucracalda/auth-v4-review.md)

### A11Y-8 Hover-only effects are gated behind (hover: hover) and (pointer: fine)

Hover-only effects are gated behind `(hover: hover) and (pointer: fine)`; never rely on hover for meaning on touch.

_Source:_ EMIL "Touch device hover states"

### A11Y-9 Errors say what happened and offer a way out ("Receber link de acesso"), shown as…

Errors say what happened and offer a way out ("Receber link de acesso"), shown as one banner, not three signals at once; do not rely on red borders alone.

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md); [Impeccable clarify.md](../sources/new-short-insiderforce/impeccable/reference/clarify.md)

### A11Y-10 Remove the assumption of gender in copy ("Bem-vinda" excluded the user

Remove the assumption of gender in copy ("Bem-vinda" excluded the user; owner chose "Que bom te ver de novo").

_Source:_ [auth review](../projects/lucracalda/auth-v4-review.md)

### A11Y-11 Content readable at rest, without script and under reduced motion: motion only…

Content readable at rest, without script and under reduced motion: motion only adds to a page that is already whole.

_Source:_ [taste-skill motion.md](../sources/new-short-insiderforce/taste-skill/references/motion.md)
