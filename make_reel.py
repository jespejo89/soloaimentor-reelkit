import os
"""Make a @soloaimentor Reel from a script file.
Usage: python3 make_reel.py scripts/<name>.json [preview]
Output: reels/<slug>/<slug>.mp4 and reels/<slug>/<slug>_frames.png"""
import json, os, shutil, subprocess, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx
from kokoro_onnx import Kokoro
import shutil as _sh
_c = os.environ.get("CHROME") or _sh.which("google-chrome") or _sh.which("chromium")
CHROME = {"executable_path": _c} if _c else {}
from playwright.sync_api import sync_playwright

KIT = os.path.dirname(os.path.abspath(__file__))
FPS, SR = 30, 24000
script = json.load(open(sys.argv[1])); preview = "preview" in sys.argv[2:]
slug = script["slug"]; OUT = f"{KIT}/reels/{slug}"; os.makedirs(OUT, exist_ok=True)
VOICE, SPEED = script.get("voice", "am_echo"), script.get("speed", 1.25)
MODELS = os.environ.get("REELKIT_MODELS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "models"))
k = Kokoro(os.path.join(MODELS, "kokoro-v1.0-timed.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))  # this build reports when each sound is spoken

def synth_timed(text):
    """Voice one line and get exact word timing from the voice engine's own sound durations."""
    a, sr, tm = k.create_timed(text, voice=VOICE, speed=SPEED, lang="en-us", sentence_pause=0.08, clause_pause=0.0)
    a = a.astype(np.float32); words = text.split()
    thr = 0.02 * np.abs(a).max(); idx = np.where(np.abs(a) > thr)[0]
    s0, s1 = max(0, idx[0] - 240), min(len(a), idx[-1] + 480)
    a = a[s0:s1]; off = s0 / SR; dur = len(a) / SR
    groups, cur = [], []
    for x in tm:
        if x.phoneme.strip() == "":
            if cur: groups.append(cur); cur = []
        else: cur.append(x)
    if cur: groups.append(cur)
    if len(groups) <= len(words):
        wt = match_words(words, groups, off, dur)
    else:  # fallback: share the line's time by word length
        print("  timing fallback for:", text)
        wts = [len(w) + 2 for w in words]; tot = sum(wts); c = 0; wt = []
        for w, x in zip(words, wts): wt.append((w, c, c + dur * x / tot)); c += dur * x / tot
    return a, dur, wt


def match_words(words, groups, off, dur):
    """Match words to sound groups. The engine sometimes joins short words ("in the", "to be") into one group:
    find the best way to give each group 1-3 consecutive words, then split a joined group's time by letters."""
    import math
    letters = [max(1, sum(ch.isalpha() for ch in w)) for w in words]
    plen = [max(1, sum(1 for x in g if x.phoneme.isalpha())) for g in groups]
    n, m = len(words), len(groups); INF = 1e18
    dp = [[INF] * (m + 1) for _ in range(n + 1)]; back = [[0] * (m + 1) for _ in range(n + 1)]; dp[0][0] = 0
    for i in range(n + 1):
        for j in range(m):
            if dp[i][j] == INF: continue
            for kk in (1, 2, 3):
                if i + kk > n: break
                c = math.log((sum(letters[i:i + kk]) + 1) / (plen[j] + 1)) ** 2 + (0.15 if kk > 1 else 0)
                if dp[i][j] + c < dp[i + kk][j + 1]: dp[i + kk][j + 1] = dp[i][j] + c; back[i + kk][j + 1] = kk
    out = []; i, j = n, m; spans = []
    while j > 0: kk = back[i][j]; spans.append((i - kk, i, j - 1)); i -= kk; j -= 1
    for a, b, gi in reversed(spans):
        g = groups[gi]; t0 = max(0.0, g[0].start - off); t1 = min(dur, g[-1].end - off); tot = sum(letters[a:b]); c = t0
        for w in range(a, b):
            d = (t1 - t0) * letters[w] / tot; out.append((words[w], c, c + d)); c += d
    return out

# ---------- voice + timing ----------
GAP, LEAD, TAIL = script.get("gap", 0.22), 0.45, 1.8
parts = [np.zeros(int(SR * LEAD), np.float32)]; t = LEAD; scenes = []
for sc in script["scenes"]:
    a, dur, wtimes = synth_timed(sc["say"])
    wl = [{"w": w, "t0": round(t + s0, 3), "t1": round(t + e0, 3)} for (w, s0, e0) in wtimes]
    scenes.append({"text": sc["say"], "start": round(t, 3), "dur": round(dur, 3), "words": wl})
    parts += [a, np.zeros(int(SR * GAP), np.float32)]; t += dur + GAP
parts.append(np.zeros(int(SR * TAIL), np.float32))
voice = np.concatenate(parts); total = len(voice) / SR; N = int(total * FPS); hop = SR // FPS
amp = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(N)])
amp = np.convolve(np.clip(amp / (np.percentile(amp, 95) + 1e-9), 0, 1), [0.25, 0.5, 0.25], mode="same")
gear = np.cumsum(80.0 / FPS * (1 + 2.2 * amp))
T = {"fps": FPS, "total": round(total, 3), "scenes": scenes, "amp": [round(float(x), 3) for x in amp], "gear": [round(float(x), 1) for x in gear]}
json.dump(T, open(f"{OUT}/timing.json", "w")); sf.write(f"{OUT}/voice.wav", voice, SR)
print(f"{slug}: {total:.1f}s, {len(scenes)} scenes")

# ---------- frames ----------
FR = f"{OUT}/frames"; shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
with sync_playwright() as p:
    b = p.chromium.launch(**CHROME, args=["--no-sandbox", "--force-color-profile=srgb"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" else None)
    pg.add_init_script(f"window.TIMING = {json.dumps(T)}; window.SCRIPT = {json.dumps(script)};")
    pg.goto(f"file://{KIT}/template.html"); pg.wait_for_function("window.READY === true", timeout=15000); pg.evaluate("document.fonts.ready")
    if errs: print("PAGE ERRORS:", errs); sys.exit(1)
    cues = pg.evaluate("window.CUES")
    if preview:
        times = [s["start"] + min(1.4, s["dur"] * .8) for s in scenes]
        for i, tt in enumerate(times):
            pg.evaluate(f"window.seekTo({tt}, {int(tt * FPS)})"); pg.screenshot(path=f"{FR}/p{i:02d}.jpg", type="jpeg", quality=85)
    else:
        for n in range(N):
            pg.evaluate(f"window.seekTo({n / FPS}, {n})"); pg.screenshot(path=f"{FR}/f{n:04d}.jpg", type="jpeg", quality=93)
    if errs: print("PAGE ERRORS:", errs)
    b.close()

def strip(files, out, w=216):
    from PIL import Image
    ims = [Image.open(f).resize((w, int(w * 16 / 9))) for f in files]
    s = Image.new("RGB", (w * len(ims), ims[0].height)); [s.paste(im, (k * w, 0)) for k, im in enumerate(ims)]; s.save(out)

if preview:
    strip(sorted(f"{FR}/{f}" for f in os.listdir(FR)), f"{OUT}/{slug}_preview.png"); print("preview:", f"{OUT}/{slug}_preview.png"); sys.exit()

# ---------- sound + encode ----------
sf.write(f"{OUT}/mix.wav", sfx.mix_cues(voice, cues), SR)
mp4 = f"{OUT}/{slug}.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/f%04d.jpg", "-i", f"{OUT}/mix.wav",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                "-shortest", "-movflags", "+faststart", mp4], check=True)
picks = [f"{FR}/f{min(N - 1, int((s['start'] + min(1.4, s['dur'] * .8)) * FPS)):04d}.jpg" for s in scenes]
strip(picks, f"{OUT}/{slug}_frames.png")
shutil.rmtree(FR); [os.remove(f"{OUT}/{f}") for f in ("mix.wav",)]
print("wrote", mp4)
