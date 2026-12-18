# LucraCalda · price block info as tags (direction, 2026-12-18)

Status: **v3 approved by Tales** (2026-12-18, "perfect! pass it for me please!"). Implementation handoff spec: /workspace/team/design/planos-price-block/spec.md (box). Renders: `/workspace/team/design/planos-price-block/` on the box.

## Owner feedback
- 2026-12-18 (Tales, desktop): the two raw lines under the price ("No anual, R$ 149/ano (≈ R$ 12,42/mês, economize ~38%)." and "Contas novas ganham 7 dias de teste do Pro, sem cartão e sem cobrança.") made the block "ugly as fuck". He asked whether the info is needed and, if it is, to blend it into the old UI, "as an tag on the price or something", instead of raw text.
- Neither line is on origin/main (3674acc). It is Tales's local #146 work (trial visibility on / and /planos).

## Product facts (Money Maker, 2026-12-18)
- The annual plan is real and purchasable: R$ 149/ano by card or Pix. /planos already has the Mensal/Anual `BillingIntervalToggle` (white pill, espresso active segment). Do not add a second toggle.
- Keep the trial info (#146; Termos promises "contas novas ganham 7 dias de teste do Pro"). The exact sentence is not required.

## Direction
- Reuse the existing Mensal/Anual toggle under the headline (no second toggle).
- A second hanging price tag in the "/mês" tag style (white, 3px espresso stroke, peach string hole), tucked under the "/mês" tag on desktop and beside it on mobile:
  - Mensal: "Anual R$ 12,42/mês" / "−38% vs. mensal"
  - Anual: "R$ 149/ano" / "−38% vs. mensal"
- Anual keeps the big number as the monthly equivalent, **R$ 12,42**, with "/mês" still on the first tag, so the six-brigadeiro comparison ("por mês") stays true. The billed amount, R$ 149/ano, is on the second tag. Showing 149 big would break the "/mês" tag and the brigadeiro note.
- Trial: a small paper chip "7 dias grátis" (ink stroke, offset ink shadow, emerald dot) stuck on the top-right corner of "Assinar o Pro →". The chip borrows the CTA card's paper-button language from v4 gumroad.
- Microcopy under the CTA: "Contas novas testam sem cartão e sem cobrança." / "Depois, pague com cartão, saldo Mercado Pago ou Pix."
- Unchanged: headline, price, "/mês" tag, six-brigadeiro note, Pro sentence, illustrations, peach field. No circle scribble (owner rejection, 2026-12-06).

## Open for polish
- Desktop: the price group shifts 44px left so the wider second tag clears the edge. Check 1024–1280.
- Whether the second tag should swap content with a short fade when the toggle changes (transform/opacity only, reduced motion static).

## v2 · owner feedback (2026-12-18, 16:00)
- Tales on v1: "i didn't like the visual polution of these 2 elements, maybe /ano could be a square on top right instead of another tag stacking under the month tag, evaluate with the whole skills you have". The two stacked hanging tags ("/mês" + the annual tag) read as clutter.

## v2 · revision (direction, awaiting go-ahead)
Renders: `/workspace/team/design/planos-price-block/v2/` (v1 kept alongside).
- Second hanging tag removed. Only the single "/mês" tag stays, in its original place. The desktop price group is centred again (the v1 44px left shift is undone).
- Toggle: a small "−38%" pill inside the Anual segment. It is emerald #157347 on emerald-soft #E3EFE7 while Mensal is selected (contrast 4.97:1). When Anual is selected the segment is espresso, so the pill switches to peach #F8CC94 with espresso text (12.3:1). Quiet, no outline.
- Anual only: a small square cream sticker (#FFF8F1, 3px espresso stroke, 3/4 ink offset shadow, +6° tilt) at the top-right of the big price, clear of the digits and of the "/mês" tag. It reads "R$ 149/ano" with a tiny second line "cobrado 1x por ano", kept because the big number shows the monthly equivalent (12,42). On mobile (390) there is no room to the right of "12,42", so the sticker sits just above the price's top-right corner, to the right of the toggle.
- Mensal: nothing extra near the price.
- Trial chip "7 dias grátis" and microcopy unchanged.
- Anti-slop check: one tag, one small pill, one sticker only in Anual. No new colours outside the tokens, two type families.

## v3 · owner feedback (2026-12-18, 16:12)
- Tales on v2: "now we need to fit better this -38% so it don't ocupy the pill space". The "−38%" pill inside the Anual segment took up the segment's space: Anual was much wider than Mensal, and the pill dominated the segment.

## v3 · revision (direction, awaiting go-ahead)
Renders: /workspace/team/design/planos-price-block/v3/ (v1 and v2 kept), plus toggle-zoom.png (3x crops of the toggle, desktop and mobile, both states).
- The pill is gone from inside the Anual segment. "−38%" is now a tiny notification-style badge on the top-right corner of the toggle, overlapping the toggle's outer edge: 10.5px/800 text, 18px tall, about 40px wide, −4° tilt, peach #F8CC94 with espresso #1C120E text in both states (contrast 12.3:1).
- Mensal and Anual segments are equal again (77/76px), and the toggle is back to its main size (161×42px, white pill, 4px padding).
- The badge is not clipped: it sits inside the section frame, 17px (desktop) and 8px (mobile) below the headline. It does not touch the "R$ 149/ano" square in Anual.
- Mobile polish: in Anual the square "R$ 149/ano · cobrado 1x por ano" now sits beside the "/mês" tag (right of it, slightly tilted), not at the right edge next to the toggle. Desktop square unchanged.
- Implementation note: the badge is a span inside .toggle, so it inherited the segment rule ".toggle span{min-width:76px;padding:9px 16px}" and first rendered 77px wide, covering "Anual". Scope the badge rule to .toggle .save and reset min-width/padding when building it.
- Copy unchanged from v2.

## v3 · approved (2026-12-18, 16:15)
- Tales approved v3: "perfect! pass it for me please!".
- Handoff spec for Dev and Money Maker: /workspace/team/design/planos-price-block/spec.md (box). Renders: /workspace/team/design/planos-price-block/v3/.
- Polish check at other desktop widths: 1280 is fine at scale 1 (square clear of the cupcake, about 89px from the right edge). From 1024 to about 1160 the desktop layout already cuts the /mês tag and brigadeiro note on live main, and the square would be cut too. Spec fix: from 1024 to 1199 scale only the price cluster, from 0.80 at 1024 up to 1.0 at 1200. Check renders are in v3/checks/.
- The two raw #146 lines are not in 3674acc but are on current origin/main (803c06f); the spec says to remove them.

## v3 · OpenPaper digital twin updated (2026-12-18, 16:25)
- Tales said yes to updating the OpenPaper twin. File "LucraCalda — Digital Twin", edited through the live MCP (backup: C:\Users\tales\.openpaper\backups\20261218-161801-designer-price-block\).
- The twin had no raw #146 lines. The old "Pague com cartão ou saldo Mercado Pago" line became the two-line trial/payment microcopy.
- Desktop "Landing · Desktop · v4 gumroad" › "Planos · v4 gumroad (calda)": toggle 161×42 at 28px under the headline, −38% corner badge, "7 dias grátis" chip on the CTA; price and everything below moved down 65px, lower block +24px for the second microcopy line. Mobile "Landing · Mobile · v4 gumroad" › "Planos · v4 gumroad (calda)": same, +44px; mobile microcopy 14px, broken as the mock (3 lines).
- Anual states are separate artboards: "Planos · estado Anual" (page 01 · Landing, right of Motion · v4 gumroad) and "Planos · estado Anual · Mobile" (page 06 · Mobile, right of the mobile v4 gumroad).
- Lesson: in the sticker, "R$ 149/ano" wraps as "R$" / "149/ano" in the mock. Set the line break explicitly in OpenPaper, otherwise it breaks as "R$ 149/an" / "o".
- Exports: /workspace/team/design/planos-price-block/openpaper/ (box).

## Anual square copy fix · owner feedback (2026-12-18, 16:32)
- Tales on the Anual state: "isn't that wrong? /mes /ano?" Next to the big "R$ 12,42" with the "/mês" tag, the square "R$ 149/ano · cobrado 1x por ano" read as a second, conflicting price unit.
- Fix: the square now says **"R$ 149"** (Fraunces, big) over **"no ano"** (small). No "/ano" anywhere in the square. I compared it with "1x de / R$ 149 / no ano": that one is busier and shrinks the amount on mobile, so I kept the two-line version. Size, tilt and position are unchanged.
- Applied to OpenPaper "Planos · estado Anual" and "Planos · estado Anual · Mobile" (backup: C:\Users\tales\.openpaper\backups\20261218-163224-designer-anual-sticker-copy\), to v3/mock.html (anual renders and contact sheet re-rendered), and to spec.md section 2.4.
- Rule: when a price sticker sits next to a price shown per month, describe the billing ("R$ 149 no ano") instead of repeating a unit ("/ano").
