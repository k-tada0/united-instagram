#!/usr/bin/env python3
"""オリジナルBGMを合成する（著作権フリー：すべてプログラムで生成）。

使い方:
  python3 scripts/make_bgm.py calm out.wav [秒]   # オルゴール系（ゆったりした映像向け）
  python3 scripts/make_bgm.py pop  out.wav [秒]   # ポップ系（動きの速い映像向け）
  python3 scripts/make_bgm.py auto out.wav 動画.mp4  # 映像の動きを測って自動で選ぶ
"""
import numpy as np, wave, sys, subprocess, re

SR = 44100
def nf(m): return 440 * 2 ** ((m - 69) / 12)

def add(buf, start, sig, pan=0.5):
    s = int(start * SR); e = min(len(buf), s + len(sig))
    if e > s:
        buf[s:e, 0] += sig[:e - s] * (1 - pan) * 2 ** 0.5
        buf[s:e, 1] += sig[:e - s] * pan * 2 ** 0.5

def bell(f, length=2.0, amp=0.1, decay=2.2):
    t = np.arange(int(SR * length)) / SR
    env = np.exp(-t * decay) * (1 - np.exp(-t * 200))
    s = np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*3) + 0.12*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*5)
    return amp * env * s

def pad(freqs, length, amp=0.05, attack=1.2):
    t = np.arange(int(SR * length)) / SR
    env = np.minimum(1, t / attack) * np.minimum(1, (length - t) / attack)
    s = sum(np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*f*1.003*t) for f in freqs)
    return amp * env * s / len(freqs)

def pluck(f, length=0.35, amp=0.12):
    t = np.arange(int(SR * length)) / SR
    env = np.exp(-t * 9) * (1 - np.exp(-t * 400))
    saw = sum(np.sin(2*np.pi*f*k*t) / k for k in range(1, 7))
    return amp * env * saw

def kick(amp=0.5):
    t = np.arange(int(SR * 0.3)) / SR
    f = 50 + 90 * np.exp(-t * 30)
    return amp * np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t * 9)

def snare(amp=0.18, rng=np.random.default_rng(1)):
    t = np.arange(int(SR * 0.2)) / SR
    return amp * (rng.standard_normal(len(t)) * np.exp(-t * 22) + 0.5*np.sin(2*np.pi*190*t)*np.exp(-t*25))

def hat(amp=0.05, rng=np.random.default_rng(2)):
    t = np.arange(int(SR * 0.05)) / SR
    n = rng.standard_normal(len(t)); n = np.diff(n, prepend=0)
    return amp * n * np.exp(-t * 80)

def bass(f, length, amp=0.16):
    t = np.arange(int(SR * length)) / SR
    env = np.minimum(1, t / 0.01) * np.exp(-t * 3)
    return amp * env * (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t))

PROG = [[48,55,64,67],[47,55,62,67],[45,52,60,64],[41,53,57,60]]  # C G/B Am F

def calm(seconds):
    beat = 60 / 72; bar = 4 * beat
    n = int(np.ceil(seconds / bar)); x = np.zeros((int(SR * (n * bar + 3)), 2))
    for b in range(n):
        ch = PROG[b % 4]; t0 = b * bar
        add(x, t0, pad([nf(m) for m in ch], bar + 1.0))
        add(x, t0, bell(nf(ch[0] - 12), 3.5, 0.12))
        for i, k in enumerate([0,1,2,3,2,1,2,3]):
            add(x, t0 + i*beat/2, bell(nf(ch[k] + 12), 2.0, 0.10), 0.3 + 0.4*(i % 2))
        if b % 8 >= 4:
            for j, m in enumerate({0:[76,74],1:[74,72],2:[72,71],3:[69,72]}[b % 4]):
                add(x, t0 + j*2*beat, bell(nf(m), 2.5, 0.13))
    return x

def pop(seconds):
    beat = 60 / 120; bar = 4 * beat
    n = int(np.ceil(seconds / bar)); x = np.zeros((int(SR * (n * bar + 2)), 2))
    prog = [[48,55,64,67],[43,55,62,67],[45,52,60,64],[41,53,57,60]]  # C G Am F
    mel = [[72,74,76,79,76,74,72,74],[74,76,79,81,79,76,74,71],[72,76,79,76,72,71,69,71],[69,72,77,76,74,72,74,76]]
    for b in range(n):
        ch = prog[b % 4]; t0 = b * bar; intro = b < 2
        add(x, t0, pad([nf(m) for m in ch[1:]], bar, 0.035, 0.05))
        for i in range(8):
            add(x, t0 + i*beat/2, pluck(nf(ch[1 + i % 3] + 12), 0.3, 0.07), 0.3 + 0.4*(i % 2))
            if not intro: add(x, t0 + i*beat/2, hat(0.05), 0.6)
        for i in range(4):
            if not intro or i == 0: add(x, t0 + i*beat, kick(0.45))
            if not intro and i in (1, 3): add(x, t0 + i*beat, snare(0.16), 0.45)
            add(x, t0 + i*beat, bass(nf(ch[0] - 12), beat * 0.9, 0.15 if not intro else 0.08))
        if not intro:
            for i, m in enumerate(mel[b % 4]):
                add(x, t0 + i*beat/2, bell(nf(m), 0.6, 0.09, 6), 0.5)
    return x

def motion_score(video):
    """映像の動きの量（フレーム間の平均変化）。おおよそ 0〜1。"""
    out2 = subprocess.run(["ffmpeg","-hide_banner","-i",video,"-vf","fps=5,scale=160:-1,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG","-f","null","-"],
                          capture_output=True, text=True).stderr
    vals = [float(v) for v in re.findall(r"YAVG=([\d.]+)", out2)]
    return (sum(vals) / len(vals) / 40) if vals else 0.0

def video_seconds(video):
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",video],
                                capture_output=True, text=True).stdout.strip())

def write(x, path, seconds):
    x = x[:int(SR * seconds)]
    x /= np.max(np.abs(x)) * 1.12
    f = int(SR * min(2.5, seconds / 5)); x[-f:] *= np.linspace(1, 0, f)[:, None]
    x[:int(SR*0.2)] *= np.linspace(0, 1, int(SR*0.2))[:, None]
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()

if __name__ == "__main__":
    style, out = sys.argv[1], sys.argv[2]
    if style == "auto":
        video = sys.argv[3]; secs = video_seconds(video); score = motion_score(video)
        style = "pop" if score > 0.15 else "calm"
        print(f"動き {score:.2f} → {style}")
    else:
        secs = float(sys.argv[3]) if len(sys.argv) > 3 else 30
    write({"calm": calm, "pop": pop}[style](secs), out, secs)
    print(out, style, f"{secs:.1f}s")
