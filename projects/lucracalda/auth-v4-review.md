# LucraCalda · Login / Cadastro / Recuperar (v4) - review and direction
Lens: Rian Dutra (problem first, friction, less choice, honest imagery, user over concept) + Emil Kowalski (invisible details, motion with purpose).
Status: DIRECTION ONLY. No polish until Tales says go.

## Problem and audience
- The confeiteira opens LucraCalda on her phone, often between orders, with flour on her hands, wanting to price something now. Every second at the door is friction before the value.
- Auth screens exist to get her in. They are not the place to sell, decorate or make her think.

## Hypotheses (Se... então... porque...)
1. Se oferecermos "Continuar com Google" no topo, então o cadastro sobe e o "esqueci a senha" cai, porque ela já está logada no Google no celular e não precisa inventar senha.
2. Se tirarmos o checkbox de termos e o nome do negócio do cadastro, então mais gente termina o cadastro, porque cada campo a mais é um motivo para desistir antes de ver o primeiro preço.
3. Se o login oferecer "Receber link de acesso" por e-mail, então menos gente cai no fluxo de recuperação, porque quem esqueceu a senha entra direto sem criar outra.
(Chosen: 1 and 2 for design; 3 as secondary option.)

## Findings (Before / After / Why)
| Before | After | Why |
| --- | --- | --- |
| 3 cake tiles above "Bem-vinda de volta" | Remove; give the LucraCalda mark room, or one real, owned illustration later | Rian: every element needs a reason; generic food icons read as stock and add nothing to logging in |
| Email + password is the only way in | "Continuar com Google" first, then "ou use seu e-mail" divider, then the form | Fewer steps, no password to forget; Supabase supports it |
| Cadastro: Nome do negócio + e-mail + senha + terms checkbox | E-mail + senha only; terms as a line under the button ("Ao criar conta, você concorda com os Termos e a Política"); ask the business name on the first screen after signup | Less choice and fewer fields; the name is better asked when it is used (tabela/Zap) |
| Password rule shown as grey hint, error only after submit ("Senha curta") | Live checklist under the field (8+ caracteres, 1 número) that ticks green as she types; error only on blur | Show the rule as progress, not as punishment |
| Login error: banner AND red on both fields AND "Confira maiúsculas e minúsculas" | One banner: "E-mail ou senha não conferem." with an inline action "Receber link de acesso"; fields keep neutral border, focus returns to senha | One message, one way out; triple red feels like scolding |
| "Esse e-mail já tem conta. Entrar com ela" | Keep, and carry the e-mail prefilled into Login | Best pattern on the board; finish it |
| Recuperar: key icon in a pink square | Drop the icon or use the brand mark; keep "Esqueceu a senha? Acontece." | Copy already carries the warmth; the icon is generic |
| Recuperar: e-mail field empty | Prefill with what she typed on Login | She already told us |
| No "nova senha" screen and no "link expirou" state | Add both: Nova senha (one field + eye toggle + live checklist, auto-login after save) and Link expirado (one button "Mandar outro link") | Gaps in the flow; the reset link lands nowhere designed |
| Big empty gap between form and button | Button sticks above the keyboard (keyboard-aware), form sits higher; no dead zone with keyboard open | Thumb reach without a hole in the middle of the screen |
| "Esqueci minha senha" small text link | 44 px tall tap area, right aligned under senha | Touch target |
| Subtitle light grey on cream | Darken to meet 4.5:1 | Contrast |
| Loading: whole form greyed + spinner + "Entrando..." | Fields keep their look (read-only); only the button changes; fixed button width; label crossfades with 2px blur; fast spinner | No layout shift; less "frozen" feeling (Emil: faster spinner feels faster) |
| Button has no press state | `:active { transform: scale(0.97) }`, `transition: transform 160ms cubic-bezier(.23,1,.32,1)` | Feels like it heard her |
| Error banner just appears | opacity 0 → 1 + translateY(-4px → 0), 200ms ease-out; wrong password: a tiny 3-step shake (6px) on the button, removed under prefers-reduced-motion | Feedback with purpose, not decoration |
| Login ↔ Cadastro ↔ Recuperar jump | 200ms crossfade, no slide; exit faster than enter | Seen often; keep it short |
| "Enviamos um link" icon static | Envelope icon enters scale 0.9 → 1 + opacity, spring (duration .5, bounce .2) | Rare screen: delight allowed |
| Generic inputs | `type=email`, `inputmode=email`, `autocomplete=email`, `autocapitalize=off`; `current-password` on login, `new-password` on cadastro/nova senha; `enterkeyhint=next/go` | Password managers and the iOS/Android keyboard do the work |

## Keep
- "Esqueceu a senha? Acontece." and "Vamos dar preço certo aos seus doces": warm, direct, her language.
- "Abrir meu e-mail" deep link + "Reenviar em 0:42" + spam hint.
- Sticky primary button, carmim #C42B56, eye toggle.

## Decisions
- Dec 6, 2026: Tales chose "Que bom te ver de novo" to replace "Bem-vinda de volta" (gender-neutral).

## Doubts / what to test
- Google button share vs e-mail on real signups (Supabase auth logs).
- Whether the business name asked later still gets filled (check % filled after 7 days).

