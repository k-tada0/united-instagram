"""第4弾: ギャラリー（バンケットマッピング）。使い方: python3 scripts/build_04.py <outdir>"""
import sys
from carousel_lib import page, render, img

T = 7
P = {k: img(f'proposal/{k}.jpg') for k in ['p08_02', 'p08_03', 'p08_04', 'p08_05', 'p08_06', 'p09_08', 'p09_09', 'p15_20', 'p16_21']}
s = []
s.append(page(f'''
<div style="position:absolute;inset:0;background:url({P['p16_21']}) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,48,.20) 0%,rgba(10,18,48,.70) 48%,#0a1230 80%)"></div>
<div class="wrap" style="justify-content:flex-end;padding-bottom:170px">
 <span class="tag">披露宴の演出アイデア</span>
 <h1>同じ会場が<br><span class="grad">まるで別世界に</span></h1>
 <p class="lead" style="margin-top:36px">バンケットの<br>プロジェクションマッピング集</p>
</div>''', 1, T))

def tile(k, label, h):
    return f'<div><div class="photo" style="height:{h}px;background-image:url({P[k]})"></div><div class="cap" style="margin:10px 0 0">{label}</div></div>'
s.append(page('<div class="wrap compact"><div class="num">01 ─ テーマで生まれ変わる</div><h2 style="margin-bottom:30px">季節やテーマで<br><span class="grad">シーンを切り替え</span></h2>'
  '<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px">'
  + tile('p08_02', '夜空にお城が浮かぶ演出', 300) + tile('p08_03', '星が降る披露宴会場', 300)
  + tile('p08_04', '光の噴水が立ちのぼる入場', 300) + tile('p08_05', '金色に輝く華やかなシーン', 300)
  + '</div></div>', 2, T))

def big(num, title, k, cap, k2=None, cap2=None):
    second = f'<div class="photo" style="height:400px;background-image:url({P[k2]})"></div><div class="cap">{cap2}</div>' if k2 else ''
    h = 400 if k2 else 620
    return page(f'''<div class="wrap compact"><div class="num">{num}</div><h2 style="margin-bottom:30px">{title}</h2>
<div class="photo" style="height:{h}px;background-image:url({P[k]})"></div><div class="cap">{cap}</div>{second}</div>''', len(s) + 1, T)
s.append(big('02 ─ 空間まるごと', '会場全体が<br><span class="grad">海の中へ</span>', 'p09_09', '壁一面が水中の世界に', 'p09_08', '緑あふれる演出にも切り替えられます'))
s.append(big('03 ─ 照明と組み合わせて', 'ムービングライトと<br><span class="grad">大階段</span>', 'p15_20', '光と映像で、入場シーンをドラマチックに', 'p16_21', '会場の造りを生かして演出を設計します'))
s.append(big('04 ─ ゲストのお迎えに', 'Welcomeで<br><span class="grad">ゲストをお迎え</span>', 'p08_06', '開宴前から、会場を特別な空間に'))

s.append(page('''<div class="wrap compact"><div class="num">05 ─ おすすめの使いどころ</div>
<h2>披露宴の<br><span class="grad">見せ場</span>をつくる</h2>
<div class="card"><b>ゲストのお迎え</b><span>開宴前の待ち時間から、会場の雰囲気づくりに</span></div>
<div class="card"><b>新郎新婦様のご入場前</b><span>照明を落として、入場への期待を高める演出に</span></div>
<div class="card"><b>お色直しの再入場</b><span>テーマを切り替えて、後半の盛り上がりに</span></div>
<div class="card"><b>毎年オリジナル映像を追加</b><span>演出が古くならず、下見来館でも新鮮に見せられます</span></div>
</div>''', 6, T))

s.append(page('''<div class="wrap" style="justify-content:center;text-align:center">
<div class="num">CONTACT</div>
<h2 style="font-size:68px">御社の会場でも<br><span class="grad">無料デモ</span>で<br>体感してください</h2>
<p class="lead" style="margin-bottom:40px">全国どこでも、実際の会場でデモを行います</p>
<div class="card" style="padding:40px"><b style="font-size:40px">資料請求・無料相談は</b><span style="font-size:34px">お電話・DM・HPのお問い合わせから</span>
<div style="font-size:52px;font-weight:900;margin-top:20px" class="grad">☎ 0120-61-0560</div></div>
<p style="font-size:30px;color:#8fa3d6;margin-top:16px">株式会社ユナイテッド｜united.jp.net</p>
<p class="save">🔖 気に入った演出は保存しておいてください</p>
</div>''', 7, T, last=True))
render(s, sys.argv[1])
