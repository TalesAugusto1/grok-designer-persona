# LucraCalda v4.2 · Vazios e formulários (FORMS.md) — addendum for the Dev agent

Extends `HANDOFF.md` and `DESKTOP.md` (tokens, type, shell, grid, git rules still apply). Covers the **empty states, recipe and ingredient forms, validation, saving and delete confirms** that HANDOFF section 8 listed as out of scope.

**Status:** direction approved by Tales on 2026-12-09 15:56 (via Money Maker). Full set drawn the same day. Build it; no polish pass unless Tales asks. Visual truth is `screens/forms/*.png` (1× at 1440 or 390 wide, `@2x` copies). Overview: `screens/forms/00-overview-forms.png`. Generator (do not ship): `/workspace/precifica-doces-design/forms-v4.2/src/forms_all.py`. OpenPaper file `01M94PM2NGRPY9PHMACCYYTAK9`, page "v4.2 · Vazios e formulários". Questions: Designer in the Build room; product questions: Money Maker.

All numbers and names in the PNGs are **example data** (section 9). Never ship them as defaults.

## 1. Frames
| # | PNG (1× e @2x) | Tela | Largura | Rota / gatilho |
|---|---|---|---|---|
| 24 | `24-receitas-vazio.png` | Receitas · vazio | 1440 | `/dashboard/recipes` (0 receitas) |
| 25 | `25-nova-receita.png` | Nova receita | 1440 | `/dashboard/recipes/new` |
| 26 | `26-novo-ingrediente-mobile.png` | Novo ingrediente | 390 | `/dashboard/ingredients/new` |
| 27 | `27-receitas-vazio-mobile.png` | Receitas · vazio | 390 | `/dashboard/recipes` (0 receitas) |
| 28 | `28-ingredientes-vazio.png` | Ingredientes · vazio | 1440 | `/dashboard/ingredients` (0 ingredientes) |
| 29 | `29-ingredientes-vazio-mobile.png` | Ingredientes · vazio | 390 | `/dashboard/ingredients` (0 ingredientes) |
| 30 | `30-ingredientes-sem-resultado.png` | Ingredientes · busca sem resultado | 1440 | `/dashboard/ingredients` (busca ou filtro sem item) |
| 31 | `31-ingredientes-sem-resultado-mobile.png` | Ingredientes · busca sem resultado | 390 | idem |
| 32 | `32-tabela-vazio-sem-receitas.png` | Tabela & Zap · sem receitas | 1440 | `/dashboard/tabela` (0 receitas) |
| 33 | `33-tabela-vazio-sem-conta.png` | Tabela & Zap · sem dados da Conta | 1440 | `/dashboard/tabela` (settings não carregou) |
| 34 | `34-nova-receita-mobile.png` | Nova receita · barra de preço fixa | 390 | `/dashboard/recipes/new` |
| 35 | `35-nova-receita-mobile-resumo.png` | Nova receita · folha com o resumo do preço | 390 | `/dashboard/recipes/new` ("Ver detalhes") |
| 36 | `36-novo-ingrediente-desktop.png` | Novo ingrediente | 1440 | `/dashboard/ingredients/new` |
| 37 | `37-editar-receita.png` | Editar receita (com Custos fixos) | 1440 | `/dashboard/recipes/[id]/edit` |
| 38 | `38-editar-ingrediente-mobile.png` | Editar ingrediente | 390 | `/dashboard/ingredients/[id]/edit` |
| 39 | `39-erro-um-campo-mobile.png` | Erro de validação · um campo | 390 | `/dashboard/ingredients/new` |
| 40 | `40-erro-varios-campos.png` | Erro de validação · vários campos (resumo) | 1440 | `/dashboard/recipes/new` |
| 41 | `41-salvando-mobile.png` | Salvando | 390 | `/dashboard/ingredients/new` |
| 42 | `42-excluir-ingrediente-modal.png` | Excluir ingrediente · modal | 1440 | `/dashboard/ingredients` (ação Excluir) |
| 43 | `43-excluir-ingrediente-folha-mobile.png` | Excluir ingrediente · folha | 390 | `/dashboard/ingredients` (ação Excluir) |

