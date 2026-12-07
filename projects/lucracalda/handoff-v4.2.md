# LucraCalda v4.2 "Design System" — developer handoff (for the Dev agent)

Owner: Tales Augusto. Designer: Designer agent. Date: 2026-12-06.
Status: **v4.2 is APPROVED by Tales (2026-12-06 22:28).** Build it. Do not redesign, do not polish beyond it. Ignore v4.1 and v5 (rejected history).

## 0. Read this first (5 lines)
1. v4.2 restyles **16 mobile artboards (390 px)**: Login (3 states), Cadastro (2), Recuperar senha (4), Landing, Paywall + Assinatura (5). Everything else stays on **v4** (section 8).
2. Signature element: a dense **icon wall** behind every screen under a **70% paper veil + 2 px blur**; coloured hero blocks carry the same wall baked into their tile. Files + CSS + Solid component are in `assets/icon-wall/`; read `ICON-WALL.md`. Numbers are locked.
3. Tokens: v4 `--v3-*` unchanged; promote `--v5-copper-ink` and `--v5-carmim-pressed` to required; add `--lc-*` (`tokens/`). Fonts unchanged (Fraunces + Plus Jakarta Sans).
4. `screens/*.png` are the visual truth (2x, 780 px wide). `code/*.jsx` are OpenPaper exports (Tailwind v4 syntax, convert per section 3); `components/COMPONENTS.md` has px specs + Tailwind 3.4 recipes.
5. Several flows need decisions or new backend (Google sign-in and password recovery do not exist in the repo; Pix/card states vs the Mercado Pago preapproval flow; fake testimonial): **read section 12 before coding**; ask Tales via the group chat, do not guess.

## 1. Goal
Restyle the public/auth/billing surface of `TalesAugusto1/precifica-doces` (TypeScript, SolidStart/Solid, Tailwind **3.4**, Supabase, pnpm, Biome, Vitest, Playwright; copy in **pt-BR**) so it matches v4.2 and the already-approved v4 dashboard. Keep Supabase auth, `AuthContext`, `toPtAuthError`, the Mercado Pago client and webhooks; change the UI and add the missing routes/states listed below.

## 2. What is in this folder
| Path | What |
|---|---|
| `HANDOFF.md` | this file |
| `ICON-WALL.md` | signature element: exact values, veil per surface, usage, fallbacks |
| `assets/icon-wall/` | `paper.svg dark.svg white.svg` tiles, `frosted/*.svg` baked hero tiles, `icon-wall.css`, `IconWall.tsx`, `icon-wall.layout.json`, generator scripts, `demo.html`, `alt-outline-NOT-APPROVED/` |
| `assets/icons/` | 24 wall icons: `sprite.svg` + one SVG each |
| `tokens/` | `tokens.css` (`:root` block), `tokens.json`, `tailwind.config.snippet.ts`, `DIFF-vs-v4.md` |
| `components/COMPONENTS.md` | specs + Tailwind recipes for every new/changed component |
| `screens/` | 17 PNGs: `00-overview`, `01..15` per state, `parede-de-icones-padrao.png` (from `/workspace/precifica-doces-design/telas-faltantes-v4.2/`) |
| `code/NN-*.jsx`, `NN-*.inline.jsx` | OpenPaper JSX per artboard (Tailwind-flavoured and inline-styles). Read `.inline.jsx` for exact px/hex when a class is ambiguous |
| `ACCESSIBILITY.md` | contrast table (measured), focus, errors, motion |
| `raw/` | node ids (`ids.json`), copy dump (`copy-by-screen.json`) |
Design file: OpenPaper "Precifica Doces — Redesign mobile" (`01M94PM2NGRPY9PHMACCYYTAK9`), page "Redesign v4 · Telas faltantes" (`p-8-0`), artboards "v4.2 · …". Do not edit it; questions go to Designer in the group chat.

