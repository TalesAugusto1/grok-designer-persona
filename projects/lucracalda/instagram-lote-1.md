# LucraCalda — Instagram lote 1 (#203), design polish

**Date:** 2026-12-25
**Output:** `/workspace/instagram-creator/lote-1/final/` (12 PNGs, contact-sheet.png, NOTES.md, CREDITS.md). Nothing published; Tales posts it himself.

## Decisions
1. One visual system for the batch: paper #FAF7F2, espresso text, copper-ink #8F4F14 eyebrows and "Erro comum" tag, carmim only on CTAs, emerald only on profit. Fraunces 700 headlines, Plus Jakarta Sans body, whisk tile + LUCRACALDA top left. Dropped the draft's corner sprinkles, wavy underline and old cream/strawberry/pistachio palette.
2. App screens are post-auth v2 renders at 3x (1170 px for 390), scaled down into phone frames, with no trial banner and no toast. Screens used: recipe detail (Brigadeiro gourmet) and Tabela & Zap with the WhatsApp preview.
3. One data set across all posts, from the v2 model recipe: price R$ 2,95, cost R$ 2,06 (ingredientes R$ 0,52, embalagem R$ 0,30, gás e custos fixos R$ 0,55, seu tempo R$ 0,69 at R$ 20,83/h), profit R$ 0,89. Tabela: caixa c/ 6 R$ 22,70, kit festa 25 un R$ 73,75.
4. Post 1 example changed from R$ 0,22 × 40 = R$ 8,80 to R$ 0,30 × 40 = R$ 12,00 to match the model recipe's packaging cost.
5. Post 2 uses a real photo: Pexels 9285197, "Close-up of Brigadeiro Cookies", Paloma Clarice, Pexels License (commercial use, no attribution required).
6. "Cardápio" became "tabela" in art and captions, matching the v2 name Tabela & Zap.
7. Stories: production notes about stickers were removed from the art and moved to NOTES.md. Frame 2 phone fits between the title and the 300 px bottom safe zone.
8. Menu-image templates (#209) were not used; no post in this batch covers that Pro feature.

## Open
- Free plan says 2 receitas (landing) vs 3 (handbook). Needs confirmation.
- The art shows v2 screens, which are not in production yet.

## Stories revision (2026-12-25, after contact-sheet review)
The feed posts were approved; the 5 story frames looked unfinished (small type, empty lower half on 04a, 04d, 04e). Rebuilt at full-screen scale: headlines 100–124 px, supporting text 44 px or more, logo from 250 px, content ending around 1670 px.
- 04a: "Você manda assim:" now leads into a drawn WhatsApp chat where the reply is a guessed price ("brigadeiro 3 / caixa depende / brownie uns 6 acho / te falo certinho dps"), with the footer "Preço de cabeça, sem a caixa e sem a sua hora." The stray dash is gone.
- 04b: renamed to 04b-stories-tabela.png. Phone screen went from 440 to 752 px (frame 792 px), from the 3x v2 render, cropped just below the WhatsApp chat with a rounded bottom.
- 04c: larger price card (prices 96 px) reaching near 1670 px.
- 04d: poll placeholder at real sticker size (940 px wide, question 68 px, options 64 px). The publishing note stays in NOTES.md.
- 04e: 124 px headline, benefit recap (7 dias grátis no Pro, sem cartão para começar, grátis para 2 receitas), larger button.
