# LucraCalda v4.2 · Web (desktop)

**Approved by Tales, 2026-12-07 01:12 (America/Sao_Paulo).** His message: "perefect, aproved" — after the split-panel outline wall and the seam-fade fix (fade centered on the coloured panel's real right edge). The 1440 set (frames 00–23 plus `later-13-receitas-kpi`) is approved. No polish pass requested. Dev handoff addendum: `/workspace/team/handoff/lucracalda-ds/DESKTOP.md`.

2026-12-06 23:10 BRT. OpenPaper file 01M94PM2NGRPY9PHMACCYYTAK9, page "Redesign v4.2 · Web" (p-b-0). Direction only: no polish round until Tales says go.
Trigger (Tales, authorization pt52u): "we have only mobile design, we should also have the web version."

## Artboards (all 1440 wide)
| File | Artboard | Size |
|---|---|---|
| 00-grade.png | web · 00 · Grade 12 col + breakpoints | 1440x860 |
| 01-landing.png | web · 01 · Landing (1440) | 1440x2958 |
| 02-login.png | web · 02 · Login (1440) | 1440x900 |
| 03-preco-receita.png | web · 03 · Preço da receita (1440) | 1440x1130 |
| 00-overview-web.png | overview of the four at 30% | |
`@2x.png` files are the 2880 px exports. Generators: `src/` (wkit, wlanding, wlogin, wpreco, wgrid). Rebuild: `python3 /workspace/scripts/web_build.py landing login preco grid`, export: `web_export.py`.

## Five-line direction
1. Product: LucraCalda, the pricing tool for confeiteiras who sell from home. Web is the "bancada" version: landing for the cold visit, login for the return, the app on a laptop for ficha técnica work.
2. Character: warm, concrete, confident. A confeitaria counter, not a SaaS dashboard.
3. World: balança, caixinha, ficha, WhatsApp, Pix. Same objects as mobile (brigadeiro, pote, trufa), same copy.
4. Moments (one rich colour moment per screen): Landing = espresso hero with the app phone; Login = espresso brand panel; Preço = the espresso price ticket on the right. Green CTA band closes the landing. Everything else is paper, white cards and hairlines.
5. Signature: the icon wall + 70% / 2px veil. Same tile (47 / pitch 61, stroke 1.25). On the app screen there is no wall: it is a work surface.

ANT-15 (cream + serif rebound): kept as deliberate brand choices (ANT-9 / ANT-15 audit text): #FAF7F2 paper, roman Fraunces 700 (no italic, no decorated word; "doces" is a colour accent on the already approved hero), real product objects instead of parchment cliché. ANT-13: no stock stickers on Login; the object there is the recipe card she actually saved. Stickers appear once, on the landing CTA band, as in mobile.

## Grid
- 1440: 12 columns, column 78, gutter 24, margin 120, container 1200. Cols: 4+4+4 benefits, 6+6 hero and plans, 6 of 12 for login brand panel (708 including margin).
- App shell: sidebar 248 + content padding 40 → 1112 inner. Main 8 col = 733, panel 4 col = 355, gutter 24.
- Type scale desktop: H1 60/64, login title 60/64, H2 44/50, H3 24/30, card title 22/28, body 16–19/24–30, labels 12–14. Display price on the ticket 68/72. Min text 12, targets ≥ 44 (buttons 56, fields 48).
- Spacing: 4px base; sections 104–120 apart, cards radius 20–28, hero bottom radius 48.

## Breakpoints (documented, only 1440 is drawn)
- ≥ 1280: as drawn.
- 1024–1279: margin 40, container 944, column ~55. Landing hero stays 2 columns, phone 300 wide, floating cards (tag + alert) dropped. Plans stay side by side. Login brand panel 40%, form 60%. App: sidebar collapses to a 72 icon rail, sticky panel 320, subtitle column in Formatos hidden.
- < 1024: single column, margin 20, use mobile v4.2: hero stacks (phone after CTA), plans stack (Grátis, then Pro), login brand panel becomes the approved 390 hero, app sidebar becomes the bottom bar and the ticket moves to the top like mobile v4.

## Decisions
1. Hero is a real two-column composition (6+6) with a phone mock of the actual Preço da receita screen, not a stretched phone layout. Hero + nav fit 1440x900 (ANT-10 company-site guidance). Two floating proof cards (+R$ 43,50 na panela, leite condensado subiu 6,7%), both product facts already in the mobile copy.
2. Grátis vs Pro sit side by side with the same six rows in the same order, so the difference is read across, not scrolled. Free shows the three locked rows as muted dashes (no strikethrough). Payment line sits under the Pro CTA exactly: "Pague com cartão ou saldo Mercado Pago". No Juliana quote, no Google anywhere.
3. Headings sit straight on the veiled wall (no plates as on mobile): at 44 px and 70% veil the contrast is far above AA. Small text still sits on cards.
4. Preço da receita keeps mobile v4 order and numbers (R$ 3,80, +R$ 1,45, R$ 43,50 na panela, 38% lucro, 4 ingredientes) but splits it: left = Simular margem, Formatos de venda (table with Lucro and Preço columns), Ingredientes (share bars); right = sticky espresso summary (channel switch, price, lucro limpo, Raio-X donut, custo/lote, WhatsApp CTA) plus the insumo alert card. The WhatsApp CTA moves into the panel so it is always visible on desktop.
5. App shell: white sidebar 248, four items as asked (Receitas, Ingredientes, Tabela & Zap, Conta & Pro), active = surface-subtle with carmim icon; free-plan meter (3 de 3) and shop block at the bottom. No wall in the app.

## Build notes
- OpenPaper ignores `position: relative`; absolute children resolve against the artboard. Two floating cards on the landing therefore use artboard coordinates (left 640 / 652). Donut centre text is SVG text, notch is in flow.
- Wall tiles are the baked frosted tiles used in v4.2 mobile (hero) and the live paper tile with veil (paper sections).

## Decided (Money Maker, 2026-12-06 23:26)
1. Landing: the "taxa de um pedido" / R$ 19,00 fee strip is removed from 01-landing (and from every new frame). The honest line under the plans heading is "R$ 19,90/mês. Cancele quando quiser."
2. Conta & Pro is one page. No top bar: the sidebar footer (avatar + plano) holds the account.
3. Landing hero keeps the phone mock for now. TODO: replace it with a real screenshot of the web app once the web app ships.
4. Breakpoint 1024 confirmed. Below 1024, use the mobile v4.2 layouts.
5. Upsell: one quiet "Passe para o Pro" card in the sidebar, free plan only, hidden for Pro (19-pro-ativado shows a green "LucraCalda Pro" card instead). The paywall stays the main upsell.

## Round 2 · remaining desktop screens (2026-12-06 23:21, after Tales's "ok")
Positions on page p-b-0: auth row y=3300, onboarding + app row y=4500, assinatura + legal row y=6000 (1600 px apart). Rebuild any screen with `python3 /workspace/scripts/web_build.py <key>`, then export with `web_export.py [keys]`, which also refreshes the overview.
| PNG | Screen | Layout |
|---|---|---|
| 04-login-erro | Login · erro | split, espresso |
| 05-login-carregando | Login · carregando | split, espresso |
| 06-cadastro | Cadastro | split, emerald (white wall) |
| 07-cadastro-erro | Cadastro · erro | split, emerald |
| 08-recuperar-senha | Recuperar senha | split, copper-ink 8F4F14; "Como funciona" steps card sits where Login has the recipe card |
| 09-enviamos-link | Enviamos um link | split, copper-ink |
| 10-nova-senha | Nova senha | split, copper-ink |
| 11-link-expirado | Link expirado | split, copper-ink |
| 12-onboarding | Onboarding (step 2 of 3) | split: brand panel with steps + live "Seu 1º doce" card, sliders on the right |
| 13-receitas | Receitas | shell: 3-up recipe grid (no KPI row; old version in later-13-receitas-kpi), dashed "Quarta receita" limit card |
| 14-ingredientes | Ingredientes | shell: 8-col table + 4-col espresso Modo Mercado panel |
| 15-tabela-zap | Tabela & Zap | shell: 8-col poster preview + 4-col settings and one "Mandar no WhatsApp" button |
| 16-conta-pro | Conta & Pro | shell: kitchen + account cards, espresso Pro card on the right |
| 17-paywall | Paywall | 600 modal over Receitas, 55% espresso dim |
| 18-assinatura-gratis-vs-pro | Grátis vs Pro | shell: espresso band, comparison table + checkout card |
| 19-pro-ativado | Pro ativado | shell: emerald status band, summary (Pix) + first alert |
| 20-pendente | Pendente | shell: copper status band, timeline + summary |
| 21-falha | Falha | shell: carmim-pressed A3224A status band, summary (Mastercard •••• 1234) + Pix CTA |
| 22-termos / 23-privacidade | Legal drafts | site nav, sticky 3-col index + 8-col white reading sheet (18/30, 640 measure), "Rascunho — revisão pendente" badge, site footer |

Round 2 decisions:
1. One template per family. Auth and onboarding use the Login split (panel 708 + form card 5 col). The panel colour follows the mobile v4.2 heroes: espresso for login, emerald for cadastro, copper-ink for recovery. App pages use the 248 sidebar with 8 + 4 columns, and the right 4 columns always hold the one rich espresso panel (ticket, Modo Mercado, poster, Pro card).
2. Assinatura states live inside the app shell (Conta & Pro active), with a coloured, frosted status band as the one colour moment and a 6 + 6 summary/next-step row. Payment rules: paywall/planos line is "Pague com cartão ou saldo Mercado Pago" (Pix dropped: MP subscription checkout has no Pix, Money Maker 2026-12-07); the stored method is shown (Pix / Mastercard •••• 1234); no 4821.
3. The paywall is a centred modal over Receitas, not a full page. The free limit also shows as a dashed "Quarta receita" card in the grid, so the limit is visible before the modal.

Sample data added for desktop (not in mobile): Morango, Polpa de maracujá and Pote 250 ml in Ingredientes; Trufa formats (Caixa 6 R$ 25,00, Kit 50 R$ 175,00, iFood R$ 4,38); and KPI values (35% average margin, computed from the 3 recipes).

## Open questions (round 1, all answered on 23:26, see Decided)
1. Is the desktop landing allowed to claim "A taxa de um pedido já paga cerca de um mês de Pro"? (R$ 19,00 vs R$ 19,90; sentence is new copy, mobile only showed the numbers.)
2. Sidebar item "Conta & Pro": one page with both, or separate? And does the web app need a top bar (shop name, avatar) or is the sidebar footer enough?
3. Is a real browser screenshot of the app preferred over the phone mock in the hero once Dev ships the web app?
4. Breakpoint policy: confirm 1024 as the tablet/desktop switch (the 1024–1279 behaviour above is rules only, not drawn).
5. Free-plan nudge in the sidebar ("Passe para o Pro…"): keep, or leave upsell to the Pro paywall only?


## Decided (round 2, Money Maker, 23:35 on 2026-12-06)
1. **12-onboarding**: only step 2 is drawn. The frame carries a dashed annotation, "Template: Dev applies the same layout to steps 1 and 3 with the mobile copy".
2. **13-receitas**: KPI row removed, layout reflowed (cards row stretches to equal height, then the dashed "Quarta receita" card). The old version with KPIs is kept as a separate frame "LATER (fora da v1)" on page p-b-0 at top 7500, exported as `later-13-receitas-kpi.png` (+@2x). It is not in the overview.
3. **15-tabela-zap**: the "Mandar para" chips (Meu status / Clientes / Família) are gone, and so is the duplicate header button "Enviar no Zap". One primary button, "Mandar no WhatsApp", sits in the settings column under "COMPARTILHAR". For Dev: open a `wa.me` link with the table text (URL-encoded), and call `navigator.share` on mobile when available. "Copiar texto" stays as the ghost button in the header.
4. **18-21 Assinatura**: stays inside the app shell. 19, 20 and 21 (Mercado Pago return states) carry the annotation "Rota /assinatura/retorno" and their artboard names end in "/assinatura/retorno".

## Round 3: icon wall fix on the split-panel template (Tales, about 23:40 on 2026-12-06)
Applies to 02, 04, 05, 06, 07, 08, 09, 10, 11, 12 (all use the split panel). 03 is not a split panel (the price screen), so it is unchanged. 01, 22 and 23 keep the old wall on purpose (not a split panel).
- Both sides use one stroke-only wall (`src/wwall.py`): 5 Lucide icons (lucide-static 1.88, ISC): `cake-slice`, `cookie`, `tag`, `receipt-text`, `percent`. fill none, stroke-width 1.5 in the 24 grid, round caps and joins, icon size 40 px (about 2.5 px rendered), seeded rotations of -14 to 14 degrees. The tag's filled dot became a stroke dot.
- Colour: white on the coloured panel, espresso on the paper side, both at 0.12 opacity (set once per layer, so crossing strokes never double up).
- Tile: 440 x 880 px, pitch 88 px (was 61, so +44%), staggered rows, seamless.
- Mask on each wall layer: `radial-gradient(ellipse at 50% 50%, transparent 30%, #000 100%)`. The icons show at the panel edges and fade out behind the headline and the form card.
- The old veil and 2 px blur are gone on these frames (they made the icons muddy). The artboards no longer use the paper wall (`wall=False`).
- The wall is a separate layer ("Parede de ícones") behind the content in each panel.
- The brigadeiro avatar in the "Brigadeiro Belga 54%" card is a new vector, `SW_BRIG_LINE` in kit.py: a 32 px stroke drawing on the 24 grid, 1.8 stroke. Ball in espresso, sprinkles in copper, liner in carmim. It replaces the filled sticker in the card on 02, 04-07. Other screens keep the sticker.
- Not changed, flagged: the frosted hero bands and the poster on 15-21 still use the old filled wall.

## Round 4: seam fade on the split-panel wall (Tales, 2026-12-07 00:20)
Tales looked at a crop of the 06-cadastro seam (the green panel's rounded right edge against the paper side). The icons were sitting on the edge: a cookie and a tag were cut by the curve, and paper-side icons hugged the line. The previous radial text fade made icons *stronger* at the panel edges, so the fade sat too far left, not on the green line.

Fix, applied to 02 and 04–12:
- The seam fade is centered on the panel's real right edge, `col(6)+120` = 708 px (6×78 + 5×24 + 120). The form is `1440-708` = 732 px. This is computed from the grid on each frame, not a hardcoded center.
- 80 px of fade on each side (inside the 60–90 range). On the coloured panel, opacity goes to 0 at the edge and follows the 56 px corner arcs (signed distance). On the paper side, opacity is 0 at the form's left edge (the same x) and full at 80 px.
- An icon whose 20 px body would cross the edge or the curve is not drawn, so nothing is clipped by the panel or the rounded corners.
- Combined with the existing radial text fade (`ellipse at 50% 50%`, transparent to 30%, full at the farthest corner), as a product of the two factors. Headlines and form cards stay clean.
- Layer opacity stays 0.12, baked into a 2× PNG (Chrome raster of the SVG). OpenPaper's SVG fill renderer ignored `opacity` / `stroke-opacity` on groups, so a live SVG could not fade.
- The wall is a `background-image` on the panel and on the form, not a `position:absolute` child. OpenPaper was resolving that child's `worldX` against the artboard origin, so the paper wall overlapped the colour panel and full-strength icons sat on the seam and were cut by the curve.

No other screens were changed.
