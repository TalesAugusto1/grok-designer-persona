# img2threejs — designer notes

**Upstream:** img2threejs skill (Apache-2.0). Full agent contract: [SKILL.md](SKILL.md).

## When Designer cares

- Hero or product visualization that must match a **reference image** in **Three.js** (procedural code, not a downloaded mesh pack).
- Marketing moments, 3D loaders, abstract shapes tied to brand — **after** Tales approves WebGL weight and performance budget.
- **Not** for LucraCalda core app UI (mobile pricing); use 2D tokens and [principles/motion.md](../../../principles/motion.md) instead.

## Handoff to Dev

1. Attach the reference image and the sculpt spec / staged output from the skill pipeline.
2. State emission target if any (GLB, viewer embed).
3. Require `prefers-reduced-motion`: static poster frame or instant state, no infinite spinners.

Browse section and lighting ideas from [reference-sites.md](../../../sources/design-tools/reference-sites.md) (Awwwards, Aceternity) — rebuild in code via img2threejs, do not embed foreign WebGL snippets wholesale.