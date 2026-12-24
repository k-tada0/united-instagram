"""第13弾: 料金プラン（提案書 PRICE、5年契約の一例）。使い方: python3 scripts/build_13.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p08_02', 'p12_14']}
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({P['p08_02']}) center 65%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.20) 0%,rgba(10,18,48,.72) 46%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">結婚式場の方へ</span>
 <h1>マッピングの料金<br><span class="grad">いくらかかる？</span></h1>
 <p class="lead" style="margin-top:30px">1件あたりのレンタル料を<br>表にまとめました</p>
</div>''', 1, T))

s.append(page('''<div class="wrap"><div class="num">01 ─ 料金のしくみ</div>
<h2>お支払いは<br><span class="grad">1件（1施行）ごと</span></h2>
<div class="card"><b>機器・映像の購入費は0円</b><span>プロジェクターなどの機器、映像コンテンツ、マッピングデータの制作費はかかりません<br>※設置工事費は式場さまのご負担です</span></div>
<div class="card"><b>2つの条件で決まります</b><span>① 投影する面の数（プロジェクターの台数）<br>② 年間の施行組数</span></div>
<div class="card"><b>下見来館での使用は無料</b><span>見学のたびに何度でもご覧いただけます</span></div>
</div>''', 2, T))

rows = [('2台', '1面', '3万円', '4.5万円', '6万円'), ('4台', '2面', '4万円', '6万円', '8万円'),
        ('6台', '3面', '5万円', '7.5万円', '10万円'), ('8台', '4面', '6万円', '9万円', '12万円')]
cells = '<div class="h">プロジェクター</div><div class="h">年間100組</div><div class="h">年間75組</div><div class="h">年間50組</div>'
for a, b, c, d, e in rows:
    cells += f'<div class="k">{a}<small>{b}に投影</small></div><div class="v">{c}</div><div class="v">{d}</div><div class="v">{e}</div>'
s.append(page(f'''<style>
.pt{{display:grid;grid-template-columns:250px 1fr 1fr 1fr;gap:10px}}
.pt>div{{border-radius:18px;text-align:center;padding:26px 8px}}
.pt .h{{font-size:28px;font-weight:800;color:#b1f3ff;padding:14px 4px}}
.pt .k{{background:rgba(177,243,255,.10);font-size:38px;font-weight:800;line-height:1.2}}
.pt .k small{{display:block;font-size:24px;font-weight:500;color:#cfd9f5;margin-top:4px}}
.pt .v{{background:rgba(83,125,255,.16);border:1.5px solid rgba(106,209,239,.4);font-size:44px;font-weight:900;display:flex;align-items:center;justify-content:center}}
.nt{{font-size:24px;color:#8fa3d6;line-height:1.7;margin-top:26px}}
</style><div class="wrap compact"><div class="num">02 ─ 料金プラン</div>
<h2>1件あたりの<br><span class="grad">レンタル料</span></h2>
<div class="pt">{cells}</div>
<p class="nt">※5年契約の一例です<br>※上記以外の組数・投影面数は個別にお見積りします<br>※設置工事費は式場さまのご負担です</p>
</div>''', 3, T))

s.append(page(f'''<div class="wrap compact"><div class="num">03 ─ 表の見かた</div>
<h2>例：年間100組・<br><span class="grad">プロジェクター2台</span>なら</h2>
<div class="card"><b>1件あたり3万円</b><span>固定費ではなく、施行組数に応じた変動費です</span></div>
<div class="card"><b>演出メニューとして販売すれば利益に</b><span>たとえば新郎新婦さまへ6万円で販売すると、1件あたり3万円が式場さまの利益に<br>※金額は一例。販売価格は式場さまで設定できます</span></div>
<div class="photo" style="height:210px;background-image:url({P['p12_14']})"></div><div class="cap">会場全体を包むマッピングの例</div>
<p class="save" style="margin-top:4px">🔖 導入の検討資料に、保存して社内で共有してください</p>
</div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
