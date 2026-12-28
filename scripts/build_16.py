"""第17弾: 導入事例（匿名、提案書 CASE STUDY）。使い方: python3 scripts/build_16.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p08_05', 'p17_24', 'p04_00']}
ST = '''<style>
.ba{border-radius:26px;padding:28px 34px;margin-bottom:14px}
.ba em{font-style:normal;display:inline-block;font-size:24px;font-weight:800;letter-spacing:.1em;border-radius:999px;padding:6px 22px;margin-bottom:14px}
.ba p{font-size:31px;line-height:1.6;color:#e6edff}
.ba p b{color:#fff;font-weight:900}
.b4{background:rgba(255,255,255,.06);border:1.5px solid rgba(255,179,179,.35)}.b4 em{background:rgba(255,179,179,.2);color:#ffb3b3}
.af{background:rgba(83,125,255,.18);border:1.5px solid rgba(106,209,239,.55)}.af em{background:linear-gradient(90deg,#537dff,#6ad1ef);color:#0a1230}
.ar{text-align:center;font-size:34px;color:#6ad1ef;line-height:1;margin-bottom:14px}
</style>'''
def case(n, num, title, photo, pos, before, after):
    return page(f'''{ST}<div class="wrap compact"><div class="num">{num}</div>
<h2 style="margin-bottom:28px">{title}</h2>
<div class="photo" style="height:300px;background-image:url({photo});background-position:{pos}"></div><div class="cap" style="font-size:23px;margin:8px 0 18px">※写真はイメージです</div>
<div class="ba b4"><em>導入前</em><p>{before}</p></div><div class="ar">▼</div>
<div class="ba af" style="margin-bottom:0"><em>導入後</em><p>{after}</p></div></div>''', n, T)
s = []
s.append(page(f'''
<div style="position:absolute;left:0;right:0;top:0;height:900px;background:url({P['p08_05']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,0) 0%,rgba(10,18,48,.15) 34%,rgba(10,18,48,.9) 58%,#0a1230 66%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:150px">
 <span class="tag">導入事例</span>
 <h1>古くなった演出機材<br><span class="grad">どう入れ替えた？</span></h1>
 <p class="lead" style="margin-top:26px">チャペルとバンケット、2つの実例をご紹介<br><span style="font-size:25px;color:#8fa3d6">※写真はイメージです</span></p>
</div>''', 1, T))
s.append(case(2, 'CASE 01 ─ チャペル', '6年間同じだった映像を<br><span class="grad">入れ替え</span>', P['p17_24'], 'center 38%',
  'コンテンツ追加は<b>1曲75万円</b>、機材の一新は<b>約1,500万円</b>の見積り。費用が壁になり、同じ映像のままに',
  '施行ベースのレンタルで<b>稟議が通過</b>。コンテンツ追加も含まれ、コストを気にせず刷新できました'))
s.append(case(3, 'CASE 02 ─ バンケット', '7年前の老朽化した機材を<br><span class="grad">刷新</span>', P['p04_00'], 'center 22%',
  '明るさは導入時の<b>半分以下</b>、フリーズも頻発。導入会社からは<b>交換部品もない</b>と言われていた',
  '機材を入れ替え。施行日もトラブル対応スタッフがいる<b>安心感は以前とまったく違う</b>、とお喜びの声'))
s.append(page('''<div class="wrap compact"><div class="num">ユナイテッドのレンタルなら</div>
<h2>買い替え以外の選択肢<br><span class="grad">レンタルで刷新</span></h2>
<div class="card"><b>機器の購入費がかからない</b><span>お支払いは施行1件ごとのレンタル料<br>※設置工事費は式場さまのご負担です</span></div>
<div class="card"><b>故障・消耗品も無償で対応</b><span>代替機への入れ替えや、ランプ・フィルターなどの<br>消耗品も契約に含まれます</span></div>
<div class="card"><b>コンテンツは毎年追加</b><span>「ずっと同じ映像」になりません</span></div>
<p class="save">🔖 機材更新の検討に、保存して社内で共有してください</p>
</div>''', 4, T))
s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