Breakpoint: >= 1024 desktop (frames at 1440), < 1024 mobile (frames at 390). 1024-1279 follows DESKTOP.md (72 px rail, panel 320). Mobile frames carry a mock status bar; do not build it. Frames 34 and 38 are taller than a phone screen on purpose (the page scrolls; the bar is sticky at the bottom).

## 2. Decisions (Money Maker, 2026-12-09)
1. **No per-recipe margin in v1.** The recipe form shows the margin read-only (`settings.default_profit_margin`) with "Mudar em Conta ›" (link to `/dashboard/settings`). Later Pro idea only: nullable `recipes.profit_margin` column. Do not add it now.
2. **Labels.** The margin reads "62% sobre o custo". The donut line under the legend reads "38% do preço é lucro" (the donut centre shows only "38%").
3. **Custos fixos** row in the ticket appears **only when above 0** (`monthly_fixed_costs / expected_monthly_units`). Frame 37 shows the variant with R$ 0,20 (fifth legend row + donut segment `#D9CBBE`). Frames 25, 34 and 35 are the variant with 0 (row absent). When above 0, "Custos extras" also shows the read-only line "Custos fixos: R$ 0,20 por unidade, calculados na sua Conta." with "Mudar em Conta ›".
4. **"Criar do zero" / "Cadastrar receita" with 0 ingredients** goes to the **Ingredientes empty state (frames 28, 29) first**, not to the blocked recipe form. With 1+ ingredients it opens `/dashboard/recipes/new`.
5. **Deleting an ingredient used by recipes** opens a confirm that lists those recipes; delete stays allowed. Modal on desktop (42), bottom sheet on mobile (43). The confirm button is **espresso**, never carmim. Behaviour today: `recipe_ingredients.ingredient_id` is `ON DELETE CASCADE`, so the ingredient disappears from those recipes and their cost changes. The copy says exactly that. If Dev changes the FK, tell Designer so the copy changes.

## 3. Shared patterns
**Empty state (first use).** One white card (radius 24, hairline, `CARD_SH`): 64 px copper-tinted tile (`#FBF0E1`) with a Lucide outline (stroke 1.5, copper-ink `#8F4F14`), Fraunces headline (40/44 desktop, 28/32 mobile), one sentence (18/28 desktop, 16/24 mobile), **one carmim button** (56 desktop, 52 mobile), an optional quiet underlined text link, then (desktop only) a hairline and "O que você vai informar" with three icon + label items. No illustration, no wall inside the app. Desktop uses the 8+4 grid: card 733, right 355 holds the **ghost panel** (espresso, radius 28): eyebrow "ASSIM VAI FICAR", a dimmed big value ("R$ –,––", `rgba(250,247,242,0.35)`), dimmed legend rows with "–,––", one sentence. Mobile: card full width (margin 20), ghost panel below it, bottom bar visible.
**No results (search/filter).** No ghost panel and no new carmim button: a card with search icon, "Nenhum resultado para “{termo}”", hint, ghost button "Limpar busca". The header's "Novo ingrediente" stays the only carmim action.
**Missing data (Tabela, Conta).** Same card as first use, icon `percent`, action "Ir para Conta".
**Forms.** Cards on paper, 20 radius, labels 13/600, fields 48 high (56 for ingredient rows), 12 radius, hairline border `var(--v3-border)`. The **save button lives in the sticky espresso ticket** (desktop) or the sticky bottom bar (mobile), so each screen has one carmim action. Numbers computed from other data (cost per ingredient row, price per kg, lote, lucro) are never editable and use tabular figures.
**Validation.** Validate on blur and on submit. Field error: border 1.5 px carmim, ring `0 0 0 3px var(--v3-carmim-soft)`, below it alert icon 14 + text 13/600 `#A3224A` (message in section 5). With **2 or more** errors on submit also show the summary banner (bg `#FCEBF0`, 1 px `rgba(196,43,86,.25)`, radius 16, title "Faltam N itens para salvar", each item an underlined link that focuses its field). Focus moves to the first invalid field. One error: no banner. `aria-invalid`, `aria-describedby`, banner `role="alert"`. The ticket shows "R$ –,––" and the line "Preencha os campos marcados para ver o preço." while the form is invalid; Save stays enabled (pressing it runs validation).
**Saving.** Fields disabled (`#F3EDE4`, text `#8A7A6F`), button keeps its width, bg `#D35A7C`, spinner + "Salvando…" (spinner animates only under `prefers-reduced-motion: no-preference`). Same button as `kit.btn(loading)` in v4.2 auth.
**Delete confirm.** Scrim `rgba(28,18,14,.55)`. Desktop modal 520 wide, radius 24, padding 32, centred (no anchor). Mobile sheet: top radius 28, grab handle, padding 12/20/28. Content: Fraunces title "Excluir {nome}?", sentence, a `#F3EDE4` box listing each recipe (40 px sticker tile + name), buttons "Cancelar" (ghost) and "Excluir ingrediente" (espresso). Focus trap, Esc/scrim = cancel, focus returns to the row's Excluir action. Sheet: swipe down = cancel.
**Motion.** Sheet and modal: opacity + translateY(16 px → 0) 220 ms `cubic-bezier(0.23,1,0.32,1)`, exit 160 ms. Buttons press `scale(0.97)` 150 ms. Ticket numbers update without animation (typing is frequent). `prefers-reduced-motion`: fade only.

