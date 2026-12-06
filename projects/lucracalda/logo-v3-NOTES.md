# LucraCalda logo v3: 3 rough directions (DRAFT, nothing published)

Board: `lucracalda-v3-directions.png` (2400 px wide; SVG source next to it). Rebuild: `/workspace/designer-venv/bin/python src/board.py`.
Rough stage, as Money Maker asked: 3 directions shown side by side with the competitors, **before** any polishing. Nothing was swapped into the app, and the repo was not touched.

## 1. Problem and audience
- **Problem:** v1 (drop + R$ coin) and v2 (drop + chevron) looked generic and AI-made. The shape was stock, the feeling was off, and the mark said neither *confeitaria* nor *lucro*.
- **Audience:** a Brazilian confeiteira, often working from home, who sells bolos and doces over WhatsApp/Instagram and works prices out in a caderno. She needs to see "this tool gets my price right" *and* "this is from my world".
- **Briefing (Tales):** warm, handmade, confident. Reference: Notion, less minimal (ink-drawn, human, with personality). First impression should be half profit tool, half confeitaria. Symbol vs wordmark is the designer's call.
- **Assumptions:** the icon is seen first on the phone home screen and in a WhatsApp/Instagram circle. The palette stays (it is already in the app), and Fraunces stays as the display face.

## 2. Competitors (real icons downloaded to `competitors/`, Dec 2026)
| App | Where | Icon |
|---|---|---|
| Precifica: Precificação Doces | https://play.google.com/store/apps/details?id=br.com.renankanu.my_price | white price tag + orange R$ on royal blue |
| Lucro na Confeitaria (50k+, R$20,90/mo, closest rival) | https://play.google.com/store/apps/details?id=com.mayrinck.receitas · https://www.lucronaconfeitaria.com/ | pink bowl + $ coin on green |
| Doce Lucro (50k+) | https://play.google.com/store/apps/details?id=com.jsl.profit | glossy 3D cupcake with a cherry on teal |
| Mix – Calcular Preço de Venda (10k+) | https://play.google.com/store/apps/details?id=com.firebaseapp.sellingpricecalculator | pot on a stove with $ steam, on white |
| Preço Certo – Quanto Cobrar | https://play.google.com/store/apps/details?id=br.com.ultrona.precocerto | white $ on red |
| Precifica Fácil (web) | https://precificafacil.api.br/ | navy geometric "S" |
| (seen, not on the board) Fiche | https://play.google.com/store/apps/details?id=com.oqipe.Fiche | clipart checklist + gear |

**What the shelf says:** saturated flat backgrounds, `$`/R$ coins, clip-art or 3D food, and nothing hand-drawn. Nobody uses cream or chocolate, or an ink line. **Price tag is taken** by Precifica, **cupcake** by Doce Lucro, and **coin/$** by three of them. So v3 goes for ink drawing, cream and chocolate, and objects nobody else uses.

