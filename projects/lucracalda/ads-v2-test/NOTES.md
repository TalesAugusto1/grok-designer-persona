# LucraCalda test Instagram ads v2 (2026-12-09, TEST ONLY)

Asked by Tales through Bots Manager: redo the v1 test ad. v1 (`/workspace/marketing-tests/lucracalda_ad_final.png`) was one SDXL-base kitchen photo with a cream text band. SDXL ignored the phone, boxes and brigadeiros, left no room for text, and the scene was generic. Nothing here is posted. Brand rule still holds: no AI food photo goes out without Tales's OK.

Finals (box): `/workspace/marketing-tests/designer-v2/` with `ad-A-pergunta.png`, `ad-B-custo.png`, `ad-C-caixinha.png` (1080×1350), `story-A-pergunta.png` (1080×1920), `contact-sheet.png`, `timings.json`, `build/`.

## What changed vs v1
- The layout is designed, and the AI only supplies props. The hero is a phone drawn in CSS showing the real v4.2 price screen for Brigadeiro Belga 54% (rebuilt from `web-v4.2/03-preco-receita`). Brigadeiro and gift-box cutouts sit around it with contact shadows.
- The model went from SDXL base to RealVisXL V5.0 fp16 (downloaded to gnome-castle, sha256 verified). Prompts ask for one isolated subject on a seamless paper or espresso backdrop. rembg (isnet-general-use) cuts them out on the box.

## Concepts
| File | Idea | Headline | Data shown |
|---|---|---|---|
| ad-A-pergunta | Paper. Question, phone, one big 3/4 brigadeiro | "Quanto você lucra em cada brigadeiro?" | +R$ 1,45 lucro/un callout (from the price card) |
| ad-B-custo | Espresso. Cost vs price, phone centred, two brigadeiros grounded | "Seu brigadeiro custa R$ 2,35. Por quanto você vende?" | the price card |
| ad-C-caixinha | Paper flat lay. Box of 6 next to "Formatos de venda" | "Caixinha com 6 por R$ 27,80." | +R$ 8,70 lucro na caixa |
| story-A-pergunta | A in 9:16 | same as A, plus "Pro: R$ 19,90/mês. Cancele quando quiser." | |

All numbers are example UI data from the approved frame 03 (cost 2,35; price 3,80; profit 1,45 = 38% of price / 62% over cost; box of 6 = 27,80 / +8,70). No testimonials or stats. The copy went through humanizer (PT-BR). "3 receitas grátis, sem cartão" comes from the approved landing.

## Decisions and why
- Carmim is used only on the CTA pill (and inside the phone on the real WhatsApp button). Emerald carries the profit callout. BRA-15 + "one accent" rule.
- Lucide outline wall (cake-slice, cookie, tag, receipt-text, percent; stroke 1.5; 0.07–0.11 opacity) is radially masked so it fades behind the headline and phone (owner feedback 2026-12-06 23:40).
- Logo = the app header lockup (LC tile + LUCRACALDA). The logo direction is still open, so no new mark was invented.
- Prompt lesson: SDXL-class models don't count. "Box of six" first gave 9 or 16. A landscape latent (1216×832) plus "two rows of three" gave a clean 2×3 on 1 of 6 seeds. Always check the count when the copy states a number.
- Cutout lesson: on top-down groups, rembg isnet can drop one item, and u2net can keep the shadow between items. Check every cutout on a saturated colour before compositing.
- A scrolled phone screen needs the sticky header (status bar + compact title), or the dynamic island sits on top of content and a sliver of the previous card peeks out.

## Open / to test
- Which concept Tales likes. My pick for the story was A (clearest at thumbnail).
- Real food photo swap: the layouts take any transparent PNG (`cutouts/picks.json`), so Tales's own brigadeiro photos can replace the AI props without re-layout.
