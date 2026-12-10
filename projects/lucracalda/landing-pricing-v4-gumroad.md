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

## Motion (owner request 2026-12-10: "now we need to add the animations to this screen"; "also the melted effect to go melting slowly once the melt is on screen")
- Prototype (GSAP 3.13 + ScrollTrigger, full page incl. hero and footer): `/workspace/team/designer/lucracalda-gumroad/animated/index.html`. Spec with per-element table + tokens: `animated/motion-spec.md`. Recordings: `animated/recording/desktop.mp4` (1440, 30.6s), `mobile.mp4` (390, 24.1s), `pricing.gif` (720w, 6s).
- Feel: warm, handmade, restrained; no bounce. Reveals once at ~20% in view (`top 80%`), 12–14px / 240–280ms ease-out (MOT-21). Buttons: hover −1px (pointer:fine only), press scale .97 / 160ms.
- Sequence: hero copy staggers in + phone floats (±8px, 3s) → doodles draw by stroke-dashoffset (900ms), fills fade after → whisk damped wobble → receipt slides in with rotation settle to 3°, rows stagger 60ms, "R$ 3,80" counts 0→3,80 in 700ms → dotted arrow draws receipt → Zap (waits for the receipt to finish), bubble pops from .96 at its tail, Belga row highlights → "19,90" rises 1s expo.out, price tag swings from its hole (damped, 1.4s), six brigadeiros pop (60ms stagger).
- **Calda drip melt (owner steering):** when the planos bottom edge is ~30% in view (`top 70%`, once), each drip starts short (max(round tip + 14px, 18% of full)) and slowly melts down to full length in 2.5–4s, sine.inOut, staggered 180ms per drip + 0–350ms random. Only after each drip finishes does its subtle ooze loop start (100%↔105–108%, 4–6s yoyo). Wavy top undulates very slowly (14s cycle, paused offscreen). Reduced motion: drips at full length, static.
- Build detail: split the single field path into a fill (wavy top, straight bottom), a top-wave stroke, bottom-edge stroke segments that skip each drip mouth, and one fill + open U stroke per drip, so each drip's length can animate without breaking the 3px ink line; the round tip is rebuilt every frame from the length proxy.
- OpenPaper: note frame "Motion · v4 gumroad" (9JO-0) on 01 · Landing to the right of 8ZU-0 (x 7600). Backup `C:\Users\tales\.openpaper\backups\20261210-181615-designer\`.
- Hero FloatingAlert ("Leite condensado subiu 6,7%") left out (unbuilt feature); hero background solid espresso instead of the icon wall.

### Idle loops (owner 2026-12-10: "the animations are perfect! i just feel we are missing idle animations, while the screen has no interaction, something small yet significative so we dont have whole static content")
- Added to `animated/index.html`; spec section "Idle" in `animated/motion-spec.md`.
- Chosen: hero phone/recipe card float (6s) · doodle brigadeiros + piping bag breathe ±1–1.5° and scale 1→1.015 (4.6–7.4s, seeded) · sparkles twinkle scale 1→1.14 / opacity 1→.7 (3.2–4.4s) · whisk sway ±1.6° from the handle (6.8s) · receipt paper flutter ±0.45°, y −1.5px (7.6s) · Zap bubble soft highlight glides to the next row every 4s · price tag pendulum ±1.8° from its hole (5.2s) · six brigadeiros bob −4px one at a time, 0.9s apart, 2.4s rest (≈7.8s) · button arrows nudge → 3px every 5s · calda ooze and wavy top as before.
- Skipped: steam (no steam doodle) and typing dots (would add UI not in the design).
- Rule: each loop is created paused and armed only after its element's entrance; one manager plays it only while armed + on screen + tab visible. Transform/opacity only. Reduced motion: none.
- Recordings re-cut with ~4.3s untouched idle on the hero and ~4.5s on pricing: `animated/recording/desktop.mp4` (37.7s), `mobile.mp4` (31.6s); previous cuts kept as `desktop-v1.mp4`, `mobile-v1.mp4`.
- OpenPaper: "Idle · enquanto ninguém mexe" section appended to note frame 9JO-0 (frame height 1300 → 1900 so it fits). Backup `C:\Users\tales\.openpaper\backups\20261210-185415-designer\`.

### Lonely icons float (owner 2026-12-10: "i also would like a up/down slow animation for the lonely icons and so, slow")
- Every standalone doodle or small icon that isn't attached to a card sits in a wrapper `.floaty` that carries the absolute position and a slow vertical float (y, sine.inOut, yoyo). The doodle inside keeps its own breathe/sway/twinkle, so the transforms never fight.
- Big doodles (brigadeiros, whisks, piping bag): 6–10px full travel. Small icons (sparkles, nav/footer logo whisk, CTA stickers): 3–5px. Period 5–9s, seeded random period and phase per element.
- Not floated: button arrows, the ✓, the brigadeiro in the mobile recipe card, the six-brigadeiro note, the price tag, the dotted connector arrows.
- Same manager: after the entrance, paused offscreen and on a hidden tab, none under reduced motion. Measured over 10s: desktop big doodles 6.6–9.5px, small 3–5px.

### Icon wallpaper restored (owner 2026-12-10: "background icons should still be here, don't undo them")
- **Owner feedback: Tales wants the background icon wallpaper kept on LucraCalda landing; never remove it.**
- Prototype: the paper sections use the approved v4.2 icon wall `animated/icon-wall/paper.svg` (549×366 tile, same file as the code's `public/icon-wall/paper.svg`) under a paper veil (#FAF7F2 70%, blur 2px). The hero uses the landing outline wall `icon-wall/tile-white.svg` (440×880, opacity .55, left-fade mask as in `src/styles/icon-wall.css`). Static; it scrolls with the page.
- OpenPaper: page-level wall + veil on both v4 artboards (desktop 8ZW-0/8ZX-0, mobile 978-0/979-0) unhidden at their original opacity; hero outline walls 8ZZ-0/97B-0 were already visible. Their original height (2150/3199) is shorter than the v4 artboards (4180/4488). Backup `C:\Users\tales\.openpaper\backups\20261210-190609-designer\`.

### Soft clearings behind the main copy (owner screenshot 2026-12-10)
- Like the cleared space behind the hero headline, the wallpaper fades out behind the main copy: "Feito para quem vive de doce"; "Você conta o que gastou. A gente mostra quanto cobrar." + subline; "E o cardápio sai pronto para o Zap…"; pricing headings + price block.
- Each clearing is a soft ellipse (radial paper gradient centre → transparent, blur 10px) behind the text and above the wall. The pattern stays at the edges and in the gaps; no hard rectangles. `placeClears()` in the prototype measures each block and places the ellipse; on resize it re-places.
- OpenPaper: ellipses 9MQ-0/9MR-0/9MS-0 (desktop benefits) and 9MU-0/9MV-0/9MW-0 (mobile benefits) at index 0 of the section; pricing 9MT-0 (desktop) and 9MX-0 (mobile) placed after the calda SVG and coloured paper 90% so they read as a soft lighter glow on the peach. Exports `op/op-desktop-clear3.png`, `op/op-mobile-clear3.png`. Backup `C:\Users\tales\.openpaper\backups\20261210-191632-designer\`.

### Calda creamy top edge · travelling wave (owner 2026-12-10: "this creamy line can move, like slow repeating waves")
- The old 14s undulation was too subtle. Replaced by a slow, clearly visible travelling wave: the ink stroke (`.f-top`) and the fill (`.f-fill`) are in one `<g class="wave">`, so they move together.
- Tileable path y = A·sin(2πx/λ) + 0.28·A·sin(4πx/λ + 1.3), drawn from −λ to W + 2λ. The group translates x 0 → −λ, linear, repeat −1, 12s per loop. One wavelength per loop means no seam (frames one λ apart are pixel-identical on desktop; on mobile the only diff is the floating brigadeiro doodle).
- Desktop λ 520px, A 13px (≈43px/s). Mobile λ 300px, A 8px (≈25px/s). Same idle manager: paused offscreen and on a hidden tab; no tween under reduced motion.
- Recordings: new hold on the top edge of the calda (`wave-pricing`, ≈5.6s) before the pricing idle hold. Current cuts `animated/recording/desktop.mp4` (51.8s) and `mobile.mp4` (45.8s) include float, wallpaper, clearings and wave; earlier cuts kept as `*-v1`, `*-v2` (idle) and `*-v3` (float + wallpaper, 19:11).
- OpenPaper: rows "Ícones soltos · flutuar", "Papel de parede de ícones", "Clareiras suaves" and "Topo cremoso da calda · onda" appended to note frame 9JO-0 (height 1900 → 2240). Backup `C:\Users\tales\.openpaper\backups\20261210-192855-designer\`.

### Pricing glow extended downward (owner 2026-12-10: "increase the white so it reaches a bit more of the bottom please")
- The pricing clearing is now two halves of one ellipse that share the old centre. The upper half keeps the old shape, so the top and the peak brightness are unchanged. The lower half has a longer vertical radius: its box ends 40px (desktop) / 50px (mobile) below the "No Pro, as receitas são ilimitadas…" line. Complementary masks split the halves at the centre line, where they are identical, so there is no seam.
- Prototype: `.clear.pclear` + `.clear.pclear2` in `animated/index.html`; CSS vars `--pc/--ru/--rl` set by `placeClears()`. The lower half uses `radial-gradient(ellipse 50% …)`, because on mobile the box is taller than it is wide and `closest-side` would cap the vertical radius at half the width.
- Measured (blue channel, calda base 148, peak ≈241): top half identical to before. Desktop bottom of the numerals (≈600) 160 → 219, body line (≈690) 148 → 178, back to base by ≈760 (CTA top 759). Mobile bottom of the numerals (≈350) 158 → 239, six-brigadeiro note (≈500) 148 → 220, body line (≈625) 148 → 176, base by ≈700 (CTA top 700).
- On mobile the six-brigadeiro note sits between the price and the body line, so it is now lit too.
- OpenPaper: mobile clearing duplicated (9MX-0 upper half, 9NA-0 lower half), box −5 → 714, split at 31.99%. Desktop clearing 9MT-0 was left as it was: its 1280×840 ellipse already matched the new prototype desktop (body line ≈690: OP 187 vs prototype 178). Backup `C:\Users\tales\.openpaper\backups\20261210-194258-designer\`.
- Crops (prototype left, OpenPaper right): `/workspace/team/designer/lucracalda-gumroad/pricing-glow-desktop.png`, `pricing-glow-mobile.png`.

### Closing CTA · hand-cut emerald card (owner 2026-12-10: "same green color, but enhance this section now")
- Five-line direction: (1) same emerald #157347, one hand-cut card with the 3px ink stroke, tilt −0.6° (−0.5° mobile); (2) one idea, a price receipt stuck on the card ("Brigadeiro Belga · R$ 3,80 · lucro +R$ 1,45") plus a doodle brigadeiro and two sparkles; (3) headline 96px/46px in paper with "lucro" in peach #F8CC94, no circle around it; (4) chunky paper button with ink stroke and offset ink shadow (no carmim, carmim stays on the Pro CTA only); (5) reassurance line "3 receitas grátis, sem cartão." under the button.
- Rules that drove it: UI-38 (organic over grids, hand-drawn objects from the audience's world, tilted, one stroke, flat fills); ANT-13 (the three treat tiles had no job, removed); A11Y-2 (paper on emerald and emerald on white both pass).
- Copy (pt-BR, unchanged from the old card except the note): "Seu próximo doce já sai com lucro." / "Cadastre o seu brigadeiro agora e veja o preço certo em 2 minutos." / "Começar grátis →" / "3 receitas grátis, sem cartão."
- Card is a drawn SVG edge path (`cardPath`, wobble 4.4px, corner radius min(60, h/4)), same recipe as the receipt and bubble objects, so stroke weight matches. Desktop 1200×559, mobile 350×517. Paper clearing ellipse behind it (110px/90px overhang desktop, 60/70 mobile); wallpaper stays at the outer edges.
- Drips: the planos section is raised above the card (z-index 2) so the longest drip (150px desktop, 96px mobile) lands on the card's top edge; card margin-top 140px desktop / 92px mobile, margin-bottom 44px.
- Motion: entrance once at top 70% (30% into view): card settles (y 28 → 0, −1.4° → −0.6°, scale .985 → 1, .6s power3.out), headline rises 34px, sub + button rise staggered, sticker drops from y −72 / −16° to 5° (expo.out, .7s). Idle after entrance: sticker sways ±1.3° (4.8s), brigadeiro and sparkles float (floaty wrapper); paused offscreen and on a hidden tab. Button: hover lifts 1px/2px and grows the shadow to 6/8px, press scales .97 with a 2/3px shadow. Reduced motion: static final state (tilt and sticker rotation from CSS).
- Gotchas: mobile overrides must sit after the base `.cta-*` rules; `placeClears()` must skip `.cta-clear`; a single `t8done` callback list avoids `eventCallback` overwrites.
- OpenPaper: desktop card 9NB-0 (replaced 965-0) at y3474, mobile card 9NY-0 (replaced 9BY-0) at y3604; footers moved down (96O-0 → y4097, 9CF-0 → y4185), artboards grown (8ZU-0/8ZV-0/8ZW-0/8ZX-0 → 4453, 976-0/977-0/978-0/979-0 → 4707). OpenPaper's Fraunces has no optical-size axis, so it draws wider than the web: desktop headline is 84px there (96px in the prototype), mobile 46px matches. Motion row "CTA final · cartão recortado" added to 9JO-0 (height 2240 → 2440). Backup `C:\Users\tales\.openpaper\backups\20261210-202242-designer-cta\`.
- Exports: prototype `/workspace/team/designer/lucracalda-gumroad/cta/cta-desktop.png`, `cta-mobile.png`; OpenPaper `cta/openpaper-cta-desktop.png`, `openpaper-cta-mobile.png`; pre-change copy `cta/index-before.html`.

### Brigadeiro doodle redrawn (owner 2026-12-10: "this can be improved", crop of the CTA brigadeiro)
- Old: flat pure-black ball, pastel dash sprinkles, white zigzag teeth on the cup rim, plain brown trapezoid cup with 4 straight lines.
- New symbol (`#brigadeiro`, viewBox 0 0 140 140), same 3px espresso ink outline, hand-drawn slightly irregular lines (UI-38: hand-drawn objects from the audience's world, one stroke, flat fills):
  - Ball: chocolate #4A2A1C, slightly imperfect round silhouette (wobbly closed curve), darker #2E1A12 crescent shade on the lower-right edge, soft off-white highlight crescent top-left (#F6ECDD).
  - Granulado: ~18 short rounded chocolate sprinkles, darker #26140C and lighter #9C6440, varied angles, kept on the upper/middle ball so none sit on the cup rim. Default is chocolate only (no colour variant used).
  - Cup: copper #B86B23 ruffled paper forminha; the front rim is a row of 7 rounded scallops in front of the ball (no white zigzag teeth), curved pleats in a light #F3D2A6 / dark #8A4A12 rhythm following the cup's taper; subtle ground shadow ellipse under the cup (opacity .13).
  - Small variant `#brigadeiro-sm`: 7 sprinkles instead of ~18, no ground shadow, fewer pleats; used where the doodle is 27–44px.
