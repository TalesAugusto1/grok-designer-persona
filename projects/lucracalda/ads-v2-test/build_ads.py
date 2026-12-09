"""LucraCalda test ads v2 (Designer). HTML layouts rendered by headless Chrome.
Phone frame + app screen are drawn in HTML/CSS (rebuilt from approved frame web-v4.2/03-preco-receita).
AI is used only for the brigadeiro/box cutouts in ../cutouts (RealVisXL on gnome-castle, rembg on the box).
Usage: python3 build_ads.py   -> ../ad-A-pergunta.png, ../ad-B-custo.png, ../ad-C-caixinha.png, ../story-A-pergunta.png"""
import os, sys, subprocess, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); CUT = os.path.join(OUT, 'cutouts')
sys.path.insert(0, '/workspace/precifica-doces-design/web-v4.2/src')
from wwall import L as LUCIDE
FR = '/usr/share/fonts/truetype/sand-box/google/Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf'
PJ = '/usr/share/fonts/truetype/sand-box/google/Plus Jakarta Sans/PlusJakartaSans-VariableFont_wght.ttf'
C = dict(paper='#FAF7F2', esp='#1C120E', carmim='#C42B56', em='#157347', em2='#34D399', copper='#B86B23', cink='#8F4F14',
         muted='#6B5D55', line='rgba(28,18,14,0.08)')
CUTS = json.load(open(os.path.join(CUT, 'picks.json')))  # role -> png file name

BASE_CSS = f"""
@font-face {{ font-family: Fraunces; src: url('file://{FR}'); font-weight: 100 900; }}
@font-face {{ font-family: Jakarta; src: url('file://{PJ}'); font-weight: 200 800; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: var(--W); height: var(--H); overflow: hidden; font-family: Jakarta; -webkit-font-smoothing: antialiased; font-variant-numeric: tabular-nums; }}
.disp {{ font-family: Fraunces; font-variation-settings: 'opsz' 144, 'SOFT' 50, 'WONK' 0; font-weight: 700; }}
.abs {{ position: absolute; }}
"""

def wall(w, h, color, op, mask):
    """Lucide outline wall (cake-slice, cookie, tag, receipt-text, percent), stroke 1.5, faded by a CSS mask."""
    rnd = random.Random(7); P = 92; S = 40; s = S / 24; out = []
    names = list(LUCIDE)
    for r in range(int(h / P) + 2):
        for c in range(int(w / P) + 2):
            n = names[(c + 2 * r) % 5]; x = c * P + (P / 2 if r % 2 else 0); y = r * P + 20
            rot = rnd.choice([-14, -8, 0, 8, 14])
            out.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot} {S/2} {S/2}) scale({s:.4f})">{LUCIDE[n]}</g>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" fill="none" stroke="{color}" stroke-opacity="{op}" '
           f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{"".join(out)}</svg>')
    return f'<div class="abs" style="left:0;top:0;width:{w}px;height:{h}px;-webkit-mask-image:{mask};mask-image:{mask};">{svg}</div>'

BRIG = '<svg width="40" height="40" viewBox="0 0 34 34"><path d="M7 20h20l-2.5 9h-15z" fill="#C42B56"/><path d="M9.5 23h15M10.3 26h13.4" stroke="#E26A8A" stroke-width="1"/><circle cx="17" cy="15" r="9" fill="#4A2A1C"/><circle cx="14" cy="12" r="2.6" fill="#6B4130"/><rect x="12" y="16" width="3" height="1.4" rx=".7" fill="#F6BA73" transform="rotate(-30 13.5 16.7)"/><rect x="18" y="11" width="3" height="1.4" rx=".7" fill="#FFFFFF" transform="rotate(25 19.5 11.7)"/><rect x="19" y="17" width="3" height="1.4" rx=".7" fill="#E26A8A" transform="rotate(-10 20.5 17.7)"/><rect x="15" y="8.5" width="3" height="1.4" rx=".7" fill="#34D399"/></svg>'
BOX = '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#C42B56" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/></svg>'
PARTY = '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#B86B23" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5.8 11.3 2 22l10.7-3.79"/><path d="M4 3h.01"/><path d="M22 8h.01"/><path d="M15 2h.01"/><path d="M22 20h.01"/><path d="m22 2-2.24.75a2.9 2.9 0 0 0-1.96 3.12c.1.86-.57 1.63-1.45 1.63h-.38c-.86 0-1.6.6-1.76 1.44L14 10"/><path d="m22 13-.82-.33c-.86-.34-1.82.2-1.98 1.11c-.11.7-.72 1.22-1.43 1.22H17"/><path d="m11 2 .33.82c.34.86-.2 1.82-1.11 1.98C9.52 4.9 9 5.52 9 6.23V7"/><path d="M11 13c1.93 1.93 2.83 4.17 2 5-.83.83-3.07-.07-5-2-1.93-1.93-2.83-4.17-2-5 .83-.83 3.07.07 5 2Z"/></svg>'

