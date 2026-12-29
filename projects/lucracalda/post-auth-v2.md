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
8. **Menu Image v2 (#209):** Tabela & Zap Pro shares the menu as a PNG from fixed templates A Papel, B Cartão Espresso and C Etiqueta, at 1080×1350 and 1080×1920, with long-name stress variants. Overflow rules: max 8 items on 4:5 and 12 on 9:16, names wrap to up to 3 lines, and there are regular and dense type steps. The UI covers the preview with template picker and ratio switch, a calm Pro gate with Price Block v3, the mobile share sheet, the desktop Download PNG fallback, and a success toast. Details are in `/workspace/team/design/post-auth-v2/spec.md` §5.

## MM-74 menu image export spec (2026-12-29, Designer)
- Dev-ready spec: `/workspace/team/design/post-auth-v2/menu-image/spec-mm74.md`, UI mockups in `menu-image/mm74/`.
- Templates are the approved set: B v2 Cartão de Ateliê (premium, default) + D Adesivos & Rabiscos, E Etiqueta de Preço, F Cartão do Zap. A/B/C superseded.
- Texto | Imagem switch under the h1 only when the table is filled. Preview left, controls right on desktop (same columns as Texto). Mobile: Compartilhar imagem via Web Share file share, fallback download; desktop Baixar PNG.
- Overflow: 9 items per image (proven by the long-name renders); 10+ split into evenly filled pages with a "1 de 2" footer marker. Never drop items; the old "+ K doces" rule is dropped.
- Free gate: preview of her own items (max 2), Price Block v3 with Mensal default, CTA "Ver planos do Pro →" to /dashboard/planos. Only image export is Pro; text table stays free.
- Price columns and footer note follow the selected formats and box/kit sizes.
