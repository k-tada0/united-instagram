"""第8弾: 商品紹介P1 ムービングライト（2026-11-23の自社投稿の内容を発展）。使い方: python3 scripts/build_08.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p15_20', 'p16_21', 'p24_25']}
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({P['p15_20']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.20) 0%,rgba(10,18,48,.70) 48%,#0a1230 80%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">マッピング以外もユナイテッド</span>
 <h1>ドレスの白を<br><span class="grad">“純白”に見せる</span><br>ムービングライト</h1>
</div>''', 1, T))

s.append(page('''<div class="wrap"><div class="num">01 ─ よくある悩み</div>
<h2>照明を当てると<br>ドレスが青白い…？</h2>
<div class="card ng"><b>一般的な灯体は「RGBW」</b><span>赤・緑・青＋白の4色で光をつくります</span></div>
<div class="card ng"><b>この「白」が青白く見えがち</b><span>冷たい印象になり、ドレス本来の白さが伝わりにくいことがあります</span></div>
<p class="lead" style="margin-top:20px">せっかくのドレス姿、<br>一番きれいな白で見せたいですよね。</p>
</div>''', 2, T))

s.append(page(f'''<div class="wrap compact"><div class="num">02 ─ ユナイテッドの提案</div>
<h2>「RGBL」の<br><span class="grad">ムービングライト</span></h2>
<div class="card"><b>赤・緑・青＋ライム（L）</b><span>ライムを組み合わせて白をつくるので、青白くならない“純白”に</span></div>
<div class="card"><b>ドレスを選ばない</b><span>纏うドレスを選ばず、その美しさを際立たせます</span></div>
<div class="photo" style="height:290px;background-image:url({P['p24_25']})"></div><div class="cap">光と映像を組み合わせた入場演出</div>
<p style="font-size:24px;color:#8fa3d6">納品実績：SilverStar Neptune 300 WBS（NW3）</p>
</div>''', 3, T))

s.append(page(f'''<div class="wrap compact"><div class="num">03 ─ マッピングと組み合わせて</div>
<h2>光×映像で<br><span class="grad">見せ場をつくる</span></h2>
<div class="photo" style="height:440px;background-image:url({P['p16_21']})"></div><div class="cap">大階段をムービングライトと映像で彩る演出</div>
<div class="card"><b>入場・お色直し・ファーストダンス</b><span>マッピングと照明をセットで設計できるので、演出に統一感が出ます</span></div>
</div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T, save_text='🔖 照明の見直しに、保存しておいてください'))
render(s, sys.argv[1])
