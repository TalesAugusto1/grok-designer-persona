# LucraCalda v4.2 "Design System" — developer handoff (for the Dev agent)

Owner: Tales Augusto. Designer: Designer agent. Date: 2026-12-06.
Status: **v4.2 is APPROVED by Tales (2026-12-06 22:28).** Build it. Do not redesign, do not polish beyond it. Ignore v4.1 and v5 (rejected history).

## 0. Read this first (5 lines)
1. v4.2 restyles **16 mobile artboards (390 px)**: Login (3 states), Cadastro (2), Recuperar senha (4), Landing, Paywall + Assinatura (5). Everything else stays on **v4** (section 8).
2. Signature element: a dense **icon wall** behind every screen under a **70% paper veil + 2 px blur**; coloured hero blocks carry the same wall baked into their tile. Files + CSS + Solid component are in `assets/icon-wall/`; read `ICON-WALL.md`. Numbers are locked.
3. Tokens: v4 `--v3-*` unchanged; promote `--v5-copper-ink` and `--v5-carmim-pressed` to required; add `--lc-*` (`tokens/`). Fonts unchanged (Fraunces + Plus Jakarta Sans).
4. `screens/*.png` are the visual truth (2x, 780 px wide). `code/*.jsx` are OpenPaper exports (Tailwind v4 syntax, convert per section 3); `components/COMPONENTS.md` has px specs + Tailwind 3.4 recipes.
5. Money Maker (team admin) settled the open questions on 2026-12-06 22:43: see **section 12**. Google is hidden; recovery is in scope (`/recuperar-senha`, `/redefinir-senha`); Pix stays (QA confirms in sandbox); the Juliana quote does not ship; legal pages are draft.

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
| `screens/` | 18 PNGs: `00-overview`, `01..15` per state, `16-termos-de-uso-rascunho.png`, `parede-de-icones-padrao.png` (from `/workspace/precifica-doces-design/telas-faltantes-v4.2/`) |
| `templates/supabase-recovery.html` | pt-BR Supabase recovery e-mail (copy into the app repo at `supabase/templates/`) |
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
- Sample data (Ana, Doces da Ana, Brigadeiro Belga, R$ 3,80, Mastercard •••• 1234 ...) is placeholder: see each screen.
- Animations: the design adds none beyond button press and the loading spinner.

## 4. Tokens
See `tokens/`. Import `tokens.css` `:root` into `src/styles/global.css`, merge `tailwind.config.snippet.ts`, import `icon-wall.css`. Fonts: `Fraunces:opsz,wght@9..144,600;9..144,700` and `Plus Jakarta Sans:wght@500;600;700;800` (as in the v4 handoff).
**Diffs from v4** (`tokens/DIFF-vs-v4.md`): copper-ink + carmim-pressed become required; primary-button shadow `0 6px 16px rgba(196,43,86,.28)`; v4.2 cards use `0 12px 32px rgba(28,18,14,.10)` + hairline border (v4 screens keep their shadow); five hero tones; on-dark tints; loading/error/focus state colours; wall/veil tokens; hero radius 32.

## 5. Icon wall (summary; full spec in `ICON-WALL.md`)
24 icons, **47 px**, tile pitch **61 px** (549 x 366 seamless tile), stroke **1.25** source = **2.45 px**, fixed seed, rotations -18..20°. Paper page tile: base #1C120E @.15 + carmim @.30 / emerald @.30 / copper @.36; dark tile and white tile per `ICON-WALL.md`. **Veil: #FAF7F2 @ 70% + 2 px backdrop blur** on the page; coloured heroes use the same wall at 70% in the hero's own colour (baked tiles). **Static**: no drift/parallax. Fallback without `backdrop-filter`: baked paper tile. `WallSurface` implements all of it.

## 6. Screens
Routes below were checked on `main` (2026-12-06): login `src/routes/(auth)/login.tsx` (`/login`), signup `src/routes/(auth)/signup.tsx` (`/signup`; `/cadastro` already redirects to it), landing `src/routes/index.tsx` (`/`), settings `src/routes/dashboard/settings.tsx`, billing API `src/routes/api/subscription/{checkout,cancel}.ts`, webhooks `src/routes/api/webhooks/`. **Password recovery is in scope** (new routes below). Google OAuth is out for launch (button removed). Proposed new routes are marked (new).
Copy below is exact (pt-BR). `{…}` = dynamic.

