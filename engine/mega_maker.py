"""Smarty or Not Mega Quiz renderer: 1920x1080, 30 questions in 3 rounds, ~8 min.
Usage: MEGA_JSON=mega1.json [MEGA_OUT=out.mp4] python3 mega_maker.py stills|full
"""
import cairocffi as cairo, subprocess, math, sys, os, json, random, wave
import numpy as np

W, H, FPS = 1920, 1080, 30
BG1, BG2 = (0.07, 0.03, 0.13), (0.20, 0.04, 0.24)
MAG, YEL, GRN, RED, WHT, CYA = (1, .18, .53), (1, .82, .25), (.18, .9, .42), (1, .27, .3), (1, 1, 1), (.2, .8, 1)
ORA = (1, .55, .2)
DARK = (0.05, 0.03, 0.1)
COLS = [GRN, CYA, YEL, MAG, ORA]
BOLD = cairo.FONT_WEIGHT_BOLD

D = json.load(open(os.environ.get("MEGA_JSON", "mega.json")))
EP = D.get("ep", 1)
ROUNDS = D["rounds"]
NQ = sum(len(r["qs"]) for r in ROUNDS)

INTRO, RCARD, QLEN, OUTRO = 7.0, 3.5, 15.0, 16.0
CD0, CD1 = 3.0, 8.0

# timeline: list of (start, kind, payload)
TL = []
t = 0.0
TL.append((t, "intro", None)); t += INTRO
qn = 0
for ri, r in enumerate(ROUNDS):
    TL.append((t, "round", ri)); t += RCARD
    for q in r["qs"]:
        TL.append((t, "q", (ri, qn, q))); t += QLEN; qn += 1
TL.append((t, "outro", None)); t += OUTRO
DUR = t
N = int(DUR * FPS)
for i, (_, k, p) in enumerate(TL):
    if k == "q":
        p[2]["color"] = COLS[p[1] % len(COLS)]


def clamp(x, a=0, b=1): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a))
def eo(x): return 1 - (1 - x) ** 3
def back(x, s=1.9): x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def setfont(cr, font, weight, size):
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight); cr.set_font_size(size)


def fit(cr, s, font, weight, size, maxw):
    while size > 18:
        setfont(cr, font, weight, size)
        if cr.text_extents(s)[4] <= maxw: return size
        size -= 2
    return size


def text(cr, s, x, y, size, color, font="Anton", weight=cairo.FONT_WEIGHT_NORMAL, alpha=1, align="c", scale=1, shadow=True):
    if alpha <= 0 or scale <= 0 or not s: return
    cr.save(); cr.new_path()
    setfont(cr, font, weight, size)
    xb, yb, w, h, xa, ya = cr.text_extents(s)
    cr.translate(x, y); cr.scale(scale, scale)
    ox = -w / 2 - xb if align == "c" else (-xb if align == "l" else -w - xb)
    oy = -h / 2 - yb
    if shadow:
        cr.set_source_rgba(0, 0, 0, .45 * alpha); cr.move_to(ox + 5, oy + 6); cr.show_text(s)
    cr.set_source_rgba(*color, alpha); cr.move_to(ox, oy); cr.show_text(s)
    cr.restore()


def rrect(cr, x, y, w, h, r):
    cr.new_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cr.close_path()


random.seed(4)
DOTS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(3, 8), random.uniform(.2, 1)) for _ in range(70)]
_BG = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
_c = cairo.Context(_BG)
_g = cairo.LinearGradient(0, 0, W, H); _g.add_color_stop_rgb(0, *BG1); _g.add_color_stop_rgb(1, *BG2)
_c.set_source(_g); _c.paint()


