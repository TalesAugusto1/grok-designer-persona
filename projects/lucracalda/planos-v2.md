# LucraCalda — Public /planos v2 (#210)

**Date:** 2026-12-25
**File:** `LucraCalda — Digital Twin` (`01M9GD5J87T51EGMPHGHJQV9AG`, page `01 · Landing` `p-1-0`)
**Artboards:** `NCF-0` (1280 Anual), `NGD-0` (1280 Mensal), `NK8-0` (1280 Ver tudo), `NQU-0` (1024 Anual), `NUS-0` (390 Anual Topo), `NWA-0` (390 Mensal Topo), `NXP-0` (390 Anual Rolado + Sticky CTA)
**Spec & renders:** `/workspace/team/design/planos-v2/`

## Owner Hard Overrides (2026-12-25)
1. **No footer on `/planos`:** Remove `SiteFooter` and CNPJ from this route.
2. **Single-viewport desktop fit (≥1024px):** 1280×720, 1024×720, and 1440×900 must fit completely in one viewport with zero vertical scrolling. Condense the comparison table to top 5 differences with a `Ver tudo e dúvidas →` disclosure sheet showing all 7 rows + iFood example + 4 FAQ items. No sticky header CTA needed on desktop since nothing scrolls.
3. **Mobile (390×844):** Light scrolling is OK; Pro card sits above the comparison table so hero + Price Block v3 + CTA fit above the fold; fixed bottom sticky CTA bar appears when the main card CTA scrolls out of view.

## Key Design Decisions
- **Editorial paper hero:** Dropped the heavy dark espresso banner box; placed the Fraunces `<h1>` (`Planos simples para a sua confeitaria.`) on `#FAF7F2` (removed `"balcão"`) with 3 self-explanatory proof items (`Receitas sem limite no Pro`, `Preço do iFood e 99 com a taxa`, `Aviso quando o ingrediente sobe`).
- **Approved Price Block v3:** Reused `BillingIntervalToggle` with `−38%` peach sticker, Fraunces `R$ 12,42` / `R$ 19,90`, tilted `/mês` and square `R$ 149 no ano` stickers (no `/ano` anywhere), Carmim CTA with `• 7 dias grátis` chip, and exact two-line microcopy. Scaled only `.price-cluster` to `0.80` at 1024–1199px (`UI-9`, `UI-7`, `UI-11`).
- **Subordinate payment selector:** Replaced competing full-width payment pills with a quiet 2-option segmented radio tray (`Cartão ou MP — Renova sozinho` | `Pix — Pagamento único`).
- **v2 taxonomy:** Replaced `"Cardápio para o Zap"` with `"Tabela de preços para o WhatsApp"`.

## MM-73 spec refresh (2026-12-29, Designer)
- Dev-ready spec: `/workspace/team/design/planos-v2/spec-mm73.md`, mockups in `/workspace/team/design/planos-v2/mm73/`.
- Kept the Dec 25 v2 direction. Applied Tales's later decisions: Mensal default; no payment tray on public /planos for any auth state (tray stays only on /dashboard/planos checkout).
- Fixes found in the refresh: mobile FAQ said "R$ 149 por ano" (now "no ano"); dialog footer said "Pro Anual" in Mensal (now follows the interval); the 390 dialog clipped table rows (card needs height auto).
- Logged-in public /planos: header "Assinar", "Criar conta grátis" line hidden, CTAs go to /dashboard/planos. While auth loads, CTAs do not navigate.
- #239 checkout error stays as shipped on /dashboard/planos.
- Measured on mockups: 1280×720, 1024×720, 1440×900 fit with no scroll; 390 CTA bottom ≈626–636px.
