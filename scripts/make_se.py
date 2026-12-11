#!/usr/bin/env python3
"""オリジナル効果音（SE）を合成し、映像の場面転換に合わせて配置する。

  python3 scripts/make_se.py pack <出力フォルダ>          # 効果音を書き出す
  python3 scripts/make_se.py cues <動画> [しきい値0.3]    # 場面転換の時刻を表示
  python3 scripts/make_se.py track <動画> <style calm|pop> <出力wav>
      # 場面転換ごとに効果音を置いた音声トラックを作る（BGMと重ねて使う）

効果音: sparkle(きらめき) whoosh(シュッ) impact(ドン) rise(盛り上がり) chime(チャイム)
"""
import numpy as np, wave, sys, os, re, subprocess
SR = 44100
rng = np.random.default_rng(7)

def env(t, a, d): return (1 - np.exp(-t / max(a, 1e-4))) * np.exp(-t / d)

def sparkle(n=14, length=1.4):
    x = np.zeros((int(SR * length), 2))
    for i in range(n):
        f = rng.uniform(2500, 6500); st = rng.uniform(0, length * 0.55)
        t = np.arange(int(SR * 0.35)) / SR; s = 0.25 * np.sin(2*np.pi*f*t) * env(t, 0.002, 0.07)
        a = int(st * SR); pan = rng.uniform(0.15, 0.85)
        x[a:a+len(s), 0] += s * (1-pan); x[a:a+len(s), 1] += s * pan
    return x

def whoosh(length=0.8):
    t = np.arange(int(SR * length)) / SR
    n = rng.standard_normal(len(t))
    # 帯域を時間とともに上げる簡易フィルタ
    out = np.zeros_like(n); y = 0
    cut = 0.02 + 0.25 * np.sin(np.pi * t / length)
    for i in range(len(n)): y += cut[i] * (n[i] - y); out[i] = y
    e = np.sin(np.pi * t / length) ** 2
    pan = t / length
    s = 0.9 * out * e
    return np.stack([s * (1 - pan), s * pan], 1)

def impact(length=1.6):
    t = np.arange(int(SR * length)) / SR
    f = 40 + 120 * np.exp(-t * 18)
    body = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t * 3.5)
    click = rng.standard_normal(len(t)) * np.exp(-t * 60) * 0.4
    tail = rng.standard_normal(len(t)) * np.exp(-t * 4) * 0.05
    s = 0.9 * (body + click + tail)
    return np.stack([s, s], 1)

def rise(length=2.0):
    t = np.arange(int(SR * length)) / SR
    f = 200 * (2 ** (3 * t / length))
    tone = sum(np.sin(2*np.pi*np.cumsum(f*k)/SR)/k for k in (1, 2, 3))
    noise = rng.standard_normal(len(t)) * 0.3
    e = (t / length) ** 2
    s = 0.35 * (tone + noise) * e
    return np.stack([s, s], 1)

def chime(length=2.5):
    t = np.arange(int(SR * length)) / SR; x = np.zeros((len(t), 2))
    for i, m in enumerate([84, 88, 91, 96]):
        f = 440 * 2 ** ((m - 69) / 12); st = int(i * 0.09 * SR); tt = t[:len(t)-st]
        s = 0.22 * (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*2.76*f*tt)) * env(tt, 0.002, 0.6)
        pan = 0.3 + 0.13 * i; x[st:, 0] += s*(1-pan); x[st:, 1] += s*pan
    return x

SE = {"sparkle": sparkle, "whoosh": whoosh, "impact": impact, "rise": rise, "chime": chime}

def save(x, path):
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()

def cues(video, thr=0.3):
    err = subprocess.run(["ffmpeg","-hide_banner","-i",video,"-vf",f"scale=320:-1,select='gt(scene,{thr})',showinfo","-f","null","-"],
                         capture_output=True, text=True).stderr
    ts = [float(v) for v in re.findall(r"pts_time:([\d.]+)", err)]
    out = []
    for t in ts:  # 1.5秒以内の連続は1つにまとめる
        if not out or t - out[-1] > 1.5: out.append(t)
    return out

def track(video, style, path):
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",video],
                               capture_output=True, text=True).stdout)
    x = np.zeros((int(SR * (dur + 3)), 2))
    seq = ["whoosh", "sparkle", "impact", "sparkle"] if style == "pop" else ["sparkle", "chime"]
    vol = {"whoosh": 0.35, "sparkle": 0.3, "impact": 0.45, "rise": 0.3, "chime": 0.3}
    cs = cues(video)
    for i, t in enumerate(cs):
        name = seq[i % len(seq)]; s = SE[name](); s = s / (np.max(np.abs(s)) + 1e-9) * vol[name]
        start = t - (0.35 if name in ("whoosh", "rise") else 0.0)  # 転換の直前から鳴らす
        a = max(0, int(start * SR)); x[a:a+len(s)] += s[:len(x)-a]
    x = x[:int(SR * dur)]
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
    print(f"{len(cs)}か所に効果音: " + ", ".join(f"{t:.1f}s" for t in cs))

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pack":
        os.makedirs(sys.argv[2], exist_ok=True)
        for k, f in SE.items(): save(f(), os.path.join(sys.argv[2], f"se_{k}.wav")); print(k)
    elif cmd == "cues": print(cues(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.3))
    elif cmd == "track": track(sys.argv[2], sys.argv[3], sys.argv[4])
