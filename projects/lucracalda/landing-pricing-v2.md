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