def screen(scroll=0):
    """Mobile price-result screen, 390x844 logical. Data = example UI data from approved frame 03."""
    leg = ''.join(f'<div style="display:flex;align-items:center;gap:8px;font-size:12.5px;color:rgba(250,247,242,.82);height:22px;">'
                  f'<span style="width:8px;height:8px;border-radius:2px;background:{c}"></span><span style="flex:1">{n}</span>'
                  f'<b style="color:#FAF7F2;font-weight:700">{v}</b></div>'
                  for n, v, c in [('Insumos', '1,32', '#E26A8A'), ('Seu tempo', '0,60', '#E8A33D'), ('Emb. + gás', '0,43', '#A8968A'), ('Lucro', '1,45', '#34D399')])
    # angles: 1.32/3.80, .60, .43, 1.45
    a1 = 1.32/3.8*360; a2 = a1+.6/3.8*360; a3 = a2+.43/3.8*360
    donut = (f'<div style="width:92px;height:92px;border-radius:50%;background:conic-gradient(#E26A8A 0 {a1:.1f}deg,#E8A33D {a1:.1f}deg {a2:.1f}deg,#A8968A {a2:.1f}deg {a3:.1f}deg,#34D399 {a3:.1f}deg 360deg);'
             f'display:flex;align-items:center;justify-content:center;"><div style="width:64px;height:64px;border-radius:50%;background:#1C120E;display:flex;flex-direction:column;align-items:center;justify-content:center;">'
             f'<div class="disp" style="color:#FAF7F2;font-size:22px;line-height:22px">38%</div><div style="color:#34D399;font-size:8.5px;font-weight:700;letter-spacing:.06em">LUCRO</div></div></div>')
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:12px;padding:12px 16px;border-top:1px solid {C["line"]};{bg}">'
                   f'<div style="width:44px;height:44px;border-radius:12px;background:{tb};display:flex;align-items:center;justify-content:center;transform:scale(.9)">{ic}</div>'
                   f'<div style="flex:1"><div style="font-size:15px;font-weight:700;color:#1C120E;white-space:nowrap">{n}</div><div style="font-size:12px;color:{C["muted"]};white-space:nowrap">{s}</div></div>'
                   f'<div style="white-space:nowrap;font-size:12.5px;font-weight:700;color:#157347;background:#E3F1E8;border-radius:999px;padding:5px 10px">{l}</div>'
                   f'<div style="width:88px;text-align:right;white-space:nowrap;font-size:17px;font-weight:800;color:#1C120E">{p}</div></div>'
                   for n, s, l, p, ic, tb, bg in [
                       ('Unidade', '1 brigadeiro', '+R$ 1,45', 'R$ 3,80', BRIG, '#F3E6DA', ''),
                       ('Caixa c/ 6', '6 brigadeiros', '+R$ 8,70', 'R$ 27,80', BOX, '#FBE7EC', 'background:#F6EFE7;'),
                       ('Kit festa 50', '50 brigadeiros', '+R$ 72,50', 'R$ 190,00', PARTY, '#F8EBDD', '')])
    ing = ''.join(f'<div style="display:flex;align-items:center;gap:10px;padding:10px 16px;border-top:1px solid {C['line']};font-size:13.5px">'
                  f'<span style="flex:1;color:#1C120E;font-weight:600;white-space:nowrap">{n}</span><span style="color:{C['muted']};width:48px;text-align:right">{q}</span>'
                  f'<b style="width:70px;text-align:right;color:#1C120E">{p}</b></div>'
                  for n, q, p in [('Leite condensado', '790 g', 'R$ 15,98'), ('Chocolate belga 54%', '200 g', 'R$ 14,90'), ('Granulado callebaut', '80 g', 'R$ 4,73'), ('Creme de leite', '200 g', 'R$ 3,99')])
    status = ('<div style="height:50px;display:flex;align-items:center;justify-content:space-between;padding:6px 30px 0 34px;font-size:16px;font-weight:700;color:#1C120E">'
              '<span>9:41</span><span style="display:flex;gap:6px;align-items:center">'
              '<svg width="18" height="11"><rect x="0" y="7" width="3" height="4" rx="1" fill="#1C120E"/><rect x="5" y="5" width="3" height="6" rx="1" fill="#1C120E"/><rect x="10" y="2.5" width="3" height="8.5" rx="1" fill="#1C120E"/><rect x="15" y="0" width="3" height="11" rx="1" fill="#1C120E"/></svg>'
              '<svg width="26" height="12"><rect x=".5" y=".5" width="22" height="11" rx="3.5" fill="none" stroke="#1C120E" stroke-opacity=".4"/><rect x="2.5" y="2.5" width="17" height="7" rx="2" fill="#1C120E"/><rect x="24" y="4" width="1.6" height="4" rx=".8" fill="#1C120E" fill-opacity=".4"/></svg></span></div>')
    chip = lambda t, st='': f'<div style="background:#fff;border:1px solid {C["line"]};border-radius:999px;padding:6px 12px;font-size:12.5px;color:{C["muted"]};{st}">{t}</div>'
    sticky = ('' if not scroll else
              f'<div style="position:absolute;z-index:2;left:0;top:0;width:390px;background:#FAF7F2;border-bottom:1px solid {C["line"]}">{status}'
              f'<div style="display:flex;align-items:center;gap:10px;padding:2px 20px 12px;font-size:14px;color:{C["muted"]}"><span>‹</span>'
              f'<span class="disp" style="font-size:18px;color:#1C120E">Brigadeiro Belga 54%</span><span style="margin-left:auto;color:#157347;font-weight:600;font-size:13px">● Salvo</span></div></div>')
    return f"""<div style="width:390px;height:844px;background:#FAF7F2;overflow:hidden;position:relative;">{sticky}
<div style="transform:translateY(-{scroll}px)">
{status}
<div style="display:flex;justify-content:space-between;align-items:center;padding:8px 20px 0;font-size:14px;color:{C['muted']}">
 <span>‹&nbsp; Receitas</span><span style="color:#157347;font-weight:600;font-size:13px">● Salvo</span></div>
<div class="disp" style="font-size:29px;line-height:34px;color:#1C120E;padding:14px 20px 10px">Brigadeiro Belga 54%</div>
<div style="display:flex;gap:8px;padding:0 20px 16px">{chip('Rende <b style="color:#1C120E">30 un</b>')}{chip('Tempo <b style="color:#1C120E">45 min</b>')}{chip('R$ 24/h','background:#F6E6D6;border-color:transparent;color:#8F4F14;font-weight:700')}</div>
<div style="margin:0 14px;background:#1C120E;border-radius:24px;padding:14px 16px 16px;box-shadow:0 14px 30px rgba(28,18,14,.18)">
 <div style="display:flex;background:rgba(255,255,255,.07);border-radius:12px;padding:3px;font-size:12px;font-weight:600">
  <div style="flex:1;text-align:center;background:#FAF7F2;color:#1C120E;border-radius:9px;padding:7px 0">No Zap · R$ 3,80</div>
  <div style="flex:1;text-align:center;color:rgba(250,247,242,.7);padding:7px 0">iFood 20% · R$ 4,75</div></div>
 <div style="color:rgba(250,247,242,.66);font-size:10.5px;font-weight:700;letter-spacing:.08em;margin-top:14px">COBRAR POR UNIDADE</div>
 <div class="disp" style="color:#FAF7F2;font-size:62px;line-height:66px;margin-top:2px">R$ 3,80</div>
 <div style="margin-top:10px;display:flex;align-items:center;justify-content:space-between;border:1px solid rgba(52,211,153,.35);background:rgba(21,115,71,.22);border-radius:14px;padding:10px 12px">
  <div><div style="color:#FAF7F2;font-size:12.5px;font-weight:600">Seu lucro limpo</div><div style="color:rgba(250,247,242,.66);font-size:11.5px">R$ 43,50 na panela</div></div>
  <div style="color:#34D399;font-size:24px;font-weight:800">+R$ 1,45</div></div>
 <div style="display:flex;gap:16px;align-items:center;margin-top:14px">{donut}<div style="flex:1">{leg}</div></div>
 <div style="height:1px;background:rgba(255,255,255,.1);margin:14px 0 10px"></div>
 <div style="display:flex;justify-content:space-between;font-size:12.5px;color:rgba(250,247,242,.7)"><span>Custo R$ 2,35/un</span><b style="color:#FAF7F2">Lote R$ 70,50</b></div>
 <div style="margin-top:12px;background:#C42B56;color:#fff;border-radius:14px;height:46px;display:flex;align-items:center;justify-content:center;font-size:14.5px;font-weight:700">Enviar preços no WhatsApp</div>
</div>
<div style="margin:16px 14px 0;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 1px 0 {C['line']},0 10px 24px rgba(28,18,14,.06)">
 <div style="display:flex;justify-content:space-between;align-items:center;padding:16px 16px 12px"><span class="disp" style="font-size:19px;color:#1C120E">Formatos de venda</span>
 <span style="font-size:11px;color:{C['muted']};font-weight:600">LUCRO · PREÇO</span></div>{rows}</div>
<div style="margin:16px 14px 0;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 1px 0 {C['line']},0 10px 24px rgba(28,18,14,.06)">
 <div style="display:flex;justify-content:space-between;align-items:center;padding:16px 16px 10px"><span class="disp" style="font-size:19px;color:#1C120E">Ingredientes da panela</span></div>{ing}
 <div style="padding:10px 16px 14px;font-size:12px;color:{C['muted']};border-top:1px solid {C['line']}">R$ 39,60 lote · R$ 1,32/un</div></div>
<div style="height:200px"></div>
</div></div>"""