def background(cr, t, tint=None, pulse=0):
    cr.set_source_surface(_BG, 0, 0); cr.paint()
    if tint:
        rg = cairo.RadialGradient(W / 2, -100, 50, W / 2, -100, 1100)
        rg.add_color_stop_rgba(0, *tint, .20); rg.add_color_stop_rgba(1, *tint, 0)
        cr.set_source(rg); cr.paint()
    for x, y, r, sp in DOTS:
        cr.new_path(); cr.set_source_rgba(1, 1, 1, .06 + .05 * sp)
        cr.arc((x + t * 40 * sp) % W, y, r, 0, 2 * math.pi); cr.fill()
    if pulse: cr.set_source_rgba(*MAG, .08 * pulse); cr.paint()


def topbar(cr, label, right, frac):
    text(cr, f"SMARTY OR NOT · MEGA QUIZ #{EP}", 60, 52, 30, (.8, .85, .95), font="Inter", weight=BOLD, align="l", shadow=False, alpha=.9)
    text(cr, right, W - 60, 52, 30, (.8, .85, .95), font="Inter", weight=BOLD, align="r", shadow=False, alpha=.9)
    cr.new_path(); cr.set_source_rgba(1, 1, 1, .10); rrect(cr, 60, 1040, W - 120, 10, 5); cr.fill()
    if frac > 0:
        cr.set_source_rgba(*YEL, .9); rrect(cr, 60, 1040, max(10, (W - 120) * frac), 10, 5); cr.fill()


def intro(cr, t):
    s1 = back(prog(t, 0, .4)) if t < .4 else 1 + .02 * math.sin(t * 6)
    out = eo(prog(t, INTRO - .5, INTRO))
    dy = -out * 700
    text(cr, "SMARTY OR NOT?", W / 2, 230 + dy, 90, CYA, scale=s1)
    text(cr, f"MEGA QUIZ #{EP}", W / 2, 380 + dy, 190, YEL, scale=s1)
    a = eo(prog(t, .6, 1.0))
    text(cr, f"{NQ} QUESTIONS  ·  {len(ROUNDS)} ROUNDS  ·  EASY TO GENIUS", W / 2, 540 + dy, 56, WHT, alpha=a)
    for k, r in enumerate(ROUNDS):
        b = eo(prog(t, 1.2 + k * .25, 1.6 + k * .25))
        x = W / 2 - 600 + k * 420
        cr.set_source_rgba(*COLS[k + 1 if k else 0], b); rrect(cr, x - 190 + 10, 630 + dy, 380, 120, 30); cr.fill()
        text(cr, r["name"], x + 10, 668 + dy, 44, DARK, alpha=b, shadow=False)
        text(cr, r["sub"], x + 10, 718 + dy, 26, DARK, font="Inter", weight=BOLD, alpha=b, shadow=False)
    c = eo(prog(t, 2.4, 2.8))
    text(cr, "Grab a pen and keep score. Pause any time to think.", W / 2, 840 + dy, 44, WHT, font="Inter", weight=BOLD, alpha=c)
    d = eo(prog(t, 3.2, 3.6))
    text(cr, "Comment your final score at the end!", W / 2, 920 + dy, 44, YEL, font="Inter", weight=BOLD, alpha=d)


def roundcard(cr, t, ri):
    r = ROUNDS[ri]
    col = COLS[ri + 1 if ri else 0]
    s = back(prog(t, 0, .4)) if t < .4 else 1
    out = eo(prog(t, RCARD - .35, RCARD))
    dx = -out * W
    text(cr, r["name"], W / 2 + dx, 400, 220, col, scale=s)
    a = eo(prog(t, .4, .8))
    text(cr, r["sub"], W / 2 + dx, 580, 80, WHT, alpha=a)
    text(cr, f"{len(r['qs'])} QUESTIONS", W / 2 + dx, 690, 40, (.8, .85, .95), font="Inter", weight=BOLD, alpha=a)
    if ri > 0:
        b = eo(prog(t, .9, 1.3))
        done = sum(len(x["qs"]) for x in ROUNDS[:ri])
        text(cr, f"SCORE CHECK: HOW MANY OUT OF {done} SO FAR?", W / 2 + dx, 820, 48, YEL, alpha=b)


