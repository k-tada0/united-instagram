# united-instagram

株式会社ユナイテッドの Instagram 投稿素材。ここの画像は Instagram API に渡す公開URLとして使います。
完成品の保管・社内確認は Lark「インスタグラム用」フォルダ。

- `posts/<番号-名前>/` … 投稿1本ぶん（01.jpg〜、caption.txt）
- `scripts/build_carousel.py` … HTML から 1080x1350 のスライド画像を作る
- `scripts/publish.py` … カルーセル投稿（`--publish` を付けたときだけ投稿。Meta統合ログインのトークンを IG_ACCESS_TOKEN に入れて graph.facebook.com を使う）

投稿は必ず担当者の OK を得てから行います。
