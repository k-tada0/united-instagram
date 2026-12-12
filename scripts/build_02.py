"""第2弾: 獲得組数＝来館数×決定率。使い方: python3 scripts/build_02.py <outdir>"""
import sys
from carousel_lib import page, render, img

T = 7
cover = img('proposal/p08_02.jpg')
sea = img('proposal/p09_09.jpg')
star = img('proposal/p11_12.jpg')
s = []
# 1 cover
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({cover}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.30) 0%,rgba(10,18,48,.75) 45%,#0a1230 78%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">結婚式場の方へ</span>
 <h1>成約を増やす<br>カギは<br><span class="grad">「決定率」</span></h1>
 <p class="lead" style="margin-top:36px">下見来館の“体験”で<br>決定率を上げる考え方</p>
</div>''', 1, T))
# 2 formula
s.append(page('''<div class="wrap"><div class="num">01 ─ 成約の公式</div>
<h2>獲得組数は<br>この掛け算で決まる</h2>
<div class="card" style="text-align:center;padding:46px 30px">
 <div style="display:flex;align-items:center;justify-content:center;gap:22px;font-weight:900">
  <div><div style="font-size:58px">来館数</div></div>
  <div style="font-size:56px;color:#6ad1ef">×</div>
  <div><div style="font-size:58px" class="grad">決定率</div></div>
  <div style="font-size:56px;color:#6ad1ef">＝</div>
  <div><div style="font-size:58px">獲得組数</div></div>
 </div></div>
<p class="lead" style="margin-top:30px">来館数を増やすか、決定率を上げるか。<br>打ち手はこの2つです。</p>
<div class="card" style="margin-top:34px"><b style="font-size:34px;color:#b1f3ff">たとえば来館100組なら</b>
<span style="font-size:34px;line-height:1.8">決定率30% → <b style="display:inline;font-size:40px">30組</b><br>決定率40% → <b style="display:inline;font-size:40px" class="grad">40組</b></span></div>
<p style="font-size:26px;color:#8fa3d6">※数字は説明のための例です</p>
</div>''', 2, T))
# 3 compare
s.append(page('''<div class="wrap"><div class="num">02 ─ 2つの打ち手</div>
<h2>決定率は<br><span class="grad">会場で上げられる</span></h2>
<div class="card ng"><b>来館数を増やす</b><span>広告費をかけて増やすもの。<br>費用をかけ続ける必要があります</span></div>
<div class="card"><b style="color:#b1f3ff">決定率を上げる</b><span>来館されたお客様の“体験”で<br>引き上げられるもの</span></div>
<p class="lead" style="margin-top:40px">同じ来館数でも、決定率が上がれば<br>獲得組数は増えます。</p>
</div>''', 3, T))
# 4 flow
def step(t, sub=''):
    return f'<div class="card" style="text-align:center;padding:24px 30px;margin-bottom:0"><b style="font-size:40px;margin:0">{t}</b>{f"<span>{sub}</span>" if sub else ""}</div>'
arrow = '<div style="text-align:center;font-size:40px;color:#6ad1ef;margin:8px 0">↓</div>'
s.append(page('<div class="wrap compact"><div class="num">03 ─ 下見来館で起きること</div><h2>見学のその場で<br><span class="grad">当日を思い描ける</span></h2>'
  + step('来館・会場見学') + arrow + step('マッピングを体験', '会場が演出で一変する瞬間を見る') + arrow
  + step('本番当日をイメージ', '「ここで、こんな演出ができる」') + arrow + step('ご成約') + '</div>', 4, T))
# 5 why rental
s.append(page('''<div class="wrap compact"><div class="num">04 ─ ユナイテッドなら</div>
<h2>常設だから<br><span class="grad">見学のたびに見せられる</span></h2>
<div class="card"><b>下見来館時の使用は無料</b><span>見学でのご使用に料金はかかりません</span></div>
<div class="card"><b>常設で、何度でも</b><span>機材を毎回設置せず、来館のたびにご覧いただけます</span></div>
<div class="card"><b>見せ方の研修つき</b><span>新規来館・フェアで成約につなげる使い方までお伝えします</span></div>
</div>''', 5, T))
# 6 gallery
s.append(page(f'''<div class="wrap compact"><div class="num">05 ─ 見学で体験いただける演出</div>
<h2 style="margin-bottom:28px">こんな空間を<br>その場で体感</h2>
<div class="photo" style="height:340px;background-image:url({sea})"></div><div class="cap">バンケットが海の中へ</div>
<div class="photo" style="height:340px;background-image:url({star})"></div><div class="cap">チャペルに満天の星空</div>
</div>''', 6, T))
# 7 CTA
s.append(page('''<div class="wrap" style="justify-content:center;text-align:center">
<div class="num">CONTACT</div>
<h2 style="font-size:68px">まずは<br><span class="grad">無料デモ</span>で<br>体感してください</h2>
<p class="lead" style="margin-bottom:40px">全国どこでも、実際の会場でデモを行います</p>
<div class="card" style="padding:40px"><b style="font-size:40px">資料請求・無料相談は</b><span style="font-size:34px">お電話・DM・HPのお問い合わせから</span>
<div style="font-size:52px;font-weight:900;margin-top:20px" class="grad">☎ 0120-61-0560</div></div>
<p style="font-size:30px;color:#8fa3d6;margin-top:16px">株式会社ユナイテッド｜united.jp.net</p>
<p class="save">🔖 保存して、社内での検討にお使いください</p>
</div>''', 7, T, last=True))
render(s, sys.argv[1])
