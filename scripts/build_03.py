"""第3弾: 1件ごとに利益が生まれる。使い方: python3 scripts/build_03.py <outdir>"""
import sys
from carousel_lib import page, render, img

T = 7
cover = img('proposal/p08_04.jpg')
NOTE = '※年間100組・5年契約、販売価格をレンタル料の2倍に設定し、全組にご採用いただいた場合の試算。下見来館での決定率アップの効果は含みません。'
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({cover}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.30) 0%,rgba(10,18,48,.75) 45%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">結婚式場の方へ</span>
 <h1>マッピングを<br>「コスト」から<br><span class="grad">「利益」へ</span></h1>
 <p class="lead" style="margin-top:36px">1件ごとの料金だから、<br>使うほど利益が生まれます</p>
</div>''', 1, T))

def box(label, val, sub, hl=False):
    v = f'<div class="grad" style="display:inline-block">{val}</div>' if hl else val
    return (f'<div class="card" style="flex:1;text-align:center;padding:30px 10px;margin:0">'
            f'<span style="font-size:26px;display:block">{label}</span>'
            f'<div style="font-size:62px;font-weight:900;margin:8px 0">{v}</div>'
            f'<span style="font-size:24px">{sub}</span></div>')
op = '<div style="font-size:50px;color:#6ad1ef;font-weight:900;align-self:center">{}</div>'
s.append(page('<div class="wrap"><div class="num">01 ─ しくみ</div><h2>差額が、そのまま<br><span class="grad">式場様の利益に</span></h2>'
  '<div style="display:flex;gap:14px">' + box('新郎新婦様へ<br>販売（例）', '6万', '円／1件') + op.format('−')
  + box('ユナイテッドへ<br>お支払い', '3万', '円／1件') + op.format('＝') + box('式場様の<br>利益', '3万', '円／1件', True) + '</div>'
  '<p class="lead" style="margin-top:44px">レンタル料は1件ごとのお支払い。演出メニューとして新郎新婦様へご販売いただくと、その差額が利益になります。</p>'
  '<p style="font-size:26px;color:#8fa3d6;margin-top:20px">※金額は一例です（プロジェクター2台の場合）。販売価格は式場様にてご設定ください。</p></div>', 2, T))

s.append(page(f'''<div class="wrap"><div class="num">02 ─ 年間でみると</div>
<h2>年間100組なら<br><span class="grad">年300万円</span>の利益</h2>
<div class="card" style="text-align:center;padding:46px 30px">
 <div style="font-size:40px;font-weight:700;line-height:1.9">1件あたりの利益 <span class="grad" style="font-size:56px;font-weight:900">3万円</span><br>× 年間 <span style="font-size:56px;font-weight:900">100組</span><br>＝ <span class="grad" style="font-size:72px;font-weight:900">300万円</span></div></div>
<p class="lead" style="margin-top:20px">機材を買うと「回収」から始まりますが、<br>レンタルなら1件目から利益です。</p>
<p style="font-size:24px;color:#8fa3d6;margin-top:18px">{NOTE}</p></div>''', 3, T))

def row(n, per, year):
    return (f'<div class="card" style="display:flex;align-items:center;justify-content:space-between;padding:26px 36px;margin-bottom:18px">'
            f'<b style="font-size:38px;margin:0">プロジェクター{n}台</b>'
            f'<span style="font-size:28px">1件 {per}万円</span>'
            f'<span style="font-size:52px;font-weight:900" class="grad">年{year}万円</span></div>')
s.append(page('<div class="wrap compact"><div class="num">03 ─ 規模別の試算</div><h2>台数が増えるほど<br><span class="grad">1件の利益も大きく</span></h2>'
  + row(2, 3, 300) + row(4, 4, 400) + row(6, 5, 500) + row(8, 6, 600)
  + f'<p style="font-size:24px;color:#8fa3d6;margin-top:10px">1件の利益×年間100組。{NOTE}</p></div>', 4, T))

def bar(n, total, h):
    return (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end">'
            f'<div style="font-size:34px;font-weight:900;margin-bottom:12px" class="grad">{total}</div>'
            f'<div style="width:100%;height:{h}px;border-radius:18px 18px 6px 6px;background:linear-gradient(180deg,#6ad1ef,#537dff)"></div>'
            f'<div style="font-size:26px;margin-top:14px;color:#cfd9f5">{n}台</div></div>')
s.append(page('<div class="wrap"><div class="num">04 ─ 5年間の累計</div><h2>5年間で<br><span class="grad">最大3,000万円</span></h2>'
  '<div style="display:flex;gap:30px;height:560px;align-items:flex-end;padding:0 10px">'
  + bar(2, '1,500万', 250) + bar(4, '2,000万', 333) + bar(6, '2,500万', 416) + bar(8, '3,000万', 500) + '</div>'
  + f'<p style="font-size:24px;color:#8fa3d6;margin-top:30px">プロジェクター台数別・5年間の累計利益。{NOTE}</p></div>', 5, T))

s.append(page('''<div class="wrap compact"><div class="num">05 ─ さらに</div>
<h2>利益のほかにも<br><span class="grad">うれしいポイント</span></h2>
<div class="card"><b>決定率アップは別に上乗せ</b><span>試算には、下見来館で見せることによる決定率アップの効果は含んでいません</span></div>
<div class="card"><b>使った分だけのお支払い</b><span>繁忙期は多く、閑散期は少なく。固定費ではなく変動費です</span></div>
<div class="card"><b>導入初期費用0円</b><span>機器・映像コンテンツ・マッピングデータ制作は0円。※設置工事費は式場様のご負担です</span></div>
</div>''', 6, T))

s.append(page('''<div class="wrap" style="justify-content:center;text-align:center">
<div class="num">CONTACT</div>
<h2 style="font-size:68px">まずは<br><span class="grad">無料相談</span>で<br>お気軽にどうぞ</h2>
<p class="lead" style="margin-bottom:40px">プロジェクター台数と年間組数に合わせて<br>プランをご提案します</p>
<div class="card" style="padding:40px"><b style="font-size:40px">資料請求・無料相談は</b><span style="font-size:34px">お電話・DM・HPのお問い合わせから</span>
<div style="font-size:52px;font-weight:900;margin-top:20px" class="grad">☎ 0120-61-0560</div></div>
<p style="font-size:30px;color:#8fa3d6;margin-top:16px">株式会社ユナイテッド｜united.jp.net</p>
<p class="save">🔖 保存して、社内での検討にお使いください</p>
</div>''', 7, T, last=True))
render(s, sys.argv[1])