## 3. Hypotheses (Se… então… porque…), with the ones chosen in bold
1. **If the mark is an object she touches every day (balança), then she will see it as a tool *for her*, because it joins precision (price) and the kitchen.**
2. **If the logo repeats a gesture she already makes (circling the final price in the caderno), then it will feel handmade and confident, because it is her own handwriting habit, not a symbol.**
3. **If the icon is a brigadeiro, then any Brazilian confeiteira gets it in under 2 s, because the brigadeiro is the unit everyone prices first ("quanto cobro o cento?").**
4. If it is ink-drawn on cream, then it will stand out on a shelf of saturated flat icons (Von Restorff).
5. If chocolate returns to the icon, it will stop reading as a beauty or period-tracker app (the v2 problem).
6. If the profit cue comes from her world (the needle swinging, the circled price), we don't need arrows or coins.
7. If the wordmark gets a characterful italic, the name carries "calda" warmth even when the symbol is absent.
8. If the drawing has a deliberate print offset (colour slightly off the ink line, like a sticker on a cake box), it will read as crafted, not as a vector default.
9. If the mark works at 16 px without changing identity, it is a real mark and not decoration (v2 critique #5).
10. If the illustration style is consistent, it can become the system (app empty states, posts), the way Notion does it.

## 4. The 3 directions (concept, not colour)
Shared system: **Fraunces Italic 800, SOFT 100, WONK 1** for the name (same family as the app, so recognition isn't broken; the italic adds the handmade confidence) + Inter for UI. The drawings use a chocolate ink line of constant weight (17/512), round caps, a gentle deliberate wobble, and flat fills offset 8/7 px (print misregistration). There are no gradients, gloss or stock geometry. The palette is unchanged.

- **A · Balança da vó** (`A-balanca/`): a vintage enamel kitchen dial scale (strawberry body, cream dial) weighing a drip cake with a strawberry. The needle swings to the right. Tool + confeitaria in one drawing. Icon on cream.
- **B · Preço circulado** (`B-preco-circulado/`): wordmark-led. "Lucra Calda" in Fraunces Italic, with *Lucra* circled by a fast, tapered strawberry marker loop that overshoots where it closes, like the price she circles in the caderno. Icon: cream italic "L" inside the same loop, on chocolate.
- **C · Brigadeiro de respeito** (`C-brigadeiro/`): one brigadeiro in a ruffled strawberry forminha, with colourful granulado (cream, strawberry, pistachio), ink-drawn. Icon on pistachio.

Each folder has: `lockup-cream.svg/png`, `lockup-one-color.svg/png`, `icon.svg`, `icon-512.png`, `icon-48.png`, `icon-16.png` (A uses a simplified scale-only drawing at 16/48), `icon-one-color.svg/png`, `avatar-circle.svg` + `avatar-circle-1080.png`.

## 5. Rejected and why
- **Price tag / etiqueta on a cake box**: Precifica's icon is already a price tag with R$. It would fail the stand-out test.
- **Cupcake / cherry**: Doce Lucro owns it (and it's the generic "sweets app" icon).
- **Drip-cake bars as a chart**: hanging drips read as falling (loss), not rising.
- **Calda glaze dripping over the letters**: already tried in round 1 (direction C "Cobertura"), and it reads as a novelty "drip font".
- **Calda swash under the word**: tried in this round; it became a Nike-like swoosh and had no meaning beyond decoration.
- **Piping bag drawing a rising line**: still an arrow in disguise.
- **Drop, coin, chevron**: rejected in v1/v2 (water/oil/pin associations).

## 6. Scores (Rian Dutra checklist, 16 items)
| Item | A Balança | B Circulado | C Brigadeiro |
|---|---|---|---|
| Problem/audience stated, assumptions listed | ✓ | ✓ | ✓ |
| 3 directions differ in concept | ✓ | ✓ | ✓ |
| From the confeiteira's world | ✓ | ✓ (gesture from the caderno) | ✓ |
| Stands out from competitors | ✓ (strongest) | ✓ | ✗ (same family as the Doce Lucro cupcake) |
| Shown in a system (icon, avatar, WhatsApp) | partial (no post yet) | partial | partial |
| Reads at 48 and 16 px; 1 colour; grayscale | ✗ at 16 px (cake drops out; separate small drawing) | ✓ | ✓ (16 px is a blob, but still a brigadeiro) |
| Colour reason + contrast | ✓ | ✓ (pink on chocolate 4.19) | ✓ ink carries it; pink cup vs pistachio is only 1.41, so it relies on the line |
| One idea per mark | borderline (scale + cake + berry) | ✓ | ✓ |
| Consistent construction | ✓ | ✓ | ✓ |
| ≤ 2 type families | ✓ | ✓ | ✓ |
| Minimal but complete, not AI-generic | ✓ | ✓ | ✓ |
| Honest imagery | ✓ | ✓ | ✓ |
| Mobile first | ✓ | ✓ | ✓ |
| Every choice justifiable | ✓ | ✓ | ✓ |
| Doubts listed | ✓ | ✓ | ✓ |
| Better than v2, and I can say why | ✓ | ✓ | ✓ |
| Half profit / half confeitaria (briefing) | ✓ best | ✓ (profit leads) | ✗ (confeitaria only) |
| **Score (board)** | **12/16** | **14/16** | **11/16** |
(The board rounds "partial" items down.)

## 7. Recommendation
**B, "Preço circulado", as the logo, with A's and C's drawings kept as the brand's illustration set.** B is the only one that keeps the same identity from the 512 icon down to 16 px and in one colour. The circling gesture can become the product language too: circle the suggested price in the app, the price table sent on WhatsApp, and posts. That is the Notion model Tales pointed to: a simple, confident mark, with warmth and personality carried by hand-drawn illustration (the balança for "pricing" screens, the brigadeiro for onboarding and stickers). If Tales wants the symbol itself to say confeitaria, A is the runner-up, but it needs a real simplification pass for small sizes.

## 8. Doubts and what to test
- Does "L inside a loop" read as *her* circle or as a stamp/registered seal? Test with 5 confeiteiras: show the icon for 2 s and ask what it is.
- Is the Fraunces Italic too retro/"padaria antiga" for a profit tool? Compare it with Fraunces Roman 800 in the same lockup.
- A: would a confeiteira recognise a dial scale (most use digital ones now)? The "da vó" nostalgia might be exactly the warmth, or it might feel dated.
- C: is the face-less brigadeiro charming enough, or does it need a character (Notion-style face) to get the "personality" Tales asked for?
- The misregistration offset: is it handmade charm, or does it look like a print error at large sizes? Try 4 px vs 8 px.
- Name/handle availability (@lucracalda, domains) is still unconfirmed. Check before any polish.
- Next step once Tales picks: refine 1 direction, then make a system sheet (header, one post, WhatsApp price table, empty state).
