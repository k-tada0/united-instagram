import base64, subprocess, sys, os
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
photo = base64.b64encode(open(os.path.join(HERE,'..','assets','cover_bridal.jpg'),'rb').read()).decode()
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
def page(body, n, total, last=False):
    foot = f'<div class="foot"><span>UNITED｜プロジェクションマッピング</span><span class="swipe">{"" if last else "スワイプ →"} {n}/{total}</span></div>'
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bg"></div><div class="beam"></div>{body}{foot}</body></html>'
T = 7
slides = []
# 1 cover
slides.append(page(f'''
<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{photo}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.35) 0%,rgba(10,18,48,.75) 45%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">式場・葬儀場の方へ</span>
 <h1>プロジェクション<br>マッピングは<br><span class="grad">「買う」より「借りる」</span></h1>
 <p class="lead" style="margin-top:36px">導入コスト実質0円のしくみを<br>まとめました</p>
</div>''',1,T))
# 2 problem
slides.append(page('''<div class="wrap"><div class="num">01 ─ よくある悩み</div>
<h2>購入すると<br>こんな負担が…</h2>
<div class="card ng"><b>✕ 莫大な初期費用</b><span>複数台のプロジェクター＋映像制作費</span></div>
<div class="card ng"><b>✕ 故障・消耗品の出費</b><span>ランプ交換や修理費が別途かかる</span></div>
<div class="card ng"><b>✕ 映像がマンネリ化</b><span>納品時のコンテンツを何年も使い続けることに</span></div>
<div class="card ng"><b>✕ 固定資産になる</b><span>購入機器は固定資産として課税対象に</span></div>
</div>''',2,T))
# 3 mechanism
slides.append(page('''<div class="wrap compact"><div class="num">02 ─ しくみ</div>
<h2>ユナイテッドは<br><span class="grad">すべて常設レンタル</span></h2>
<div class="card" style="text-align:center;padding:34px"><span style="font-size:32px">導入時にかかるのは</span>
<b style="font-size:76px;margin:10px 0" class="grad">工事費のみ</b><span style="font-size:32px">機材の購入費は0円</span></div>
<div style="text-align:center;font-size:48px;color:#6ad1ef;margin:0 0 14px">↓</div>
<div class="card" style="text-align:center;padding:34px"><span style="font-size:32px">あとは</span>
<b style="font-size:64px;margin:10px 0">施行1組ごとの<br>レンタル料だけ</b><span style="font-size:30px">繁忙期は多く、閑散期は少なく。<br>使った分だけのお支払いです</span></div>
</div>''',3,T))
# 4 price
def plan(name, price, faces, desc):
    return f'<div class="card" style="display:flex;align-items:center;justify-content:space-between"><div><b>{name}</b><span>{faces}｜{desc}</span></div><div style="text-align:right;white-space:nowrap"><span style="font-size:76px;font-weight:900" class="grad">{price}</span><span style="font-size:30px">円/組</span></div></div>'
slides.append(page('<div class="wrap"><div class="num">03 ─ 料金の一例（ブライダル）</div><h2>1組あたり<br><span class="grad">3万円から</span></h2>'
 + plan('ライト','3万','投影1面','入場・退場時の演出')
 + plan('スタンダード','5万','投影3面','メイン＋左右の壁面')
 + plan('エンタープライズ','6万','投影4面','四方の壁面で空間演出')
 + '<p style="font-size:26px;color:#8fa3d6;margin-top:14px">※表示価格は参考です。詳細はお見積もりにて。</p></div>',4,T))
# 5 included
slides.append(page('''<div class="wrap"><div class="num">04 ─ レンタル料に含まれるもの</div>
<h2>メンテナンス<br>コストは<span class="grad">0円</span></h2>
<div class="card"><b>🎥 機材一式</b><span>プロジェクター・コントローラー</span></div>
<div class="card"><b>🎨 オリジナル映像制作</b><span>会場の形に合わせてオーダーメイド</span></div>
<div class="card"><b>🔧 故障・消耗品はすべて弊社負担</b><span>ランプ等も込み。不具合がなくても年1回定期点検</span></div>
</div>''',5,T))
# 6 strengths
slides.append(page('''<div class="wrap compact"><div class="num">05 ─ 選ばれる理由</div>
<h2>導入後も<br><span class="grad">ずっと安心</span></h2>
<div class="card"><b>365日トラブル対応</b><span>LINEで技術スタッフと直接やりとり。PCの不具合はリモートで解決</span></div>
<div class="card"><b>毎年コンテンツを追加</b><span>オリジナル汎用3パターンを毎年追加。映像が古くなりません</span></div>
<div class="card"><b>オペレート研修つき</b><span>新規来館・フェアで成約につなげる使い方までお伝えします</span></div>
<div class="card"><b>経費として計上できる</b><span>固定費を変動費に。資産にならないので身軽です</span></div>
</div>''',6,T))
# 7 CTA
slides.append(page('''<div class="wrap" style="justify-content:center;text-align:center">
<div class="num">CONTACT</div>
<h2 style="font-size:72px">まずは<br><span class="grad">無料デモ</span>で<br>体感してください</h2>
<p class="lead" style="margin-bottom:50px">全国対応・年間3,000件の施行実績<br>大規模な改修は不要、写真1枚から設計できます</p>
<div class="card" style="padding:40px"><b style="font-size:40px">資料請求・無料相談は</b><span style="font-size:34px">お電話・DM・HPのお問い合わせから</span>
<div style="font-size:52px;font-weight:900;margin-top:20px" class="grad">☎ 0120-61-0560</div></div>
<p style="font-size:30px;color:#8fa3d6;margin-top:20px">株式会社ユナイテッド｜united.jp.net</p>
</div>''',7,T,last=True))
for i,h in enumerate(slides,1):
    f=os.path.join(out,f'_s{i}.html'); open(f,'w').write(h)
    png=os.path.join(out,f'{i:02d}.png')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars',
      '--window-size=1080,1350',f'--screenshot={png}','--virtual-time-budget=3000',f'file://{f}'],check=True,capture_output=True)
    os.remove(f); print(png)
