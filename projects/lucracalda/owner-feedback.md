# LucraCalda: owner feedback log

Durable likes, dislikes and rejected directions from Tales. Newest first.

Craft rules promoted into principles (keep dating new feedback here; extend the IDs when a rule generalizes): [UI-18](../../principles/ui-craft.md), [UI-25](../../principles/ui-craft.md)–[UI-31](../../principles/ui-craft.md), [PRO-20](../../principles/process.md)–[PRO-22](../../principles/process.md). Product facts (Pix, pricing, flags) stay in this log per [PRO-21](../../principles/process.md).

## 2026-12-09 15:50

- Money Maker (via Tales's "make it work", 2026-12-09): design empty states and recipe/ingredient forms in v4.2. Direction drawn (frames 24-26, projects/lucracalda/forms-v4.2/NOTES.md): one white card + Lucide outline + one carmim action; dark panel shows the ghost of the result; save button lives in the sticky dark ticket; ingredient unit as chips on mobile; "Lucro sobre o custo" wording. Awaiting go-ahead before polish. Open questions for Money Maker listed in NOTES.md.

## 2026-12-07 01:12 (desktop v4.2 approved)

- **Desktop v4.2 approved by Tales, 2026-12-07 01:12** (America/Sao_Paulo). His message: "perefect, aproved", after reviewing the cadastro split panel with the outline wall and the seam fade centered on the green edge. The full 1440 set is approved (frames 00–23, including the archived `later-13-receitas-kpi` frame, which stays out of v1). No polish pass requested.
- Handoff addendum for Dev: `/workspace/team/handoff/lucracalda-ds/DESKTOP.md` and `screens/desktop/`.

## 2026-12-07 (Money Maker)

- Pix dropped: MP subscription checkout has no Pix (Money Maker, 2026-12-07). Paywall and Grátis vs Pro line is now "Pague com cartão ou saldo Mercado Pago". Applied on desktop 01-landing, 16-conta-pro, 17-paywall and 18-assinatura-gratis-vs-pro, and on mobile 11-paywall-limite-gratis and 12-assinatura-gratis-vs-pro.

## 2026-12-07 00:20 (desktop, 06-cadastro seam)

- **Disliked:** after the outline-wall pass, the fade at the split-panel seam was not on the coloured panel's right edge. It sat too far left. Icons sat on the edge; a cookie and a tag were cut by the 56 px rounded corners, and paper-side icons hugged the line.
- **Asked for, and done:** a symmetric fade, 80 px on each side, centered on the panel's real right edge (`col(6)+120` = 708 px). Coloured-side icons go to 0 opacity at the edge (the fade follows the corner arcs). Paper-side icons start from 0 at that same edge and reach full at 80 px. Combined with the radial text fade. No icon is clipped by the edge or the corners.
- **Rule for later work:** on a split panel, the wall fade must be centered on the actual panel edge, including rounded corners, not on the panel's mid-point. In OpenPaper, paint the wall as a background on the panel and the form; a `position:absolute` child was placed at the artboard origin, so the paper wall overlapped the colour panel.

## 2026-12-06 23:40 (desktop, 06-cadastro review)

- **Disliked:** the coloured left panel of the desktop split template. Its filled, dark icons turn into muddy blobs (cupcakes, candies) and clash with the thin outlines on the paper side.
- **Asked for, and done:** one stroke-only wall on both sides (fill none, stroke-width 1.5, white at 0.12 on colour, espresso at 0.12 on paper), 5 icons from one library (Lucide: cake-slice, cookie, tag, receipt-text, percent), tile pitch +44% (61 to 88 px), a radial mask (transparent to 30%, full at the edges) so the headline and the card stay clean, and a crisp vector brigadeiro avatar in the sample-recipe card instead of the blurry filled sticker.
- **Rule for later work:** on dark or coloured panels, use light outlines at very low opacity, never dark silhouettes. A wall must use one icon set with one line weight, and it must fade out behind text.
- Open: the frosted hero bands and the poster on desktop 15-21 still use the old filled wall. Not requested yet.

## 2026-12-06 23:26

- Money Maker answered the desktop questions: remove the R$ 19,00 / taxa-de-um-pedido line (use "R$ 19,90/mês. Cancele quando quiser."); Conta & Pro is one page with no top bar; keep the phone mock until the web app ships; 1024 breakpoint confirmed (mobile v4.2 below); one quiet sidebar "Passe para o Pro" card, free plan only.

## 2026-12-06 23:21

- 2026-12-06 23:21: desktop direction approved; drawing remaining desktop screens.

## 2026-12-06 23:10

- Tales wants a web/desktop version; direction pass on landing, login, preço da receita (2026-12-06 23:10: Tales wants a web/desktop version; direction pass on landing, login, preço da receita). Notes: projects/lucracalda/web-v4.2.md.

## 2026-12-06 22:43

- Money Maker (team administrator; Tales delegated these decisions) answered the v4.2 section 12 questions. Applied to the artboards and the Dev handoff at /workspace/team/handoff/lucracalda-ds/:
- Juliana quote: hidden behind FEATURE_TESTIMONIAL, off by default; no placeholder ships (removed from the Landing artboard).
- Payments: keep Pix (hosted Mercado Pago checkout supports Pix, card, saldo and boleto). Paywall copy "Pague com Pix, cartão ou saldo Mercado Pago". Stored method: card brand + last 4, or the method name; fallback "Pagamento via Mercado Pago". No hardcoded 4821. QA confirms Pix in sandbox.
- Google sign-in: hide for launch; button and divider removed from Login and Cadastro.
- Recovery in scope. Routes /recuperar-senha and /redefinir-senha. Email template in the handoff.
- Termos and Privacidade: Dev builds draft pages (badge "Rascunho — revisão pendente"). Fale com a gente is mailto from PUBLIC_CONTACT_EMAIL, hidden when unset.
- White chips/badges on coloured heroes darkened from 16%/18% to 10% (emerald 4.23→4.78, copper-ink 4.48→5.11).

## 2026-12-06 22:28

- 2026-12-06 22:28: v4.2 approved by Tales; handed off to Dev at /workspace/team/handoff/lucracalda-ds/
- Designer note: approved hero walls render as soft dark silhouettes (baked tile), page wall is outline-only; handoff ships the approved look and flags the outline variant as not approved.

## 2026-12-06 22:12

- Thinner icon strokes, icons a bit bigger again.

## 2026-12-06 22:07

- Veil approved and locked at 70% / 2px blur ("PERFECT"); icons ~20-25% bigger.

## 2026-12-06 21:46

- 64%/0px still too see-through; wants light blur (~15% of 8px) and less visible wall.

## 2026-12-06 21:43

- Veil final ~64%, no blur (58% slightly too faint).

## 2026-12-06 21:39

- Frosted layer too strong (74% + 8px blur made icons indistinguishable); icons must stay recognizable, just quieter.

## 2026-12-06 21:21

- Wants a translucent frosted layer between the icon wall and content so the background is less visible.

## 2026-12-06 21:03 (OpenPaper review)

- **Loved:** page "Redesign v4 · Visual copy". It is the style reference for new screens.
- **Disliked:** Auth v4.1 background watermark. Icons need thicker strokes, tighter spacing and much more variety, like a dense "walking wall" pattern, not sparse scattered marks.
- **Rejected:** the hand-drawn circle around a title word. Don't use it again.
- **Too empty:** screens need more color and fuller composition. Use carmim, emerald and copper and their tints more boldly on the #FAF7F2 paper base.
- **Rejected:** Redesign v5 · Refinado (page deleted).
- **Redo requested (Telas faltantes):** Login, Cadastro, Recuperar senha, Landing, Assinatura (Pro plan).
- The login title stays "Que bom te ver de novo".

## 2026-12-09 15:56

- Tales approved the empty-states / forms direction (frames 24-26) on 2026-12-09 15:56, via Money Maker. Money Maker's answers: (1) no per-recipe margin in v1, show it read-only with "Mudar em Conta ›", nullable `recipes.profit_margin` is a later Pro idea; (2) labels "62% sobre o custo" and "38% do preço é lucro"; (3) Custos fixos row in the ticket only when above 0; (4) "Criar receita" with no ingredients goes to the Ingredientes empty state first; (5) deleting an ingredient used by recipes opens a confirm listing them, delete still allowed, espresso confirm button, modal on desktop and bottom sheet on mobile.
- Full set (frames 24-43) drawn and handed off 2026-12-09: `/workspace/team/handoff/lucracalda-ds/FORMS.md`, `screens/forms/`, HANDOFF.md section 15, rebuilt lucracalda-ds.zip. Reusable rules promoted: UI-32 to UI-35, PRO-23. Product facts stay here and in `forms-v4.2/`.

## 2026-12-09 (Tales via Bots Manager): test Instagram ad v2

- **Disliked (v1):** a generic food scene, SDXL ignoring the phone, boxes and brigadeiros, no text space, and a layout that was only a photo plus a cream text band.
- **Asked for:** real layouts with the real app UI on a phone as the hero, local generation on gnome-castle, brand system v4.2, test only. Done in [ads-v2-test](ads-v2-test/NOTES.md); rule promoted as [BRA-15](../../principles/brand-logo.md).
- Waiting: Tales's pick among A/B/C.


## 2026-12-10 (Tales, direct): landing benefícios + planos

- v3 premium: "currently this whole composition looks generic and ai made".
- Grid references (Hedgerow, Furrow, Atelier, Ribbon, Studio, Dose, Hairline): **rejected** — "all them are too much grid/squared, we need something more organic and human like".
- Organic references: **picked Gumroad pricing only** ("the only acceptable one"). Direction drawn and **approved** ("perfect!"), rebuilt in OpenPaper as `· v4 gumroad`. Notes: projects/lucracalda/landing-pricing-v4-gumroad.md.
- Circle scribble around the price skipped on purpose (2026-12-06 rejection still stands).

## 2026-12-10 (Tales, via parent): landing v4 gumroad follow-ups
- Idle: "i just feel we are missing idle animations, while the screen has no interaction, something small yet significative".
- Lonely icons: "i also would like a up/down slow animation for the lonely icons and so, slow".
- Wallpaper: "background icons should still be here, don't undo them". **Tales wants the background icon wallpaper kept on LucraCalda landing; never remove it.**
- Soft clearings behind the main copy on the paper sections, like the cleared space behind the hero headline.
- Calda top: "this creamy line can move, like slow repeating waves".
- 2026-12-10 CTA: "same green color, but enhance this section now" (closing emerald card under the calda drips). Kept emerald #157347 exactly; card now hand-cut, bigger headline, receipt sticker, chunky paper button, "3 receitas grátis, sem cartão." See landing-pricing-v4-gumroad.md.
- 2026-12-10 Brigadeiro doodle (CTA bottom-right): "this can be improved". Redrawn: chocolate ball #4A2A1C with darker side shade, highlight crescent and chocolate granulado; ruffled copper forminha with rounded scallops, no white zigzag teeth. See landing-pricing-v4-gumroad.md.
- 2026-12-10 CTA drips: "the green can be a bit up so the cream pass a bit over it". Card moved up 42px desktop / 30px mobile so the long and right-medium drips run onto the green; mobile receipt sticker nudged down and tightened to stay clear of the right drips. See landing-pricing-v4-gumroad.md.

## 2026-12-25 (Tales via Money Maker): Menu Image v2 · Template B ("Cartão Espresso", #209)

- **Critique of old B:** Needed to get "A LOT better" — felt like a flat dark HTML table inside a basic rounded border, with an almost-invisible dark whisk mark, chunky uniform Fraunces weights, oversized `R$` symbols, and a ~40% dead void at the bottom of 9:16.
- **Directions explored:** Direction 1 (*Cartão de Ateliê* — dark-cocoa cotton cardstock with SVG grain, candlelight sheen, double architectural hairline frame with mitered copper corner brackets, copper-foil whisk medallion, Fraunces optical display + italic subtitle, radial dot leaders, refined tabular BRL prices, symmetric `flex: 1` row dividers) vs Direction 2 (*Menu Dourado em Moldura* — recessed velvet card with pill unit prices and zebra rows).
- **Decision:** Picked and polished **Direction 1 (*Cartão de Ateliê*)** because Direction 2 read closer to a dark-mode app UI card while Direction 1 reads as printed luxury patisserie stationery (`UI-1`, `UI-2`, `UI-3`, `UI-4`, `UI-5`, `UI-8`, `BRA-5`, `BRA-6`, `BRA-11`, `BRA-13`). Pure CSS/SVG, zero AI imagery, §5.2 overflow rules verified on 60-char business name + 9 long items.
- **Deliverables:** `/workspace/team/design/post-auth-v2/menu-image/b-v2/` (4 PNGs + HTML sources, `before-after.png`, `notes.md`, `directions/`).
- **OpenPaper ("LucraCalda — Digital Twin", page `03 · App`):** Added alongside untouched old B (`F94-0`..`F97-0`) at `y=2100`: `MWB-0` (4:5), `MZX-0` (9:16), `N3J-0` (4:5 long), `N7Z-0` (9:16 long).

## 2026-12-25 (review feedback): Menu B v2 fix round

- **Direction accepted** ("the direction is good"), with two fixes before shipping.
- **Glyph bug:** "WhatsApp" in the Fraunces italic subtitle rendered as "WħatsApp". Rule: on Fraunces italic strings, turn off discretionary/historical ligatures and contextual alternates (`font-variant-ligatures: common-ligatures; font-feature-settings: "dlig" 0, "hlig" 0, "calt" 0, "ss01" 0`, plus `"WONK" 0`) and check every italic string at full size.
- **Airy story layout:** `flex: 1` rows on a short 6-item list in 9:16 read empty, not luxurious. Rule: cap the row pitch (here 104px at 1080 wide) and spend the freed space on purpose: larger header (crest, title) and a list block with balanced space above and below, closed by a small ornament. The long-names 9:16 stays as it was.
- **Dot leaders** must be visible but quiet: 1.7px dots at 62% peach, 11px pitch. 1px dots at 38% were too faint to read.
- **OpenPaper:** updated `MWB-0`, `MZX-0`, `N3J-0`, `N7Z-0` in place. They now sit at `y=0` (moved by another job earlier). Backup `menu-b-v2-fix-20261225-205904`.

## 2026-12-25: Playful Menu Image Templates #209 (D, E, F)

- **Context:** Tales approved B v2 (*Cartão de Ateliê*) as the premium/dark option and asked for 3 playful companion templates that clearly match the LucraCalda v2 app (Paper `#FAF7F2`, Cream `#FFF8F1`, Emerald `#157347`, Carmim `#C42B56`, Peach `#F8CC94`, Espresso `#1C120E`, Copper `#B86B23`, Fraunces + Plus Jakarta Sans, 2px Espresso sticker borders with hard offset shadows, tilted badges, chips).
- **Three directions shipped** (all pure HTML/CSS/SVG, no AI imagery, no emoji, BRL `R$ 2,95` tabular numerals, subtle `feito com LucraCalda` footer, tested at 4:5, 9:16, and 60-char biz + 9 long items):
  1. **Menu D (*Adesivos & Rabiscos*):** Dot-grid recipe paper, sparse brand-line SVG doodles (brigadeiro in ruffled forminha, piping bag, corner sprinkles), tilted Peach `CARDÁPIO` sticker, and white sticker cards with subtle alternating tilts and tilted unit-price stickers.
  2. **Menu E (*Etiqueta de Preço*):** High-contrast Espresso hero banner with tilted Carmim ribbon + punched Peach tag, over a 2×3 rhythmic grid of die-cut price tags (punched string holes, Carmim/Emerald/Espresso header bands, giant Fraunces prices); dense/long mode switches to a 1-column horizontal ticket stack with left punched hole and bold right price stub.
  3. **Menu F (*Cartão do Zap*):** Warm LucraCalda conversation-card language (no fake WhatsApp chrome, no WhatsApp logo): `Hoje · Cardápio atualizado` pill, incoming greeting bubble with Emerald whisk avatar, forwarded-style white menu card with 6px Emerald accent bar + soft Emerald unit-price pills + geometric double-check, and an outgoing-style reply-prompt sticker bubble.
- **OpenPaper lesson:** When inserting `position: absolute` badges via `write_html` into OpenPaper, attach them to the root canvas frame (which preserves `relative`) rather than a nested flex child, because OpenPaper resolves absolute `top/left` against the root canvas when nested frames lose `position: relative`.
- **Outputs:** `/workspace/team/design/post-auth-v2/menu-image/playful/` (12 PNGs + HTMLs + `build-playful.mjs` + `contact-sheet.png` + `notes.md`). OpenPaper page `03 · App`: `NZZ-0`, `O2V-0`, `O5V-0`, `O9U-0` (D); `ODT-0`, `OHG-0`, `OL3-0`, `OPE-0` (E); `OTP-0`, `OWT-0`, `OZX-0`, `P44-0` (F). Backup: `menu-playful-20261225-211439`.


## 2026-12-25 (review): Playful menu 9:16 dead space

- E judged excellent; 4:5 versions good. Regular 9:16 of D and F had dead space.
- D 9:16: larger one-line title, larger doodle stickers beside the title, taller row cards (~152px), lower doodles beside the house note. Pill-to-header gap ~68px; note-to-footer gap under 120px.
- F 9:16: date pill near y=216, extra incoming bubble, taller rows (142px), reply sticker plus second outgoing bubble "Quero 1 caixa com 6" without emoji.
- E 9:16 checked and left as is: the vertical gaps are balanced, and taller tags only added empty space inside each tag.
- Rule: on a story frame, do not center a short list inside leftover space. Grow the header and the rows, and place a closing element near the footer so the frame is filled on purpose.

## 2026-12-25 · Nova receita v2
- Owner critique: "can be better, more microanimations, more design, more visual that belongs to LucraCalda, less AI lookalike".
- Answer: notebook form (O doce / Ingredientes / Embalagem e gás) + sticky espresso live price ticket with "Para onde vai cada real"; doodle empty state; chip ingredient rows with quick-add; CSS motion spec. Files: /workspace/team/design/nova-receita-v2/.
- Learning: when pushing HTML to OpenPaper, inline the authored CSS rules (not computed styles) and resolve var() to literal values; custom properties like --scroll must be substituted.
- Learning: after an OpenPaper push, export and compare with the box render. The mobile tab bar did not paint until it was set to position:absolute; bottom:0 with display:flex and flex:1 items.
- Learning: on 390 empty, keep quick-add chips and the illustrated empty state above the sticky summary bar.
- Free plan is 2 recipes: fixed 73 text nodes and removed 27 third bar segments across the OpenPaper file, excluding onboarding artboards.

## 2026-12-25 · Nova receita v2 follow-up (Money Maker answers)
- Fixed costs now come from her #215 onboarding answers: R$ 1.200/mês ÷ 400 un/mês = R$ 3,00/un. Example rebalanced: custo R$ 5,35, lucro R$ 3,32, preço R$ 8,67/un, iFood R$ 10,84, lote custo R$ 160,50, lucro R$ 99,60. Line: "Custos fixos: R$ 3,00/un · das suas respostas do início, dá para mudar em Conta". Flag: R$ 8,67 per brigadeiro is high for a shop price.
- Free-plan recipe lists show at most 2 cards; Recipes · Desktop/Mobile cut to 2, generic "Receita 2" renamed "Brownie de doce de leite".
- Learning: OpenPaper write_html mode "replace" replaces the target artboard and gives it a new id. Afterwards rename the new board and re-apply any manual style fixes (mobile tab bar pin). Use insert-children into the existing board when ids must stay stable.
- Learning: adding a breakdown row can push the note under a sticky ticket out of an 800px frame; re-check the bottom edge after content changes.
