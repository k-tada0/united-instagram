"""第6弾: 演出機材の健康診断チェックリスト（TDの質問例より）。使い方: python3 scripts/build_06.py <outdir>"""
import sys
from carousel_lib import page, render, img, products_page

T = 6
cover = img('proposal/p08_05.jpg')
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({cover}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.30) 0%,rgba(10,18,48,.75) 45%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">式場・ホテルご担当者さまへ</span>
 <h1>その機材、<br>大丈夫ですか？</h1>
 <p class="lead" style="margin-top:30px"><span class="grad" style="font-size:52px;font-weight:900">演出機材の健康診断</span><br>当てはまる項目をチェック✓</p>
</div>''', 1, T))

def checks(num, title, items, note=''):
    rows = ''.join(f'<div class="chk"><i>□</i><div><b>{q}</b><span>{a}</span></div></div>' for q, a in items)
    return page(f'''<div class="wrap compact"><div class="num">{num}</div>
<h2 style="margin-bottom:30px">{title}</h2>{rows}
<p style="font-size:26px;color:#8fa3d6;margin-top:8px">{note}</p></div>''', len(s) + 1, T)

s.append(checks('CHECK 1 ─ プロジェクター', '<span class="grad">プロジェクター</span>', [
    ('導入当初より映像が暗くなった', '→ ランプ交換、レーザー光源機への入れ替え'),
    ('電源が入らない・途中で消えることがある', '→ 点検、予備機の確保、機材の更新'),
    ('ファンの音が気になる', '→ 点検、静音モデルへの更新'),
    ('映像のぼやけ・色味・解像度が気になる', '→ 高解像度・高輝度機への更新、入力機器の見直し'),
], '✓が付いたら、そろそろ見直しどきかもしれません。'))

s.append(checks('CHECK 2 ─ プロジェクションマッピング', '<span class="grad">マッピング</span>', [
    ('映像や音楽のコンテンツが導入時のまま', '→ コンテンツの新規制作・リニューアル'),
    ('コントローラー（PC）の動作が不安定', '→ PC入れ替え、バックアップ環境の構築'),
    ('本番で「再生できない」「止まる」経験がある', '→ 保守契約、予備機、事前テスト体制'),
], '映像を新しくするだけで、下見来館の印象も変わります。'))

s.append(checks('CHECK 3 ─ ムービングライト', '<span class="grad">ムービングライト</span>', [
    ('以前より光量が落ちたと感じる', '→ ランプ交換、LED機への更新'),
    ('ランプ交換の費用が毎年かかっている', '→ LED化によるランニングコスト削減の試算'),
    ('動かない・反応しないことがある', '→ 修理、機材の更新'),
], 'LED機なら、ランプ交換の手間と費用を減らせます。'))

s.append(page('''<div class="wrap compact"><div class="num">NEXT ─ ✓が付いたら</div>
<h2>まずは<br><span class="grad">お気軽にご相談を</span></h2>
<p class="lead" style="margin-bottom:26px">次の3点を教えていただければ、<br>回答に合わせてご提案します。</p>
<div class="card"><b>① 今お使いの機材と台数</b><span>プロジェクター・ムービングライトなど</span></div>
<div class="card"><b>② 導入時期</b><span>おおよその年数で大丈夫です</span></div>
<div class="card"><b>③ 保守・メンテナンスの担当</b><span>自社／業者／そのつど手配 など</span></div>
<p style="font-size:28px;color:#dfe8ff;margin-top:6px">改修・リニューアルやイベントのご予定もお聞かせください。</p>
</div>''', 5, T))

s.append(products_page(6, T, save_text='🔖 保存して、機材の点検時にお使いください'))
render(s, sys.argv[1])
