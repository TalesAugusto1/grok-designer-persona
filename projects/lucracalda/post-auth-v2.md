# LucraCalda — Post-auth v2 (#199 Onboarding + #200 Dashboard)

**Date:** 2026-12-25
**File:** `LucraCalda — Digital Twin` (`01M9GD5J87T51EGMPHGHJQV9AG`, 44 new v2 artboards; all v1 artboards preserved untouched)

## Key Design Decisions
1. **First-login funnel:** New users with zero recipes route directly into Onboarding Step 1 (no empty-list detour). Saving routes to `Receitas` list, not deep into Recipe Detail. Step 3 shows the `Para onde vai cada real` breakdown inline.
2. **Consistent taxonomy & single `<h1>`:** Unified on `Receitas` (dropped `"Balcão"`), `Ingredientes`, `Tabela & Zap` (dropped `"Cardápio"`), and `Conta & Pro` (dropped `"Meu Negócio"`), with strictly one `<h1>` per screen.
3. **Credible confeiteira pricing defaults:** Replaced prod's unrealistic `R$ 5,00/un` fixed-cost rateio (`100 un/mês`) with `R$ 400 / 800 un = R$ 0,50/un` (`Brigadeiro gourmet = R$ 2,95`, lucro `+R$ 0,89/un`). Flagged default `expected_monthly_units` for Money Maker.
4. **Modo Mercado craft:** Dark espresso simulator on desktop + bottom sheet over dimmed list at 390px, keyboard-accessible rows (`tabindex="0"`), and neutral `Sem alteração` copy instead of `−0,00`.
5. **Tabela & Zap (T1 Conversa):** Realistic WhatsApp chat preview decoupled from copy actions; `Lista de Páscoa` separated into its own explained card.
6. **Conta & Pro (Planos Price Block v3):** Single-line `R$ 12,42` with tilted `/mês` and `R$ 149 no ano` stickers, `• 7 dias grátis` CTA badge, `Gerenciar no Mercado Pago` hidden during free trial, and dedicated Danger Zone card for `Excluir minha conta`.
7. **QA loop:** All 46 findings from QA's first-time walkthrough mapped 1-to-1 in `/workspace/team/design/post-auth-v2/decisions.md`.
