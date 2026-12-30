"""第19弾: 婚姻届製作所との共同企画（提案書 REASON 06）。使い方: python3 scripts/build_18.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'proposal/{k}.jpg') for k in ['p05_01', 'p12_15']}
paper = '''<style>
.pp{position:absolute;left:215px;top:95px;width:650px;height:560px;background:linear-gradient(160deg,#fff,#fdeef3);border-radius:18px;transform:rotate(-5deg);box-shadow:0 40px 90px rgba(0,0,0,.5),0 0 120px rgba(106,209,239,.25);color:#54407a;padding:44px 48px}
.pp.b{background:linear-gradient(160deg,#dfe9ff,#cfe9f7);transform:rotate(6deg) translate(26px,8px);box-shadow:0 30px 60px rgba(0,0,0,.4)}
.pp h3{font-size:62px;font-weight:900;letter-spacing:.35em;text-align:center;margin-bottom:26px;color:#4a3a78}
.pp .r{display:grid;grid-template-columns:110px 1fr 1fr;border-top:2px solid #cbbbe0}
.pp .r.z{border-bottom:2px solid #cbbbe0}
.pp .r div{height:66px;border-right:2px solid #cbbbe0;font-size:22px;display:flex;align-items:center;justify-content:center;color:#8a78b0}
.pp .r div:last-child{border-right:0}
.pp .ht{position:absolute;right:46px;bottom:34px;font-size:92px;line-height:1;color:#ff8fae}
.pp .ht2{position:absolute;left:52px;bottom:46px;font-size:46px;line-height:1;color:#8fb0ff}
</style>
<div class="pp b"></div>
<div class="pp"><h3>婚姻届</h3>
<div class="r"><div></div><div>夫になる人</div><div>妻になる人</div></div>
<div class="r"><div>氏名</div><div></div><div></div></div>
<div class="r"><div>住所</div><div></div><div></div></div>
<div class="r z"><div>本籍</div><div></div><div></div></div>
<div class="ht2">♥ ♥ ♥</div><div class="ht">♥</div></div>'''
s = []
s.append(page(f'''{paper}
<div class="wrap" style="justify-content:flex-end;padding-bottom:150px">
 <span class="tag">結婚式場の方へ</span>
 <h1 style="font-size:78px">結婚を控えたふたりと<br><span class="grad">出会うきっかけ</span>を</h1>
 <p class="lead" style="margin-top:26px">「婚姻届製作所」との共同企画のご紹介</p>
</div>''', 1, T))
s.append(page(f'''<div class="wrap compact"><div class="num">01 ─ 婚姻届製作所とは</div>
<h2>オリジナル婚姻届の<br><span class="grad">オンラインショップ</span></h2>
<div class="card" style="text-align:center;padding:36px"><span style="font-size:32px">ご購入いただいているカップル</span>
<div class="grad" style="font-size:112px;font-weight:900;line-height:1.25">年間1万組以上</div></div>
<div class="card"><b>当社代表が運営しています</b><span>だから、式場さまとの企画もスムーズにご一緒できます</span></div>
<div class="photo" style="height:300px;background-image:url({P['p05_01']});background-position:left 30%"></div><div class="cap" style="margin-bottom:0">披露宴会場でのマッピング演出例</div>
</div>''', 2, T))
s.append(page('''<style>
.fl{display:flex;gap:28px;align-items:center;background:rgba(255,255,255,.07);border:1.5px solid rgba(177,243,255,.25);border-radius:26px;padding:28px 34px}
.fl i{font-style:normal;flex:none;width:84px;height:84px;border-radius:24px;background:linear-gradient(135deg,#537dff,#6ad1ef);color:#0a1230;font-weight:900;font-size:42px;display:flex;align-items:center;justify-content:center}
.fl em{font-style:normal;font-size:25px;font-weight:700;color:#b1f3ff}
.fl b{display:block;font-size:38px;font-weight:800;margin:2px 0 4px}.fl span{display:block;font-size:28px;color:#cfd9f5;line-height:1.55}
.ar{text-align:center;font-size:32px;color:#6ad1ef;line-height:1;margin:12px 0}
</style><div class="wrap compact"><div class="num">02 ─ 企画の一例</div>
<h2>たとえば<br><span class="grad">挙式プレゼント企画</span></h2>
<div class="fl"><i>1</i><div><em>婚姻届製作所</em><b>カップルへご案内</b><span>婚姻届をご購入のおふたりに、<br>挙式プレゼント企画をお知らせします</span></div></div><div class="ar">▼</div>
<div class="fl"><i>2</i><div><em>結婚式場さま</em><b>挙式をプレゼント</b><span>会場の魅力を、実際に体験していただけます</span></div></div><div class="ar">▼</div>
<div class="fl"><i>3</i><div><em>その先へ</em><b>披露宴・パーティーのご相談</b><span>おふたりとの接点が、次のご成約のきっかけに</span></div></div>
<p style="font-size:25px;color:#8fa3d6;margin-top:24px">※企画の一例です。内容は式場さまとご相談して決めます</p>
</div>''', 3, T))
s.append(page(f'''<div class="wrap compact"><div class="num">03 ─ 演出と集客をセットで</div>
<h2>出会いから成約まで<br><span class="grad">一緒に考えます</span></h2>
<div class="photo" style="height:330px;background-image:url({P['p12_15']});background-position:center 45%"></div><div class="cap">チャペルのマッピング演出例</div>
<div class="card"><b>出会う</b><span>婚姻届製作所との共同企画で、<br>結婚を控えたカップルとの接点づくり</span></div>
<div class="card"><b>心をつかむ</b><span>下見来館時のマッピング体験で、会場の印象を残す</span></div>
<p class="save" style="margin-top:6px">🔖 集客の検討に、保存して社内で共有してください</p>
</div>''', 4, T))
s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
