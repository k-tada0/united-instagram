"""カルーセル共通部品（第1弾と同じデザイン）。"""
import base64, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'assets')
def img(rel):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(ASSETS, rel), 'rb').read()).decode()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'Noto Sans JP',sans-serif;color:#fff;background:#0a1230;position:relative}
.bg{position:absolute;inset:0;background:
 radial-gradient(900px 600px at 85% -10%,rgba(83,125,255,.45),transparent 60%),
 radial-gradient(700px 600px at -10% 110%,rgba(7,143,161,.40),transparent 60%),#0a1230}
.beam{position:absolute;top:-200px;left:640px;width:260px;height:1800px;transform:rotate(28deg);
 background:linear-gradient(90deg,transparent,rgba(177,243,255,.07),transparent)}
.wrap{position:absolute;inset:0;padding:110px 90px 120px;display:flex;flex-direction:column}
.tag{display:inline-block;align-self:flex-start;font-size:28px;font-weight:700;letter-spacing:.12em;
 padding:10px 26px;border-radius:999px;background:linear-gradient(90deg,#537dff,#6ad1ef);color:#0a1230}
.num{font-size:30px;font-weight:700;letter-spacing:.2em;color:#b1f3ff;margin-bottom:24px}
h1{font-size:84px;line-height:1.3;font-weight:900;letter-spacing:.02em;margin-top:40px}
h2{font-size:66px;line-height:1.35;font-weight:900;margin-bottom:56px}
.grad{background:linear-gradient(90deg,#8fb0ff,#b1f3ff);-webkit-background-clip:text;color:transparent}
p.lead{font-size:38px;line-height:1.7;font-weight:500;color:#dfe8ff}
.card{background:rgba(255,255,255,.07);border:1.5px solid rgba(177,243,255,.25);border-radius:28px;padding:34px 40px;margin-bottom:26px}
.card b{display:block;font-size:42px;font-weight:800;margin-bottom:10px}
.card span{font-size:31px;line-height:1.6;color:#cfd9f5;font-weight:400}
.ng b{color:#ffb3b3}
.compact h2{margin-bottom:36px}.compact .card{padding:26px 36px;margin-bottom:20px}.compact .card b{font-size:38px;margin-bottom:6px}.compact .card span{font-size:29px}
.foot{position:absolute;left:90px;right:90px;bottom:60px;display:flex;justify-content:space-between;font-size:24px;color:#8fa3d6;letter-spacing:.1em}
.swipe{color:#b1f3ff;font-weight:700}
"""
CSS += """
.photo{border-radius:28px;background-size:cover;background-position:center;border:1.5px solid rgba(177,243,255,.25)}
.cap{font-size:28px;color:#cfd9f5;margin:12px 0 26px}
.save{margin-top:26px;font-size:30px;color:#b1f3ff;font-weight:700}
"""
def page(body, n, total, last=False):
    foot = f'<div class="foot"><span>UNITED｜プロジェクションマッピング</span><span class="swipe">{"" if last else "スワイプ →"} {n}/{total}</span></div>'
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bg"></div><div class="beam"></div>{body}{foot}</body></html>'
def render(slides, out):
    out = os.path.abspath(out)
    os.makedirs(out, exist_ok=True)
    for i, h in enumerate(slides, 1):
        f = os.path.join(out, f'_s{i}.html'); open(f, 'w').write(h)
        png = os.path.join(out, f'{i:02d}.png')
        subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars',
          '--window-size=1080,1350', f'--screenshot={png}', '--virtual-time-budget=3000', f'file://{f}'], check=True, capture_output=True)
        os.remove(f)
        from PIL import Image
        Image.open(png).convert('RGB').save(os.path.join(out, f'{i:02d}.jpg'), quality=92)
        print(png)
