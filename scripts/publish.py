#!/usr/bin/env python3
"""Instagram へカルーセル投稿する（Instagram API・統合ログイン / graph.facebook.com）。

使い方:
  python3 scripts/publish.py posts/01-zero-cost            # 確認だけ（投稿しない）
  python3 scripts/publish.py posts/01-zero-cost --publish  # 実際に投稿する

環境変数:
  IG_ACCESS_TOKEN  Instagram のアクセストークン（必須）
  IG_USER_ID       Instagram のユーザーID（省略時は /me/assigned_instagram_accounts から取得）
  IG_API_VERSION   API バージョン（既定 v26.0）
  IMAGE_BASE_URL   画像の公開URLの先頭（既定 GitHub raw の main ブランチ）
"""
import json, os, re, sys, time, urllib.parse, urllib.request

VER = os.environ.get("IG_API_VERSION", "v26.0")
API = f"https://graph.facebook.com/{VER}"
BASE = os.environ.get("IMAGE_BASE_URL",
    "https://raw.githubusercontent.com/k-tada0/united-instagram/main")

def call(method, path, **params):
    params["access_token"] = os.environ["IG_ACCESS_TOKEN"]
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
    if method == "GET":
        req = urllib.request.Request(url + "?" + data.decode())
    else:
        req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"API error {e.code} on {path}: {e.read().decode()}")

def wait_ready(cid):
    for _ in range(30):
        st = call("GET", cid, fields="status_code").get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            sys.exit(f"container {cid} status {st}")
        time.sleep(3)
    sys.exit(f"container {cid} not ready")

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    folder = sys.argv[1].rstrip("/")
    do_publish = "--publish" in sys.argv
    imgs = sorted(f for f in os.listdir(folder) if f.lower().endswith(".jpg"))
    caption = open(os.path.join(folder, "caption.txt"), encoding="utf-8").read().strip()
    urls = [f"{BASE}/{folder}/{f}" for f in imgs]
    if not 2 <= len(urls) <= 20:
        sys.exit("カルーセルは画像2〜20枚が必要です")
    print("画像:", *urls, sep="\n  ")
    print(f"キャプション: {len(caption)}文字")
    tags = re.findall(r"[#＃]\S+", caption)
    print(f"ハッシュタグ: {len(tags)}個", *tags)
    if len(tags) > 5:
        sys.exit("ハッシュタグは5個までです（Instagramの上限）")
    alt_path = os.path.join(folder, "alt.txt")
    alts = open(alt_path, encoding="utf-8").read().strip().splitlines() if os.path.exists(alt_path) else []
    if alts:
        print(f"代替テキスト: {len(alts)}枚分")
    if not do_publish:
        print("確認のみ（--publish を付けると投稿します）")
        return
    uid = os.environ.get("IG_USER_ID")
    if not uid:
        accts = call("GET", "me/assigned_instagram_accounts", fields="id,username")["data"]
        acct = next(a for a in accts if a.get("username") == "united_jp")
        uid = acct["id"]
    print("投稿先:", uid)
    children = []
    for i, u in enumerate(urls):
        extra = {"alt_text": alts[i]} if i < len(alts) and alts[i].strip() else {}
        try:
            c = call("POST", f"{uid}/media", image_url=u, is_carousel_item="true", **extra)["id"]
        except Exception as e:
            if not extra:
                raise
            print("代替テキストなしで再試行:", e)
            c = call("POST", f"{uid}/media", image_url=u, is_carousel_item="true")["id"]
        wait_ready(c); children.append(c); print("子コンテナ", c)
    parent = call("POST", f"{uid}/media", media_type="CAROUSEL",
                  children=",".join(children), caption=caption)["id"]
    wait_ready(parent)
    res = call("POST", f"{uid}/media_publish", creation_id=parent)
    link = call("GET", res["id"], fields="permalink").get("permalink")
    print("投稿しました:", res["id"], link or "")

if __name__ == "__main__":
    main()
