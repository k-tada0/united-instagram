"""第7弾: 買取とレンタルの比較（提案書 REASON 07）。使い方: python3 scripts/build_07.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
cover = img('proposal/p09_07.jpg')
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({cover}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.30) 0%,rgba(10,18,48,.75) 45%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">結婚式場の方へ</span>
 <h1>マッピング機材<br><span class="grad">買う？借りる？</span></h1>
 <p class="lead" style="margin-top:36px">買取とレンタルを<br>6つの項目で比べました</p>
</div>''', 1, T))

CSS_T = '''<style>
.cmp{display:grid;grid-template-columns:220px 1fr 1fr;gap:14px}
.cmp>div{border-radius:20px;padding:40px 22px;font-size:34px;line-height:1.5}
.cmp .h{font-size:30px;font-weight:800;text-align:center;padding:20px}
.cmp .k{background:rgba(177,243,255,.10);font-weight:800;font-size:32px;display:flex;align-items:center}
.cmp .buy{background:rgba(255,179,179,.08);border:1.5px solid rgba(255,179,179,.25);color:#ffd2d2}
.cmp .ren{background:rgba(83,125,255,.18);border:1.5px solid rgba(106,209,239,.5);color:#fff;font-weight:700}
</style>'''
def table(num, title, rows, n):
    cells = '<div></div><div class="h buy">機器を買い取る</div><div class="h ren">ユナイテッドの<br>レンタル</div>'
    for k, b, r in rows:
        cells += f'<div class="k">{k}</div><div class="buy">{b}</div><div class="ren">{r}</div>'
    return page(f'''{CSS_T}<div class="wrap compact"><div class="num">{num}</div><h2 style="margin-bottom:30px">{title}</h2>
<div class="cmp">{cells}</div></div>''', n, T)

s.append(table('01 ─ お金の比較', '<span class="grad">導入とランニング</span>', [
    ('初期費用', '数百万〜数千万円', '0円<br><span style="font-size:25px;font-weight:400">※工事費のみ式場様負担</span>'),
    ('故障・<br>消耗品', '修理費・交換費をその都度負担', '無償<br><span style="font-size:25px;font-weight:400">代替機への入れ替えも無償</span>'),
    ('コンテンツ<br>追加', '追加のたびに制作費', '毎年追加<br><span style="font-size:25px;font-weight:400">契約に含む</span>'),
], 2))
s.append(table('02 ─ 経営の比較', '<span class="grad">会計と収益</span>', [
    ('会計上の<br>扱い', '固定資産として計上・課税対象', '経費として計上可能'),
    ('費用の<br>発生', '使わなくても固定でかかる', '施行組数に応じた変動費'),
    ('収益性', '投資の回収が必要', '1件ごとに利益が生まれる'),
], 3))

s.append(page('''<div class="wrap" style="justify-content:center"><div class="num">03 ─ まとめ</div>
<h2>買取は<br>“出ていく費用”</h2>
<div class="card" style="text-align:center;padding:44px 30px"><span style="font-size:34px;line-height:1.8">ユナイテッドのレンタルは<br><b style="display:inline;font-size:52px" class="grad">導入したその日から<br>利益を生み続ける設備</b></span></div>
<p class="lead" style="margin-top:20px">機材の買い替え時期が近い会場さまも、<br>一度比べてみてください。</p></div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
