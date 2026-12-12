"""投稿の届き方を確認する（instagram_manage_insights 権限が必要）。
使い方: python3 scripts/insights.py [日数=7] [投稿数=10]
アカウント全体のリーチ（フォロワー/フォロワー外）と、最近の投稿ごとのリーチ・保存・シェアを表示する。"""
import json, os, sys, time, urllib.parse, urllib.request

API = "https://graph.facebook.com/" + os.environ.get("IG_API_VERSION", "v26.0")
UID = os.environ.get("IG_USER_ID", "17841408165346108")

def get(path, **p):
    p["access_token"] = os.environ["IG_ACCESS_TOKEN"]
    with urllib.request.urlopen(f"{API}/{path}?{urllib.parse.urlencode(p)}") as r:
        return json.load(r)

def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    until = int(time.time()); since = until - days * 86400
    d = get(f"{UID}/insights", metric="reach,views", period="day", metric_type="total_value",
            breakdown="follow_type", since=since, until=until)
    print(f"■ アカウント全体（直近{days}日）")
    for m in d["data"]:
        tv = m["total_value"]
        parts = {r["dimension_values"][0]: r["value"] for b in tv["breakdowns"] for r in b.get("results", [])}
        print(f"  {m['name']}: 合計{tv.get('value')}  フォロワー{parts.get('FOLLOWER',0)} / フォロワー外{parts.get('NON_FOLLOWER',0)}")
    print(f"■ 最近の投稿{n}件")
    for x in get(f"{UID}/media", fields="id,media_type,timestamp,permalink", limit=n)["data"]:
        try:
            r = get(f"{x['id']}/insights", metric="reach,saved,shares")
            v = {m["name"]: m["values"][0]["value"] for m in r["data"]}
        except Exception as e:
            v = {"error": str(e)}
        print(f"  {x['timestamp'][:10]} {x['media_type']:15} リーチ{v.get('reach','-'):>4} 保存{v.get('saved','-')} シェア{v.get('shares','-')}  {x['permalink']}")

if __name__ == "__main__":
    main()