def phone(w, scroll=0, tilt=0, shadow='light'):
    """Phone frame drawn in CSS. w = outer width in px. Screen 390x844 scaled into it."""
    bez = round(w * 0.034); sw = w - 2 * bez; k = sw / 390; sh = 844 * k; h = sh + 2 * bez; r = w * 0.155
    sh_css = ('0 2px 4px rgba(28,18,14,.10), 0 22px 44px rgba(28,18,14,.16), 0 60px 110px -20px rgba(28,18,14,.28)' if shadow == 'light'
              else '0 2px 4px rgba(0,0,0,.4), 0 30px 70px rgba(0,0,0,.55), 0 0 0 1px rgba(255,255,255,.05)')
    return (f'<div style="position:relative;width:{w}px;height:{h:.0f}px;border-radius:{r:.0f}px;background:linear-gradient(160deg,#3A2A22,#120B08 40%,#241812);'
            f'box-shadow:{sh_css}, inset 0 0 0 1.5px rgba(255,255,255,.10);transform:rotate({tilt}deg);">'
            f'<div style="position:absolute;left:{bez}px;top:{bez}px;width:{sw:.1f}px;height:{sh:.1f}px;border-radius:{r-bez:.0f}px;overflow:hidden;background:#FAF7F2">'
            f'<div style="transform:scale({k:.5f});transform-origin:0 0">{screen(scroll)}</div>'
            f'<div style="position:absolute;left:50%;top:{11*k:.1f}px;width:{118*k:.1f}px;height:{34*k:.1f}px;margin-left:-{59*k:.1f}px;border-radius:99px;background:#0B0705"></div></div></div>')

