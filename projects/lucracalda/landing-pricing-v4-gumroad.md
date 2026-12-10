# LucraCalda landing · benefícios + planos v4 "gumroad" (2026-12-10)

Approved by Tales on 2026-12-10 ("perfect!"), then rebuilt in OpenPaper.

## How we got here (owner feedback)
- v3 premium was called "generic and AI made": pastel panel with icon tiles, white shadow cards, heading-left/grey-paragraph-right intro, side-by-side plan cards with checkmarks, icon wallpaper.
- First reference sheet (7 refs from this repo's Hallmark/editorial links: Hedgerow, Furrow, Atelier, Ribbon, Studio, Dose, Hairline) was rejected: **"all them are too much grid/squared, we need something more organic and human like"**.
- Second sheet (8 organic refs: Union Boulangerie, Tastefully Studio, Gumroad pricing, Graza, mmm.page, Omsom, Tally, Buttondown). Tales picked **Gumroad pricing only** ("the only acceptable one").

## Decisions
- No tier cards. One huge price (R$ 19,90, Fraunces 300px) is the hero of the plans section. Grátis is one sentence + outline button ("Ou comece grátis: 3 receitas, sem cartão.").
- **No circle scribble around the price/title.** The Gumroad brief suggested one, but Tales rejected the hand-drawn circle around a title word on 2026-12-06 (see owner-feedback.md). "/mês" sits on a hand-drawn price tag hanging off the 0 instead.
- Benefits are two big loose sentences beside drawn objects (a receipt with a torn zigzag edge for the R$ 3,80 brigadeiro breakdown, and a hand-drawn Zap bubble), joined by a dotted arrow (receipt total → Zap line). No cards, no wallpaper.
- Signature: **calda**. The plans section is a flat doce-de-leite field (`--lc-field-calda` = `--color-ondark-peach` #F8CC94) with a soft wavy top and caramel drips along the bottom.
- Drawing kit, hand-written SVG, one 3px espresso stroke (`--lc-ink-stroke`), flat brand fills: brigadeiro in paper cup, whisk, piping bag, price tag, receipt, sparkles, dotted arrows, squiggle. No AI images, no stock.
- "Menos que 6 brigadeiros de R$ 3,80 por mês." with six drawn brigadeiros (6 × 3,80 = 22,80 > 19,90; uses the sample price only).
- Carmim only on "Assinar o Pro →" (single arrow). Payment line "Pague com cartão ou saldo Mercado Pago" (no Pix). No Alerta/Histórico items.

## Where
- HTML direction + renders: `/workspace/team/designer/lucracalda-gumroad/` (index.html, desktop.png, mobile.png, crop-*.png, openpaper-*.png).
- OpenPaper "LucraCalda — Digital Twin": `Landing · Desktop · v4 gumroad` (01 · Landing, x 6080) and `Landing · Mobile · v4 gumroad` (06 · Mobile, x 1650 y 3400). Duplicates of the originals; hero, CTA final and footer kept; page wall + veil hidden on these two artboards. Backup `C:\Users\tales\.openpaper\backups\20261210-174017-designer\`.

## Gaps / OpenPaper quirks
- OpenPaper's Fraunces exposes only the `wght` axis: no SOFT/WONK and no optical size, so display type renders a bit wider and sharper than the HTML. Line breaks were forced with newlines and the price group re-centred.
- An absolutely positioned SVG paints above in-flow siblings in the same frame regardless of layer order. Put the SVG and the content frame both `position:absolute` (SVG first) when a drawn outline sits behind text.
- Tokens added to the file: `--lc-field-calda`, `--lc-ink-stroke`, plus text/leading sizes for the new scale (`--text-38/46/54/58/64/92/108/120/300`, `--tracking-tight-4`, `--spacing-11`). Not in code yet.
- Code has no motion for this yet; only button press/hover was specified.
