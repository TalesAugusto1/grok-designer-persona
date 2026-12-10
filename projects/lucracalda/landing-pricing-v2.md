# Landing v2: benefícios + planos (proposal, 2026-12-10)

Job from Money Maker (for Tales). Direction-level proposal in OpenPaper file "LucraCalda — Digital Twin" (gnome-castle), source = code feat/lighthouse c123481. Originals untouched. Status: waiting for Tales to compare.

Artboards: "Landing · Desktop · v2 benefícios+planos" and "… · sem em-breve" (page 01 Landing); "Landing · Mobile · v2 benefícios+planos" and "… · sem em-breve" (page 06 Mobile). Exports: /workspace/team/designer/lucracalda-pricing-v2/.

## Decisions
- Benefits get hierarchy, not equal tiles: lead card "Preço certo em 2 minutos" (≈7/12) carries a real product snippet, a cost ticket for Brigadeiro Belga (Ingredientes 1,32 + Seu tempo 0,60 + Embalagem e gás 0,43 + lucro 1,45 = R$ 3,80, the same sample as the hero). Zap card gets its own chat icon (it reused the lightning before).
- Unbuilt features (issue #26): "Aviso quando um insumo sobe", "Alerta quando um insumo sobe", "Histórico de preço dos ingredientes" are marked "Em breve" (pill + clock icon, muted label) and live in their own layer group ("em breve · grupo") so code can drop them in one cut. Copy uses future tense ("Você vai ver"). The sem-em-breve variant shows 2 benefits (lead + Zap with a sample "Cardápio de hoje" message) and 4 plan rows.
- Plans: same rows in the same order on both cards, fixed 40px rows with hairlines, fixed head height, so rows line up across Grátis and Pro (desktop). Mobile stacks with the same order.
- Pro fixes: single arrow ("Assinar o Pro" + one arrow icon), "/mês" inline on the price baseline, "LUCRACALDA PRO" badge compact (11px, 22px tall, copper-ink).
- Subtitle (humanized): "3 receitas grátis, sem cartão. Precisa de mais? O Pro sai por R$ 19,90/mês e você cancela quando quiser."
- Tokens only. Gaps: no token for 1px hairline (used color-mix espresso 8% / canvas 12%, as existing), plate padding 6px 11px reused from code, snippet widths 300px are layout sizes.
- Open: paywall copy says "Pix, cartão ou saldo Mercado Pago" (2026-12-06 decision) but the landing still says "cartão ou saldo Mercado Pago"; kept as in code, flagged to Money Maker.

## Polish pass (2026-12-10 16:00, Tales picked "sem em-breve")
Only the two sem-em-breve artboards were touched (desktop + mobile). Exports: `*-sem-em-breve-polished.png` in /workspace/team/designer/lucracalda-pricing-v2/. Backup: C:\Users\tales\.openpaper\backups\20261210-160104-designer\.
- New tokens on the file: `--color-border-hairline` (rgba(28,18,14,.08)) and `--color-border-hairline-inverse` (rgba(250,247,242,.12)). precifica-doces feat/lighthouse has no named hairline var; code uses Tailwind alpha modifiers on `espresso` (`border-espresso/8`, `line`, `line-subtle`), so the names are new. OpenPaper rejects color-mix as a color-token value, so they are plain rgba like the other alpha tokens. Used for card borders, ticket/message borders, row dividers (light and inverse) and the card shadow colour.
- Raw values replaced: heading plate padding 6px 11px -> `--spacing-2` / `--spacing-3`; 300px snippets -> 46% flex-basis of the lead card (desktop) and 100% width (message card, mobile); icon tiles `--spacing-12`; check circles `--spacing-6` with 14px glyphs; badge 24px tall (`--spacing-6`), 11px/extrabold, `--spacing-2-5` side padding; price block fixed `--spacing-14` so Grátis and Pro rows share y.
- Rhythm: 24 between heading and cards, 16 between cards, 64 (desktop) / 48 (mobile) between sections; card padding `--spacing-8` desktop, `--spacing-card-pad` mobile.
- Non-breaking spaces stop widows: "vive de doce" (mobile title), "em 2 minutos", "o Zap", "com o Pro."
- Mobile: buttons stay `--spacing-btn-h` (52px, over 44). Rows are not tappable, so 40px row height is fine.
- Still raw, on purpose: SVG glyph sizes (14/18/24px attributes), 1px border widths, carmim CTA shadow (`color-mix` carmim 28%, same as code), 94% canvas plate mix, 72% canvas mix for secondary text on espresso, 46% lead-card split. No size token for 14/18px icons or hairline widths.
- Contrast checked: muted on white 6.3, on tints 5.5, canvas 72% on espresso 9.2, white on copper-ink 6.4, white on carmim 5.5.
