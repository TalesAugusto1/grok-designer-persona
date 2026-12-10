# LucraCalda landing · benefícios + planos v3 premium (2026-12-10)

Owner feedback (OWNER 2026-12-10, relayed by Money Maker): "the individual components are good, but the overall composition doesn't work". Go premium, with micro-animations.

Artboards (OpenPaper "LucraCalda — Digital Twin"): `Landing · Desktop · v3 premium` (01 · Landing, 89H-0) and `Landing · Mobile · v3 premium` (06 · Mobile, 8GR-0). These are duplicates of the polished "sem em-breve" v2 with the sections rebuilt. Backup: `C:\Users\tales\.openpaper\backups\20261210-162620-designer\`.
Box files: `/workspace/team/designer/lucracalda-pricing-v3/` (PNGs, AUDIT.md, motion-spec.md, prototype/, recording/).

## Decisions
- One dominant moment per section. Benefícios is a single carmim-soft panel (radius-hero, 48 px pad) split 7/5: price ticket left, Zap message right, hairline divider. It replaces equal tinted icon cards.
- Shared thread: brigadeiro R$ 3,80. It is the ticket total, then the highlighted row in the Zap message, then the Pro line "Menos que 6 brigadeiros de R$ 3,80 por mês." The arithmetic is honest (6 × 3,80 = 22,80 > 19,90) and uses the sample price, so it is not an invented metric.
- Pro is dominant (7/12, espresso, 60/64 price, strong shadow, 56 px CTA). Grátis is quiet (5/12, canvas bg, border, no shadow, outline button). Rows align because both heads are a fixed 160 px (`calc(spacing-16*2 + spacing-8)`) and the price box is 80 px (`spacing-20`) with flex-end.
- Same editorial split intro on both sections (H2 ~50% left, lead ~38% right). Rhythm: 96 px between sections and before the CTA, 64 px CTA → footer. Mobile: 64 / 40.
- Mobile stacks Pro before Grátis. **Open question for Money Maker:** the landing goal is a free signup, so test Pro-first against Grátis-first.
- Mobile ticket total drops to 32 px and the card pad to 16 px so "Cobre por unidade R$ 3,80" stays on one line.
- Payment line kept as "Pague com cartão ou saldo Mercado Pago" (open: add Pix if checkout supports it).

## Motion (see motion-spec.md on the box)
- The authored moment: ticket rows stagger (50 ms, tightening) → total counts up 0 → 3,80 (700 ms, power2.out, tabular figures) → the Zap row highlight fades in. Everything else is a 12–16 px, 240–280 ms reveal fired once.
- Pro enters before Grátis. Grátis↔Pro hover emphasis: the hovered card lifts 4 px and Pro's shadow layer drops to .45 while Grátis is hovered. Plan rows get a tint layer at 150 ms. CTA press is scale .97 at 160 ms. All hover is gated by (hover:hover) and (pointer:fine).
- Reduced motion: final state shown, no count-up, no translate. Press becomes a colour change to carmim-pressed.

## Gaps
- OpenPaper has no shadow tokens, so the shadows are raw rgba values matching `--lc-shadow-card`. The intro 50%/38% split widths are raw percentages.
- The code has no motion tokens. Proposed: `--ease-out`, `--dur-press/hover/emph`.