## 3. How to read the JSX (it is not copy-paste)
Same rules as the v4 handoff: `className`->`class`; Tailwind v4 shorthand `bg-(--v3-canvas)` -> theme colours or `bg-[var(--v3-canvas)]`; `wrap-anywhere`->`break-words`; drop `[font-synthesis:none]` and OpenPaper ids; SVG attrs in kebab-case for Solid.
Extra for v4.2:
- **Do not build the phone chrome**: "9:41" status bar + signal/wifi/battery, and on the landing the `lucracalda.com.br` pill (layer "Navegador").
- `background-image: url(...)` values in the exports are the wall tiles: **ignore them, use `assets/icon-wall/*`** (`WallSurface`).
- Artboards are 844 px high (fixed hero heights include the 54 px mock status bar): build content-driven layouts, hero bottom = card top + ~24 px.
- Sample data (Ana, Doces da Ana, Brigadeiro Belga, R$ 3,80, 4821 ...) is placeholder: see each screen.
- Animations: the design adds none beyond button press and the loading spinner.

## 4. Tokens
See `tokens/`. Import `tokens.css` `:root` into `src/styles/global.css`, merge `tailwind.config.snippet.ts`, import `icon-wall.css`. Fonts: `Fraunces:opsz,wght@9..144,600;9..144,700` and `Plus Jakarta Sans:wght@500;600;700;800` (as in the v4 handoff).
**Diffs from v4** (`tokens/DIFF-vs-v4.md`): copper-ink + carmim-pressed become required; primary-button shadow `0 6px 16px rgba(196,43,86,.28)`; v4.2 cards use `0 12px 32px rgba(28,18,14,.10)` + hairline border (v4 screens keep their shadow); five hero tones; on-dark tints; loading/error/focus state colours; wall/veil tokens; hero radius 32.

## 5. Icon wall (summary; full spec in `ICON-WALL.md`)
24 icons, **47 px**, tile pitch **61 px** (549 x 366 seamless tile), stroke **1.25** source = **2.45 px**, fixed seed, rotations -18..20°. Paper page tile: base #1C120E @.15 + carmim @.30 / emerald @.30 / copper @.36; dark tile and white tile per `ICON-WALL.md`. **Veil: #FAF7F2 @ 70% + 2 px backdrop blur** on the page; coloured heroes use the same wall at 70% in the hero's own colour (baked tiles). **Static**: no drift/parallax. Fallback without `backdrop-filter`: baked paper tile. `WallSurface` implements all of it.

## 6. Screens
Routes below were checked on `main` (2026-12-06): login `src/routes/(auth)/login.tsx` (`/login`), signup `src/routes/(auth)/signup.tsx` (`/signup`; `/cadastro` already redirects to it), landing `src/routes/index.tsx` (`/`), settings `src/routes/dashboard/settings.tsx`, billing API `src/routes/api/subscription/{checkout,cancel}.ts`, webhooks `src/routes/api/webhooks/`. **Password recovery and Google sign-in do not exist yet** (new work, section 12). Proposed new routes are marked (new).
Copy below is exact (pt-BR). `{…}` = dynamic.