### 6.1 Login — `/login` (screens 01, 02, 03)
Purpose: returning confeiteira signs in. Hero espresso + wall; title "Que bom te ver de novo" (keep: Tales's wording).
Content, top to bottom: Wordmark row + Doces stickers · title **Que bom te ver de novo** · sub **Seus preços e receitas estão do jeitinho que você deixou.** · chips **Brigadeiro R$ 3,80** / **+R$ 1,45** / **R$ 24/h** (static sample) · card: **E-mail** (placeholder example `ana@docesdaana.com.br` is sample; real placeholder "seu@email.com"), **Senha** (eye toggle), link **Esqueci minha senha** (right aligned), primary **Entrar →** (inside the card) · footer pill **Ainda não tem conta? Cadastre-se grátis** (-> `/signup`).
**Do not ship "Continuar com Google"** or the "ou use seu e-mail" divider (Money Maker: OAuth comes later; the button was removed from the frames and the card gap closed).
States:
- **base (01)**: password field focused look.
- **erro de credencial (02)**: banner **E-mail ou senha não conferem. Confira e tente de novo, ou crie uma senha nova.**; both fields in error state; helper under Senha **Confira maiúsculas e minúsculas na senha.**; link and button unchanged.
- **carregando (03)**: fields disabled; button **Entrando…** with spinner (`aria-busy`); "Esqueci minha senha" muted.
Behaviour: `auth.signIn(email, password)` then navigate as today (`/dashboard`); map failures via `toPtAuthError` but show the designed message for invalid credentials. `role="alert"` on the banner, focus to the E-mail field after an error. "Esqueci minha senha" -> `/recuperar-senha` (new), carrying the typed e-mail in `?email=` or sessionStorage. Submit disabled while loading (prevent double submit).

### 6.2 Cadastro — `/signup` (screens 04, 05)
Purpose: create account. Hero emerald; the free-tier promise is the headline.
Content: title **Vamos dar preço certo aos seus doces** (30/34) · sub **Grátis para até 3 receitas. Sem cartão, sem pegadinha.** · chips **Pronto em 2 min** / **Preço + lucro + margem** (white on emerald, chip fill `rgba(255,255,255,0.10)` — see tokens) · card: **E-mail**, **Senha**, rule chips **8+ caracteres** / **1 número**, primary **Criar conta grátis →**, terms **Ao criar conta, você concorda com os Termos de uso e a Política de privacidade.** (both underlined bold links → `/termos` and `/privacidade`) · footer pill **Já tenho conta? Entrar** (-> `/login`).
**Do not ship the Google button or divider** (removed from the frames).
States:
- **base (04)**: rule chips both ok (green) in the sample; chips pending/neutral until typed.
- **erro (05)**: E-mail field error with helper **Esse e-mail já tem conta. Entrar com ele** ("Entrar com ele" underlined link -> `/login?email=…`); Senha field error with helper **Senha curta: use pelo menos 8 caracteres.**; chips: **8+ caracteres** fail (red, x), **1 número** ok.
Behaviour: keep the existing `signup` logic; client-side rules = length >= 8 and >= 1 digit (live, `aria-live="polite"`); show field errors on blur/submit; map "user already registered" to the e-mail error. Post-signup confirmation state is **not designed** (12).

### 6.3 Recuperar senha — 4 states (screens 06, 07, 08, 09) — all new routes
Shared: hero **copper-ink** + wall, header row "‹ Entrar" (back to `/login`), 64 px tilted icon tile, title/sub, card, **Como funciona** steps card.
Purpose: self-service password reset, reassuring, short.
1. **Request (06)** `/recuperar-senha` (new). Icon: key. Title **Esqueceu a senha? Acontece.** Sub **Digite o e-mail da sua conta e mandamos um link para você criar uma senha nova.** Card: **E-mail da conta** (focus), primary **Enviar link →**. Steps: active = 1. Footer **Lembrou a senha? Entrar**.
2. **Enviamos um link (07)** same route, state after submit. Icon: mail with emerald check badge. Title **Enviamos um link**. Sub **Mandamos para {email}. O link vale por 1 hora. Se não aparecer, dá uma olhadinha no spam.** (e-mail in bold white). Card: **Procure por este e-mail:** + email preview (LC tile, **LucraCalda**, **agora**, **Seu link para criar uma senha nova**), primary **Abrir meu e-mail** (mail-app icon), ghost **Voltar para o login**. Steps: 1 done (check), active = 2. Footer pill **Não chegou? Reenviar em 0:42** (countdown).
3. **Nova senha (08)** `/redefinir-senha` (new; target of the e-mail link). Icon: lock. Title **Crie uma senha nova**. Sub **Para {email}. Depois de salvar, você já entra direto.** Card: **Nova senha** (state ok with eye toggle), strength meter + **Boa senha. Dá para salvar.**, rule chips **8+ caracteres** / **1 número**, primary **Salvar e entrar →**. Steps: 1 done, active = 2. No footer.
4. **Link expirado (09)** same route as 3 when the link is invalid/expired. Icon: clock with carmim x badge. Title **Esse link expirou**. Sub **Por segurança, cada link vale por 1 hora. Peça outro para {email} e crie a senha nova em seguida.** Card: safe note (shield) **Sua conta está segura** / **Ninguém mudou sua senha. Só o link venceu.**; primary **Mandar outro link** (mail icon); ghost **Voltar para o login**. Steps: active = 1. No footer.
Behaviour: Supabase `auth.resetPasswordForEmail(email, { redirectTo: `${SITE_URL}/redefinir-senha` })`; the recovery link creates a session (`PASSWORD_RECOVERY`), `/redefinir-senha` calls `auth.updateUser({ password })` then continues to `/dashboard` ("entra direto"). Expired/invalid link: Supabase returns `error_code=otp_expired` in the URL hash -> show state 4. Never reveal whether the e-mail exists (always show state 2). Resend countdown 60 s (inferred), then a "Reenviar e-mail" link. "Abrir meu e-mail" = `mailto:` (inferred). Rate-limit errors: show the info banner style with a short pt-BR message (not designed). Configure the Supabase recovery template from `templates/supabase-recovery.html` (copy to `supabase/templates/` in the app repo): sender name **LucraCalda**, subject **Seu link para criar uma senha nova**, button **Criar senha nova**, link valid 1 hora. Allow-list `/redefinir-senha`.

### 6.4 Landing — `/` (screen 10)
Purpose: convert a visitor to a free signup; Pro is the second step. Order of sections:
1. **Topo** (espresso hero, radius 36): Wordmark + **Entrar** (-> `/login`); tag **Para confeiteiras que vendem de casa**; H1 **Descubra o preço certo dos seus doces** ("doces" in rose `#FF9BB5`); sub **Coloque ingredientes, embalagem e o seu tempo. A gente mostra quanto cobrar e quanto sobra no seu bolso.**; CTA **Começar grátis →** (`/signup`); reassurance **3 receitas grátis · sem cartão · pronto em 2 minutos**; floating tag **+R$ 43,50 na panela**; recipe preview card (**Brigadeiro Belga 54%**, **30 un · 45 min**, **R$ 3,80 /un**, **+R$ 1,45 lucro**, **Caixa 6** R$ 27,80, **Kit 50** R$ 190,00, **iFood** R$ 4,75); caption **Assim aparece cada receita no app: preço, lucro e margem.** (static marketing sample).
2. **Benefícios**: plate **Feito para quem vive de doce**; cards: **Preço certo em 2 minutos** — Ingredientes, embalagem e o seu tempo entram na conta. Sem planilha. · **Aviso quando um insumo sobe** — Leite condensado subiu 6,7%? Você vê na hora quanto saiu do seu lucro. · **Cardápio pronto para o Zap** — Arte bonita ou texto pronto, sempre com os preços de hoje.
3. **Planos**: plate **Comece grátis. Cresça com o Pro.** / **Sem fidelidade. Cancele quando quiser.**; Free card **Grátis · R$ 0**: Até 3 receitas · Preço, lucro e margem de cada doce · Cardápio para o Zap · **Começar grátis**; Pro card (espresso) **LUCRACALDA PRO** · Para quem vende toda semana · **R$ 19,90 /mês** · Receitas ilimitadas · Preço do iFood e do 99 já com a taxa · Alerta quando um insumo sobe · Histórico de preço dos ingredientes · **Assinar o Pro →**.
4. **CTA final** (emerald): stickers; **Seu próximo doce já sai com lucro.**; **Cadastre o seu brigadeiro agora e veja o preço certo em 2 minutos.**; **Começar grátis →** (paper button).
5. **Rodapé** (flat espresso): LC + LucraCalda; **Planos** · **Termos de uso** · **Privacidade** · **Fale com a gente**; **© 2026 LucraCalda · lucracalda.com.br** / **Feito com carinho para confeiteiras do Brasil.**
**Depoimento:** do not ship the Juliana Souza placeholder. The carmim quote block is behind `FEATURE_TESTIMONIAL` (off by default) until a real customer quote exists; the approved landing artboard has no quote section.
Behaviour: CTAs "Começar grátis" and "Assinar o Pro" -> `/signup` (Pro purchase happens inside the app); "Planos" scrolls to the Planos section; **Termos de uso** -> `/termos`, **Privacidade** -> `/privacidade` (draft pages, section 6.8); **Fale com a gente** is `mailto:{PUBLIC_CONTACT_EMAIL}` and is **hidden when `PUBLIC_CONTACT_EMAIL` is unset**. Page is public, SEO title/description in pt-BR (not designed; keep existing). Wide screens: centre a ~430 px column (inferred).

### 6.5 Paywall — limite do plano grátis (screen 11)
Purpose: stop politely at the 4th recipe and sell Pro without losing the 3 existing ones. A bottom sheet over the **Balcão** (v4 screen 2) with a 55% espresso scrim (the screen behind is the real v4 Balcão in the app, not the mock: the wall is not part of that background).
Content: header **LUCRACALDA** / **Doces da Ana** + chip **3 de 3 grátis**, **Balcão**, **+ Nova receita** (existing v4); sheet head (espresso + wall): badge **LUCRACALDA PRO**, meter + **3 de 3**, title **Você usou as 3 receitas grátis**, sub **Para criar a 4ª receita, assine o Pro. As 3 que você já tem continuam salvas.**; benefits **Receitas ilimitadas** · **Preço do iFood e do 99 já com a taxa** · **Alerta quando um insumo sobe** · **Histórico de preço dos ingredientes**; price **R$ 19,90 /mês** + **Sem fidelidade. / Cancele quando quiser.**; primary **Assinar Pro →**; **Pague com Pix, cartão ou saldo Mercado Pago**; **Agora não**.
Behaviour: shown when a free user (3 recipes) taps "+ Nova receita" (and via the "3 de 3 grátis" chip, inferred). "Assinar Pro" -> existing `POST /api/subscription/checkout` -> redirect to `init_point`. "Agora não" closes. Dialog semantics + focus trap (COMPONENTS 11). Copy uses the limit constant (3) and count.

### 6.6 Assinatura — Grátis vs Pro (screen 12) — new route `/dashboard/planos` (proposed)
Purpose: the "decide" page reached from Conta ("Assinar Pro") and paywall links. Hero espresso: badge **LUCRACALDA PRO**, close, title **Comece grátis. Cresça com o Pro.**, sub **Os 3 primeiros doces são por nossa conta. Quando o balcão crescer, o Pro acompanha.**, chips **Ilimitadas** / **iFood e 99** / **Alertas**. Comparison card (Grátis | Pro): Receitas 3 / Ilimitadas · Preço, lucro e margem ✓✓ · Cardápio para o Zap ✓✓ · Preço do iFood e do 99 com a taxa –✓ · Alerta quando um insumo sobe –✓ · Histórico de preço dos ingredientes –✓. iFood card: **1 pedido iFood · R$ 95** / **–R$ 19,00 de taxa** / **A taxa de 1 pedido ≈ 1 mês de Pro**. Footer: **R$ 19,90 /mês**, **Sem fidelidade. / Cancele quando quiser.**, **Assinar Pro →**, **Pague com Pix, cartão ou saldo Mercado Pago**.
Behaviour: same checkout call. Close -> `/dashboard/settings`.

### 6.7 Assinatura — resultado (screens 13, 14, 15)
Status heroes: close row + Pro badge (translucent), tilted icon tile, title, sub; then cards; two buttons at the bottom.
- **Pro ativado (13)**, hero emerald, check. Title **Pro ativado**. Sub **Pronto, Ana! Agora você pode cadastrar quantas receitas quiser, e a gente avisa quando um insumo subir.** Summary: **Plano** LucraCalda Pro · **Valor** R$ 19,90/mês · **Pagamento** Pix (sample of a stored method) · **Próxima cobrança** 6 de jan. de 2027. Alert card **Seu primeiro alerta já chegou** / **Leite condensado subiu 6,7%. A Trufa de Maracujá ficou R$ 0,12 mais cara por unidade.** / link **Ver alerta**. Buttons **Criar minha 4ª receita →** (`/dashboard/recipes/new`), ghost **Ver minha conta** (`/dashboard/settings`).
- **Pendente (14)**, hero copper-ink, clock. This artboard is the **Pix pending** example. Title **Aguardando o pagamento**. Sub **O Pix pode levar alguns minutos para cair. Assim que o Mercado Pago confirmar, o Pro liga sozinho e avisamos por e-mail.** Timeline: **Pix de R$ 19,90 gerado** 14:02 (done) · **Mercado Pago confirmando** agora (current) · **LucraCalda Pro ativado** (todo). Banner ok **Pode fechar esta tela. Suas receitas continuam aí.** Buttons **Voltar para o balcão** (`/dashboard/recipes`), ghost **Copiar código Pix de novo** (toast **Código copiado ✓**, `role="status"`, ~2 s) — show this button only when the method is Pix.
- **Falha (15)**, hero carmim-pressed, x. Title **Pagamento não aprovado**. Sub **O Mercado Pago recusou o cartão. Fique tranquila: nenhum valor foi cobrado.** (no hardcoded card number). Summary: Plano LucraCalda Pro · Valor R$ 19,90/mês · **Pagamento** Mastercard •••• 1234 (sample of brand + last 4) · **Status** Recusado (carmim-pressed). Banner info **Limite insuficiente. Tente outro cartão ou pague com Pix, que libera o Pro na hora.** Buttons **Pagar com Pix** (pix icon), ghost **Tentar de novo com cartão**.
**Payment method display** (all three screens, the "Pagamento" row): if a card is stored, show **{brand} •••• {last4}**; otherwise show the method name (**Pix** or **saldo Mercado Pago**); if nothing is stored, show **Pagamento via Mercado Pago**. Never hardcode "4821". For a pending or failed **card** payment, drop Pix-only UI (the "Copiar código Pix" button, "Pix de R$ 19,90 gerado" timeline). Other failure reasons than "Limite insuficiente" use a generic line: "Tente outro cartão ou pague com Pix."
Behaviour/data: checkout `back_url` on `main` is `/dashboard/settings?checkout=return`; render these states from the stored subscription status (webhook), not from the redirect alone. Name, date, method, time and alert values are **dynamic**; omit a row/card when its data is missing (never ship the sample values). **QA confirms Pix in sandbox.**

### 6.8 Termos de uso and Política de privacidade — `/termos`, `/privacidade` (new; screen 16)
Purpose: real, minimal legal pages, marked **DRAFT for Tales**. One OpenPaper frame (`16-termos-de-uso-rascunho.png`) is the layout for both; swap the title and the body sections. Do not publish as final legal advice — Tales reviews the copy.
Layout (v4.2 tokens, paper wall + veil): header row with back "‹ Início" (-> `/`); LC wordmark; Fraunces title (**Termos de uso** or **Política de privacidade**); badge **Rascunho — revisão pendente** (`bg-copper-soft`, `text-copper-ink`, pill); "Última atualização: {date}"; body at **16px / 1.6** (`text-base leading-relaxed`), max-width **~65ch**, espresso; section headings Fraunces 20/26; footer as on the landing (flat espresso, no wall).
Footer links: Início, Termos de uso, Privacidade, and **Fale com a gente** = `mailto:{PUBLIC_CONTACT_EMAIL}`, **hidden when `PUBLIC_CONTACT_EMAIL` is unset**. The artboard shows the visible state (the env is set).
Draft body in the frame is starter copy for Tales to rewrite. Keep the badge until he approves.

## 7. What changed vs v4
- v4 covered the 6 logged-in dashboard screens. v4.2 designs the **outside**: login, signup, recovery (new), landing, paywall and plan/result screens.
- New global look for these screens: icon wall + 70% veil on `#FAF7F2`; heroes in five tones; frosted wall inside heroes; white floating cards with bigger soft shadow; Doces stickers on auth and landing CTA.
- Login: title "Que bom te ver de novo" (was "Bem-vinda de volta" on `main`), Entrar button inside the card, no Google button (OAuth later), error banner above the fields.
- Tokens: section 4 and `tokens/DIFF-vs-v4.md`. No v4 colour changed; button shadow changed.
- Auth v4.1 (circled words, sparse icons) is dead: do not look at it.
- Dashboard (v4) screens unchanged by this handoff: keep building/keeping them as in `../lucracalda-v4/`.

## 8. OUT OF SCOPE (not designed yet; keep the v4 versions until Designer ships them)
- **Empty states** (no recipes, no ingredients, no settings row, no search results ...).
- **Recipe form and ingredient forms** (`recipes/new`, `recipes/[id]/edit`, `ingredients/new`, `ingredients/[id]/edit`).
- Also not designed: signup e-mail-confirmation screen, error/offline pages, 404, desktop/tablet layouts, dark mode, onboarding (v4 screen 1 stays as is), cancel-subscription flow, **Google OAuth** (button hidden; do not add it at launch).
**Now in scope** (Money Maker 22:43): password recovery, the recovery e-mail template, draft Termos/Privacidade pages, "Fale com a gente" mailto.
Do not invent the remaining items. If a flow forces one, use the existing v4/legacy screen and tell Designer.

## 9. Components
`components/COMPONENTS.md`: WallSurface, wordmark row, stickers, hero text, auth card, field + states, buttons (press `active:scale-[0.97]`), chips, banner, link row, steps "Como funciona", email preview, strength meter, plan comparison, iFood card, subscribe footer, paywall sheet, Pro badge/close/status hero, benefit rows, summary card, first-alert card, payment timeline, landing sections. Extend the v4 `Button`, `Chip`, `Card`, `Wordmark`; keep icons inline SVG behind one `Icon` component.

## 10. Accessibility
`ACCESSIBILITY.md` has the measured contrast table, focus, error and motion rules. Summary: all body text on veil/plates/cards/dark heroes >= 4.5:1 (checked worst-case under an icon stroke); **known gaps kept as designed, flagged for Tales: white chips/badges on emerald and copper-ink heroes (4.1-4.5:1), the quote sub on carmim (4.5), loading button (3.8, inactive), hairline input borders (1.3:1)**. Focus ring = carmim border + 3 px carmim-soft ring; never remove outlines; keyboard order = visual order; errors announced (`role="alert"`) and linked (`aria-describedby`); targets >= 48 px.

## 11. Acceptance checklist
- [ ] Each of the 15 states matches its PNG at 390 px (Playwright screenshot vs `screens/*`), also checked at 360 and 320 (no horizontal scroll, no 3-line price wraps, no text under 12 px).
- [ ] Copy matches this file character by character (pt-BR, accents, "R$ 19,90", "–R$ 19,00" with en dash, "≈", "…" in "Entrando…", "Pague com Pix, cartão ou saldo Mercado Pago").
- [ ] No "Continuar com Google" and no "ou use seu e-mail" divider on Login or Cadastro.
- [ ] No Juliana Souza (or any placeholder) testimonial on the landing; `FEATURE_TESTIMONIAL` off.
- [ ] Payment row follows the method rules (brand + last 4, or Pix / saldo Mercado Pago, or "Pagamento via Mercado Pago"); no hardcoded "4821".
- [ ] Recovery routes are `/recuperar-senha` and `/redefinir-senha`; Supabase template installed from `templates/supabase-recovery.html`.
- [ ] `/termos` and `/privacidade` exist as draft pages with the "Rascunho — revisão pendente" badge; "Fale com a gente" uses `PUBLIC_CONTACT_EMAIL` and hides when unset.
- [ ] White chips/badges on coloured heroes use `rgba(255,255,255,0.10)` (AA 4.5:1 on emerald/copper-ink/carmim).
- [ ] QA confirms Pix in the Mercado Pago sandbox.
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

## 12. Decisions (Money Maker, 2026-12-06 22:43)

Tales delegated these product decisions to Money Maker (team administrator). They are final for this build.

1. **Juliana quote.** Hidden behind a feature flag (`FEATURE_TESTIMONIAL`), **off by default**, until a real customer quote exists. **No placeholder ships.** The approved landing artboard no longer includes the depoimento block. Keep the component in the codebase, gated, so a real quote can be dropped in later.

2. **Payments: keep Pix.** The Mercado Pago hosted subscription checkout supports Pix, card, saldo and boleto. **QA confirms Pix in sandbox.**
   - Paywall and Grátis vs Pro line: **Pague com Pix, cartão ou saldo Mercado Pago**.
   - Assinatura screens show the **stored** payment method: card brand and last 4 only when it is a card (artboard sample: "Mastercard •••• 1234"); otherwise the method name (**Pix** / **saldo Mercado Pago**). The Pro ativado artboard samples "Pix". The Pendente artboard is the Pix-pending state (keep "Copiar código Pix de novo" only when the method is Pix).
   - Fallback when nothing is stored: **Pagamento via Mercado Pago**.
   - Never hardcode "4821". Falha subtitle is **O Mercado Pago recusou o cartão. Fique tranquila: nenhum valor foi cobrado.**
   - Status mapping (unchanged billing logic): approved → ativado, pending/in_process → pendente, rejected/cancelled → falha.

3. **Google sign-in.** Hide the button for launch; OAuth comes later. It has been **removed** from the Login and Cadastro frames (gap closed). Do not render "Continuar com Google" or the "ou use seu e-mail" divider.

4. **Recovery is in scope.** Routes: **`/recuperar-senha`** (request + "enviamos um link") and **`/redefinir-senha`** (nova senha + link expirado). Add the redirect URL to the Supabase allow-list. Install the e-mail template: copy `templates/supabase-recovery.html` to `supabase/templates/` in the app repo. Sender **LucraCalda**, subject **Seu link para criar uma senha nova**.

5. **Termos and Privacidade.** Dev creates minimal real pages at `/termos` and `/privacidade`, marked **DRAFT for Tales** (badge **Rascunho — revisão pendente**). Follow screen 16 and section 6.8. **"Fale com a gente"** is `mailto:{PUBLIC_CONTACT_EMAIL}` and is hidden when that env is unset.

6. **Chips.** White chips and badges on coloured heroes use fill **`rgba(255,255,255,0.10)`** (was 0.16 / 0.18) so the text meets AA 4.5:1. Measured ratios (white text on the chip over the solid hero): emerald 4.23→**4.78**, copper-ink 4.48→**5.11**, carmim 4.28→**4.73**, carmim-pressed 5.33→**6.03**. Badges (was 0.18): emerald 4.06→**4.78**, copper-ink 4.29→**5.11**. Tokens: `--lc-chip-on-colour-bg`, `--lc-badge-on-colour-bg`.

Inferred defaults that still apply: login chips and the landing recipe preview are static sample data; resend countdown 60 s then "Reenviar e-mail"; "Abrir meu e-mail" = `mailto:`; `/dashboard/planos` as the plans route; subscribe footer may be sticky; paywall also opens from the "3 de 3 grátis" chip; input font 16 px; press state uses carmim-pressed.

## 13. Git / delivery rules (same as v4)
- Repo `TalesAugusto1/precifica-doces`; branch from **`main`** (e.g. `feat/ui-v4.2-auth-landing-billing`). **Never push to `prod`.**
- Conventional commits (`feat(ui): …`); **no `Co-authored-by` trailer** for agents; check commit attribution is off.
- Before pushing: `pnpm lint`, `pnpm test:ci`, `pnpm build`. Add Vitest tests for new logic, Playwright smoke for routes.
- PRs into `main`, no auto reviewers, **do not merge without Tales's explicit OK**. Suggested split: (1) tokens + wall + shared components, (2) login/signup + recovery, (3) landing + paywall/plans/results. Attach before/after screenshots (Playwright 390x844 vs `screens/*.png`).
- Do not edit the OpenPaper design.
