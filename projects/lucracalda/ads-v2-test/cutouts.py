"""Cut out the picked RealVisXL candidates with rembg (isnet-general-use), trim to content, write ../cutouts/*.png + picks.json."""
import os, json
from PIL import Image
from rembg import remove, new_session
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = f'{D}/gen'; O = f'{D}/cutouts'
PICKS = {'hero34': 'single34_s47.png', 'dark_a': 'single_dark_s23.png', 'dark_b': 'single_dark_s89.png', 'trio': 'trio_top_s47.png', 'box': 'box6_s5.png'}
ses = new_session('isnet-general-use'); out = {}
for role, f in PICKS.items():
    im = remove(Image.open(f'{G}/{f}').convert('RGB'), session=ses, post_process_mask=True)
    a = im.getchannel('A').point(lambda v: 0 if v < 12 else v); im.putalpha(a)
    im = im.crop(a.getbbox()); n = f'{role}__{f}'; im.save(f'{O}/{n}'); out[role] = n; print(role, f, im.size)
json.dump(out, open(f'{O}/picks.json', 'w'), indent=1)