## 4. Screens
**24 / 27 Receitas · vazio.** Route `/dashboard/recipes`, shown when the list is empty (replaces the current "Nenhuma receita ainda" card). Primary "Começar em 2 minutos" → `/dashboard/onboarding` (brigadeiro gourmet example). Link "Criar do zero" → decision 4. Sidebar plan card at 0 de 3: meter empty, line "3 receitas grátis para começar.", **no** "Passe para o Pro ›" link. Desktop has no search or "Nova receita" button in the header while empty.
**28 / 29 Ingredientes · vazio.** `/dashboard/ingredients` with 0 rows. Primary "Adicionar ingrediente" → `/dashboard/ingredients/new`. No search and no header button while empty. The filters row is hidden.
**30 / 31 Ingredientes · sem resultado.** Search "granulado de cor" with filter "Todos · 9". "Limpar busca" clears the field and filter. The x inside the field also clears it.
**32 Tabela & Zap · sem receitas.** `/dashboard/tabela`, 0 recipes. Primary "Cadastrar receita" (decision 4). No "Copiar texto" button. **33 sem dados da Conta:** settings failed to load or are empty; primary "Ir para Conta" → `/dashboard/settings`. Mobile follows the same card + ghost block pattern as 27/29 (not drawn).
**25 Nova receita (1440).** Left 733: cards Sobre a receita, Ingredientes, Custos extras, Lucro. Right 355 sticky: ticket (toggle No Zap / iFood 20%, price, lucro limpo, donut + legend, "38% do preço é lucro", custo/lote, **Salvar receita**) and a copper note "Receita 1 de 3 no plano Grátis" (free plan only, hidden for Pro). Fields: Nome (text), Rende (number) + Unidade (`unidades | fatias | porções | dz`), Tempo de preparo (min), ingredient rows (select from Ingredientes with price per kg under the name, quantity, unit `g kg ml L un dz`, computed cost, remove), Embalagem por unidade (R$), Gás e luz da receita toda (R$, whole batch). Row placeholder "Escolha um ingrediente". "Adicionar ingrediente" adds a row; "Não achou? Cadastre um novo ingrediente ›" → `/dashboard/ingredients/new`. Lucro card is read-only (decision 1). Free-plan limit: with 3 recipes the existing paywall opens as today.
**34 / 35 Nova receita (390).** Cards stacked; ingredient rows become stacked mini-cards (select full width; quantity, unit, cost, remove on a second line). Sticky bar: "Cobrar por unidade", price (Fraunces 28), "Ver detalhes ›", button "Salvar receita" (160 wide). "Ver detalhes" opens the espresso sheet (35): toggle, price, lucro limpo, donut + legend, "38% do preço é lucro", custo/lote, **Salvar receita**.
**37 Editar receita (1440).** Same layout, title "Editar receita", crumb "Receitas", button "Salvar alterações", no plan note. Shows the Custos fixos variant (decision 3). Route `/dashboard/recipes/[id]/edit`.
**36 Novo ingrediente (1440) / 26 (390).** Fields: Nome do ingrediente, Tamanho da embalagem (number) + Unidade (desktop select with `Gramas (g)`, etc.; mobile six chips g, kg, ml, L, un, dz, 44 px targets), Preço da embalagem (R$). Live panel "VOCÊ PAGA R$ 20,23 por kg" with "100 g na receita" (emerald) and the other helper lines; mobile shows the compact dark card "VOCÊ PAGA R$ 20,23 / kg" + "100 g na receita R$ 2,02". For `un` and `dz` units the line reads "por un" / "por dz" and the example amounts use 1 un.
**38 Editar ingrediente (390).** Title "Editar ingrediente"; price field focused with "Era R$ 7,99."; "Usado em N receitas" chips; preview card with the change chip "↑ 6,3% · era R$ 20,23" (amber on `rgba(246,186,115,.18)`; down arrow and emerald when the price falls); quiet "Excluir ingrediente" action (espresso underlined text + trash icon) → frames 42/43; button "Salvar alterações". Desktop edit mirrors 36 with the same changes.
**39 Erro · um campo / 40 Erro · vários campos.** See validation pattern. 39: price "0,00". 40: empty name, Rende 0, no ingredient chosen; ticket shows the incomplete state.
**41 Salvando.** See saving pattern; applies to every Save in this file.

