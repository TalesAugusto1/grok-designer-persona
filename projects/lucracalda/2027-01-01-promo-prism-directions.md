# LucraCalda: prism-style promo banner, 2 directions (2027-01-01)

Requested by Money Maker for Tales: promo images in the style of a dark Prisma banner (glossy 3D glass object, two tilted phones with real screens, light streaks, QR card), made our own. Directions first; polish and the 1080x1350 / 1080x1920 sizes only after Tales picks one. Nothing posted (IG account disabled).

Files: `/workspace/team/design/promo-prism/` (direction-A/B-1200x628.png + @1x, src/, assets/, README.md).

## Directions
- **A · Faithful:** reference layout. Glass whisk left, warm beam entering from the left, two tilted phones center (kg detail in front, recipe list behind), brand-color streaks and QR card right, "lucracalda.com.br" under the card. No headline.
- **B · Refraction into price:** whisk centered, white beam from top left, five brand-color rays leave the base of the whisk downward onto the real price "R$ 88,89/kg" / "bolo de 2 kg: R$ 177,79" (Fraunces). Phones flank it, QR bottom right.

## Decisions
- Glass whisk = canonical Option B icon (whisk-in-droplet with gold swoosh), rendered as clear glass with a copper-gold swoosh by image generation with the icon as reference. Try 3 of 4 picked; cut out with luminance alpha.
- Palette on espresso: peach, cream, carmim, copper, emerald streaks. No rainbow.
- Real screens only: kg-234 24-detail-390 and 34-list-390. Phone frames in CSS, no Dynamic Island (it covered the header logo).
- QR: segno, EC H, logo in the center still decodes. Check the QR in the final 1x export, not only the source file: B's first 124 px card failed at 1x and was enlarged to 150 px.

## Status
Awaiting Tales's pick. Open: list card shows iFood R$ 111,12 for the kg recipe (older mismatch), visible on the back/left phone.
