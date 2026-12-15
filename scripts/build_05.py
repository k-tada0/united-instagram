"""第5弾: メンテナンスフリー。使い方: python3 scripts/build_05.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 7
cover = img('proposal/p09_07.jpg')
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({cover}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.30) 0%,rgba(10,18,48,.75) 45%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">結婚式場の方へ</span>
 <h1>機材の故障も<br>消耗品も<br><span class="grad">無償で対応</span></h1>
 <p class="lead" style="margin-top:36px">ユナイテッドの<br>「メンテナンスフリー」のしくみ</p>
</div>''', 1, T))

s.append(page('''<div class="wrap"><div class="num">01 ─ 買取の場合</div>
<h2>機材を買うと<br>こんな出費が…</h2>
<div class="card ng"><b>✕ 故障のたびに修理費</b><span>そのつど見積もり・支払いが発生</span></div>
<div class="card ng"><b>✕ ランプ・フィルター代</b><span>消耗品の交換費用が毎年かかる</span></div>
<div class="card ng"><b>✕ 修理中は演出できない</b><span>代わりの機材を自分で手配する必要も</span></div>
</div>''', 2, T))

s.append(page('''<div class="wrap compact"><div class="num">02 ─ ユナイテッドなら</div>
<h2>ランニングコストは<br><span class="grad">レンタル料だけ</span></h2>
<div class="card"><b>故障の修理は無償</b><span>契約期間中の機器の故障に無償で対応</span></div>
<div class="card"><b>代替機への入れ替えも無償</b><span>演出を止めずに運用を続けられます</span></div>
<div class="card"><b>消耗品もすべて込み</b><span>ランプ・フィルターなどの消耗品も無償</span></div>
<div class="card"><b>年1回の定期点検</b><span>不具合がなくても毎年点検を行います</span></div>
</div>''', 3, T))

s.append(page('''<div class="wrap compact"><div class="num">03 ─ もしものときも</div>
<h2>365日、<br><span class="grad">LINEですぐ相談</span></h2>
<div class="card"><b>技術スタッフと直接やりとり</b><span>LINE公式アカウントで、365日トラブルに対応</span></div>
<div class="card"><b>PCの不具合は遠隔で解決</b><span>不具合の確認や設定の調整もリモートで</span></div>
<div class="card"><b>オペレート研修つき</b><span>操作に加え、新規来館・施行時の効果的な使い方までご説明</span></div>
<div class="card"><b>タッチするだけの簡単操作</b><span>映像の番号をタッチするだけ。スタッフ誰でも扱えます</span></div>
</div>''', 4, T))

s.append(page('''<div class="wrap" style="justify-content:center"><div class="num">04 ─ まとめ</div>
<h2>「壊れたらどうしよう」が<br><span class="grad">なくなります</span></h2>
<div class="card" style="text-align:center;padding:40px"><span style="font-size:34px;line-height:1.9">修理費 <b style="display:inline;font-size:44px" class="grad">0円</b>　消耗品 <b style="display:inline;font-size:44px" class="grad">0円</b><br>代替機 <b style="display:inline;font-size:44px" class="grad">0円</b>　定期点検 <b style="display:inline;font-size:44px" class="grad">0円</b></span></div>
<p class="lead" style="margin-top:20px">安心して、毎日の施行と<br>下見来館に集中いただけます。</p>
<p style="font-size:24px;color:#8fa3d6;margin-top:16px">※契約期間中の常設レンタルの場合。設置工事費は式場様のご負担です。</p></div>''', 5, T))

s.append(troubles_page(6, T))
s.append(products_page(7, T))
render(s, sys.argv[1])