def question(cr, t, ri, qn, q):
    exit_ = eo(prog(t, QLEN - .35, QLEN))
    ax = -exit_ * W
    col = q["color"]
    # field badge
    a = eo(prog(t, 0, .3))
    lab = f"Q{qn + 1}  ·  {q['field']}"
    setfont(cr, "Inter", BOLD, 34); bw = cr.text_extents(lab)[4] + 80
    cr.set_source_rgba(*col, a); rrect(cr, W / 2 - bw / 2 + ax, 108, bw, 66, 33); cr.fill()
    text(cr, lab, W / 2 + ax, 142, 34, DARK, font="Inter", weight=BOLD, alpha=a, shadow=False)
    # question words pop in
    size = min(fit(cr, ln, "Anton", cairo.FONT_WEIGHT_NORMAL, 100, 1700) for ln in q["lines"])
    i = 0
    for li, ln in enumerate(q["lines"]):
        setfont(cr, "Anton", cairo.FONT_WEIGHT_NORMAL, size)
        words = ln.split(" "); sp = cr.text_extents(" ")[4]
        widths = [cr.text_extents(w)[4] for w in words]
        x = W / 2 - (sum(widths) + sp * (len(words) - 1)) / 2
        for w, wd in zip(words, widths):
            st = .1 + i * .07
            p = back(prog(t, st, st + .25)) if t < st + .25 else 1
            text(cr, w, x + wd / 2 + ax, 250 + li * size * 1.18, size, WHT, scale=p)
            x += wd + sp; i += 1
    # options grid
    rev = prog(t, CD1, CD1 + .35)
    opts = q["opts"]; n = len(opts)
    for k, val in enumerate(opts):
        p = eo(prog(t, .7 + k * .12, 1.1 + k * .12))
        if p <= 0: continue
        cx = k % 2; ry = k // 2
        bwid, bh = 800, 116
        x0 = 140 + cx * 840 if n > 1 else W / 2 - bwid / 2
        y = 470 + ry * 146
        x = x0 + (1 - p) * (W + 200) * (-1 if cx == 0 else 1) + ax
        ok = k == q["ok"]
        if rev > 0 and ok:
            fill = tuple(WHT[c] * (1 - rev) + GRN[c] * rev for c in range(3)); fa = 1
        else:
            fill = WHT; fa = 1 - .65 * rev
        bump = 1 + .05 * math.sin(prog(t, CD1, CD1 + .5) * math.pi) if ok else 1
        cr.save(); cr.translate(x + bwid / 2, y + bh / 2); cr.scale(bump, bump); cr.translate(-(x + bwid / 2), -(y + bh / 2))
        cr.set_source_rgba(*fill, .95 if (ok and rev) else .14 * fa); rrect(cr, x, y, bwid, bh, 30); cr.fill()
        cr.set_line_width(4); cr.set_source_rgba(*fill, .9 * fa); rrect(cr, x, y, bwid, bh, 30); cr.stroke()
        cr.new_path(); cr.set_source_rgba(*((0.05, .3, .12) if (ok and rev) else MAG), fa); cr.arc(x + 64, y + bh / 2, 40, 0, 2 * math.pi); cr.fill()
        text(cr, "ABCD"[k], x + 64, y + bh / 2, 46, WHT, font="Inter", weight=BOLD, alpha=fa, shadow=False)
        vs = fit(cr, val, "Inter", BOLD, 54, 560)
        text(cr, val, x + 130, y + bh / 2 + 2, vs, (0.04, .18, .08) if (ok and rev) else WHT, font="Inter", weight=BOLD, alpha=fa, align="l", shadow=False)
        mx, my = x + bwid - 60, y + bh / 2
        if rev > 0 and not ok:
            cr.new_path(); cr.set_source_rgba(*RED, rev * .9); cr.set_line_width(9)
            cr.move_to(mx - 20, my - 20); cr.line_to(mx + 20, my + 20); cr.move_to(mx + 20, my - 20); cr.line_to(mx - 20, my + 20); cr.stroke()
        if rev > 0 and ok:
            cr.new_path(); cr.set_source_rgba(.04, .2, .08, rev); cr.set_line_width(12)
            cr.move_to(mx - 26, my); cr.line_to(mx - 7, my + 20); cr.line_to(mx + 28, my - 22); cr.stroke()
        cr.restore()
    yb = 470 + ((n + 1) // 2) * 146 + 40  # below the grid
    cy = yb + 90
    # countdown
    if CD0 - .4 <= t < CD1 + .4:
        a = eo(prog(t, CD0 - .4, CD0)) * (1 - prog(t, CD1, CD1 + .4))
        cx, R = W / 2 + ax, 70
        frac = clamp((CD1 - t) / (CD1 - CD0))
        cr.new_path(); cr.set_line_width(16); cr.set_source_rgba(1, 1, 1, .15 * a); cr.arc(cx, cy, R, 0, 2 * math.pi); cr.stroke()
        c2 = YEL if frac > .4 else RED
        cr.new_path(); cr.set_source_rgba(*c2, a); cr.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); cr.stroke()
        nn = max(1, math.ceil(CD1 - t)) if t >= CD0 else int(CD1 - CD0)
        sub = (t - CD0) % 1.0 if t >= CD0 else 1
        text(cr, str(nn), cx, cy + 3, 80, c2, alpha=a, scale=1 + .3 * math.exp(-sub * 9))
        pa = eo(prog(t, CD0 - .2, CD0 + .2)) * (1 - prog(t, CD1 - .2, CD1))
        text(cr, "LOCK IN YOUR ANSWER!", W / 2 + ax - 420, cy, 40, YEL, font="Inter", weight=BOLD, alpha=pa)
        text(cr, "PAUSE IF YOU NEED MORE TIME", W / 2 + ax + 440, cy, 32, (.8, .85, .95), font="Inter", weight=BOLD, alpha=pa)
    # reveal
    if t >= CD1 + .2:
        a = eo(prog(t, CD1 + .2, CD1 + .5))
        s = back(prog(t, CD1 + .2, CD1 + .55)) if t < CD1 + .55 else 1
        asz = fit(cr, q["ans"], "Anton", cairo.FONT_WEIGHT_NORMAL, 96, 1500)
        text(cr, q["ans"], W / 2 + ax, cy - 15, asz, GRN, alpha=a, scale=s)
        a2 = eo(prog(t, CD1 + .7, CD1 + 1.0))
        ws = fit(cr, q["why"], "Inter", BOLD, 40, 1700)
        text(cr, q["why"], W / 2 + ax, cy + 80, ws, WHT, font="Inter", weight=BOLD, alpha=a2)
        # like / subscribe nudges (Q1: like, end of round 1 and round 2: subscribe)
        msg = None
        if qn == 0: msg = ("GOT IT RIGHT? TAP LIKE", (1, 1, 1), DARK)
        elif qn in (9, 19): msg = ("SUBSCRIBE FOR DAILY QUIZZES", (1, .17, .33), WHT)
        if msg and t >= CD1 + 1.2:
            n = eo(prog(t, CD1 + 1.2, CD1 + 1.5)) * (1 - prog(t, QLEN - .5, QLEN - .25))
            label, bg, fg = msg
            setfont(cr, "Anton", cairo.FONT_WEIGHT_NORMAL, 44); bw = cr.text_extents(label)[4] + 120
            cr.set_source_rgba(*bg, .95 * n); rrect(cr, W - 60 - bw + ax, 120, bw, 76, 38); cr.fill()
            text(cr, label, W - 60 - bw / 2 + ax, 158, 44, fg, alpha=n, shadow=False)


