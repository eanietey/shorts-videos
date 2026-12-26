"""Smarty or Not: a British voice reads the quiz aloud over a finished video. The owner wants this on EVERY video (2026-12-26).
    python3 read_aloud.py KIND say.json in.mp4 out.mp4        KIND = daily | levels | mega
The picture is copied untouched; only the sound changes (music drops while he speaks).

say.json = a list with one object per question, in the order of the video:
    {"q": "How much body heat leaves through your head?",
     "opts": ["Half", "Forty percent", "Ten", "Seventy-five"],
     "ans": "About ten percent! Your head only loses its fair share."}
Write it the way it is SPOKEN: normal sentence case, numbers and symbols in words (twenty-six point two miles, ninety-seven percent),
British spelling, options cut to the words that matter, in the order shown on screen. `ans` = the answer, then a few words of reason
(daily: up to 10 words in all, levels: up to 7, mega: up to 18). Never say an answer before its reveal.
If a line does not fit its time, the script names it and stops: shorten that line and run again. Never post without the voice.
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
MODELS = os.environ.get("VOICE_MODELS", HERE)

def deps():
    try: import kokoro_onnx, soundfile  # noqa
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "kokoro-onnx", "soundfile", "numpy"], check=True)
    for f in ("voices-v1.0.bin", "kokoro-v1.0.onnx"):
        p = os.path.join(MODELS, f)
        if not os.path.exists(p):
            subprocess.run(["curl", "-fsSL", "--retry", "4", "-o", p + ".part",
                            "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/" + f], check=True)
            os.replace(p + ".part", p)

def plan(kind, n):
    """-> total length, [(start, question must end by, answer from, answer to)], [(from, to, fixed line)]   (same timings as the three makers)"""
    if kind == "daily":
        st = [0, 10, 23]
        return 38.0, [(s + .10, s + 5.85, s + 6.75, s + 9.75) for s in st], [
            (20.10, 22.85, "Last question. Follow before it starts!"),
            (33.05, 37.70, "How many did you get? Got three? Follow. Got zero? Follow harder!")]
    if kind == "levels":
        st = [2.6 + 9 * i + (3 if i == 5 else 0) for i in range(6)]
        w = [(s + .10, s + (8.1 if i == 5 else 6.1), s + (8.85 if i == 5 else 6.85), s + (10.9 if i == 5 else 8.95)) for i, s in enumerate(st)]
        return 66.6, w, [(.10, 2.5, "Can you reach level six?"),
                         (st[5] - 2.9, st[5] - .1, "Last level. Follow before it starts!"),
                         (st[5] + 11.1, 66.3, "How many levels did you beat? All six? Follow! New levels every day.")]
    t = 7.0; w = []; fixed = [(.30, 6.8, "Smarty or not? Mega Quiz! Thirty questions, three rounds. Grab a pen, and keep score.")]
    for r in range(3):
        fixed.append((t + .3, t + 3.3, ["Round one. Let's go!", "Round two. It gets harder!", "Round three. Genius level!"][r])); t += 3.5
        for _ in range(10): w.append((t + .15, t + 7.3, t + 8.2, t + 14.5)); t += 15
    fixed.append((t + .3, t + 9, "How many did you get? Comment your score. Subscribe, and see you next week!"))
    return t + 16, w, fixed

def main(kind, say, src, dst):
    deps()
    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(MODELS + "/kokoro-v1.0.onnx", MODELS + "/voices-v1.0.bin"); g = k.get_voice_style
    voice = g("bm_george") * .7 + g("bm_lewis") * .3          # the owner's British voice, same as The Wiser Dark
    Q = json.load(open(say)); total, win, fixed = plan(kind, len(Q))
    if len(Q) != len(win): sys.exit(f"say.json has {len(Q)} questions, a {kind} video has {len(win)}")
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    if abs(dur - total) > .25: sys.exit(f"{src} lasts {dur:.2f} s, expected {total:.2f}: the timings would not match")
    out = np.zeros(int(SR * total) + SR)
    def speak(t, sp):
        x, sr = k.create(t, voice=voice, speed=sp, lang="en-gb")
        i = np.where(np.abs(x) > .012)[0]; x = x[max(0, i[0] - 200):i[-1] + 1200]
        n = int(len(x) * SR / sr); y = np.interp(np.arange(n) * sr / SR, np.arange(len(x)), x)
        return y * .13 / np.sqrt(np.mean(y[np.abs(y) > .02] ** 2))
    def put(parts, a, b, what):
        """parts are said one after the other between a and b, as calmly as fits"""
        for sp in (1.05, 1.12, 1.2, 1.28, 1.36, 1.45, 1.52):
            ys = [speak(p, sp) for p in parts]; L = sum(map(len, ys)) / SR + .15 * (len(ys) - 1)
            if L <= b - a: break
        else: bad.append(f"TOO LONG by {L - (b - a):.1f} s: {what}: {' '.join(parts)}"); return
        s = int(a * SR)
        for y in ys: out[s:s + len(y)] += y; s += len(y) + int(.15 * SR)
        print(f"{a:6.2f} to {a + L:6.2f} (limit {b:6.2f}) speed {sp}  {' '.join(parts)}")
    bad = []
    for i, (q, (a, b, c, d)) in enumerate(zip(Q, win), 1):
        o = [x.strip().rstrip("?.!") for x in q["opts"]]
        put([q["q"], "? ".join(o[:-1]) + "? Or " + o[-1] + "?"], a, b, f"question {i}")
        put([q["ans"]], c, d, f"answer {i}")
    for a, b, t in fixed: put([t], a, b, "fixed line")
    if bad: sys.exit("\n".join(bad))
    wav = dst + ".voice.wav"; sf.write(wav, np.clip(out[:int(SR * total)], -.98, .98), SR)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-i", wav, "-filter_complex",
        "[1:a]asplit=2[k][v];[0:a]aresample=48000,volume=0.42[m];[m][k]sidechaincompress=threshold=0.012:ratio=8:attack=15:release=300[d];"
        "[d][v]amix=inputs=2:normalize=0,volume=3.5dB,alimiter=limit=0.84:level=0,aresample=48000[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dst], check=True)
    os.remove(wav); print("VOICE OK", dst)

if __name__ == "__main__": main(*sys.argv[1:5])
