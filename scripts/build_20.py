"""第21弾: 季節の演出カレンダー。使い方: python3 scripts/build_20.py <outdir>"""
import sys
from carousel_lib import page, render, img, troubles_page, products_page

T = 6
P = {k: img(f'video/{k}.jpg') for k in ['sakura', 'green', 'lights', 'orange']}
P['sea'] = img('proposal/p09_09.jpg')
t = lambda n: img(f'proposal/p33_t{n}.jpg')
def ph(k, h, pos='center'): return f'<div class="photo" style="height:{h}px;background-image:url({P[k]});background-position:{pos}"></div>'
s = []
s.append(page(f'''
<div style="position:absolute;left:0;right:0;top:0;height:800px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:6px">
<div style="background:url({P['sakura']}) 72% 60%/190%"></div><div style="background:url({P['sea']}) center 40%/cover"></div>
<div style="background:url({P['orange']}) 78% 60%/190%"></div><div style="background:url({P['lights']}) 20% 50%/cover"></div></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,0) 0%,rgba(10,18,48,0) 44%,rgba(10,18,48,.85) 56%,#0a1230 60%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:150px">
 <span class="tag">保存版</span>
 <h1>季節で選ぶ<br><span class="grad">マッピング演出</span></h1>
 <p class="lead" style="margin-top:26px">1月から12月までの映像カレンダー</p>
</div>''', 1, T))
def two(num, a, b, n):
    return page(f'''<div class="wrap compact"><div class="num">{num[0]}</div><h2>{num[1]}</h2>
{ph(*a[0])}<div class="cap">{a[1]}</div>{ph(*b[0])}<div class="cap" style="margin-bottom:0">{b[1]}</div></div>''', n, T)
s.append(two(('SPRING / SUMMER', 'やわらかな春<br><span class="grad">さわやかな夏</span>'),
  (('sakura', 370, 'center 62%'), '春：満開の桜を会場いっぱいに'), (('sea', 370, 'center 45%'), '夏：光が差し込む海の中へ'), 2))
s.append(two(('AUTUMN / WINTER', 'あたたかい秋<br><span class="grad">きらめく冬</span>'),
  (('orange', 370, 'center 62%'), '秋：夕焼け色の和柄で、ぬくもりのある空間に'), (('lights', 370, 'center 55%'), '冬：街のイルミネーションのような灯り'), 3))
M = [(1, '和柄', 73), (2, 'ハート', 50), (3, '桜', 91), (4, '桜', 91), (5, '新緑', 106), (6, 'バラ', 147),
     (7, 'ひまわり', 118), (8, '花火', 95), (9, '月夜', 72), (10, 'ハロウィン', 85), (11, '紅葉', 92), (12, 'クリスマス', 87)]
M[3] = (4, '春の花', 53)
cells = ''.join(f'<div class="m"><div class="p" style="background-image:url({t(n)})"></div><b>{m}月</b><span>{x}</span></div>' for m, x, n in M)
s.append(page(f'''<style>.cal{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px 18px}}.m{{text-align:center}}
.m .p{{height:186px;border-radius:22px;background-size:cover;background-position:center;border:1.5px solid rgba(177,243,255,.3)}}
.m b{{font-size:30px;font-weight:900;color:#b1f3ff;margin-right:8px}}.m span{{font-size:25px;color:#e6edff}}</style>
<div class="wrap compact"><div class="num">MAPPING CALENDAR</div>
<h2 style="margin-bottom:28px">12か月の<br><span class="grad">映像カレンダー</span></h2>
<div class="cal">{cells}</div>
<p style="font-size:24px;color:#8fa3d6;margin-top:20px">※操作画面にある映像の一例です。番号をタッチするだけで切り替わります</p>
<p class="save" style="margin-top:12px">🔖 保存して、季節の演出選びにお使いください</p></div>''', 4, T))
s.append(troubles_page(5, T))
s.append(products_page(6, T))
render(s, sys.argv[1])