## Prompt para o Cursor (PT-BR), para quando o Tales der o go
Duplique as telas de auth da página "Redesign v4 · Visual" (7 Login, 8 Cadastro, 9 Recuperar e os estados de erro/carregando/enviado) numa nova página "Auth v4.1". Aplique:
1. Login: remova os 3 bolinhos do topo; deixe o logo LucraCalda com respiro. Adicione "Continuar com Google" acima do formulário e um divisor "ou use seu e-mail".
2. Cadastro: só e-mail e senha. Tire "Nome do negócio" e o checkbox; coloque abaixo do botão "Ao criar conta, você concorda com os Termos de uso e a Política de privacidade" com os links.
3. Senha (cadastro e nova senha): checklist ao vivo embaixo do campo (8+ caracteres, 1 número) que fica verde ao cumprir.
4. Erro de login: só um banner "E-mail ou senha não conferem." com a ação "Receber link de acesso". Campos sem borda vermelha.
5. "Esse e-mail já tem conta. Entrar com ela": mantenha.
6. Recuperar: tire o ícone de chave; e-mail já preenchido.
7. Crie duas telas novas: "Nova senha" (um campo + olho + checklist, botão "Salvar e entrar") e "Link expirado" (botão "Mandar outro link").
8. Carregando: campos mantêm a aparência; só o botão muda para spinner + "Entrando...", mesma largura.
9. Troque o título do Login "Bem-vinda de volta" por "Que bom te ver de novo" (em todos os estados do Login).
10. Contraste: subtítulos com pelo menos 4.5:1 no fundo #FAF7F2. Links de toque com 44px de altura.
Mantenha tokens v4 (canvas #FAF7F2, espresso #1C120E, carmim #C42B56, emerald #157347, Fraunces + Plus Jakarta Sans).

## Visual delight layer (added Dec 6, 2026 at Tales's request) - DIRECTION, pick one
Why it's allowed: auth screens are seen rarely (Emil: rare screens can carry delight); beauty raises perceived usability (Rian: efeito estética-usabilidade). Every ornament must come from her world and mean something (Rian), so no generic blobs or gradients.
A. Caderno (recommended): faint ruled-paper lines on #FAF7F2 (espresso 4%), a hand-drawn carmim circle that draws itself around one headline word once (stroke-dashoffset, 700ms ease-out, 200ms delay), and pencil doodles of confeitaria tools in the corners. Ties to logo direction B "Preço circulado".
B. Ateliê: an outline watermark pattern of confeitaria tools (fouet, saco de confeitar, fita, etiqueta de preço, forminha) at 5% opacity, drifting diagonally in a 90s linear loop.
C. Granulado: 8-12 sprinkle shapes in carmim/emerald/copper at 10-15% floating very slowly, reacting slightly to the keyboard opening. Risk: looks childish or like a kids' app.
Rules for any option: opacity <= 6% behind the form (text contrast unchanged), transform/opacity only, motion pauses while typing or when the keyboard is open, static under prefers-reduced-motion, paused when the tab is hidden, the form enters with a short stagger (40-60ms, non-uniform), and the "Enviamos um link" screen gets an envelope pop (spring .5/.2).

### Decision (Dec 6, 2026): Tales chose A Caderno + B Ateliê watermark.
### Prompt para o Cursor - camada visual (Caderno + marca d'água Ateliê)
Na página "Auth v4.1", adicione uma camada visual de fundo em todas as telas de auth (Login, Cadastro, Recuperar, Nova senha, Link expirado e seus estados):

1. Pauta de caderno: linhas horizontais finas (1px, espresso #1C120E a 4%) a cada 28px sobre o fundo #FAF7F2, e uma margem vertical à esquerda em carmim #C42B56 a 6%.
2. Marca d'água Ateliê: padrão repetido de ícones em traço fino, estilo desenho a lápis (fouet, saco de confeitar, fita/laço, etiqueta de preço, forminha de doce, rolo de massa), espresso a 5%, girados levemente (-8° a 8°) e espaçados de forma irregular. Fica atrás do conteúdo, nunca mais forte que 6% atrás dos campos.
3. Círculo à mão: no título de cada tela, uma palavra ganha um círculo desenhado à mão em carmim (traço 2px, ponta irregular, como caneta circulando um preço no caderno): Login "de novo", Cadastro "preço certo", Recuperar "Acontece.", Nova senha "nova", Link expirado "expirou".
4. Animações (crie os keyframes e anote em cada tela):
   - Marca d'água: deslocamento diagonal contínuo, loop de 90s, linear, só transform.
   - Círculo: desenha uma vez ao abrir a tela (stroke-dashoffset), 700ms, cubic-bezier(0.23,1,0.32,1), 200ms de atraso.
   - Formulário: entrada em cascata (opacity 0→1 + translateY 8px→0), 300ms ease-out, atrasos 0/50/90/120/150ms.
   - Botão: :active scale(0.97), 160ms.
   - "Enviamos um link": ícone do envelope entra com scale 0.9→1 + opacity, spring (duração 0.5, bounce 0.2).
   - Regras: a marca d'água pausa enquanto ela digita ou com o teclado aberto; com prefers-reduced-motion tudo fica estático (o círculo aparece já desenhado); nada anima propriedades de layout.
5. Contraste dos textos e campos não pode mudar: confira 4.5:1 com a camada aplicada.

Mantenha tokens v4 (canvas #FAF7F2, espresso #1C120E, carmim #C42B56, emerald #157347, Fraunces + Plus Jakarta Sans). Sem gradientes, brilhos ou formas genéricas.
