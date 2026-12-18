# LucraCalda · price block info as tags (direction, 2026-12-18)

Status: **direction only**, waiting for Tales's go-ahead before polish. Renders: `/workspace/team/design/planos-price-block/` on the box.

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
