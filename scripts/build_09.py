"""第9弾: ギャラリー（チャペルマッピング）。使い方: python3 scripts/build_09.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p11_12', 'p12_13', 'p12_14', 'p17_24']}
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({P['p11_12']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.10) 0%,rgba(10,18,48,.65) 50%,#0a1230 80%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">挙式の演出アイデア</span>
 <h1>チャペルに<br><span class="grad">満天の星空</span>を</h1>
 <p class="lead" style="margin-top:36px">挙式の感動を高める<br>チャペルマッピング集</p>
</div>''', 1, T))

s.append(page(f'''<div class="wrap compact"><div class="num">01 ─ 祭壇を彩る</div>
<h2 style="margin-bottom:30px">祭壇を彩る<br><span class="grad">ハートと緑</span></h2>
<div style="display:flex;gap:22px">
<div class="photo" style="flex:1.1;height:720px;background-image:url({P['p17_24']})"></div>
<div style="flex:1;display:flex;flex-direction:column;gap:20px">
<div class="card" style="margin:0"><b>緑あふれる森の中へ</b><span>白いチャペルが、映像で一気に華やかに</span></div>
<div class="card" style="margin:0"><b>ハートが舞う祭壇</b><span>誓いのシーンをやさしく演出</span></div>
<div class="card" style="margin:0"><b>映像は入れ替えOK</b><span>季節やテーマに合わせて何度でも新鮮に</span></div>
</div></div></div>''', 2, T))

s.append(page(f'''<div class="wrap compact"><div class="num">02 ─ 小さなチャペルも</div>
<h2 style="margin-bottom:30px">小さなチャペルも、<br><span class="grad">特別な空間に</span></h2>
<div class="photo" style="height:390px;background-image:url({P['p12_14']})"></div><div class="cap">ゴシック建築に変わるチャペル</div>
<div class="photo" style="height:390px;background-image:url({P['p12_13']})"></div><div class="cap">光の模様に包まれるバージンロード</div>
</div>''', 3, T))

s.append(page('''<div class="wrap compact"><div class="num">03 ─ おすすめの使いどころ</div>
<h2>挙式の<br><span class="grad">見せ場</span>をつくる</h2>
<div class="card"><b>挙式前の待ち時間</b><span>天井一面の星空で、ゲストの期待を高める</span></div>
<div class="card"><b>新婦入場</b><span>扉が開く瞬間に合わせて、光が降り注ぐ演出</span></div>
<div class="card"><b>誓いのあと・退場</b><span>ハートや花で、祝福ムードを盛り上げる</span></div>
<div class="card"><b>下見来館で見せる</b><span>見学のその場で、挙式当日をイメージしていただけます</span></div>
</div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T, save_text='🔖 気に入った演出は保存しておいてください'))
render(s, sys.argv[1])
