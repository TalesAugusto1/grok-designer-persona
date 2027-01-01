# LucraCalda · #221 paywall do limite: anual e Pix (spec, 2026-12-31)

Spec: /workspace/team/design/spec-221/spec.md · mocks 01–34 na mesma pasta (390, 1280, 200% real = 640×400 CSS px, DSF 2).

## Decisions
- The free-limit paywall sheet (PaywallPrompt) becomes where the plan and payment are chosen. Mensal is the default, Anual the alternative (issue #221, #210 decision, Dev constraint).
- Reused from price block v3: BillingIntervalToggle with the peach −38% corner badge, and the annual price rule (big number is the monthly equivalent R$ 12,42 /mês, billed total written "R$ 149 no ano", never "/ano").
- Not reused: the tilted /mês and square stickers (tight sheet; owner found stacked tags cluttered on 2026-12-18) and the "7 dias grátis" chip (users at the limit already have accounts).
- Payment choice reuses the quiet two-option tray from planos-v2/mm73 (Cartão ou MP / Pix). Public /planos still has no payment tray (mm73).
- Pix opens as a step inside the same sheet: QR, copia e cola, "Vale até", waiting/copied/expired/error. No countdown.
- Plan choice comes before the saved-recipe list so it shows first at 200% zoom. Footer with the main button and "Agora não" stays fixed.
- "Ver planos do Pro →" links on recipe/ingredient locks are unchanged.
- Prices only from plan-prices.ts: R$ 19,90/mês, R$ 149 no ano, ≈ R$ 12,42/mês, ~38%.

## Open
- Whether Pix can be unavailable (no flag found in code).
- Confirm checkout may start inside the sheet instead of linking to /dashboard/planos.
