"""第11弾: 商品紹介 入場演出の組み合わせ（ムービングライト・スモーク・レーザー・SPARKULAR×マッピング）。使い方: python3 scripts/build_11.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p16_21', 'p24_25', 'p08_04', 'p15_20']}
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({P['p16_21']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.15) 0%,rgba(10,18,48,.70) 48%,#0a1230 80%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">マッピング以外もユナイテッド</span>
 <h1>入場シーンは<br><span class="grad">“光の組み合わせ”</span><br>でつくる</h1>
 <p class="lead" style="margin-top:30px">照明・スモーク・レーザー・SPARKULAR</p>
</div>''', 1, T))

s.append(page(f'''<div class="wrap compact"><div class="num">01 ─ なぜ入場？</div>
<h2>披露宴の第一印象は<br><span class="grad">入場の数十秒</span></h2>
<div class="card"><b>ゲスト全員が扉に注目する瞬間</b><span>ここで空気が変わると、その後の演出まで心に残ります</span></div>
<div class="card"><b>1つの機材より、組み合わせ</b><span>映像・照明・スモーク・特殊効果を重ねることで、写真にも動画にも映える入場に</span></div>
<div class="photo" style="height:330px;background-image:url({P['p24_25']})"></div><div class="cap">光と映像を組み合わせた入場演出</div>
</div>''', 2, T))

s.append(page('''<style>
.st{display:flex;gap:26px;align-items:flex-start;margin-bottom:22px}
.st i{font-style:normal;flex:none;width:76px;height:76px;border-radius:22px;background:linear-gradient(135deg,#537dff,#6ad1ef);color:#0a1230;font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center}
.st b{display:block;font-size:38px;font-weight:800}
.st em{font-style:normal;font-size:26px;color:#b1f3ff;font-weight:700;display:block;margin:2px 0 4px}
.st span{display:block;font-size:28px;color:#cfd9f5;line-height:1.55}
</style><div class="wrap compact"><div class="num">02 ─ 組み合わせの一例</div>
<h2>入場を<br><span class="grad">4つの場面</span>で演出</h2>
<div class="st"><i>1</i><div><b>暗転してスモーク</b><em>スモークマシン</em><span>うっすら煙をためると、光の筋がくっきり見えます</span></div></div>
<div class="st"><i>2</i><div><b>扉が開いて、スポット</b><em>ムービングライト</em><span>おふたりを光で追いかけ、ドレスの白をきれいに</span></div></div>
<div class="st"><i>3</i><div><b>歩くあいだ、会場を包む</b><em>レーザー演出 × マッピング</em><span>光のラインと映像で、空間全体が動き出します</span></div></div>
<div class="st"><i>4</i><div><b>高砂で、クライマックス</b><em>SPARKULAR</em><span>火を使わない光の噴水で、拍手の瞬間を盛り上げます</span></div></div>
</div>''', 3, T))

s.append(page(f'''<div class="wrap compact"><div class="num">03 ─ まとめてご相談ください</div>
<h2>機材ごとではなく<br><span class="grad">演出まるごと</span>設計</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">
 <div class="photo" style="height:300px;background-image:url({P['p08_04']})"></div>
 <div class="photo" style="height:300px;background-image:url({P['p15_20']})"></div>
</div><div class="cap">光の噴水が立ちのぼる入場／ムービングライトと大階段</div>
<div class="card"><b>窓口はひとつ</b><span>映像・照明・特殊効果をまとめて提案するので、演出に統一感が出ます</span></div>
<div class="card"><b>今ある機材も活かせます</b><span>お使いの機材との組み合わせや、入れ替えのご相談もどうぞ</span></div>
</div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T, save_text='🔖 入場演出の見直しに、保存して社内で共有してください'))
render(s, sys.argv[1])
