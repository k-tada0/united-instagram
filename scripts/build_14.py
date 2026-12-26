"""第15弾: ギャラリー 外観マッピング・ウェルカムスペース。使い方: python3 scripts/build_14.py <outdir>
p14_16c / p14_17c は店名の看板が入らないように切り出した写真。"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p14_16c', 'p14_17c', 'p14_18', 'p14_19', 'p13_22', 'p13_27']}
s = []
s.append(page(f'''
<div style="position:absolute;left:0;right:0;top:0;height:1008px;background:url({P['p14_17c']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,0) 0%,rgba(10,18,48,.15) 38%,rgba(10,18,48,.85) 60%,#0a1230 74%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:150px">
 <span class="tag">結婚式場・ホテルの方へ</span>
 <h1>建物の外観も<br><span class="grad">演出の舞台</span>になる</h1>
 <p class="lead" style="margin-top:26px">外観・ウェルカムスペースのマッピング集</p>
</div>''', 1, T))

s.append(page(f'''<div class="wrap compact"><div class="num">01 ─ 建物の外観</div>
<h2>同じ建物が、<br><span class="grad">映像でここまで変わる</span></h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
<div><div class="photo" style="height:520px;background-image:url({P['p14_16c']})"></div><div class="cap">壁をカラフルに彩る</div></div>
<div><div class="photo" style="height:520px;background-image:url({P['p14_17c']})"></div><div class="cap">輪郭を光でなぞる</div></div></div>
<div class="card"><b>窓や柱の形に合わせて投影</b><span>建物の造形に合わせて映像をつくるので、壁そのものが動き出したように見えます</span></div>
</div>''', 2, T))

s.append(page(f'''<div class="wrap compact"><div class="num">02 ─ 洋館の外壁</div>
<h2>夜の外壁が<br><span class="grad">ゲストを迎える</span></h2>
<div class="photo" style="height:372px;background-image:url({P['p14_18']})"></div><div class="cap">外壁に広がる花の色彩</div>
<div class="photo" style="height:372px;background-image:url({P['p14_19']})"></div><div class="cap" style="margin-bottom:0">外壁全体を光で包み込む演出</div>
</div>''', 3, T))

s.append(page(f'''<div class="wrap compact"><div class="num">03 ─ 館内もまるごと</div>
<h2>到着から披露宴まで<br><span class="grad">演出がつながる</span></h2>
<div class="photo" style="height:350px;background-image:url({P['p13_27']});background-position:center 20%"></div><div class="cap">ウェルカムスペース：開宴前の待ち時間に</div>
<div class="photo" style="height:350px;background-image:url({P['p13_22']})"></div><div class="cap" style="margin-bottom:14px">披露宴会場：LEDムービングライト × マッピング</div>
<p class="save" style="margin-top:0">🔖 演出の参考に、保存して社内で共有してください</p>
</div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
