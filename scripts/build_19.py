"""第20弾: 写真とメッセージのマッピング集（提案書 p26 GALLERY — PHOTO & MESSAGE）。使い方: python3 scripts/build_19.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p26_30c', 'p26_30', 'p26_31c', 'p26_32', 'p26_33']}
s = []
s.append(page(f'''
<div style="position:absolute;left:0;right:0;top:0;height:680px;background:url({P['p26_30c']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,0) 0%,rgba(10,18,48,.05) 34%,rgba(10,18,48,.8) 47%,#0a1230 51%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:150px">
 <span class="tag">結婚式の演出アイデア</span>
 <h1>おふたりの写真と言葉を<br><span class="grad">空間に映す</span></h1>
 <p class="lead" style="margin-top:26px">写真・メッセージ入りマッピング集</p>
</div>'''.replace('<h1>', '<h1 style="font-size:78px">'), 1, T))
s.append(page(f'''<div class="wrap compact"><div class="num">01 ─ 床に映す</div>
<h2>歩んできた日々を<br><span class="grad">バージンロード</span>に</h2>
<div class="photo" style="height:372px;background-image:url({P['p26_30']})"></div><div class="cap">成長の写真が並ぶ道を、ふたりで歩く</div>
<div class="photo" style="height:300px;background-image:url({P['p26_31c']})"></div><div class="cap">床いっぱいに思い出の写真と年齢を</div>
</div>''', 2, T))
s.append(page(f'''<div class="wrap compact"><div class="num">02 ─ 壁に映す</div>
<h2>言葉を添えて<br><span class="grad">物語</span>のように</h2>
<div class="photo" style="height:372px;background-image:url({P['p26_32']})"></div><div class="cap">生まれた日から始まる物語</div>
<div class="photo" style="height:372px;background-image:url({P['p26_33']})"></div><div class="cap" style="margin-bottom:0">感謝のメッセージを縦書きで</div>
</div>''', 3, T))
s.append(page('''<div class="wrap compact"><div class="num">03 ─ おすすめの使いどころ</div>
<h2>心に残る場面を<br><span class="grad">写真と言葉</span>で</h2>
<div class="card"><b>挙式のご入場前に</b><span>生まれた日からの歩みを映して、ゲストと一緒に振り返る</span></div>
<div class="card"><b>バージンロードを歩く時間に</b><span>足元の写真が、ご家族との思い出をつなぐ</span></div>
<div class="card"><b>披露宴の歓談中に</b><span>お写真やプロフィールを会場いっぱいに</span></div>
<p style="font-size:26px;color:#8fa3d6;line-height:1.7">※有料オプションの演出です。会場の設備や形に合わせてご提案します</p>
<p class="save">🔖 演出の参考に、保存しておいてください</p>
</div>''', 4, T))
s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
