# LucraCalda: /login ↔ /signup shared-shell transition (Direction 1), 2026-12-17

Tales asked for "a greater screen transition between /login and /signup" and picked **Direction 1: shared-shell liquid color wipe + morphing card** on Dec 17, 2026.
Spec for Dev: `/workspace/team/design/auth-switch-transition-spec.md` on the box. Storyboards: `/workspace/team/design/auth-switch-d.png` (1440×900) and `/workspace/team/design/auth-switch-m.png` (390×844). Generator: `/workspace/team/design/auth-switch/`.
Related: [cream-transition.md](cream-transition.md) (issue #99).

## Decision

- The split shell stays mounted across /login ↔ /signup: `LUCRACALDA` mark, floating `Brigadeiro Belga 54%` card, `‹ Voltar ao site`, paper doodle wall `#FAF7F2` and the outer white auth card never unmount or blink.
- Left brand panel (desktop) or top banner (mobile): a curved wave of the destination colour pours over the old one. /login → /signup: emerald `#157347` rises from the bottom, crest higher on the right. /signup → /login: espresso `#1C120E` descends from the top, mirrored.
- Wave: two sheets, a lighter leading crest (emerald wipe `#3E9068`, espresso wipe `#4A3B33`) 18 px ahead (desktop) / 10 px (mobile), then the solid colour. Crest band 56 px desktop / 30 px mobile, gentle slope plus two sine terms. Only `transform: translate3d` animates inside the clipped surface. 520 ms, `cubic-bezier(0.65, 0, 0.35, 1)`. The base `data-brand` swaps on transition end.
- Brand copy: outgoing opacity + translateY −8 px + blur 2 px over 160 ms ease-in; incoming from +10 px over 260 ms `cubic-bezier(0.22, 1, 0.36, 1)` starting at 140 ms.
- Brigadeiro card: stays pinned, nudges −1.5° extra rotation and −2 px between 200 and 480 ms (peak ~340 ms), then settles back to its −3° rest.
- White card: measured height animates 360 ms `cubic-bezier(0.22, 1, 0.36, 1)` (desktop 372 ↔ 578 px, mobile 304 ↔ 503 px); fields crossfade 140 ms out, 220 ms in from 140 ms with 8 px directional translateY. A typed e-mail carries over to the other form; the password never does.
- Footer switcher pill: opacity crossfade in place, no horizontal shift.
- Reduced motion: instant swap, optionally a 120 ms opacity fade. Direct loads render the end state with no animation.
- Coexistence: landing/`/planos` → /signup keeps the #99 cream transition. Only /login ↔ /signup uses the liquid wipe.

## Code facts (precifica-doces origin/main 89bbe4c)

- `src/routes/(auth)/` is a pathless group with no layout route. `login.tsx` and `signup.tsx` each mount their own `AuthSplitShell` (`brand="espresso"` / `brand="emerald"`), so the shell remounts on every switch.
- Spec proposes a nested pathless group `src/routes/(auth)/(pair).tsx` with `(pair)/login.tsx` and `(pair)/signup.tsx`, owning `AuthSplitShell` once. Recovery routes (`recuperar-senha`, `redefinir-senha`, copper-ink) stay outside.
- The layout must keep `[data-split-tone]` / `.lc-surface[data-tone="emerald"]` in SSR HTML so #99's `signupShellReady()` still resolves.

## Principles applied

- MOT-24: shared elements stay in place between related screens.
- MOT-8: CSS transitions so rapid toggling retargets mid-flight.
- MOT-15: calm, artisanal calda feel, no bounce.
- MOT-16: one authored moment, only on this switch.
- Also MOT-7 (transform/opacity; one documented `height` exception for the card morph), MOT-17, MOT-21, MOT-25.
