# LucraCalda — Open Graph / WhatsApp link preview (1200×630), 2026-12-16

Requested by Money Maker (Build room, Dec 16): replace the 512px square `og:image` (QA nit 4 on PR #87) with a proper 1200×630 share image. Follow-up after #87 ships. Not yet handed to Dev or approved by Tales.

## Decision: canonical app icon
- Tales chose **Option B** on Dec 16: the brown whisk-in-droplet with gold swoosh (`public/icon.svg` on `main`, from `c123481`). Never the pink droplet, never the old white whisk-in-circle.
- On dark backgrounds the icon sits on a `#FFF8F1` cream rounded tile (radius = 25% of tile side, as in `BrandMark onDark`), as used in PR #86.

## Asset
Files on the box: `/workspace/team/design/og-image/` — `og-image.png` (1200×630, ~116 KB), `og-image.jpg` (q90, ~66 KB), source `og-image.html` + `src/` (icon.svg and the site's own woff2 fonts from `main`), checks `check-300w.png`, `check-center-crop.png` (630×630).
Rendered with headless Chrome at device scale 1 from HTML/SVG.

Layout:
- Espresso `#1C120E` hero background with the landing's outline icon wall (white 10%, 1.5 stroke), faded out behind the center text with an eased radial mask (owner rule 2026-12-06 23:40; UI-42 eased fades).
- Centered column: cream tile + LUCRACALDA wordmark, H1 "Descubra o preço certo dos seus **doces**" in Fraunces 700, "doces" in the landing's on-dark rose `#FF9BB5`, then "✓ 5 receitas grátis · sem cartão".
- `lucracalda.com.br` small at the bottom center.
- Right margin (outside the center 630 safe zone): quiet receipt "Brigadeiro Belga · 1 unidade" with the landing's cost lines and "Cobre por unidade R$ 3,80", rotated 2°.
- All copy reused from the live landing hero/receipt; no new claims. Carmim not used (no CTA on a preview image).
- Dropped: the peach chip "Para confeiteiras que vendem de casa" on the left. It wrapped to 4 lines in the 285px side margin and read as a blob.

Why centered: WhatsApp and some apps crop link previews to the center square, so the icon, wordmark and headline must live inside x 285–915. Checked at 300px wide: headline and lockup stay readable.

Rules applied: BRA-5, BRA-14, BRA-15 (layout drawn in code), UI-39 (balanced headline), UI-42.

Open: left side margin is intentionally empty (wall only); if balance is wanted, add a quiet left element only if it stays legible and never enters the safe zone. Dev follow-up should also set `og:image:width/height`, `og:image:alt`, and `twitter:card` to `summary_large_image`.