def outro(cr, t):
    a = eo(prog(t, 0, .35)); s1 = back(prog(t, 0, .4)) if t < .4 else 1
    text(cr, "HOW MANY DID YOU GET?", W / 2, 150, 120, YEL, alpha=a, scale=s1)
    tiers = [("0-10", "ROOKIE", RED), ("11-20", "SMART", CYA), ("21-26", "GENIUS", GRN), ("27-30", "LEGEND", YEL)]
    for k, (rng, name, col) in enumerate(tiers):
        b = eo(prog(t, .5 + k * .3, .9 + k * .3))
        x = 150 + k * 420
        cr.set_source_rgba(*col, b); rrect(cr, x, 280, 380, 170, 34); cr.fill()
        text(cr, rng, x + 190, 335, 62, DARK, alpha=b, shadow=False)
        text(cr, name, x + 190, 410, 40, DARK, font="Inter", weight=BOLD, alpha=b, shadow=False)
    c = eo(prog(t, 2.0, 2.4))
    text(cr, "Comment your score: let's see who's a LEGEND", W / 2, 530, 48, WHT, font="Inter", weight=BOLD, alpha=c)
    bt = eo(prog(t, 2.8, 3.2))
    if bt > 0:
        pulse = 1 + .04 * math.sin((t - 2.8) * 8)
        tap = prog(t, 4.0, 4.15) - prog(t, 4.15, 4.35)
        sc = bt * pulse * (1 - .08 * tap)
        cx, cy, bw, bh = W / 2, 690, 640, 140
        cr.save(); cr.translate(cx, cy); cr.scale(sc, sc)
        glow = cairo.RadialGradient(0, 0, 40, 0, 0, 460); glow.add_color_stop_rgba(0, 1, .17, .33, .45); glow.add_color_stop_rgba(1, 1, .17, .33, 0)
        cr.set_source(glow); cr.paint_with_alpha(bt)
        done = t > 4.2
        cr.set_source_rgba(*((.18, .9, .42) if done else (1, .17, .33)), 1); rrect(cr, -bw / 2, -bh / 2, bw, bh, bh / 2); cr.fill()
        text(cr, "SUBSCRIBED" if done else "SUBSCRIBE", 0, 4, 80, DARK if done else WHT, shadow=False)
        cr.restore()
        if 3.9 < t < 4.6:
            rp = prog(t, 4.1, 4.6)
            cr.new_path(); cr.set_line_width(8); cr.set_source_rgba(1, 1, 1, .8 * (1 - rp)); cr.arc(cx + 170, cy + 20, 30 + 90 * rp, 0, 2 * math.pi); cr.stroke()
    d = eo(prog(t, 4.6, 5.0))
    text(cr, "A new quiz Short every day  +  a Mega Quiz every week", W / 2, 850, 48, WHT, font="Inter", weight=BOLD, alpha=d)
    e = eo(prog(t, 5.4, 5.8))
    text(cr, "SEE YOU NEXT WEEK!", W / 2, 950, 70, CYA, alpha=e, scale=back(prog(t, 5.4, 5.8)) if t < 5.8 else 1)