### 6.1 Login — `/login` (screens 01, 02, 03)
Purpose: returning confeiteira signs in. Hero espresso + wall; title "Que bom te ver de novo" (keep: Tales's wording).
Content, top to bottom: Wordmark row + Doces stickers · title **Que bom te ver de novo** · sub **Seus preços e receitas estão do jeitinho que você deixou.** · chips **Brigadeiro R$ 3,80** / **+R$ 1,45** / **R$ 24/h** (static sample, see 12) · card: button **Continuar com Google**, divider **ou use seu e-mail**, **E-mail** (placeholder example `ana@docesdaana.com.br` is sample; real placeholder "seu@email.com"), **Senha** (eye toggle), link **Esqueci minha senha** (right aligned), primary **Entrar →** (inside the card) · footer pill **Ainda não tem conta? Cadastre-se grátis** (-> `/signup`).
States:
- **base (01)**: Google + divider visible; password field focused look.
- **erro de credencial (02)**: Google + divider are replaced by banner **E-mail ou senha não conferem. Confira e tente de novo, ou crie uma senha nova.**; both fields in error state; helper under Senha **Confira maiúsculas e minúsculas na senha.**; link and button unchanged.
- **carregando (03)**: fields disabled; button **Entrando…** with spinner (`aria-busy`); "Esqueci minha senha" muted; Google visible but inactive.
Behaviour: `auth.signIn(email, password)` then navigate as today (`/dashboard`); map failures via `toPtAuthError` but show the designed message for invalid credentials. `role="alert"` on the banner, focus to the E-mail field after an error. "Esqueci minha senha" -> `/recuperar-senha` (new), carrying the typed e-mail in `?email=` or sessionStorage. Submit disabled while loading (prevent double submit).

### 6.2 Cadastro — `/signup` (screens 04, 05)
Purpose: create account. Hero emerald; the free-tier promise is the headline.
Content: title **Vamos dar preço certo aos seus doces** (30/34) · sub **Grátis para até 3 receitas. Sem cartão, sem pegadinha.** · chips **Pronto em 2 min** / **Preço + lucro + margem** · card: **Continuar com Google**, **ou use seu e-mail**, **E-mail**, **Senha**, rule chips **8+ caracteres** / **1 número**, primary **Criar conta grátis →**, terms **Ao criar conta, você concorda com os Termos de uso e a Política de privacidade.** (both underlined bold links) · footer pill **Já tenho conta? Entrar** (-> `/login`).
States:
- **base (04)**: rule chips both ok (green) in the sample; chips pending/neutral until typed.
- **erro (05)**: E-mail field error with helper **Esse e-mail já tem conta. Entrar com ele** ("Entrar com ele" underlined link -> `/login?email=…`); Senha field error with helper **Senha curta: use pelo menos 8 caracteres.**; chips: **8+ caracteres** fail (red, x), **1 número** ok.
Behaviour: keep the existing `signup` logic; client-side rules = length >= 8 and >= 1 digit (live, `aria-live="polite"`); show field errors on blur/submit; map "user already registered" to the e-mail error. Post-signup confirmation state is **not designed** (12).

### 6.3 Recuperar senha — 4 states (screens 06, 07, 08, 09) — all new routes
Shared: hero **copper-ink** + wall, header row "‹ Entrar" (back to `/login`), 64 px tilted icon tile, title/sub, card, **Como funciona** steps card.
Purpose: self-service password reset, reassuring, short.
1. **Request (06)** `/recuperar-senha` (new). Icon: key. Title **Esqueceu a senha? Acontece.** Sub **Digite o e-mail da sua conta e mandamos um link para você criar uma senha nova.** Card: **E-mail da conta** (focus), primary **Enviar link →**. Steps: active = 1. Footer **Lembrou a senha? Entrar**.
2. **Enviamos um link (07)** same route, state after submit. Icon: mail with emerald check badge. Title **Enviamos um link**. Sub **Mandamos para {email}. O link vale por 1 hora. Se não aparecer, dá uma olhadinha no spam.** (e-mail in bold white). Card: **Procure por este e-mail:** + email preview (LC tile, **LucraCalda**, **agora**, **Seu link para criar uma senha nova**), primary **Abrir meu e-mail** (mail-app icon), ghost **Voltar para o login**. Steps: 1 done (check), active = 2. Footer pill **Não chegou? Reenviar em 0:42** (countdown).
3. **Nova senha (08)** `/nova-senha` (new; target of the e-mail link). Icon: lock. Title **Crie uma senha nova**. Sub **Para {email}. Depois de salvar, você já entra direto.** Card: **Nova senha** (state ok with eye toggle), strength meter + **Boa senha. Dá para salvar.**, rule chips **8+ caracteres** / **1 número**, primary **Salvar e entrar →**. Steps: 1 done, active = 2. No footer.
4. **Link expirado (09)** same route as 3 when the link is invalid/expired. Icon: clock with carmim x badge. Title **Esse link expirou**. Sub **Por segurança, cada link vale por 1 hora. Peça outro para {email} e crie a senha nova em seguida.** Card: safe note (shield) **Sua conta está segura** / **Ninguém mudou sua senha. Só o link venceu.**; primary **Mandar outro link** (mail icon); ghost **Voltar para o login**. Steps: active = 1. No footer.
Behaviour: Supabase `auth.resetPasswordForEmail(email, { redirectTo: `${SITE_URL}/nova-senha` })`; the recovery link creates a session (`PASSWORD_RECOVERY`), `/nova-senha` calls `auth.updateUser({ password })` then continues to `/dashboard` ("entra direto"). Expired/invalid link: Supabase returns `error_code=otp_expired` in the URL hash -> show state 4. Never reveal whether the e-mail exists (always show state 2). Resend countdown 60 s (inferred), then a "Reenviar e-mail" link. "Abrir meu e-mail" = `mailto:` (inferred). Rate-limit errors: show the info banner style with a short pt-BR message (not designed).

### 6.4 Landing — `/` (screen 10)
Purpose: convert a visitor to a free signup; Pro is the second step. Order of sections:
1. **Topo** (espresso hero, radius 36): Wordmark + **Entrar** (-> `/login`); tag **Para confeiteiras que vendem de casa**; H1 **Descubra o preço certo dos seus doces** ("doces" in rose `#FF9BB5`); sub **Coloque ingredientes, embalagem e o seu tempo. A gente mostra quanto cobrar e quanto sobra no seu bolso.**; CTA **Começar grátis →** (`/signup`); reassurance **3 receitas grátis · sem cartão · pronto em 2 minutos**; floating tag **+R$ 43,50 na panela**; recipe preview card (**Brigadeiro Belga 54%**, **30 un · 45 min**, **R$ 3,80 /un**, **+R$ 1,45 lucro**, **Caixa 6** R$ 27,80, **Kit 50** R$ 190,00, **iFood** R$ 4,75); caption **Assim aparece cada receita no app: preço, lucro e margem.** (static marketing sample).
2. **Benefícios**: plate **Feito para quem vive de doce**; cards: **Preço certo em 2 minutos** — Ingredientes, embalagem e o seu tempo entram na conta. Sem planilha. · **Aviso quando um insumo sobe** — Leite condensado subiu 6,7%? Você vê na hora quanto saiu do seu lucro. · **Cardápio pronto para o Zap** — Arte bonita ou texto pronto, sempre com os preços de hoje.
3. **Depoimento** (carmim block): “Eu cobrava R$ 2,50 no brigadeiro e nem sabia que estava pagando para trabalhar.” — JS · **Juliana Souza** · Ju Doces Finos · Campinas, SP · tag **Exemplo · trocar por depoimento real**. **Placeholder, see 12.1.**
4. **Planos**: plate **Comece grátis. Cresça com o Pro.** / **Sem fidelidade. Cancele quando quiser.**; Free card **Grátis · R$ 0**: Até 3 receitas · Preço, lucro e margem de cada doce · Cardápio para o Zap · **Começar grátis**; Pro card (espresso) **LUCRACALDA PRO** · Para quem vende toda semana · **R$ 19,90 /mês** · Receitas ilimitadas · Preço do iFood e do 99 já com a taxa · Alerta quando um insumo sobe · Histórico de preço dos ingredientes · **Assinar o Pro →**.
5. **CTA final** (emerald): stickers; **Seu próximo doce já sai com lucro.**; **Cadastre o seu brigadeiro agora e veja o preço certo em 2 minutos.**; **Começar grátis →** (paper button).
6. **Rodapé** (flat espresso): LC + LucraCalda; **Planos** · **Termos de uso** · **Privacidade** · **Fale com a gente**; **© 2026 LucraCalda · lucracalda.com.br** / **Feito com carinho para confeiteiras do Brasil.**
Behaviour: CTAs "Começar grátis" and "Assinar o Pro" -> `/signup` (Pro purchase happens inside the app, inferred); "Planos" scrolls to section 4; Termos/Privacidade/Fale com a gente need targets (12). Page is public, SEO title/description in pt-BR (not designed; keep existing). Wide screens: centre a ~430 px column (inferred).

### 6.5 Paywall — limite do plano grátis (screen 11)
Purpose: stop politely at the 4th recipe and sell Pro without losing the 3 existing ones. A bottom sheet over the **Balcão** (v4 screen 2) with a 55% espresso scrim (the screen behind is the real v4 Balcão in the app, not the mock: the wall is not part of that background).
Content: header **LUCRACALDA** / **Doces da Ana** + chip **3 de 3 grátis**, **Balcão**, **+ Nova receita** (existing v4); sheet head (espresso + wall): badge **LUCRACALDA PRO**, meter + **3 de 3**, title **Você usou as 3 receitas grátis**, sub **Para criar a 4ª receita, assine o Pro. As 3 que você já tem continuam salvas.**; benefits **Receitas ilimitadas** · **Preço do iFood e do 99 já com a taxa** · **Alerta quando um insumo sobe** · **Histórico de preço dos ingredientes**; price **R$ 19,90 /mês** + **Sem fidelidade. / Cancele quando quiser.**; primary **Assinar Pro →**; **Pagamento seguro pelo Mercado Pago · Pix ou cartão**; **Agora não**.
Behaviour: shown when a free user (3 recipes) taps "+ Nova receita" (and via the "3 de 3 grátis" chip, inferred). "Assinar Pro" -> existing `POST /api/subscription/checkout` -> redirect to `init_point`. "Agora não" closes. Dialog semantics + focus trap (COMPONENTS 11). Copy uses the limit constant (3) and count.

### 6.6 Assinatura — Grátis vs Pro (screen 12) — new route `/dashboard/planos` (proposed)
Purpose: the "decide" page reached from Conta ("Assinar Pro") and paywall links. Hero espresso: badge **LUCRACALDA PRO**, close, title **Comece grátis. Cresça com o Pro.**, sub **Os 3 primeiros doces são por nossa conta. Quando o balcão crescer, o Pro acompanha.**, chips **Ilimitadas** / **iFood e 99** / **Alertas**. Comparison card (Grátis | Pro): Receitas 3 / Ilimitadas · Preço, lucro e margem ✓✓ · Cardápio para o Zap ✓✓ · Preço do iFood e do 99 com a taxa –✓ · Alerta quando um insumo sobe –✓ · Histórico de preço dos ingredientes –✓. iFood card: **1 pedido iFood · R$ 95** / **–R$ 19,00 de taxa** / **A taxa de 1 pedido ≈ 1 mês de Pro**. Footer: **R$ 19,90 /mês**, **Sem fidelidade. / Cancele quando quiser.**, **Assinar Pro →**, **Pagamento seguro pelo Mercado Pago · Pix ou cartão**.
Behaviour: same checkout call. Close -> `/dashboard/settings`.

### 6.7 Assinatura — resultado (screens 13, 14, 15)
Status heroes: close row + Pro badge (translucent), tilted icon tile, title, sub; then cards; two buttons at the bottom.
- **Pro ativado (13)**, hero emerald, check. Title **Pro ativado**. Sub **Pronto, Ana! Agora você pode cadastrar quantas receitas quiser, e a gente avisa quando um insumo subir.** Summary: **Plano** LucraCalda Pro · **Valor** R$ 19,90/mês · **Pagamento** Pix · Mercado Pago · **Próxima cobrança** 6 de jan. de 2027. Alert card **Seu primeiro alerta já chegou** / **Leite condensado subiu 6,7%. A Trufa de Maracujá ficou R$ 0,12 mais cara por unidade.** / link **Ver alerta**. Buttons **Criar minha 4ª receita →** (`/dashboard/recipes/new`), ghost **Ver minha conta** (`/dashboard/settings`).
- **Pendente (14)**, hero copper-ink, clock. Title **Aguardando o pagamento**. Sub **O Pix pode levar alguns minutos para cair. Assim que o Mercado Pago confirmar, o Pro liga sozinho e avisamos por e-mail.** Timeline: **Pix de R$ 19,90 gerado** 14:02 (done) · **Mercado Pago confirmando** agora (current) · **LucraCalda Pro ativado** (todo). Banner ok **Pode fechar esta tela. Suas receitas continuam aí.** Buttons **Voltar para o balcão** (`/dashboard/recipes`), ghost **Copiar código Pix de novo** (toast **Código copiado ✓**, `role="status"`, ~2 s).
- **Falha (15)**, hero carmim-pressed, x. Title **Pagamento não aprovado**. Sub **O Mercado Pago recusou o cartão final 4821. Fique tranquila: nenhum valor foi cobrado.** Summary: Plano LucraCalda Pro · Valor R$ 19,90/mês · **Pagamento** Cartão •••• 4821 · **Status** Recusado (carmim-pressed). Banner info **Limite insuficiente. Tente outro cartão ou pague com Pix, que libera o Pro na hora.** Buttons **Pagar com Pix** (pix icon), ghost **Tentar de novo com cartão**.
Behaviour/data: today the checkout `back_url` is `/dashboard/settings?checkout=return` and state arrives by webhook, so these three screens must be driven by the stored subscription status, not by the redirect alone (12.2). Name, date, card digits, time and alert values are **dynamic**; omit a row/card when its data is missing (never show the sample values).

## 7. What changed vs v4
- v4 covered the 6 logged-in dashboard screens. v4.2 designs the **outside**: login, signup, recovery (new), landing, paywall and plan/result screens.
- New global look for these screens: icon wall + 70% veil on `#FAF7F2`; heroes in five tones; frosted wall inside heroes; white floating cards with bigger soft shadow; Doces stickers on auth and landing CTA.
- Login: title "Que bom te ver de novo" (was "Bem-vinda de volta" on `main`), Entrar button inside the card, error banner replaces the Google block.
- Tokens: section 4 and `tokens/DIFF-vs-v4.md`. No v4 colour changed; button shadow changed.
- Auth v4.1 (circled words, sparse icons) is dead: do not look at it.
- Dashboard (v4) screens unchanged by this handoff: keep building/keeping them as in `../lucracalda-v4/`.

## 8. OUT OF SCOPE (not designed yet; keep the v4 versions until Designer ships them)
- **Empty states** (no recipes, no ingredients, no settings row, no search results ...).
- **Recipe form and ingredient forms** (`recipes/new`, `recipes/[id]/edit`, `ingredients/new`, `ingredients/[id]/edit`).
- Also not designed: signup e-mail-confirmation screen, error/offline pages, 404, legal pages (Termos, Privacidade), "Fale com a gente", desktop/tablet layouts, dark mode, e-mail templates, onboarding (v4 screen 1 stays as is), cancel-subscription flow.
Do not invent these. If a flow forces one, use the existing v4/legacy screen and tell Designer.

## 9. Components
`components/COMPONENTS.md`: WallSurface, wordmark row, stickers, hero text, auth card, field + states, buttons (press `active:scale-[0.97]`), chips, banner, link row, steps "Como funciona", email preview, strength meter, plan comparison, iFood card, subscribe footer, paywall sheet, Pro badge/close/status hero, benefit rows, summary card, first-alert card, payment timeline, landing sections. Extend the v4 `Button`, `Chip`, `Card`, `Wordmark`; keep icons inline SVG behind one `Icon` component.

## 10. Accessibility
`ACCESSIBILITY.md` has the measured contrast table, focus, error and motion rules. Summary: all body text on veil/plates/cards/dark heroes >= 4.5:1 (checked worst-case under an icon stroke); **known gaps kept as designed, flagged for Tales: white chips/badges on emerald and copper-ink heroes (4.1-4.5:1), the quote sub on carmim (4.5), loading button (3.8, inactive), hairline input borders (1.3:1)**. Focus ring = carmim border + 3 px carmim-soft ring; never remove outlines; keyboard order = visual order; errors announced (`role="alert"`) and linked (`aria-describedby`); targets >= 48 px.

## 11. Acceptance checklist
- [ ] Each of the 15 states matches its PNG at 390 px (Playwright screenshot vs `screens/*`), also checked at 360 and 320 (no horizontal scroll, no 3-line price wraps, no text under 12 px).
- [ ] Copy matches this file character by character (pt-BR, accents, "R$ 19,90", "–R$ 19,00" with en dash, "≈", "…" in "Entrando…").
- [ ] Wall: 47 px icons, 61 px pitch, 549x366 tile, veil 70% + 2 px blur on paper, baked tiles on heroes, static, scrolls with content; heroes keep the approved dark-silhouette look (ICON-WALL.md); fallback verified by disabling `backdrop-filter`.
- [ ] Tokens added exactly as `tokens/`; no new ad-hoc hex in components (except the documented inline ones).
- [ ] Buttons press scale 0.97 (150 ms ease-out); spinner only animates under `prefers-reduced-motion: no-preference`.
- [ ] Inputs: all 5 states; errors linked and announced; autocomplete attributes; font-size >= 16 on inputs.
- [ ] Recovery flow works end to end against Supabase (request, e-mail link, set password, expired link), never reveals account existence.
- [ ] Paywall: dialog semantics, focus trap, Esc/scrim/"Agora não" close, focus restored.
- [ ] Result screens driven by real subscription status; sample values never shipped.
- [ ] Contrast + keyboard + screen-reader pass (ACCESSIBILITY.md list).
- [ ] No mock chrome (status bar, URL pill); no OpenPaper ids in markup.
- [ ] v4 dashboard screens, empty states and recipe/ingredient forms untouched.
- [ ] `pnpm lint`, `pnpm test:ci`, `pnpm build` green; Vitest for new pure logic (password rules, countdown, status->state mapping); Playwright smoke for login/signup/recovery routes.

## 12. Open questions and inferred decisions (resolve with Tales, do not guess silently)
**Needs a decision before shipping that part**
1. **Landing testimonial is fabricated** ("Juliana Souza", tag "Exemplo · trocar por depoimento real"). Do **not** ship it as a real review. Build the section behind a flag, hidden until Tales supplies a real quote.
2. **Mercado Pago flow vs the designed states.** `main` creates a **preapproval** (recurring) and returns to `/dashboard/settings?checkout=return`; the design shows **Pix** (pending, "Pagar com Pix", "Copiar código Pix") and **card final 4821 / "Limite insuficiente"** (falha). Confirm with Tales which methods the preapproval really offers. Build the three result states from the stored subscription status (webhook) and the payment detail you actually have; hide Pix-only elements if Pix is not available; do not change billing logic beyond mapping statuses (approved -> ativado, pending/in_process -> pendente, rejected/cancelled -> falha). Only the "limite insuficiente" reason is designed; other reasons need a generic fallback line (e.g. "Tente outro cartão ou pague com Pix.") and a note to Designer.
3. **Google sign-in does not exist** on `main`. The Google button + divider are in login/signup. Either configure Supabase Google OAuth (`signInWithOAuth({ provider: 'google' })`) or hide button + divider and tell Tales.
4. **Password recovery does not exist.** New routes `/recuperar-senha` and `/nova-senha` (names proposed), Supabase redirect URL allow-list and recovery e-mail template (sender "LucraCalda", subject "Seu link para criar uma senha nova", pt-BR body) must be configured.
5. **Legal/support targets**: Termos de uso, Política de privacidade, Fale com a gente have no pages. Link to existing pages if they exist, else ask Tales (mailto/WhatsApp) — do not publish empty pages.
**Inferred by Designer (safe defaults, change if Tales disagrees)**
- Login chips and landing preview are static marketing sample data.
- Hero icons render as soft dark silhouettes on coloured/dark heroes (matches the approved PNGs, comes from the baked tile); outline-only variant provided but NOT approved.
- Resend countdown 60 s then "Reenviar e-mail"; "Abrir meu e-mail" = `mailto:`; strength levels below "boa" reuse the meter with muted text.
- `/dashboard/planos` as the route for screen 12; result states rendered on the checkout return (`?checkout=return`) or under `/dashboard/assinatura/*`, Dev's call.
- Subscribe footer on planos: in-flow at the end of the page in the design; `sticky bottom-0` is allowed.
- Paywall also opens from the "3 de 3 grátis" chip; "4ª" = limit + 1 and "Pronto, Ana!" uses the first name when known (else "Pronto!").
- Input font 16 px (design 15), optional hover on primary, `prefers-reduced-transparency` / `forced-colors` flat fallback, 430 px column on wide screens: invisible or safety changes, not in the design.
- Press state of primary uses `carmim-pressed` (from the v4 handoff recommendation).

## 13. Git / delivery rules (same as v4)
- Repo `TalesAugusto1/precifica-doces`; branch from **`main`** (e.g. `feat/ui-v4.2-auth-landing-billing`). **Never push to `prod`.**
- Conventional commits (`feat(ui): …`); **no `Co-authored-by` trailer** for agents; check commit attribution is off.
- Before pushing: `pnpm lint`, `pnpm test:ci`, `pnpm build`. Add Vitest tests for new logic, Playwright smoke for routes.
- PRs into `main`, no auto reviewers, **do not merge without Tales's explicit OK**. Suggested split: (1) tokens + wall + shared components, (2) login/signup + recovery, (3) landing + paywall/plans/results. Attach before/after screenshots (Playwright 390x844 vs `screens/*.png`).
- Do not edit the OpenPaper design.
