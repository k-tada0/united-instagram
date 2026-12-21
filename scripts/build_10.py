"""第10弾: 5年間の長期フォロー＋コンテンツ定期追加（提案書 REASON 04・05、CASE 01）。使い方: python3 scripts/build_10.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p09_07', 'p09_08', 'p09_09']}
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({P['p09_09']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.25) 0%,rgba(10,18,48,.72) 45%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">結婚式場の方へ</span>
 <h1>導入して終わり<br>ではなく<br><span class="grad">5年間、進化し続ける</span></h1>
 <p class="lead" style="margin-top:30px">マッピングの「その後」の話です</p>
</div>''', 1, T))

s.append(page('''<div class="wrap"><div class="num">01 ─ よくある悩み</div>
<h2>導入したときの映像、<br><span class="grad">何年も同じまま</span>に<br>なっていませんか？</h2>
<div class="card ng"><b>機材を買い取ると…</b><span>コンテンツを追加するたびに制作費がかかり、導入当初の映像のままになりがちです</span></div>
<div class="card ng"><b>ある式場さまの例</b><span>6年前に導入。コンテンツ追加は1曲75万円、機材の一新は約1,500万円の見積りで、同じ映像のままに</span></div>
<p class="lead" style="margin-top:16px">見学に来るカップルにとっては<br>「いつも同じ演出」に見えてしまうことも。</p>
</div>''', 2, T))

s.append(page(f'''<div class="wrap compact"><div class="num">02 ─ コンテンツを定期追加</div>
<h2>同じ会場でも<br><span class="grad">毎年、新しい演出に</span></h2>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px">
 <div class="photo" style="height:230px;background-image:url({P['p09_07']})"></div>
 <div class="photo" style="height:230px;background-image:url({P['p09_08']})"></div>
 <div class="photo" style="height:230px;background-image:url({P['p09_09']})"></div>
</div><div class="cap">同じバンケットに映した、雰囲気の違う3つの演出</div>
<div class="card"><b>毎年コンテンツを追加</b><span>追加は契約に含まれるので、制作費を気にせず演出を新しくできます</span></div>
<div class="card"><b>オリジナルもご相談ください</b><span>会場さまだけのオーダー制作も承ります</span></div>
</div>''', 3, T))

s.append(page('''<style>
.tl{position:relative;padding-left:56px}
.tl:before{content:"";position:absolute;left:18px;top:10px;bottom:10px;width:4px;border-radius:2px;background:linear-gradient(180deg,#537dff,#6ad1ef)}
.tl>div{position:relative;margin-bottom:22px}
.tl>div:before{content:"";position:absolute;left:-48px;top:10px;width:24px;height:24px;border-radius:50%;background:#b1f3ff;box-shadow:0 0 0 6px rgba(177,243,255,.2)}
.tl b{display:block;font-size:36px;font-weight:800}
.tl span{display:block;font-size:28px;color:#cfd9f5;line-height:1.55;margin-top:4px}
</style><div class="wrap compact"><div class="num">03 ─ 5年間の長期フォロー</div>
<h2>契約の5年間、<br><span class="grad">ずっと伴走します</span></h2>
<div class="tl">
 <div><b>導入時：オペレート研修</b><span>機器の操作に加え、見学来館・施行での効果的な使い方まで</span></div>
 <div><b>毎年：定期点検＋コンテンツ追加</b><span>不具合がなくても年1回点検。演出も毎年新しく</span></div>
 <div><b>いつでも：365日LINEで対応</b><span>技術スタッフと直接やりとり。PCの不具合は遠隔で解決</span></div>
 <div><b>運用・集客のご相談も</b><span>式場運営の実績を活かし、使い方の提案までサポート</span></div>
</div>
<p class="save" style="margin-top:6px">🔖 機材の見直しのときに、保存して社内で共有してください</p>
</div>''', 4, T))

s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