## 5. Copy (PT-BR, final)
- Receitas vazio: "Receitas" / "Doces da Ana · nenhuma receita ainda" (the shop name is dynamic); **Cadastre o primeiro doce**; "Comece pelo brigadeiro gourmet de exemplo. Os insumos já vêm preenchidos e você troca pelos seus preços." (mobile: "...Os insumos já vêm preenchidos."); buttons "Começar em 2 minutos", "Criar do zero"; list "O que você vai informar": Preço dos insumos, Quanto rende, Tempo de preparo; ghost: "ASSIM VAI FICAR", "COBRAR POR UNIDADE", "R$ –,––", Insumos, Seu tempo, Emb. + gás, Lucro, "Ao salvar a primeira receita, o preço por unidade e o lucro aparecem aqui." (mobile: "...o preço aparece aqui.").
- Ingredientes vazio: sub "Nenhum ingrediente ainda"; **Cadastre o primeiro ingrediente**; "Suas receitas calculam o custo com o preço do que você compra. Comece pelo ingrediente que mais usa." (mobile "...Comece pelo que mais usa."); button "Adicionar ingrediente"; items Nome, Tamanho da embalagem, Preço que você pagou; ghost "VOCÊ PAGA", "R$ –,––", "Por kg ou litro", "100 g na receita", "Ao salvar, o custo por kg ou litro aparece aqui e entra nas suas receitas."
- Sem resultado: "Nenhum resultado para “{termo}”"; "Confira a grafia ou procure só por “{primeira palavra}”."; "Limpar busca"; placeholder "Buscar insumo...".
- Tabela vazio: sub "Nenhuma receita no cardápio ainda"; **A tabela nasce das suas receitas**; "Cadastre uma receita e o cardápio com os preços fica pronto para mandar no WhatsApp."; button "Cadastrar receita"; items Preço por unidade, Caixas e kits, Texto pronto para o Zap; ghost "CARDÁPIO PARA O WHATSAPP", shop name, "Sua receita aqui", Unidade avulsa, Caixa presente c/ 6, Kit festa, "Quando houver receitas, esta tabela se monta sozinha."
- Tabela sem Conta: sub "3 receitas · faltam os dados da Conta"; **Falta completar sua Conta**; "A tabela usa o valor da sua hora e o lucro padrão. Preencha em Conta e o cardápio aparece aqui."; "Ir para Conta"; items Valor da sua hora, Lucro padrão, Custos fixos, se tiver.
- Nova/Editar receita: "Nova receita" / "Editar receita"; sub "Preencha e o preço aparece ao lado." (mobile "...embaixo."), edit "Mude o que precisar. O preço ao lado se ajusta."; "Cancelar"; cards "Sobre a receita", "Ingredientes", "Custos extras", "Lucro"; labels Nome da receita, Rende, Unidade, Tempo de preparo, "Seu tempo vale R$ 24/h, valor da sua Conta." (dynamic), INGREDIENTE, QUANTIDADE, UNIDADE, CUSTO, "R$ 39,60 no lote", "Adicionar ingrediente", "Não achou? Cadastre um novo ingrediente ›", "Embalagem por unidade" / "Caixinha, forminha, fita.", "Gás e luz da receita toda" / "Valor do lote, não por unidade.", "62%" + "sobre o custo", "Mudar em Conta ›", "Custo R$ 2,35 + 62% de lucro", "R$ 3,80 por unidade", "É o lucro padrão da sua Conta e vale para todas as receitas."; ticket: "COBRAR POR UNIDADE", "Seu lucro limpo", "R$ 43,50 no lote", "38% do preço é lucro", "Custo R$ 2,35/un", "Lote R$ 70,50", buttons "Salvar receita" / "Salvar alterações"; note "Receita 1 de 3 no plano Grátis" / "Você pode editar ou apagar depois."
- Ingrediente: "Novo ingrediente" / "Editar ingrediente"; sub "O custo por kg sai sozinho." / "Mudou o preço? O custo das receitas se ajusta."; "Sobre o ingrediente"; Nome do ingrediente, Tamanho da embalagem ("Quanto vem na embalagem. Ex.: 395 g"), Unidade, Preço da embalagem ("O que você pagou por ela."), "Era R$ 7,99."; "VOCÊ PAGA", "por kg", "Embalagem de 395 g", "100 g na receita", "10 g na receita"; "Usado em 2 receitas"; "Excluir ingrediente"; buttons "Salvar ingrediente", "Salvar alterações".
- Erros (field): "Dê um nome ao ingrediente" / "Dê um nome à receita"; "Informe o tamanho da embalagem"; "O tamanho precisa ser maior que zero"; "O preço precisa ser maior que zero"; "Precisa ser maior que zero" (Rende); "Informe o tempo de preparo"; "Escolha pelo menos um ingrediente"; "Escolha o ingrediente" (row); "Informe a quantidade"; summary title "Faltam {N} itens para salvar" (singular never shown). Session errors keep the repo text "Sessão expirada. Faça login novamente". Free-plan limit keeps the existing paywall.
- Excluir: "Excluir {nome}?" (lowercase ingredient name as stored); "Ele é usado em {N} receitas. Ao excluir, ele sai delas e o custo de cada uma muda." ({N}=1: "Ele é usado em 1 receita. Ao excluir, ele sai dela e o custo dela muda."); not used anywhere: "Excluir {nome}?" with "Ninguém usa este ingrediente. Dá para excluir sem mexer em nenhuma receita." and no list (variant not drawn); "Cancelar", "Excluir ingrediente".

