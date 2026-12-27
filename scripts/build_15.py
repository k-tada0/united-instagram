"""第16弾: タッチパネルで簡単操作・遠隔サポート（提案書 p33・p24）。使い方: python3 scripts/build_15.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p33_28', 'p33_grid', 'p33_t91', 'p33_t118', 'p33_t92', 'p33_t87']}
s = []
s.append(page(f'''
<div style="position:absolute;left:0;right:0;top:0;height:800px;background:url({P['p33_grid']}) left top/auto 860px"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,0) 0%,rgba(10,18,48,.12) 34%,rgba(10,18,48,.9) 54%,#0a1230 60%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:150px">
 <span class="tag">結婚式場の方へ</span>
 <h1>マッピングの操作<br><span class="grad">番号をタッチ</span><br>するだけ</h1>
 <p class="lead" style="margin-top:26px">会場スタッフの誰でも扱えます</p>
</div>''', 1, T))

s.append(page(f'''<div class="wrap compact"><div class="num">01 ─ 実際の操作画面</div>
<h2>映像を選んで<br><span class="grad">タッチで切り替え</span></h2>
<div class="photo" style="height:645px;background-image:url({P['p33_28']});background-size:100% 100%"></div><div class="cap">操作画面の一例</div>
<div class="card" style="margin-bottom:0"><b>フェードも投影面もボタンひとつ</b><span>フェードイン・アウトも、投影する面の切り替えも<br>同じ画面で操作できます</span></div>
</div>''', 2, T))

tiles = "".join(f'<div><div class="photo" style="height:213px;background-image:url({P[k]})"></div><div class="cap" style="text-align:center;margin-bottom:0">{t}</div></div>'
    for k, t in [('p33_t91', '春の桜'), ('p33_t118', '夏のひまわり'), ('p33_t92', '秋の紅葉'), ('p33_t87', 'クリスマス')])
s.append(page(f'''<div class="wrap compact"><div class="num">02 ─ 現場での使いやすさ</div>
<h2>季節の演出も<br><span class="grad">その場ですぐ</span></h2>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:36px">{tiles}</div>
<div class="card"><b>下見のご案内中にも</b><span>お客様の好みや季節に合わせて、<br>その場で映像を切り替えてご覧いただけます</span></div>
<div class="card"><b>オペレート研修つき</b><span>機器の操作に加えて、新規来館時・施行時の<br>効果的な使い方までご説明します</span></div>
</div>''', 3, T))

s.append(page('''<div class="wrap compact"><div class="num">03 ─ 遠隔サポート</div>
<h2>困ったときも<br><span class="grad">遠隔でサポート</span></h2>
<div class="card"><b>不具合の確認・設定の調整</b><span>遠隔で対応し、トラブルの際もすぐにサポートします</span></div>
<div class="card"><b>オリジナル映像の入れ込み</b><span>新郎新婦さまのオリジナルマッピングも、<br>データを遠隔で入れ込めます<br>※ネット回線が必要です</span></div>
<div class="card"><b>365日、LINEでやりとり</b><span>LINE公式アカウントで、<br>技術スタッフに直接ご相談いただけます</span></div>
<p class="save">🔖 導入の検討資料に、保存して社内で共有してください</p>
</div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
