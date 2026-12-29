"""第18弾: 導入までの流れ6ステップ（提案書 FLOW）。使い方: python3 scripts/build_17.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p08_03', 'p12_13', 'p09_08']}
ST = '''<style>
.st{display:flex;gap:28px;align-items:flex-start;position:relative;padding-bottom:34px}
.st:not(.end)::before{content:"";position:absolute;left:43px;top:88px;bottom:0;width:4px;background:linear-gradient(180deg,#6ad1ef,rgba(106,209,239,.15))}
.st i{font-style:normal;flex:none;width:90px;height:90px;border-radius:26px;background:linear-gradient(135deg,#537dff,#6ad1ef);color:#0a1230;font-weight:900;font-size:46px;display:flex;align-items:center;justify-content:center}
.st b{display:block;font-size:42px;font-weight:800;line-height:1.3}
.st span{display:block;font-size:30px;color:#cfd9f5;line-height:1.6;margin-top:6px}
</style>'''
def step(n, t, d): return f'<div class="st{" end" if n in (3, 6) else ""}"><i>{n}</i><div><b>{t}</b><span>{d}</span></div></div>'
s = []
s.append(page(f'''
<div style="position:absolute;left:0;right:0;top:0;height:940px;background:url({P['p08_03']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,0) 0%,rgba(10,18,48,.15) 36%,rgba(10,18,48,.9) 58%,#0a1230 68%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:150px">
 <span class="tag">結婚式場の方へ</span>
 <h1>マッピング導入まで<br><span class="grad">6つのステップ</span></h1>
 <p class="lead" style="margin-top:26px">お問い合わせから運用開始までの流れ</p>
</div>''', 1, T))
s.append(page(f'''{ST}<div class="wrap compact"><div class="num">STEP 1〜3 ─ 見て、確かめる</div>
<h2>まずは実際の会場で<br><span class="grad">映像を体験</span></h2>
{step(1, 'お問い合わせ', 'お電話・DM・HPのお問い合わせからどうぞ')}
{step(2, '無料デモンストレーション', '全国どこでも、実際の会場で映像をご覧いただけます')}
{step(3, '現地調査・お見積り', '会場の造形を計測して、投影プランをご提案します')}
<div class="photo" style="height:250px;background-image:url({P['p12_13']});background-position:center 60%"></div><div class="cap" style="margin-bottom:0">会場の形に合わせて映像をつくります</div>
</div>''', 2, T))
s.append(page(f'''{ST}<div class="wrap compact"><div class="num">STEP 4〜6 ─ 準備して、スタート</div>
<h2>工事から研修まで<br><span class="grad">連携して進めます</span></h2>
{step(4, 'ご契約', '5年間のレンタル契約です')}
{step(5, '設置工事・制作', '式場さま手配の工事業者さまと連携して設置。<br>会場に合わせた映像も準備します')}
{step(6, '研修・運用開始', 'オペレート研修を受けていただいたあと、運用スタート')}
<div class="photo" style="height:230px;background-image:url({P['p09_08']});background-position:center 55%"></div><div class="cap" style="margin-bottom:0">披露宴会場での演出例</div>
</div>''', 3, T))
s.append(page('''<div class="wrap compact"><div class="num">導入前に知っておきたいこと</div>
<h2>だれが<br><span class="grad">何を準備する？</span></h2>
<div class="card"><b>式場さまにお願いすること</b><span>・設置工事の業者さまの手配<br>・設置工事費のご負担</span></div>
<div class="card"><b>ユナイテッドが行うこと</b><span>・無料デモ、現地調査、お見積り<br>・機器、映像、マッピングデータの準備<br>・オペレート研修と、導入後のサポート</span></div>
<div class="card"><b>機器・映像の購入費は0円</b><span>お支払いは施行1件ごとのレンタル料です<br>※設置工事費は別途、式場さまのご負担です</span></div>
<p class="save">🔖 導入の検討資料に、保存して社内で共有してください</p>
</div>''', 4, T))
s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
