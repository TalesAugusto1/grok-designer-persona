# LucraCalda: cream-fill page transition, landing → /signup (issue #99), 2026-12-16

Requested by Tales through Money Maker. Spec for Dev: /workspace/team/design/cream-transition-spec.md on the box. Storyboards: /workspace/team/design/cream-transition/sb-d.png (1440), sb-m.png (390).

## v2 decision (creamy), 2026-12-16
Tales reviewed the v1 storyboards and asked for the transition to feel genuinely creamy (poured liquid / whipped cream and warm calda), not a flat cream-coloured sheet.

- Three layered cream curtains, each with its own wave phase:
  - back: caramel #E8CEAE
  - mid: vanilla #F7E8D4
  - front: chantilly vertical gradient #FFFBF5 → #FFF4E4 → #F5E2C8
- Vertical parallax: on the rise the back layer leads by −34 px and the mid layer by −16 px (desktop; mobile ×0.57). On the exit they trail by +30 / +14 px. Offsets are 0 when parked and when gone.
- A soft glossy ribbon rgba(255,255,255,.72) sits just under the front leading crest.
- Three soft blurred swirl bands (#FFFDF9 / #EFD6B6) run inside the body.
- Tiny rising bubbles: 16 on desktop, 10 on mobile, 4–16 px. Each has a white rim, a warm lower crescent and a specular dot, and none sits in the mark's safe zone. Three groups drift upward by −60 / −100 / −140 px over 2250 ms.
- Unchanged from v1: strictly upward, 2250 ms total, the canonical /icon.svg?v=2 mark (72 px desktop / 56 px mobile), WAAPI with transform and opacity only, trigger scope, and reduced motion (no curtain, layers or bubbles).
- Owner feedback recorded: v1 read as a flat cream sheet. For liquid or cream moments, Tales wants material depth (layers, gloss, swirls, bubbles), kept artisanal.

## v1 decision
- A chantilly cream curtain (#FFF8F1) rises from the bottom, covers the screen, holds while /signup mounts, then keeps rising off the top. Motion is strictly upward.
- Edges: one smooth, asymmetric two-crest cubic curve on the leading top edge and the trailing bottom edge. Depth came from a #F1E3D0 under-layer (superseded by the v2 layers).
- Wave heights: 112/96 px on desktop, 64/56 px on mobile.
- Centrepiece during the hold: canonical /icon.svg?v=2 only, opacity 0 → 1 and scale 0.92 → 1. It rides up with the curtain on exit. No wordmark, text or spinner.
- Timing: rise 800 ms → hold 600 ms min (swap at 800 ms, readiness cap 1500 ms) → exit 850 ms = 2250 ms. Curtain easing cubic-bezier(0.65, 0, 0.35, 1). The mark enters at 860 ms over 320 ms. The /signup shell settles from translateY(10px) over 1900–2200 ms.
- Tech: WAAPI, transform and opacity only. GSAP is lazy-loaded on the landing only, so it stays out of the root bundle. The host lives in the Router root in app.tsx, with one delegated capture click listener.
- Scope: / → /signup (and /cadastro), plus /planos → /signup if #98 makes /planos public. Not / → /login (returning users, MOT-1 frequency), not auth-to-auth, not /dashboard/*, not back/forward.
- Reduced motion: no curtain, normal instant navigation, optionally a 180 ms opacity fade.
- Rules applied: MOT-1, MOT-3, MOT-7, MOT-8, MOT-16, MOT-17, MOT-21, MOT-25. The ≥ 2 s duration is Tales's explicit request.
