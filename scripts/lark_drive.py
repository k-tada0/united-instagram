#!/usr/bin/env python3
"""Larkドライブの簡易操作（LARK_APP_ID / LARK_APP_SECRET を使う）。
  python3 scripts/lark_drive.py ls <folder_token>
  python3 scripts/lark_drive.py mkdir <parent_token> <名前>
  python3 scripts/lark_drive.py upload <folder_token> <ファイル>...
  python3 scripts/lark_drive.py download <file_token> <保存先>
"""
import os, sys, json, uuid, urllib.request
API = "https://open.larksuite.com/open-apis"

def token():
    d = json.dumps({"app_id": os.environ["LARK_APP_ID"], "app_secret": os.environ["LARK_APP_SECRET"]}).encode()
    r = urllib.request.Request(f"{API}/auth/v3/tenant_access_token/internal", d, {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r))["tenant_access_token"]

H = None
def req(method, path, data=None, headers=None, raw=False):
    global H
    H = H or {"Authorization": "Bearer " + token()}
    r = urllib.request.Request(API + path, data, {**H, **(headers or {})}, method=method)
    try:
        with urllib.request.urlopen(r, timeout=300) as resp:
            return resp.read() if raw else json.load(resp)
    except urllib.error.HTTPError as e:
        sys.exit(f"Lark error {e.code}: {e.read()[:500]!r}")

def ls(folder):
    out, page = [], ""
    while True:
        r = req("GET", f"/drive/v1/files?folder_token={folder}&page_size=200" + (f"&page_token={page}" if page else ""))
        out += r["data"].get("files", [])
        if not r["data"].get("has_more"): return out
        page = r["data"]["next_page_token"]

def mkdir(parent, name):
    r = req("POST", "/drive/v1/files/create_folder", json.dumps({"name": name, "folder_token": parent}).encode(),
            {"Content-Type": "application/json; charset=utf-8"})
    return r["data"]["token"]

def upload(folder, path, name=None):
    name = name or os.path.basename(path); body = open(path, "rb").read()
    if len(body) > 20 * 1024 * 1024:
        return upload_big(folder, name, body)
    b = uuid.uuid4().hex; parts = []
    for k, v in [("file_name", name), ("parent_type", "explorer"), ("parent_node", folder), ("size", str(len(body)))]:
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="file"\r\nContent-Type: application/octet-stream\r\n\r\n'.encode() + body + b"\r\n")
    parts.append(f"--{b}--\r\n".encode())
    r = req("POST", "/drive/v1/files/upload_all", b"".join(parts), {"Content-Type": f"multipart/form-data; boundary={b}"})
    if r.get("code") != 0: sys.exit(f"upload失敗 {name}: {r}")
    return r["data"]["file_token"]

def _multipart(fields, blob):
    b = uuid.uuid4().hex; parts = []
    for k, v in fields:
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="file"\r\nContent-Type: application/octet-stream\r\n\r\n'.encode() + blob + b"\r\n")
    parts.append(f"--{b}--\r\n".encode())
    return b"".join(parts), {"Content-Type": f"multipart/form-data; boundary={b}"}

def upload_big(folder, name, body):
    """20MB超: upload_prepare → upload_part → upload_finish"""
    r = req("POST", "/drive/v1/files/upload_prepare", json.dumps({"file_name": name, "parent_type": "explorer",
            "parent_node": folder, "size": len(body)}).encode(), {"Content-Type": "application/json; charset=utf-8"})
    if r.get("code") != 0: sys.exit(f"upload_prepare失敗 {name}: {r}")
    d = r["data"]; uid, bs, n = d["upload_id"], d["block_size"], d["block_num"]
    for i in range(n):
        blob = body[i * bs:(i + 1) * bs]
        data, h = _multipart([("upload_id", uid), ("seq", str(i)), ("size", str(len(blob)))], blob)
        r = req("POST", "/drive/v1/files/upload_part", data, h)
        if r.get("code") != 0: sys.exit(f"upload_part失敗 {i}: {r}")
    r = req("POST", "/drive/v1/files/upload_finish", json.dumps({"upload_id": uid, "block_num": n}).encode(),
            {"Content-Type": "application/json; charset=utf-8"})
    if r.get("code") != 0: sys.exit(f"upload_finish失敗: {r}")
    return r["data"]["file_token"]

def download(tok, dest):
    open(dest, "wb").write(req("GET", f"/drive/v1/files/{tok}/download", raw=True))

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "ls":
        for f in ls(sys.argv[2]): print(f["type"], f["token"], f["name"])
    elif cmd == "mkdir": print(mkdir(sys.argv[2], sys.argv[3]))
    elif cmd == "upload":
        for p in sys.argv[3:]: print(upload(sys.argv[2], p), p)
    elif cmd == "download": download(sys.argv[2], sys.argv[3]); print(sys.argv[3])