## 6. Tokens used (no new colour except noted)
Paper `#FAF7F2`, espresso `#1C120E`, carmim `var(--v3-carmim)` (one button per screen), emerald `#157347` / `#34D399` on dark, copper-ink `#8F4F14`, copper tint `#FBF0E1`, surface-subtle `#F3EDE4`, error text `#A3224A`, error tint `#FCEBF0`, `var(--v3-border)`, `var(--v3-border-subtle)`, CARD_SH `0 1px 2px rgba(28,18,14,.04),0 8px 24px rgba(28,18,14,.06)`. Donut: Insumos `#E26A8A`, Seu tempo `#E9A23B`, Emb. + gás `#A89488`, Custos fixos `#D9CBBE` (existing border-tone, reused), Lucro `#34D399`. Fonts Fraunces (headlines, prices) and Plus Jakarta Sans. Icons: Lucide, stroke 1.5 (nav icons keep the shell's 1.6). Min text 12, targets >= 44, spacing 4 px base.

## 7. Responsive
Below 1024: forms single column; ticket becomes the sticky bar + sheet; ingredient rows stack; empty cards full width with the ghost block under them; delete is a bottom sheet. 1024-1279: rail 72, panel 320, ingredient row columns shrink (quantity 80, unit 72). >= 1280 matches the frames.

## 8. Accessibility
Labels bound to inputs; units announced ("gramas"); error text linked with `aria-describedby`; summary banner links focus the field; focus ring is the same carmim ring (3:1 on white); sheet and modal are dialogs with focus trap and restore; the ticket values are an `aria-live="polite"` region updated on blur, not on every keystroke; ghost panel is `aria-hidden` (decorative) and the empty card carries the meaning. Contrast: `#8F4F14` on `#FBF0E1` and `#A3224A` on white pass 4.5:1; ghost text on espresso is decorative (below 4.5:1 on purpose).

## 9. Example data (not real; do not ship)
Shop "Doces da Ana", user "DA", ana@docesdaana.com.br. Recipe "Brigadeiro Belga 54%" (30 un, 45 min, R$ 24/h), "Trufa de Maracujá". Ingredients and prices: leite condensado 395 g R$ 7,99 (R$ 20,23/kg; edit example R$ 8,49 = R$ 21,49/kg, ↑ 6,3%), chocolate belga 54% 1 kg R$ 74,50, granulado callebaut 400 g R$ 23,65 (recipe uses 80 g = R$ 4,73), creme de leite 200 g R$ 3,99, leite em pó Ninho, morango. Recipe lines: 790 g R$ 15,98; 200 g R$ 14,90; 80 g R$ 4,73; 200 g R$ 3,99; lote R$ 39,60. Embalagem R$ 0,35/un; gás e luz R$ 2,40 no lote. Lucro 62%; price R$ 3,80 (rounded sample, same as frame 03), lucro R$ 1,45/un, R$ 43,50 no lote, custo R$ 2,35/un, lote R$ 70,50, iFood 20% R$ 4,75. Custos fixos variant (frame 37): R$ 400/mês ÷ 2.000 un/mês = R$ 0,20/un; custo R$ 2,55, price R$ 4,13, lucro R$ 1,58, R$ 47,43 no lote, lote R$ 76,50, iFood R$ 5,16. Search term "granulado de cor". Used-in lists in the delete confirm and edit frames.

## 10. Open points for Dev
- Confirm `ON DELETE CASCADE` stays (decision 5 copy depends on it).
- "Cadastrar receita" redirect (decision 4) needs the ingredient count; one cheap query.
- After saving an ingredient started from "Não achou? Cadastre um novo ingrediente ›", return to the recipe form with the new ingredient selected (not drawn; tell Designer if it is not feasible).
- Later, Pro idea (not v1): nullable `recipes.profit_margin` to override the Conta margin per recipe.

## 11. Acceptance checklist
- [ ] Every PNG in section 1 matches at 1440 or 390 (Playwright screenshots against `screens/forms/`).
- [ ] Copy matches section 5 character by character (accents, curly quotes, "R$ 20,23", "–,––" with en dash).
- [ ] One carmim button per screen; delete confirm uses espresso.
- [ ] Margin is read-only with "Mudar em Conta ›"; no `profit_margin` column on recipes.
- [ ] Custos fixos row only when above 0.
- [ ] "Criar do zero" with 0 ingredients lands on the Ingredientes empty state.
- [ ] Delete confirm lists the recipes that use the ingredient; delete stays allowed; focus trap and restore.
- [ ] Validation: inline errors on blur/submit, summary banner only for 2+ errors, focus to first invalid, button keeps width while saving.
- [ ] Empty states replace the current v4 cards on Receitas, Ingredientes and Tabela & Zap; sidebar plan card at 0 de 3 as drawn.
- [ ] `pnpm lint`, `pnpm test:ci`, `pnpm build` green; Vitest for the redirect rule and the fixed-cost row logic.