def logo(dark=False, size=52):
    fg = '#FAF7F2' if dark else '#1C120E'; tile_bg = '#FAF7F2' if dark else '#1C120E'; tile_fg = '#1C120E' if dark else '#FAF7F2'
    return (f'<div style="display:flex;align-items:center;gap:{size*0.28:.0f}px"><div class="disp" style="width:{size}px;height:{size}px;border-radius:{size*0.27:.0f}px;background:{tile_bg};color:{tile_fg};'
            f'display:flex;align-items:center;justify-content:center;font-size:{size*0.44:.0f}px;letter-spacing:-.02em">LC</div>'
            f'<div style="color:{fg};font-weight:800;font-size:{size*0.38:.0f}px;letter-spacing:.07em">LUCRACALDA</div></div>')

def img(role, x, y, w, rot=0, extra='', ground=0.0):
    """ground>0 adds a soft contact shadow under a 3/4-view cutout (opacity = ground)."""
    from PIL import Image as _I
    iw, ih = _I.open(f'{CUT}/{CUTS[role]}').size; h = w * ih / iw
    g = (f'<div class="abs" style="left:{x + w*0.08:.0f}px;top:{y + h*0.90:.0f}px;width:{w*0.84:.0f}px;height:{w*0.13:.0f}px;border-radius:50%;'
         f'background:radial-gradient(closest-side,rgba(10,6,4,{ground}),rgba(10,6,4,0));filter:blur(4px);transform:rotate({rot}deg)"></div>') if ground else ''
    return g + f'<img class="abs" src="file://{CUT}/{CUTS[role]}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{extra}">'

