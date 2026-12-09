# LucraCalda v4.2 · Vazios e formulários (NOTES)

OpenPaper file `01M94PM2NGRPY9PHMACCYYTAK9`, page **"v4.2 · Vazios e formulários"** (`p-c-0`). Generator `src/forms_all.py` (do not ship). Rebuild: `cd src && python3 forms_all.py [frame numbers]`. Handoff for Dev: `/workspace/team/handoff/lucracalda-ds/FORMS.md` and `screens/forms/`.

History: direction frames 24-26 approved by Tales on 2026-12-09 15:56 via Money Maker; full set (frames 24-43) drawn 2026-12-09 afternoon applying Money Maker's five answers. No polish pass.

## Frames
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

Overview: `00-overview-forms.png`.

## Direction (approved, 5 lines)
1. **Pattern.** Every empty state is one white card: Lucide outline in a copper tile, Fraunces headline, one sentence, one carmim action, a quiet text link. The dark right panel shows the ghost of what the screen will produce ("R$ –,––"). No illustration, no wall inside the app.
2. **Ingredientes and Tabela.** Ingredientes vazio: `tag` icon, "Adicionar ingrediente". No results: no ghost panel, only "Limpar busca". Tabela & Zap: `receipt-text` ("Cadastrar receita") or `percent` ("Ir para Conta") when Conta data is missing.
3. **Edit and delete.** Edit reuses the form. Delete is a quiet text action; the confirm names the recipes that use the ingredient and uses an espresso button (modal on desktop, bottom sheet on mobile).
4. **Validation.** Inline under the field (carmim border + ring, #A3224A text), summary banner only for 2+ errors, focus on the first invalid field, save button keeps its width while saving.
5. **Other breakpoint.** Below 1024 the ticket becomes a sticky price bar plus a sheet, ingredient rows stack, the ghost block goes under the card.

## Money Maker's answers applied (2026-12-09)
1. No per-recipe margin in v1: the recipe form shows it read-only with "Mudar em Conta ›". **Later Pro idea:** nullable `recipes.profit_margin` column to override the Conta margin per recipe.
2. Labels: "62% sobre o custo" for the field; "38% do preço é lucro" under the donut.
3. Custos fixos row in the ticket only when above 0; frame 37 is the variant with a value (R$ 0,20/un).
4. "Criar do zero" / "Cadastrar receita" with 0 ingredients goes to the Ingredientes empty state first.
5. Deleting an ingredient used by recipes: confirm that lists them, delete still allowed, espresso confirm button. Repo fact: `recipe_ingredients.ingredient_id` is `ON DELETE CASCADE`, so the ingredient leaves those recipes; the copy says so.

## Copy
Written in PT-BR and run through the humanizer rules: no em dashes, no filler transitions, no slogan triads, no "not X but Y". Full copy catalogue in FORMS.md section 5.

## Not drawn (rules in FORMS.md)
Tabela & Zap empties on mobile, edit ingredient on desktop, the "unused ingredient" delete variant, tablet 1024-1279.

## EXAMPLE DATA (not real customer data)
Same sample as frame 03 so screens agree: shop "Doces da Ana"; recipe "Brigadeiro Belga 54%" (30 un, 45 min, R$ 24/h); lines leite condensado 790 g R$ 15,98, chocolate belga 200 g R$ 14,90, granulado 80 g R$ 4,73, creme de leite 200 g R$ 3,99 (lote R$ 39,60); embalagem R$ 0,35/un; gás e luz R$ 2,40; lucro 62%; price R$ 3,80 (rounded sample), lucro R$ 1,45, R$ 43,50 no lote, custo R$ 2,35, lote R$ 70,50, iFood 20% R$ 4,75. Ingredient sample: leite condensado 395 g R$ 7,99 = R$ 20,23/kg; edit example R$ 8,49 = R$ 21,49/kg (+6,3%). Custos fixos variant: R$ 400/mês ÷ 2.000 un = R$ 0,20/un; custo R$ 2,55, price R$ 4,13, lucro R$ 1,58, R$ 47,43 no lote, lote R$ 76,50, iFood R$ 5,16. Search term "granulado de cor". Do not ship these as defaults.
