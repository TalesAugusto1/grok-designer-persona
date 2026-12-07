# LucraCalda v4.2 · Web (desktop) · direction pass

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
2. Grátis vs Pro sit side by side with the same six rows in the same order, so the difference is read across, not scrolled. Free shows the three locked rows as muted dashes (no strikethrough). Pix line sits under the Pro CTA exactly: "Pague com Pix, cartão ou saldo Mercado Pago". No Juliana quote, no Google anywhere.
3. Headings sit straight on the veiled wall (no plates as on mobile): at 44 px and 70% veil the contrast is far above AA. Small text still sits on cards.
4. Preço da receita keeps mobile v4 order and numbers (R$ 3,80, +R$ 1,45, R$ 43,50 na panela, 38% lucro, 4 ingredientes) but splits it: left = Simular margem, Formatos de venda (table with Lucro and Preço columns), Ingredientes (share bars); right = sticky espresso summary (channel switch, price, lucro limpo, Raio-X donut, custo/lote, WhatsApp CTA) plus the insumo alert card. The WhatsApp CTA moves into the panel so it is always visible on desktop.
5. App shell: white sidebar 248, four items as asked (Receitas, Ingredientes, Tabela & Zap, Conta & Pro), active = surface-subtle with carmim icon; free-plan meter (3 de 3) and shop block at the bottom. No wall in the app.

## Build notes
- OpenPaper ignores `position: relative`; absolute children resolve against the artboard. Two floating cards on the landing therefore use artboard coordinates (left 640 / 652). Donut centre text is SVG text, notch is in flow.
- Wall tiles are the baked frosted tiles used in v4.2 mobile (hero) and the live paper tile with veil (paper sections).

## Open questions (for Money Maker, product/scope)
1. Is the desktop landing allowed to claim "A taxa de um pedido já paga cerca de um mês de Pro"? (R$ 19,00 vs R$ 19,90; sentence is new copy, mobile only showed the numbers.)
2. Sidebar item "Conta & Pro": one page with both, or separate? And does the web app need a top bar (shop name, avatar) or is the sidebar footer enough?
3. Is a real browser screenshot of the app preferred over the phone mock in the hero once Dev ships the web app?
4. Breakpoint policy: confirm 1024 as the tablet/desktop switch (the 1024–1279 behaviour above is rules only, not drawn).
5. Free-plan nudge in the sidebar ("Passe para o Pro…"): keep, or leave upsell to the Pro paywall only?