def segment(t):
    for i in range(len(TL) - 1, -1, -1):
        if t >= TL[i][0]: return TL[i]
    return TL[0]


def frame(cr, t):
    st, kind, p = segment(t)
    lt = t - st
    tint = p[2]["color"] if kind == "q" else (COLS[p + 1 if p else 0] if kind == "round" else None)
    pulse = math.exp(-((lt - CD0) % 1.0) * 6) if kind == "q" and CD0 <= lt < CD1 else 0
    background(cr, t, tint, pulse)
    if kind == "intro": intro(cr, lt)
    elif kind == "round":
        roundcard(cr, lt, p)
        topbar(cr, "", ROUNDS[p]["name"], sum(len(r["qs"]) for r in ROUNDS[:p]) / NQ)
    elif kind == "q":
        ri, qn, q = p
        question(cr, lt, ri, qn, q)
        topbar(cr, "", f"{ROUNDS[ri]['name']}  ·  QUESTION {qn + 1}/{NQ}", (qn + prog(lt, 0, QLEN)) / NQ)
    else:
        outro(cr, lt)
    fi = 1 - prog(t, 0, .3); fo = prog(t, DUR - .4, DUR)
    if fi > 0 or fo > 0: cr.set_source_rgba(*BG1, max(fi, fo)); cr.paint()