- Prototype `animated/index.html`: replaced the symbol; small instances (hero recipe icon 36px, six-brigadeiro rows 44px desktop / 34px mobile) point to `#brigadeiro-sm`; large doodles (benefits title 120px, benefits 96px, pricing 230/170/110px, CTA 216/116px) use the full symbol. Positions, sizes, rotations unchanged. The doodle is inlined by `inlineDoodles()`, so draw-in, float and bob still run on it; no clipPath ids, so repeated instances never share ids. Backup `brigadeiro/index-before.html`.
- OpenPaper: 19 doodle instances replaced via write_html replace, keeping each node's position, size and rotation; stroke widths rescaled per instance so the ink stays 3px on screen (user units = 3 × 140 / display px). Desktop: CTA 9NV-0→9OO-0, benefits 9D1-0→9OP-0 and 9D5-0→9OQ-0, pricing 9EC-0→9OR-0 and 9ED-0→9OS-0, six-row 9ES-0…9EY-0→9OT-0…9OY-0. Mobile: CTA 9OI-0→9OZ-0, pricing 9GJ-0→9P0-0, six-row 9GT-0…9GY-0→9P1-0…9P6-0. finish_working_on_nodes called. Backup `C:\Users\tales\.openpaper\backups\20261210-205209-designer-brigadeiro\`.
- Not changed: the small illustrated brigadeiro icon in the mobile hero recipe card in OpenPaper (984-0) is a different drawing (carmim cup, not the doodle); the prototype's hero recipe icon uses the doodle and was updated.
- Exports: close-up sheet `cta/brigadeiro-new.png` (old vs new at 120px and 40px, plus the small variant at 40 and 24px); CTA crops `cta/cta-desktop.png`, `cta/cta-mobile.png`, `cta/openpaper-cta-desktop.png`.
