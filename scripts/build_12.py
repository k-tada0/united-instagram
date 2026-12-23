"""第12弾: 有料オプションで単価アップ（提案書 REASON 08）。使い方: python3 scripts/build_12.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p05_01', 'p09_07', 'p08_02']}
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({P['p05_01']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.20) 0%,rgba(10,18,48,.72) 46%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">結婚式場の方へ</span>
 <h1>マッピングで<br><span class="grad">披露宴の単価アップ</span></h1>
 <p class="lead" style="margin-top:30px">新郎新婦さまに選んでいただける<br>2つの有料オプション</p>
</div>''', 1, T))

s.append(page('''<div class="wrap"><div class="num">01 ─ 考え方</div>
<h2>常設の演出に<br><span class="grad">“ふたりらしさ”</span>を足す</h2>
<div class="card"><b>標準の演出はそのまま</b><span>季節やテーマの映像は、常設マッピングで毎回お使いいただけます</span></div>
<div class="card"><b>＋αをオプションに</b><span>お写真やメッセージ、オリジナル映像を追加メニューとしてご提案。1組あたりの単価アップにつながります</span></div>
<div class="card"><b>販売価格は式場さまで設定</b><span>プランやパッケージに合わせて、自由に組み込めます</span></div>
</div>''', 2, T))

s.append(page(f'''<div class="wrap compact"><div class="num">02 ─ 2つのオプション</div>
<h2>選べる<br><span class="grad">特別なマッピング</span></h2>
<div class="photo" style="height:300px;background-image:url({P['p05_01']})"></div><div class="cap">壁一面にメッセージを映す演出</div>
<div class="card"><b>OPTION 01　写真・テキスト入り</b><span>おふたりのお写真やメッセージ、プロフィールを映像に組み込み。入場や歓談中に、ゲストの心に残る演出を</span></div>
<div class="card"><b>OPTION 02　完全オリジナル</b><span>ふたりの出会いや想いをもとに、ゼロから企画・制作。世界にひとつだけの演出です</span></div>
</div>''', 3, T))

s.append(page(f'''<div class="wrap compact"><div class="num">03 ─ おすすめの使いどころ</div>
<h2>こんな場面で<br><span class="grad">提案しやすい</span></h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">
 <div class="photo" style="height:260px;background-image:url({P['p09_07']})"></div>
 <div class="photo" style="height:260px;background-image:url({P['p08_02']})"></div>
</div><div class="cap">文字やイラストを映像に組み込んだ演出の例</div>
<div class="card"><b>入場・お色直しの再入場</b><span>おふたりの名前やメッセージで、会場全体がお迎えムードに</span></div>
<div class="card"><b>歓談中・プロフィール紹介</b><span>お写真を空間いっぱいに映して、ゲストとの会話のきっかけに</span></div>
<p class="save">🔖 プラン見直しの参考に、保存して社内で共有してください</p>
</div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
