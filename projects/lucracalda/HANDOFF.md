# LucraCalda v4 — developer handoff (for the Dev agent)

Owner: Tales Augusto. Designer: Designer agent. Date: 2026-12-06.
Status: **v4 is the approved design** (v5 was rejected; ignore anything named v5). Build it now.

## 1. Goal
Rebuild the 6 mobile screens of the app in `TalesAugusto1/precifica-doces`
(TypeScript, SolidStart/Solid, Tailwind **3.4**, Supabase, pnpm, Biome, Vitest, Playwright) so they match
the v4 design. The brand is **LucraCalda** (formerly "Precifica Doces"; PR #5/#6 already rebranded the app).
The design is a *visual/UX* change on top of the existing data layer: keep Supabase queries, auth and the pricing
library; replace the UI of the dashboard screens.

## 2. What is in this folder
| Path | What |
|---|---|
| `screens/01..06-*.png` | Reference renders at 2x (780 px wide; 03 is 780x2624 because the page scrolls). The visual source of truth. |
| `code/NN-*.jsx` | OpenPaper export, **Tailwind-flavoured JSX** (unchanged). |
| `code/NN-*.inline.jsx` | Same screens with **inline styles only**: use it to read exact px/hex values when a Tailwind class is ambiguous. |
| `code/NN-*.tree.txt` | Layer outline (names of frames: handy to name components). |
| `tokens.css` | The tokens v4 uses (`--v3-*`), marked used / not used. |
| `tokens.json`, `tokens.tailwind.css` | Raw file-wide token exports (include legacy + v5 tokens; **do not import wholesale**). |
| `keyframes.css` | All `@keyframes` the design uses. |
| `raw/` | Everything exactly as exported (basic-info, styles, export log, zip). |

Design file: OpenPaper "Precifica Doces — Redesign mobile", page "Redesign v4 · Visual" (`p-4-0`),
artboards 390x844 (screen 3 is 390x1309).

## 3. How to read the JSX (it is not copy-paste)
The export is React + **Tailwind v4 syntax**; the repo is **Solid + Tailwind v3.4**. Convert, don't paste:
- `className` -> `class`; `style={{...}}` -> Solid style objects (kebab-case keys or strings); `strokeWidth` etc. -> keep SVG attrs valid in Solid (`stroke-width`).
- Tailwind v4 shorthand `bg-(--v3-canvas)` / `text-(--v3-espresso)` -> v3: use theme colors (below) or `bg-[var(--v3-canvas)]`.
- `wrap-anywhere` -> `break-words`; `[font-synthesis:none]` can be dropped; `p-[18px_28px_10px_32px]` is valid in v3.
- Remove the `id="14O-0"`-style attributes (OpenPaper node ids).
- **Do not build the phone chrome**: the "9:41" status bar and signal/wifi/battery SVG at the top of every artboard are mock-up only.
- Artboards are clipped at 844 px high; real pages scroll (screens 2, 4, 5, 6 have more content than shown).
- Replace hard-coded sample data (Brigadeiro Belga, "Doces da Ana", R$ 3,80 ...) with real data from Supabase / `calculatePricing`.
- Replace inline animations with the keyframes in `keyframes.css`; wrap them in `@media (prefers-reduced-motion: no-preference)`.

## 4. Design tokens to add
Add to `src/styles/global.css` (`:root`) the contents of `tokens.css` (the `:root` block), and map them in `tailwind.config.ts`:
```ts
// theme.extend.colors  (keep the existing cream/chocolate/strawberry/pistachio for pages not in this redesign: landing, login, signup)
canvas: 'var(--v3-canvas)',            // #FAF7F2 page background
surface: { DEFAULT: 'var(--v3-surface)', subtle: 'var(--v3-surface-subtle)' }, // #FFFFFF / #F3EDE4
line: { DEFAULT: 'var(--v3-border)', subtle: 'var(--v3-border-subtle)' },       // #E6DDD1 / #EFE8DE
espresso: { DEFAULT: 'var(--v3-espresso)', soft: 'var(--v3-espresso-soft)' },   // #1C120E / #2C1E18 (dark cards, primary text)
'ink-muted': 'var(--v3-ink-muted)',    // #6E5D53 secondary text
carmim: { DEFAULT: 'var(--v3-carmim)', soft: 'var(--v3-carmim-soft)', pressed: 'var(--v5-carmim-pressed)' }, // #C42B56 / #FCEBF0 / #A3224A  (primary CTA, price accents)
emerald: { DEFAULT: 'var(--v3-emerald)', soft: 'var(--v3-emerald-soft)', vivid: 'var(--v3-emerald-vivid)' }, // #157347 / #E4F4EC / #34D399 (profit; vivid only on dark)
copper: { DEFAULT: 'var(--v3-copper)', soft: 'var(--v3-copper-soft)', ink: 'var(--v5-copper-ink)' },        // #B86B23 / #FBF0E1 / #8F4F14
// theme.extend.fontFamily
display: ['Fraunces', 'Georgia', 'serif'],
sans: ['"Plus Jakarta Sans"', 'system-ui', '-apple-system', 'sans-serif'],
```
Also keep `--v3-font-display` / `--v3-font-sans` variables (the JSX references them).

**Fonts** (replace the Google Fonts `@import` at the top of `global.css`):
`Fraunces:opsz,wght@9..144,600;9..144,700` (titles, prices, numerals) and `Plus Jakarta Sans:wght@500;600;700;800` (all UI text; the repo currently uses Inter, v4 does not). Prefer `font-display=swap` and preload the two most used files if easy.

Shape/spacing seen in v4: card radius 18-24 px, tiles 11-14 px, pills/chips 999 px, page side padding ~20 px (design uses 20-28 on a 390 canvas), CTA height 52-56 px,
shadows are subtle: `0 1px 3px rgba(28,18,14,.04)` on cards, `0 4px 12px rgba(196,43,86,.22)` on carmim buttons, `0 8px 24px rgba(28,18,14,.14)` on the dark hero.
Hard-coded hexes not in the token set (tokenize if convenient, otherwise keep inline): `#4A2A1C` (espresso border/track), `#E59A46` (copper on dark), `#B9A89D` (muted on dark), `#E06D85`/`#E26A8A` (carmim on dark), `#F2C14E` (trufa yellow), `#3E6FA3` (laticinios dot).

## 5. Screens -> routes
App layout/tab bar lives in `src/routes/dashboard.tsx` (tabs: Receitas, Ingredientes, Tabela, Conta). Update the tab bar to the v4 style (screens 2, 4, 5, 6 show it; screen 3 does not).

| # | Design screen | Route / file (verify on `main`) | Notes |
|---|---|---|---|
| 1 | Onboarding "Quanto vale a sua hora na cozinha?" | `src/routes/dashboard/onboarding.tsx` | Step 2 of 3. Two sliders: *Meta por mês* (R$ 3.000 sample) and *Horas por semana* (30 h). Result strip "R$ 3.000 ÷ 125h = R$ 24,00/h" (125 h ≈ 30 h x 4.17 weeks; reuse the existing hourly-rate logic in `calculator.ts`/settings). Dark preview card "Seu 1º doce, já calculado": price, "Seu lucro" chip, stacked bar Insumos / Sua hora / Emb.+gás / Lucro (should react to the sliders if cheap, otherwise static sample). 4 feature tiles (Caixa & kit, Preço iFood, Tabela no Zap, Alerta de alta). CTA "Entrar no meu balcão →" -> `/dashboard/recipes`; "Pular ›" skips. Footnote "Grátis até 3 receitas · sem cartão". |
| 2 | Receitas / "Balcão" | `src/routes/dashboard/recipes/index.tsx` | Header: brand wordmark + shop name, chip "3 de 3 grátis" (free-tier counter; tap -> Pro on screen 6), title, "+ Nova receita" (-> `recipes/new`). Dark KPI strip: average margin donut + "R$ 24/h garantidos" + 3 mini bars. Recipe cards: icon tile, name, yield + time, big price per unit, profit chip "+R$ 1,45", margin ring (e.g. 38%), WhatsApp share button, 3 price cells (Caixa / Kit / iFood). **Price-alert banner** above a card when an ingredient got more expensive ("Leite cond. ↑ 6,7% -R$ 0,12/un · Ajustar ›" -> ingredients screen); use `lib/pricing/impact.ts`. |
| 3 | Preço da receita | `src/routes/dashboard/recipes/[id]/index.tsx` | No tab bar. Header: back "‹ Balcão", "Salvo" status dot, "Editar ficha" (-> `[id]/edit`), title, meta pills (Rende, Tempo, R$/h). Dark "ticket": channel switch **No Zap / iFood 20%** (iFood price = price / (1 - fee)); "Cobrar por unidade" price; "Seu lucro limpo" box; donut Raio-X (Insumos / Seu tempo / Emb.+gás / Lucro) with centre margin %; footer "Custo R$ x/un · Lote R$ y". **Simular margem**: 3 selectable presets (lower / ideal / higher) shown as vertical bars, with "+62% sobre custo". **Formatos de venda**: quick picks 4 / 6 / 10 (box size), rows Unidade / Caixa c/ 6 / Kit festa with profit chip + price. **Ingredientes da panela** ledger with share bars, qty, cost. Sticky bottom CTA "Enviar preços no WhatsApp" (shimmer on idle). |
| 4 | Ingredientes | `src/routes/dashboard/ingredients/index.tsx` (+ `new.tsx`, `[id]/edit.tsx`) | Eyebrow "Modo mercado", title, "+ Novo". Search + "1 subiu" filter chip. **Inline quick-edit card** for the ingredient being updated: price input (R$ 7,99), derived "= R$ 20,23/kg", sparkline + "↑ 6,7%", "Salvar", and an "impacto" row listing affected recipes with delta (Brigadeiro +0,03, Trufa +0,12). Category chips (Todos 9 / Laticínios / Chocolates). List rows: icon tile, name, "1 kg · R$ 74,50/kg", price, edit pencil. |
| 5 | Tabela & Zap / "Cardápio" | `src/routes/dashboard/tabela.tsx` + `lib/pricing/whatsapp.ts`, `copy-share.ts` | Segmented **Arte / Texto**. Format toggle chips Unid. / Caixa / Kit (multi-select, all on by default). Menu "card" (dark header with shop name + "Sob encomenda", product rows with dotted leaders, footer "Encomendas · phone · Pix ou cartão"). Buttons "Enviar no Zap" (WhatsApp) and "Copiar texto". Bottom row *Meu status / Clientes / Família / Nova lista* = WhatsApp audience shortcuts: **visual only for now** (render as non-blocking placeholders or omit; ask Tales if unsure). The "Texto" tab shows the WhatsApp text preview (see rules in section 8). |
| 6 | Conta & Pro | `src/routes/dashboard/settings.tsx` (+ `lib/mercadopago/client.ts`) | Avatar monogram, shop name (title), e-mail, "Sair". Dark **Pro card**: label "LucraCalda Pro", headline "Proteja seu lucro no iFood e libere todo o cardápio.", example "1 pedido iFood · R$ 95 -> -R$ 19,00" with bar, "Taxa de 1 pedido ≈ 1 mês de Pro", 3 benefit tiles (Receitas / iFood/99 / Alertas), price **R$ 19,90/mês**, CTA "Assinar Pro →" (existing Mercado Pago flow). "Dados da sua cozinha" list with "Editar ›": Confeitaria, Meta · horas/sem, Custos fixos, Taxa delivery. Add the field "Nome da sua confeitaria" (see section 8). |

## 6. Components to extract (suggested `src/components/ui/` or `src/components/lucra/`)
`Wordmark` (see section 7), `BottomTabs`, `Button` (primary carmim / secondary outline / whatsapp; add pressed `carmim-pressed` and disabled states to the existing `Button.tsx`), `Chip`/`Pill` (neutral, profit emerald, alert copper, selectable), `Card` + `DarkCard` (espresso), `PriceBlock` (Fraunces numerals, "R$ 3,80" + "/ un"), `ProfitChip` (green; negative -> red "Prejuízo"), `MarginRing`/`Donut`, `StackedCostBar`, `Slider` (carmim/emerald/copper track), `SegmentedControl`, `IconTile` (rounded 11-14 px tile with category color), `ListRow`, `Sparkline`, `Toast`, `Eyebrow`.
Keep icons as inline SVG (the export contains them; dedupe into an `Icon` component).

## 7. Brand / logo
The app is **LucraCalda**. The v4 screens still say "PRECIFICA DOCES", "PRECIFICA PRO" and show a "PD" monogram: **replace them with LucraCalda** ("LucraCalda Pro" for the Pro label).
The logo is **not final**: build a single `<Wordmark />` component (simple text wordmark in Fraunces 700, espresso; optional small carmim mark) and use it everywhere so it can be swapped in one place. Reuse brand assets already merged in PR #5/#6 if present. Do not invent a logo symbol.

## 8. Behaviour and rules that still apply
From `/workspace/precifica-doces-design/pr4-fix-spec.md` (PR #4 is already merged; these must not regress):
1. **One shared price function** for the recipe screen and the Tabela/WhatsApp text (box, kit, iFood). Same numbers on both screens (past bug: R$ 407,46 vs R$ 404,71). Use `lib/pricing/calculator.ts` + `kits.ts` (`priceForBox`, `priceForPartyKit`, `buildPriceMenu`); do not recompute prices in components.
2. **Toast instead of `alert()`**: "Copiar texto" shows an inline toast "Texto copiado ✓" (~2 s, `role="status"`).
3. **Contrast >= 4.5:1** for all text (3:1 only for >= 18.66 px bold). Measured on v4 tokens: carmim on canvas 5.13, emerald on white 5.87, ink-muted on canvas 5.86, emerald-vivid on espresso 9.56 (fine). **Known failure: copper `#B86B23` on light backgrounds is 3.6-3.8:1** -> for copper *text* on light/copper-soft use `copper-ink #8F4F14` (5.66:1); plain `copper` only for fills, icons, and large/bold text on dark (4.5:1 on espresso).
4. **Touch targets >= 48 px** (`--tap-min`): the design has small controls (pills 34 px, box quick picks 28 px, icon buttons ~40 px). Keep the look but extend the hit area (padding or `::after` inset) to >= 48 px.
5. **Negative margin**: profit chip/amount turns red (`#B42318`, `--color-prejuizo`) with the word "Prejuízo"; margin ring red too. Never show a green "+" for negative profit.
6. **No text under 12 px.** The design uses 9-11 px for ~110 labels (eyebrows, legends, chip captions): render them at 12 px minimum (13 px for secondary info) and let the layout breathe.
7. Money format always `R$ 3,80` (pt-BR, comma decimals; thousands with dot) via `lib/format/brl.ts` / `formatBRL`.
8. WhatsApp text (Texto tab / "Enviar no Zap"): greeting "Olá! Segue a tabela de preços — {Nome da confeitaria}:" (no "da/do"; if the name is empty: "Olá! Segue minha tabela de preços:"; never "Precifica Doces"); every line names the product ("Brigadeiro gourmet — caixa c/ 6: R$ 15,00", "… — kit festa 25 un: R$ 62,50"). Preview styled as a WhatsApp bubble (bg `#E7FFDB`, text `#111B21`, radius 12 px with a flat top-left corner, max-width 85%, on `#EFEAE2`, caption "Prévia — é assim que sua cliente vê"). WhatsApp button: `#25D366` bg with dark text `#3B2418`/espresso (not white on green), or `#128C4A` with white for large bold text.
9. New settings field **"Nome da sua confeitaria"** (feeds the menu header, WhatsApp greeting, avatar monogram).
10. Defaults: box = **6 un** (`DEFAULT_BOX_UNITS`), kit festa = **25 un** (`DEFAULT_KIT_UNITS`). The design's "Kit 50 / R$ 190,00" is sample data only. Box/kit inputs must allow an empty field while typing and fall back to the default only on blur.
11. Empty state when there is no settings row: "Complete seus dados em Conta para ver a tabela" + button (no crash).
12. The old PR #4 *sticky price bar* is superseded by the v4 hero "ticket" on screen 3; keep its constraints (never wraps at 320 px, nothing hidden behind the sticky bottom CTA: give the page bottom padding >= CTA height + safe-area). If you think a sticky price bar is still needed, ask Tales.
13. Responsive: design width is 390; verify 360 and 320 (no horizontal scroll, no 3-line wraps in price rows). Respect `env(safe-area-inset-bottom)` for the tab bar and CTA.
14. Copy is Brazilian Portuguese, warm and short, speaking to the confeiteira. Keep strings as in the design except the brand renames above.

## 9. Behaviours visible in the design (summary)
- Price simulator: 3 margin presets, selecting one updates price, profit, donut, formatos and ingredient shares live; "ideal" is the default.
- Channel switch No Zap / iFood (platform fee, default 20% from settings "Taxa delivery").
- Sale formats: Unidade, Caixa c/ N (N from quick picks 4/6/10 or typed), Kit festa N; each with profit chip.
- "Enviar preços no WhatsApp" should open WhatsApp (`https://wa.me/?text=...`, suggested) with the shared menu text; "Enviar no Zap" on screen 5 same.
- Ingredient price edit shows the impact on each recipe before saving; saved increases create the alert banner on screen 2.
- Pro upsell **R$ 19,90/mês**; free tier = 3 recipes (chip "3 de 3 grátis").

## 10. Git / delivery rules
- Repo `TalesAugusto1/precifica-doces`. Branch from **`main`** (e.g. `feat/ui-v4-redesign`). **Never push to `prod`** (it triggers the deploy workflow). PR #4 (`redesign-confeitaria`) is already merged; do not reuse that branch.
- Conventional commits only (husky `commit-msg`): `feat(ui): ...`. **No `Co-authored-by: Cursor` trailer** (or any Co-authored-by for an agent); check git commit attribution is off.
- Before pushing: `pnpm lint`, `pnpm test:ci`, `pnpm build` (husky pre-push runs checks). Add/adjust Vitest tests for any pricing code you touch; Playwright smoke if routes change.
- Open a PR into `main`, assign no reviewers automatically, and **do not merge without Tales's explicit OK**. Prefer <= 3 PRs: (1) tokens + fonts + shared components + tab bar, (2) screens 1-3, (3) screens 4-6.
- In the PR description attach before/after screenshots (Playwright at 390x844 vs `screens/*.png`) and list which of the rules in section 8 you verified.
- Do not edit the OpenPaper design. Questions about the design go to Designer via the group chat.
