# LucraCalda #234: modelo "Bolo decorado por kg" (2026-12-31)

Spec: /workspace/team/design/spec-234-kg/spec.md (33 mocks, 390 / 1280 / 200%).

Decisions:
- Gallery tiles show each template's real yield unit from data ("Rende 12 fatias", "Rende 2 kg"). The toggle count comes from data: "Ver os outros 7 doces →". The new template goes last in the default order.
- Passo 1 with "Bolos por kg": hide the "Ainda não temos modelo…" note, put the cake first, and add a small peach "Novo" badge. The selected template doesn't change when the chip changes. Other categories keep the current order and the note.
- Editor: Unidade gets "kg". Kg is whole numbers only, integer ≥ 1, no migration. Error for 1,5: "Use um número inteiro de kg, como 2." Fractions are a later backlog issue.
- Kg copy: "Cobrar por kg", "Embalagem por kg", "por kg" everywhere. The whole-cake line "bolo de 2 kg: R$ 177,79" goes under the per-kg price.
- Fixed costs: one helper line in the editor only: "Cada kg vendido conta como 1 unidade no custo fixo."
- Tabela, WhatsApp, detail and list: kg recipes show "(kg)" and "(bolo de 2 kg)", with no caixa or kit lines.