def audio(path):
    sr = 44100
    n = int(DUR * sr) + sr
    out = np.zeros(n, np.float32)
    tt = np.arange(n) / sr
    # soft music bed: Am - F - C - G, 4 s per chord, warm pad + gentle plucks
    roots = [220.0, 174.61, 261.63, 196.0]
    thirds = [261.63, 220.0, 329.63, 246.94]
    fifths = [329.63, 261.63, 392.0, 293.66]
    bar = 4.0
    idx = ((tt // bar) % 4).astype(int)
    ph = (tt % bar) / bar
    env = np.minimum(1, ph * 6) * np.minimum(1, (1 - ph) * 6)
    pad = np.zeros(n, np.float32)
    for arr, amp in ((roots, .5), (thirds, .35), (fifths, .35)):
        f = np.array(arr)[idx]
        pad += amp * (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 1.003 * tt))
    pad *= env * .5
    # plucks on eighth notes: arpeggio of chord tones an octave up
    step = .5
    pl = np.zeros(n, np.float32)
    seq = [0, 1, 2, 1]
    for k in range(int(DUR / step)):
        t0 = k * step; ci = int(t0 // bar) % 4
        f = [roots, thirds, fifths][seq[k % 4]][ci] * 2
        s0 = int(t0 * sr); L = int(.45 * sr)
        x = np.arange(L) / sr
        seg = .35 * np.sin(2 * np.pi * f * x) * np.exp(-x * 9)
        pl[s0:s0 + L] += seg[:max(0, min(L, n - s0))]
    bed = (pad + pl) * .22
    # duck the bed while the countdown/reveal plays
    def add(t0, seg):
        s0 = int(t0 * sr); e = min(n, s0 + len(seg)); out[s0:e] += seg[:e - s0]
    def tone(dur, fn):
        x = np.arange(int(dur * sr)) / sr; return fn(x).astype(np.float32)
    whoosh = tone(.35, lambda x: .35 * np.sin(2 * np.pi * (300 + 900 * x) * x) * np.exp(-x * 9))
    tick = tone(.07, lambda x: .45 * np.sin(2 * np.pi * 1500 * x) * np.exp(-x * 60))
    ding = tone(1.0, lambda x: .35 * (np.sin(2 * np.pi * 880 * x) + np.sin(2 * np.pi * 1320 * x)) * np.exp(-x * 4))
    big = tone(1.2, lambda x: .5 * np.sin(2 * np.pi * (180 + 500 * x) * x) * np.exp(-x * 3))
    for st, kind, p in TL:
        if kind == "q":
            add(st, whoosh)
            for k in range(int(CD1 - CD0)): add(st + CD0 + k, tick)
            add(st + CD1, ding)
        elif kind in ("round", "intro", "outro"):
            add(st, big)
    mix = bed + out
    fade = np.minimum(1, tt / 1.0) * np.minimum(1, np.maximum(0, (DUR - tt) / 1.5))
    mix *= fade
    mix /= max(1e-6, np.abs(mix).max()) / .85
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((mix * 32767).astype("<i2").tobytes())


def run(out):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    audio("mega_audio.wav")
    tmp = out[:-4] + ".part.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", "mega_audio.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-tune", "animation", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for f in range(N):
        frame(cr, f / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, out)
    return rc


def stills(ts):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    for t in ts:
        frame(cr, t); surf.write_to_png(f"m_{t:06.1f}.png")


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        q1 = INTRO + RCARD
        qcl = INTRO + RCARD * 1 + QLEN * 2  # Q3 (2 options)
        r2 = INTRO + RCARD + QLEN * 10
        q30 = DUR - OUTRO - QLEN
        stills([3.0, INTRO + 1.5, q1 + 1.2, q1 + 5.0, q1 + 11.0, qcl + 11.0, r2 + 2.0, q30 + 5.0, q30 + 11.0, DUR - 9.0])
        print("DUR", DUR)
    else:
        sys.exit(run(os.environ.get("MEGA_OUT", "mega.mp4")))
