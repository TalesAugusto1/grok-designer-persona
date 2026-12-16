# LucraCalda: cream-fill page transition, landing → /signup (issue #99), 2026-12-16

Requested by Tales through Money Maker. Spec for Dev: `/workspace/team/design/cream-transition-spec.md` on the box. Storyboards: `/workspace/team/design/cream-transition/sb-d.png` (1440), `sb-m.png` (390). Not yet reviewed by Tales.

## Decision
- A chantilly cream curtain (`#FFF8F1`) rises from the bottom, covers the screen, holds while /signup mounts, then keeps rising off the top. Motion is strictly upward.
- Edges: one smooth, asymmetric two-crest cubic curve on the leading top edge and the trailing bottom edge. No drips, strokes, gloss or gradients. Depth comes from a `#F1E3D0` under-layer that peeks 10 px (desktop) or 6 px (mobile) past each edge, so the edge reads on both the espresso hero and paper.
- Wave heights: 112/96 px on desktop, 64/56 px on mobile. Exact paths are in the spec.
- Centrepiece during the hold: canonical `/icon.svg?v=2` only, 72 px desktop / 56 px mobile, `opacity 0 → 1` and `scale 0.92 → 1`. It rides up with the curtain on exit. No wordmark, text or spinner.
- Timing: rise 800 ms → hold 600 ms min (swap at 800 ms, readiness cap 1500 ms) → exit 850 ms = **2250 ms**. Curtain easing `cubic-bezier(0.65, 0, 0.35, 1)`. The mark enters at 860 ms over 320 ms. The /signup shell settles from `translateY(10px)` over 1900–2200 ms.
- Tech: WAAPI, transform and opacity only. GSAP is lazy-loaded on the landing only, so it stays out of the root bundle. The host lives in the Router root in `app.tsx`, with one delegated capture click listener.
- Scope: `/` → `/signup` (and `/cadastro`), plus `/planos` → `/signup` if #98 makes /planos public. **Not** `/` → `/login` (returning users, MOT-1 frequency), not auth-to-auth, not `/dashboard/*`, not back/forward.
- Reduced motion: no curtain, normal instant navigation, optionally a 180 ms opacity fade.
- Rules applied: MOT-1, MOT-3, MOT-7, MOT-8, MOT-16, MOT-17, MOT-21, MOT-25. The ≥ 2 s duration is Tales's explicit request.
