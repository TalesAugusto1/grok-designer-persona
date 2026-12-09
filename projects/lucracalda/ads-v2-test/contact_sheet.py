"""Contact sheet: 3 feed concepts + story, full row and an Instagram-grid thumbnail row (as seen at ~180px)."""
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PJ = '/usr/share/fonts/truetype/sand-box/google/Plus Jakarta Sans/PlusJakartaSans-VariableFont_wght.ttf'
f = ImageFont.truetype(PJ, 26); fs = ImageFont.truetype(PJ, 20)
names = ['ad-A-pergunta', 'ad-B-custo', 'ad-C-caixinha', 'story-A-pergunta']
S = Image.new('RGB', (2*60 + 3*560 + 40 + 400, 1060), '#EDE7DF'); d = ImageDraw.Draw(S)
d.text((60, 24), 'LucraCalda test ads v2 (Designer, 2026-12-09) - TEST ONLY, not for posting. Numbers on the phone are example UI data.', font=f, fill='#1C120E')
x = 60
for n in names:
    im = Image.open(f'{D}/{n}.png').convert('RGB')
    if n.startswith('story'): t = im.resize((400, 711)); S.paste(t, (x, 80))
    else: t = im.resize((540, 675)); S.paste(t, (x, 80))
    d.text((x, 80 + t.size[1] + 10), n + '.png', font=fs, fill='#4A3D36')
    if not n.startswith('story'):
        th = im.resize((180, 225), Image.LANCZOS); S.paste(th, (x, 820)); d.text((x + 195, 900), 'thumb 180px', font=fs, fill='#6B5D55')
    x += 560 if not n.startswith('story') else 0
S.save(f'{D}/contact-sheet.png'); print('ok', S.size)
