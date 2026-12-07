---
name: gsap-motion
description: >-
  Router for the official GSAP agent skill family (MIT): timelines, scroll-linked
  animation, React integration, plugins, performance, and utilities. Use when
  implementing or reviewing JavaScript/UI motion beyond CSS (marketing sites,
  Webflow-style interactions, SVG, sequenced UI). Prefer CSS + principles/motion.md
  for LucraCalda in-app surfaces unless Tales asks for GSAP.
---
# GSAP motion skills (family index)

Working copies synced from the installable GSAP skills pack. **License:** MIT (GSAP / Webflow).

## When to use GSAP vs CSS-only

| Context | Reach for |
|---------|-----------|
| LucraCalda mobile app (Solid) | [principles/motion.md](../../../principles/motion.md) + [Emil](../../design/emil-design-eng/SKILL.md) — transforms/opacity, short ease-out |
| Marketing / landing / scroll storytelling | **gsap-scrolltrigger**, **gsap-timeline** |
| React or Next marketing page | **gsap-react** + **gsap-core** |
| Draggable, Flip layout morph, custom ease | **gsap-plugins** |
| clamp / mapRange / snap helpers | **gsap-utils** |
| Jank or layout thrashing | **gsap-performance** |
| Vue / Svelte | **gsap-frameworks** |

Always wire `prefers-reduced-motion` via `gsap.matchMedia()` (see **gsap-core**).

## Skills in this repo

| Skill | Path |
|-------|------|
| Core tweens, easing, stagger | [../gsap-core/SKILL.md](../gsap-core/SKILL.md) |
| Timelines and sequencing | [../gsap-timeline/SKILL.md](../gsap-timeline/SKILL.md) |
| Scroll-driven animation | [../gsap-scrolltrigger/SKILL.md](../gsap-scrolltrigger/SKILL.md) |
| React (`useGSAP`, cleanup) | [../gsap-react/SKILL.md](../gsap-react/SKILL.md) |
| Plugins (Flip, Draggable, Observer, …) | [../gsap-plugins/SKILL.md](../gsap-plugins/SKILL.md) |
| Performance | [../gsap-performance/SKILL.md](../gsap-performance/SKILL.md) |
| Utilities | [../gsap-utils/SKILL.md](../gsap-utils/SKILL.md) |
| Vue / Svelte / non-React | [../gsap-frameworks/SKILL.md](../gsap-frameworks/SKILL.md) |

Pair with reference browsing: [reference-sites.md](../../../sources/design-tools/reference-sites.md).