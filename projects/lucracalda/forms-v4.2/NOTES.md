# LucraCalda v4.2 · Vazios e formulários (direção, sem polimento)

OpenPaper file `01M94PM2NGRPY9PHMACCYYTAK9`, page **"v4.2 · Vazios e formulários"** (`p-c-0`). Generator: `src/forms.py` (do not ship). Rebuild: `cd src && python3 forms.py a b c`.
Status: direction only. No polish pass until Tales or Money Maker says go.

## Frames
| PNG (1× and @2x) | Screen | Size |
|---|---|---|
| `24-receitas-vazio.png` | Receitas · vazio (primeiro uso, 0 de 3), app shell | 1440 |
| `25-nova-receita.png` | Nova receita: nome, rende, tempo, ingredientes, custos extras, lucro, preço sugerido | 1440 |
| `26-novo-ingrediente-mobile.png` | Novo ingrediente: nome, tamanho + unidade, preço → custo por kg | 390 |

## Problem and audience (assumed, nobody answered)
A confeiteira abre o app sem nenhuma receita, ou precisa cadastrar o brigadeiro dela às 22h com a panela ainda no fogo. Ela tem de entender em 2 segundos o que fazer e o que ganha. Assumptions: celular na cozinha para ingredientes, notebook para montar receita.

## Audit (anti-slop)
No gradient, glow, emoji, cartoon or invented metric. The only icons are Lucide outlines at stroke 1.5, same as the wall. Carmim stays on one button per screen. Chrome is quiet; the one rich moment is the dark price panel. Rules applied: DS-system (HANDOFF/DESKTOP), design-anti-slop §3 (quiet chrome, tokens only, 4px grid), emil-design-eng (press scale 0.97 on buttons at build time), graph hit "Empty State Design" (what will be here / how to start / visual interest).

## Direction (5 lines)
1. **Pattern.** Every empty state is one white card: Lucide outline in a copper tile, a Fraunces headline, one sentence, one carmim action, and a quiet text link. The dark right panel shows the *ghost* of what the screen will produce ("R$ –,––"), so the empty state also says what she gets. No illustration, no wall inside the app.
2. **Ingredientes and Tabela.** Ingredientes vazio: same card, `tag` icon, "Cadastre o primeiro ingrediente", action "Adicionar ingrediente" (opens the form in frame 26 style; desktop shows it as a centered 8-col card with the "Você paga" panel on the right). Search with no results: no CTA, only "Limpar busca". Tabela & Zap vazio: `receipt-text` icon, "A tabela nasce das suas receitas", action "Cadastrar receita"; without Conta data, the action is "Ir para Conta".
3. **Edit and delete.** Edit reuses the same form with the title "Editar …" and the same save button. Delete is a quiet text action in the row, never carmim; it opens a confirm (modal on desktop, bottom sheet on mobile) that names where the item is used ("Usado em 2 receitas") and confirms with an espresso button.
4. **Validation.** Inline under the field on blur and on submit: carmim 1.5px border + soft ring (same as Login · erro), alert icon, #A3224A 13/600 text. A summary banner only when 2+ fields fail; focus moves to the first invalid field. The save button keeps its width while loading. Messages say what to do: "Dê um nome ao ingrediente", "Informe o tamanho da embalagem", "O preço precisa ser maior que zero", "Escolha pelo menos um ingrediente".
5. **Other breakpoint.** Below 1024 the recipe form is one column, the ingredient row becomes a stacked card (select full width, quantity + unit below), and the price ticket collapses into a sticky bottom bar ("R$ 3,80 por unidade · Ver detalhes" opens a sheet; Salvar lives there). Empty-state card goes full width and the ghost panel drops under it. The ingredient form on mobile is frame 26. 1024–1279: rail 72, panel 320.

## Decisions drawn
- **Receitas vazio.** Primary "Começar em 2 minutos" keeps the real route `/dashboard/onboarding` (brigadeiro gourmet example). "Criar do zero" → `/dashboard/recipes/new`. Sidebar plan card at 0 de 3 reads "3 receitas grátis para começar." and hides the Pro link (nothing to upsell yet).
- **Nova receita.** Fields match the repo (`recipes/new.tsx`): name, yield quantity + unit (unidades/fatias/porções/dz), preparation time (min), ingredient rows (ingredient select, quantity, unit; cost is computed from the Ingredientes price), packaging cost per unit, energy cost (whole batch). Ingredient rows show the stored price per kg under the name so it reads as "pulled from Ingredientes". The Save button sits in the sticky dark panel (same ticket as frame 03), so there is still one carmim action. The empty 5th row shows the focus state.
- **Lucro.** Written "Lucro sobre o custo" because the calculator uses price = custo × (1 + lucro), as frame 03 does ("+62% sobre custo").
- **Novo ingrediente (mobile).** Unit as six chips (g, kg, ml, L, un, dz) instead of a `<select>`: all options visible, 44px targets. Live "Você paga R$ 20,23 / kg" preview and "100 g na receita" cost. Save button is a sticky bar. Desktop would use a select for the unit.
- Copy went through the humanizer rules (PT-BR, no em dashes, no triads as slogans, no filler).

## EXAMPLE DATA (not real customer data)
All numbers and names in these frames are **example data**, the same sample as frame 03 so the screens agree: shop "Doces da Ana", recipe "Brigadeiro Belga 54%" (30 un, 45 min, R$ 24/h), ingredients and prices (leite condensado 790 g R$ 15,98; chocolate belga 200 g R$ 14,90; granulado 80 g R$ 4,73; creme de leite 200 g R$ 3,99; embalagem R$ 0,35/un; gás e luz R$ 2,40 no lote), lucro 62%, preço R$ 3,80, lote R$ 70,50. Ingredient form example: leite condensado 395 g por R$ 7,99 = R$ 20,23/kg. Do not ship these as defaults except where the onboarding example already does.

## Open product questions (for Money Maker)
1. **Margin per recipe?** The repo has only `settings.default_profit_margin`. Frame 25 lets her change it per recipe, which needs a nullable `recipes.profit_margin`. If not in v1, render the slider read-only with "Mudar em Conta ›".
2. **Naming.** "Lucro sobre o custo 62%" (what she types) vs "38% lucro" (share of price in the donut). OK to show both as drawn?
3. **Custos fixos.** The calculator adds `monthly_fixed_costs / expected_monthly_units` per unit. The sample has R$ 0, so the ticket has no row. When it is above 0, add a fifth legend row "Custos fixos"? Proposal: yes, only when above 0.
4. **Criar do zero with no ingredients.** `recipes/new` stops with "Cadastrar primeiro ingrediente". Proposal: when she has 0 ingredients, "Criar do zero" goes to Ingredientes vazio first.
5. **Delete ingredient used in recipes.** The repo uses `window.confirm` with no usage check. Block, or warn and keep the recipes with a gap? Proposal: warn with the recipe names, delete allowed, recipes show "ingrediente removido" until fixed.
