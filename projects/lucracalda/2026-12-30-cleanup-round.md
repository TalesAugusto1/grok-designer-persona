# LucraCalda cleanup round, Dec 30 2026 (Designer decisions)
- #234 onboarding category: the question goes inside Passo 1 (no new step, flow stays 1 de 4). H1 "O que você mais vende?", 5 radio chips (espresso when on, like the Anual toggle), no preselection, optional (Money Maker agreed; empty answer = unanswered, never "outro"). Note for non-Doces: "Ainda não temos modelo pronto para isso. Comece por um doce parecido e ajuste os ingredientes depois." Label "Modelo para começar" above the gallery. Spec: team/design/onboarding-234/spec.md.
- #298 calculator errors: a field is flagged only after blur or an invalid edit; the summary line shows only while a field is visibly flagged. An empty unit falls back to "un" (no dangling "/").
- #294 free banner on mobile: keep it out of the sticky bottom stack (it took 27% of the screen); render it in page flow under the subtitle. Desktop keeps it sticky in the aside.
- #295 landing: the decorative arrow must clear every glyph by 8px or more; it runs under "R$" into the "1". One rounding helper drives every Caixa, Kit and iFood figure and the hero badge (+R$ 15,02).
- #304: Calculadora moved from the header to the footer: Calculadora, Planos, Termos de uso, Privacidade. It wraps left-aligned at 360 with no separators.
- Queued: the whisk covers "quiser." at 1024 on the landing pricing; #309 (fallback "Continuar com Brigadeiro").
