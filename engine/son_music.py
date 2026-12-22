"""The Smarty or Not sound for every maker. Pure Python + ffmpeg (no numpy needed).
mix(dur, out_wav, reveals=[...], gain_db=0): loops son_loop.wav under the video and adds a soft piano pluck at each reveal."""
import math, os, struct, subprocess, wave
HERE = os.path.dirname(os.path.abspath(__file__))
LOOP = os.path.join(HERE, "son_loop.wav")
SR = 44100
def _hz(m): return 440 * 2 ** ((m - 69) / 12)
def _pluck(m, v, dur=.8):
    f = _hz(m); n = int(dur * SR)
    return [v * min(1, i / (SR * .005)) * sum((1 / h ** 1.8) * math.exp(-(i / SR) * (5 + 3 * h)) * math.sin(2 * math.pi * f * h * i / SR) for h in range(1, 5)) for i in range(n)]
def mix(dur, out_wav, reveals=(), gain_db=0.0, events_wav=None):
    events_wav = events_wav or out_wav + ".events.wav"
    n = int(dur * SR) + 1; buf = [0.0] * n
    tri = [(_pluck(72, .12), 0), (_pluck(76, .11), .06), (_pluck(79, .10), .12)]
    for t0 in reveals:
        for s, dt in tri:
            a = int((t0 + dt) * SR)
            for i, v in enumerate(s):
                if a + i < n: buf[a + i] += v
    with wave.open(events_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", max(-32767, min(32767, int(v * 32767)))) for v in buf))
    fo = max(0.1, dur - 1.2)
    fc = (f"[0:a]atrim=0:{dur:.3f},asetpts=N/SR/TB,volume={gain_db}dB,afade=t=in:d=0.3,afade=t=out:st={fo:.3f}:d=1.2[m];"
          f"[m][1:a]amix=inputs=2:normalize=0:duration=first,lowpass=f=3500,alimiter=limit=0.89[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", LOOP, "-i", events_wav,
                    "-filter_complex", fc, "-map", "[a]", "-ar", str(SR), "-ac", "1", out_wav], check=True)
    try: os.remove(events_wav)
    except OSError: pass
    return out_wav
