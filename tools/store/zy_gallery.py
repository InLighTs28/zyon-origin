"""Frame ZyoN in-game captures for the CurseForge/Modrinth gallery.
Usage: python zy_gallery.py <captures_dir> <out_dir>
Put your F2 screenshots in <captures_dir>, named like the shot list
(01_seal.png, 02_network.png ...). Captions come from CAPTIONS below.
Output: 1280x720 PNGs with a ZyoN caption bar."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zy_visuals as V
from PIL import Image, ImageDraw

CAPTIONS = {
    '01': ('SEAL THE LIVING', 'CHARGE YOUR HAND, TOUCH A BEING: IT JOINS YOUR NETWORK'),
    '02': ('ONE NETWORK', 'WHAT HITS ONE, HITS ALL'),
    '03': ('READ YOUR RETICLE', 'FLUX, RESONANCE, SYNC AND TIMERS AROUND YOUR CROSSHAIR'),
    '04': ('THE LINK EMITTER', 'FORGED FROM SIGILITE, FOUR TIERS, YOUR TUNER'),
    '05': ('PULSE AND OATH', 'EIGHT SECONDS OF PERFECT NETWORK'),
    '06': ('PACTS', 'SEAL YOUR ALLIES, THEY CAN BREAK THE PACT ANY TIME'),
}
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for f in sorted(os.listdir(src)):
    if not f.lower().endswith('.png'): continue
    key = f[:2]
    im = Image.open(os.path.join(src, f)).convert('RGB')
    w, h = im.size; tw = min(w, h*16//9); th = tw*9//16
    im = im.crop(((w-tw)//2, (h-th)//2, (w-tw)//2+tw, (h-th)//2+th)).resize((1280, 720), Image.LANCZOS)
    title, sub = CAPTIONS.get(key, (os.path.splitext(f)[0][3:].upper(), ''))
    bar = Image.new('RGB', (1280, 96), V.BG); d = ImageDraw.Draw(bar)
    V.grid(d, 1280, 96, 16, V.GRID)
    d.line([(0, 0), (1280, 0)], fill=V.CYAN, width=3)
    icon = V.icon(V.CYAN, 0.1, 80); bar.paste(icon, (16, 8))
    V.draw_text_grad(bar, 116, 18, title, 4, V.CYAN, V.VIOLET)
    if sub: V.draw_text(d, 116, 60, sub, 2, V.WHITE)
    im.paste(bar, (0, 720-96))
    im.save(os.path.join(out, f))
    print('ok', f)
