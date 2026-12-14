from pathlib import Path
import json, io
import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
services = json.loads((ROOT/'tokens/services.json').read_text())['services']
for key, s in services.items():
    src = ROOT/'logos'/key
    out = ROOT/'dist'/key
    out.mkdir(parents=True, exist_ok=True)
    for p in src.glob('*.svg'):
        (out/p.name).write_bytes(p.read_bytes())
    def render(source, size):
        return cairosvg.svg2png(url=str(src/source), output_width=size, output_height=size)
    for size in (16,32,48,96):
        source = 'icon-solid.svg' if key=='assistant' and size<=32 else 'icon.svg'
        (out/f'favicon-{size}x{size}.png').write_bytes(render(source,size))
    ico_source = 'icon-solid.svg' if key=='assistant' else 'icon.svg'
    img = Image.open(io.BytesIO(render(ico_source,48))).convert('RGBA')
    img.save(out/'favicon.ico',format='ICO',sizes=[(16,16),(32,32),(48,48)])
    (out/'apple-touch-icon.png').write_bytes(render('icon.svg',180))
    for size in (192,512):
        source = 'icon-dots.svg' if key=='assistant' else 'icon.svg'
        (out/f'icon-{size}.png').write_bytes(render(source,size))
    (out/'icon-maskable-512.png').write_bytes(render('icon-maskable.svg',512))
    if key in {'www','jobs','my','assistant'}:
        manifest = dict(name=s['name'],short_name=s['name'],start_url='/',scope='/',display='standalone',lang='fr',background_color=s['background'],theme_color=s['background'],icons=[dict(src=f'/icon-{n}.png',sizes=f'{n}x{n}',type='image/png',purpose='any') for n in (192,512)]+[dict(src='/icon-maskable-512.png',sizes='512x512',type='image/png',purpose='maskable')])
        (out/'manifest.webmanifest').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    assert (out/'favicon.ico').read_bytes()[:4] == b'\x00\x00\x01\x00'
    print(key, 'OK')
