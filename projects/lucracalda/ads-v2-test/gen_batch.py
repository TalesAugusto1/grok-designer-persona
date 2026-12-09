"""Designer v2 food-element batch for ComfyUI on gnome-castle (RealVisXL V5.0 fp16).
Usage: python gen_batch.py OUTDIR [prompt_keys|all] [seeds]  -> writes PNGs + timings.json. Needs ComfyUI on 127.0.0.1:8188."""
import json, sys, time, urllib.request
OUT = sys.argv[1]; B = 'http://127.0.0.1:8188'
CKPT = 'RealVisXL_V5.0_fp16.safetensors'; STEPS = 30; CFG = 5.0; SAMPLER = 'dpmpp_2m_sde'; SCHED = 'karras'
NEG = ('text, letters, watermark, logo, label, people, hands, fingers, plate pattern, cluttered, props, table edge, '
       'wood, fabric, flowers, cartoon, illustration, cgi, 3d render, plastic, deformed, melted, blurry, lowres, jpeg artifacts, oversaturated')
PAPER = 'seamless warm off-white paper backdrop, plain background, nothing else in frame'
ESP = 'seamless very dark chocolate brown backdrop, plain background, nothing else in frame'
P = {
 'single34': f'professional product photography of one Brazilian gourmet brigadeiro chocolate truffle covered in fine chocolate sprinkles, sitting in a small brown fluted paper candy cup, three-quarter view, eye level, centered, isolated, {PAPER}, soft diffused studio light from the left, soft natural contact shadow, macro 100mm lens, sharp focus, realistic texture',
 'trio_top': f'top-down overhead flat lay product photo of three Brazilian brigadeiros covered in chocolate sprinkles in brown fluted paper candy cups, arranged in a loose diagonal, generous empty space between them, isolated, {PAPER}, soft diffused daylight, soft shadows, commercial food photography, sharp focus',
 'box_top': f'top-down overhead product photo of an open square kraft paper gift box holding six Brazilian brigadeiros in brown fluted paper candy cups, chocolate sprinkles, neat 2 by 3 grid, isolated, centered, {PAPER}, soft diffused studio light, soft shadow, commercial food photography, sharp focus',
 'box6': f'top-down overhead product photo of a small open rectangular kraft paper gift box holding exactly six Brazilian brigadeiros in two rows of three, each in a brown fluted paper candy cup, chocolate sprinkles, isolated, centered, {PAPER}, soft diffused studio light, soft shadow, commercial food photography, sharp focus',
 'single_dark': f'professional product photography of one Brazilian gourmet brigadeiro covered in chocolate sprinkles in a small brown fluted paper candy cup, three-quarter view, centered, isolated, {ESP}, low-key soft studio light, subtle rim light, macro 100mm lens, sharp focus, realistic texture',
}
SEEDS = [int(x) for x in (sys.argv[3].split(',') if len(sys.argv) > 3 else '11,23,47,89'.split(','))]
ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] != 'all' else None
WH = (1216, 832) if ONLY == ['box6'] else (1024, 1024)
def run(prompt, seed, out):
    g = {
     "4": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": CKPT}},
     "5": {"class_type": "EmptyLatentImage", "inputs": {"width": WH[0], "height": WH[1], "batch_size": 1}},
     "6": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["4", 1]}},
     "7": {"class_type": "CLIPTextEncode", "inputs": {"text": NEG, "clip": ["4", 1]}},
     "3": {"class_type": "KSampler", "inputs": {"seed": seed, "steps": STEPS, "cfg": CFG, "sampler_name": SAMPLER, "scheduler": SCHED, "denoise": 1.0,
            "model": ["4", 0], "positive": ["6", 0], "negative": ["7", 0], "latent_image": ["5", 0]}},
     "8": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["4", 2]}},
     "9": {"class_type": "SaveImage", "inputs": {"filename_prefix": "dv2", "images": ["8", 0]}},
    }
    req = urllib.request.Request(B + '/prompt', json.dumps({"prompt": g}).encode(), {'Content-Type': 'application/json'})
    pid = json.load(urllib.request.urlopen(req))['prompt_id']; t = time.time()
    while True:
        h = json.load(urllib.request.urlopen(f'{B}/history/{pid}'))
        if pid in h: break
        time.sleep(0.5)
    im = h[pid]['outputs']['9']['images'][0]
    open(out, 'wb').write(urllib.request.urlopen(f"{B}/view?filename={im['filename']}&subfolder={im['subfolder']}&type={im['type']}").read())
    return round(time.time() - t, 2)
res = []; T0 = time.time()
for k, p in P.items():
    if ONLY and k not in ONLY: continue
    for s in SEEDS:
        f = f'{OUT}\\{k}_s{s}.png'; sec = run(p, s, f); res.append({'file': f'{k}_s{s}.png', 'prompt_key': k, 'seed': s, 'seconds': sec}); print(k, s, sec, flush=True)
json.dump({'model': CKPT, 'steps': STEPS, 'cfg': CFG, 'sampler': f'{SAMPLER}/{SCHED}', 'size': f'{WH[0]}x{WH[1]}', 'negative': NEG, 'prompts': P,
           'results': res, 'total_gpu_seconds': round(sum(r['seconds'] for r in res), 1), 'wall_seconds': round(time.time() - T0, 1)},
          open(f'{OUT}\\timings' + ('_' + '_'.join(ONLY) if ONLY else '') + '.json', 'w'), indent=1)
print('DONE')