def cta(label='Teste grátis', big=False):
    hgt = 76 if big else 68
    return (f'<div style="display:inline-flex;align-items:center;gap:14px;background:#C42B56;color:#fff;height:{hgt}px;padding:0 34px;border-radius:{hgt/2}px;'
            f'font-size:{27 if big else 25}px;font-weight:700;box-shadow:0 10px 24px rgba(196,43,86,.25)">{label}'
            f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg></div>')

def callout(main, sub, dark=False):
    bg = '#157347'
    return (f'<div style="display:inline-flex;flex-direction:column;background:{bg};color:#fff;border-radius:20px;padding:14px 22px 15px;box-shadow:0 14px 30px rgba(21,115,71,.28)">'
            f'<span style="font-size:34px;font-weight:800;line-height:40px">{main}</span><span style="font-size:17px;font-weight:600;opacity:.92">{sub}</span></div>')

# ---------------- Concept A: a pergunta (paper) ----------------
def ad_A(W=1080, H=1350, story=False):
    m = 'radial-gradient(ellipse 75% 65% at 30% 32%, transparent 35%, #000 100%)'
    if not story:
        body = f"""
{wall(W, H, '#1C120E', 0.11, m)}
<div class="abs" style="left:72px;top:68px">{logo()}</div>
<div class="abs disp" style="left:68px;top:150px;width:560px;font-size:84px;line-height:88px;color:#1C120E;letter-spacing:-.01em">Quanto você lucra em cada brigadeiro?</div>
<div class="abs" style="left:72px;top:520px;width:480px;font-size:26px;line-height:37px;color:#4A3D36">Coloque ingredientes, embalagem e o seu tempo. O app mostra quanto cobrar e quanto sobra pra você.</div>
{img('hero34', -30, 860, 520, 0, 'filter:drop-shadow(0 14px 18px rgba(28,18,14,.14))', ground=.45)}
<div class="abs" style="left:592px;top:150px">{phone(420, tilt=4)}</div>
<div class="abs" style="left:72px;top:690px;transform:rotate(-3deg)">{callout('+R$ 1,45', 'de lucro em cada um')}</div>
<div class="abs" style="right:72px;top:1196px;display:flex;align-items:center;gap:22px"><div style="font-size:19px;color:#6B5D55;line-height:24px;text-align:right">3 receitas grátis<br>sem cartão</div>{cta()}</div>
"""
    else:
        body = f"""
{wall(W, H, '#1C120E', 0.11, 'radial-gradient(ellipse 80% 55% at 40% 34%, transparent 35%, #000 100%)')}
<div class="abs" style="left:0;top:70px;width:{W}px;height:{H}px">
<div class="abs" style="left:80px;top:180px">{logo(size=56)}</div>
<div class="abs disp" style="left:76px;top:280px;width:900px;font-size:100px;line-height:104px;color:#1C120E;letter-spacing:-.01em">Quanto você lucra em cada brigadeiro?</div>
<div class="abs" style="left:80px;top:560px;width:480px;font-size:30px;line-height:42px;color:#4A3D36">Coloque ingredientes, embalagem e o seu tempo. O app mostra quanto cobrar e quanto sobra pra você.</div>
{img('hero34', -30, 940, 540, 0, 'filter:drop-shadow(0 14px 18px rgba(28,18,14,.14))', ground=.45)}
<div class="abs" style="left:592px;top:560px">{phone(440, tilt=4)}</div>
<div class="abs" style="left:80px;top:790px;transform:rotate(-3deg)">{callout('+R$ 1,45', 'de lucro em cada um')}</div>
<div class="abs" style="left:80px;top:1440px">{cta(big=True)}</div>
<div class="abs" style="left:80px;top:1544px;width:560px;font-size:22px;line-height:30px;color:#6B5D55">3 receitas grátis, sem cartão.<br>Pro: R$ 19,90/mês. Cancele quando quiser.</div>
</div>
"""
    return W, H, C['paper'], body

# ---------------- Concept B: o custo (espresso) ----------------
def ad_B(W=1080, H=1350):
    m = 'radial-gradient(ellipse 70% 60% at 50% 55%, transparent 30%, #000 100%)'
    body = f"""
{wall(W, H, '#FAF7F2', 0.07, m)}
<div class="abs disp" style="left:0;top:84px;width:{W}px;text-align:center;font-size:72px;line-height:80px;color:#FAF7F2">Seu brigadeiro custa R$&nbsp;2,35.<br><span style="color:#E9B98A">Por quanto você vende?</span></div>
{img('dark_a', -50, 790, 440, 0, 'filter:drop-shadow(0 20px 26px rgba(0,0,0,.45))', ground=.8)}
<div class="abs" style="left:325px;top:300px">{phone(430, scroll=0, tilt=0, shadow='dark')}</div>
{img('dark_b', 770, 900, 290, 0, 'filter:drop-shadow(0 16px 20px rgba(0,0,0,.45))', ground=.8)}
<div class="abs" style="left:0;top:1170px;width:{W}px;height:180px;background:linear-gradient(180deg,rgba(28,18,14,0),#1C120E 38%)"></div>
<div class="abs" style="left:72px;top:1222px">{logo(dark=True, size=50)}</div>
<div class="abs" style="right:72px;top:1210px">{cta()}</div>
"""
    return W, H, C['esp'], body

# ---------------- Concept C: a caixinha (paper, flat lay) ----------------
def ad_C(W=1080, H=1350):
    m = 'radial-gradient(ellipse 70% 60% at 35% 70%, transparent 35%, #000 100%)'
    body = f"""
{wall(W, H, '#1C120E', 0.10, m)}
{img('trio', 720, -140, 420, 12, 'filter:drop-shadow(0 12px 16px rgba(28,18,14,.14))')}
<div class="abs disp" style="left:68px;top:84px;width:640px;font-size:80px;line-height:86px;color:#1C120E">Caixinha com 6 por R$&nbsp;27,80.</div>
<div class="abs" style="left:72px;top:280px;width:520px;font-size:27px;line-height:38px;color:#4A3D36">Quanto disso é seu? O app faz a conta da unidade e de cada caixa.</div>
<div class="abs" style="left:96px;top:420px">{phone(440, scroll=528, tilt=-5)}</div>
<div class="abs" style="left:610px;top:520px;transform:rotate(3deg)">{callout('+R$ 8,70', 'de lucro na caixa')}</div>
{img('box', 575, 680, 455, -7, 'filter:brightness(1.08) contrast(1.04) drop-shadow(0 18px 24px rgba(28,18,14,.18))')}
<div class="abs" style="left:0;top:1150px;width:{W}px;height:200px;background:linear-gradient(180deg,rgba(250,247,242,0),#FAF7F2 45%)"></div>
<div class="abs" style="left:72px;top:1222px">{logo(size=50)}</div>
<div class="abs" style="right:72px;top:1210px">{cta()}</div>
"""
    return W, H, C['paper'], body

def render(name, spec):
    W, H, bg, body = spec
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body style="--W:{W}px;--H:{H}px;background:{bg};position:relative">{body}</body></html>'
    hp = os.path.join(HERE, f'{name}.html'); open(hp, 'w').write(html)
    out = os.path.join(OUT, f'{name}.png')
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--force-device-scale-factor=1', f'--window-size={W},{H}', '--virtual-time-budget=4000', f'--screenshot={out}', f'file://{hp}'],
                   check=True, capture_output=True)
    print('wrote', out)

if __name__ == '__main__':
    only = sys.argv[1:]
    jobs = {'ad-A-pergunta': lambda: ad_A(), 'ad-B-custo': lambda: ad_B(), 'ad-C-caixinha': lambda: ad_C(), 'story-A-pergunta': lambda: ad_A(1080, 1920, story=True)}
    for n, f in jobs.items():
        if not only or n in only: render(n, f())
