"""リールを投稿する。使い方: python3 scripts/publish_reel.py posts/<フォルダ> [--publish] [--thumb 秒]
フォルダに reel.mp4 と caption.txt が必要。--publish が無いときは確認のみ（何も作らない）。"""
import os, re, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from publish import call, BASE

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    folder = sys.argv[1].rstrip("/")
    do_publish = "--publish" in sys.argv
    thumb = float(sys.argv[sys.argv.index("--thumb") + 1]) if "--thumb" in sys.argv else 0
    caption = open(os.path.join(folder, "caption.txt"), encoding="utf-8").read().strip()
    url = f"{BASE}/{folder}/reel.mp4"
    tags = re.findall(r"[#＃]\S+", caption)
    print("動画:", url); print(f"キャプション: {len(caption)}文字"); print(f"ハッシュタグ: {len(tags)}個", *tags)
    if len(tags) > 5:
        sys.exit("ハッシュタグは5個までです")
    if not do_publish:
        print("確認のみ（--publish を付けると投稿します）"); return
    uid = os.environ.get("IG_USER_ID", "17841408165346108")
    c = call("POST", f"{uid}/media", media_type="REELS", video_url=url, caption=caption,
             share_to_feed="true", thumb_offset=str(int(thumb * 1000)))["id"]
    print("コンテナ", c)
    for _ in range(60):
        st = call("GET", c, fields="status_code,status")
        print(" ", st.get("status_code"))
        if st.get("status_code") == "FINISHED": break
        if st.get("status_code") == "ERROR": sys.exit(f"動画処理エラー: {st}")
        time.sleep(10)
    else:
        sys.exit("処理が終わりませんでした")
    res = call("POST", f"{uid}/media_publish", creation_id=c)
    print("投稿しました:", res["id"], call("GET", res["id"], fields="permalink").get("permalink"))

if __name__ == "__main__":
    main()
