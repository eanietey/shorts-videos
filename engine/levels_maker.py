"""Smarty or Not: LEVELS format (60 s+ for TikTok Creator Rewards).
Six questions, easy to genius, 3 lives, halfway + danger-zone shake-ups, loop ending.
Usage: python3 levels_maker.py stills | python3 levels_maker.py  (env LEVELS_JSON, LEVELS_OUT)"""
import cairocffi as cairo, subprocess, math, sys, struct, wave, random, json, os
from collections import namedtuple
Ext = namedtuple('Ext', 'x_bearing y_bearing width height x_advance y_advance')
def ext(cr, s): return Ext(*cr.text_extents(s))

W, H, FPS = 1080, 1920, 30
BG1, BG2 = (0.07, 0.03, 0.13), (0.20, 0.04, 0.24)
MAG, YEL, GRN, RED, WHT, CYA = (1, .18, .53), (1, .82, .25), (.18, .9, .42), (1, .27, .3), (1, 1, 1), (.2, .8, 1)
DARK = (0.05, 0.03, 0.1)
LVCOL = [GRN, CYA, YEL, (1, .55, .2), MAG, RED]
LVNAME = ["EASY", "EASY", "MEDIUM", "HARD", "EXPERT", "GENIUS"]

QS = json.load(open(os.environ.get("LEVELS_JSON", "levels.json")))
assert len(QS) == 6
INTRO, QLEN, LAST, END = 2.6, 9.0, 11.0, 5.0
CD0, CD1, CD1L = 1.7, 6.7, 8.7          # 5 s timer, 7 s on level 6
GATE = 3.0                              # "follow before the last level" screen
STARTS = [INTRO + i * QLEN + (GATE if i == 5 else 0) for i in range(6)]
DUR = STARTS[5] + LAST + END
N = int(DUR * FPS)

def clamp(x, a=0, b=1): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a))
def eo(x): return 1 - (1 - x) ** 3
def back(x, s=1.9): x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2
BOLD = cairo.FONT_WEIGHT_BOLD

def fit(cr, s, font, weight, size, maxw):
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight)
    while size > 20:
        cr.set_font_size(size)
        if ext(cr, s).width <= maxw: return size
        size -= 2
    return size

def text(cr, s, x, y, size, color, font="Anton", weight=cairo.FONT_WEIGHT_NORMAL, alpha=1, align="c", scale=1, shadow=True):
    if alpha <= 0 or scale <= 0: return
    cr.save(); cr.new_path()
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight); cr.set_font_size(size)
    e = ext(cr, s)
    cr.translate(x, y); cr.scale(scale, scale)
    ox = -e.width / 2 - e.x_bearing if align == "c" else (-e.x_bearing if align == "l" else -e.width - e.x_bearing)
    oy = -e.height / 2 - e.y_bearing
    if shadow:
        cr.set_source_rgba(0, 0, 0, .45 * alpha); cr.move_to(ox + 6, oy + 8); cr.show_text(s)
    cr.set_source_rgba(*color, alpha); cr.move_to(ox, oy); cr.show_text(s)
    cr.restore()

def rrect(cr, x, y, w, h, r):
    cr.new_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cr.close_path()

def heart(cr, x, y, r, col, a=1, outline=False):
    cr.new_path(); cr.move_to(x, y + r * 1.1)
    cr.curve_to(x - r * 2.0, y - r * .2, x - r * .9, y - r * 1.6, x, y - r * .55)
    cr.curve_to(x + r * .9, y - r * 1.6, x + r * 2.0, y - r * .2, x, y + r * 1.1)
    cr.close_path()
    if outline: cr.set_line_width(4); cr.set_source_rgba(*col, a); cr.stroke()
    else: cr.set_source_rgba(*col, a); cr.fill()

random.seed(4)
DOTS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(3, 9), random.uniform(.2, 1)) for _ in range(60)]

def background(cr, t, tint=None, pulse=0, danger=0):
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, *BG1); g.add_color_stop_rgb(1, *BG2)
    cr.set_source(g); cr.paint()
    if danger:
        rg = cairo.RadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 1300)
        rg.add_color_stop_rgba(0, .6, 0, .05, 0); rg.add_color_stop_rgba(1, .75, .02, .08, .55 * danger)
        cr.set_source(rg); cr.paint()
    if tint:
        rg = cairo.RadialGradient(W / 2, 0, 50, W / 2, 0, 1100)
        rg.add_color_stop_rgba(0, *tint, .22); rg.add_color_stop_rgba(1, *tint, 0)
        cr.set_source(rg); cr.paint()
    for x, y, r, sp in DOTS:
        cr.new_path(); cr.set_source_rgba(1, 1, 1, .06 + .05 * sp)
        cr.arc(x, (y - t * 60 * sp) % H, r, 0, 2 * math.pi); cr.fill()
    if pulse: cr.set_source_rgba(*(RED if danger else MAG), .10 * pulse); cr.paint()

def teaser(cr, t, a=1):
    """Level 6 flash: used as the opening AND as the last frames, so the video loops."""
    q = QS[5]
    cr.save(); cr.translate(0, 190)      # centred, so the cover survives TikTok's grid crop
    s = 1.06 - .06 * eo(prog(t, 0, .35)) if t < .35 else 1 + .02 * math.sin(t * 8)
    cr.set_source_rgba(*RED, .95 * a); rrect(cr, W / 2 - 330, 250, 660, 110, 55); cr.fill()
    text(cr, "LEVEL 6 · GENIUS", W / 2, 305, 64, WHT, alpha=a, shadow=False)
    size = min(fit(cr, ln, "Anton", cairo.FONT_WEIGHT_NORMAL, 120, 940) for ln in q["lines"])
    for li, ln in enumerate(q["lines"]):
        text(cr, ln, W / 2, 560 + li * size * 1.2, size, WHT, alpha=a, scale=s)
    a2 = a
    text(cr, "CAN YOU GET HERE?", W / 2, 1000, 130, YEL, alpha=a2, scale=1 + .12 * math.sin(math.pi * prog(t, .5, .9)))
    a3 = a
    text(cr, "START AT LEVEL 1. YOU HAVE 3 LIVES.", W / 2, 1160, 46, WHT, font="Inter", weight=BOLD, alpha=a3)
    for k in range(3):
        heart(cr, W / 2 - 120 + k * 120, 1290, 34, (1, .17, .33), a3)
    cr.restore()

def hud(cr, qi, t, ax):
    text(cr, "SMARTY OR NOT · LEVELS", W / 2 + ax, 70, 36, (.8, .85, .95), font="Inter", weight=BOLD, alpha=.9, shadow=False)
    # level ladder
    x0, sw, gap = 90, 92, 12
    for k in range(6):
        x = x0 + k * (sw + gap) + ax
        cur, done = k == qi, k < qi
        col = LVCOL[k]
        a = 1 if (cur or done) else .25
        cr.set_source_rgba(*col, a if not cur else 1); rrect(cr, x, 188, sw, 44, 22); cr.fill()
        if cur:
            gl = .5 + .5 * math.sin(t * 6)
            cr.set_line_width(5); cr.set_source_rgba(1, 1, 1, .5 + .5 * gl); rrect(cr, x - 4, 184, sw + 8, 52, 26); cr.stroke()
        text(cr, str(k + 1), x + sw / 2, 210, 30, DARK if (cur or done) else WHT, font="Inter", weight=BOLD, alpha=1 if (cur or done) else .5, shadow=False)
    # lives
    text(cr, "LIVES", 760 + ax, 210, 28, (.8, .85, .95), font="Inter", weight=BOLD, alpha=.8, shadow=False, align="l")
    for k in range(3):
        heart(cr, 890 + k * 62 + ax, 210, 19, (1, .17, .33), 1)

def question(cr, t, qi):
    q = QS[qi]; last = qi == 5
    ql = LAST if last else QLEN
    c1 = CD1L if last else CD1
    exit_ = eo(prog(t, ql - .3, ql)) if not last else 0
    ax = -exit_ * W
    hud(cr, qi, t, ax)
    col = LVCOL[qi]
    a = eo(prog(t, 0, .25))
    lab = f"LEVEL {qi + 1} · {LVNAME[qi]} · {q['field']}"
    ls = fit(cr, lab, "Inter", BOLD, 40, 820)
    cr.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, BOLD); cr.set_font_size(ls); bw = ext(cr, lab).x_advance + 70
    cr.set_source_rgba(*col, a); rrect(cr, W / 2 - bw / 2 + ax, 262, bw, 80, 40); cr.fill()
    text(cr, lab, W / 2 + ax, 302, ls, DARK, font="Inter", weight=BOLD, alpha=a, shadow=False)
    # question
    nl = len(q["lines"])
    size = min(fit(cr, ln, "Anton", cairo.FONT_WEIGHT_NORMAL, 116 if nl < 3 else 96, 940) for ln in q["lines"])
    i = 0
    for li, ln in enumerate(q["lines"]):
        cr.select_font_face("Anton"); cr.set_font_size(size)
        words = ln.split(" "); sp = ext(cr, " ").x_advance
        widths = [ext(cr, w).x_advance for w in words]
        x = W / 2 - (sum(widths) + sp * (len(words) - 1)) / 2
        for w, wd in zip(words, widths):
            st = .1 + i * .08
            p = back(prog(t, st, st + .28)) if t < st + .28 else 1
            hi = w.strip("?") in q["hi"].split(" ")
            text(cr, w, x + wd / 2 + ax, 425 + li * size * 1.18, size, col if hi else WHT, scale=max(p, .01))
            x += wd + sp; i += 1
    # options
    oy = 425 + nl * size * 1.18 + 30
    rev = prog(t, c1, c1 + .3)
    for k, val in enumerate(q["opts"]):
        p = eo(prog(t, .5 + k * .1, .85 + k * .1))
        if p <= 0: continue
        y = oy + k * 136
        x = 120 + (1 - p) * (W + 200) * (1 if k % 2 == 0 else -1) + ax
        ok = k == q["ok"]
        if rev > 0 and ok: fill = tuple(WHT[c] * (1 - rev) + GRN[c] * rev for c in range(3)); fa = 1
        else: fill = WHT; fa = 1 - .65 * rev if rev > 0 else 1
        bump = 1 + .06 * math.sin(prog(t, c1, c1 + .5) * math.pi) if ok else 1
        cr.save(); cr.translate(x + 420, y + 60); cr.scale(bump, bump); cr.translate(-(x + 420), -(y + 60))
        cr.set_source_rgba(*fill, .95 if (ok and rev) else .14 * fa); rrect(cr, x, y, 840, 116, 30); cr.fill()
        cr.set_line_width(5); cr.set_source_rgba(*fill, .9 * fa); rrect(cr, x, y, 840, 116, 30); cr.stroke()
        cr.new_path(); cr.set_source_rgba(*((0.05, .3, .12) if (ok and rev) else col), fa); cr.arc(x + 70, y + 60, 42, 0, 2 * math.pi); cr.fill()
        text(cr, "ABCD"[k], x + 70, y + 60, 50, DARK, font="Inter", weight=BOLD, alpha=fa, shadow=False)
        vs = fit(cr, val, "Inter", BOLD, 58, 560)
        text(cr, val, x + 140, y + 62, vs, (0.04, .18, .08) if (ok and rev) else WHT, font="Inter", weight=BOLD, alpha=fa, align="l", shadow=False)
        cx, cy = x + 770, y + 60
        if rev > 0 and not ok:
            cr.new_path(); cr.set_source_rgba(*RED, rev * .9); cr.set_line_width(10)
            cr.move_to(cx - 22, cy - 22); cr.line_to(cx + 22, cy + 22); cr.move_to(cx + 22, cy - 22); cr.line_to(cx - 22, cy + 22); cr.stroke()
        if rev > 0 and ok:
            cr.new_path(); cr.set_source_rgba(.04, .2, .08, rev); cr.set_line_width(14)
            cr.move_to(cx - 28, cy); cr.line_to(cx - 8, cy + 22); cr.line_to(cx + 30, cy - 24); cr.stroke()
        cr.restore()
    by = oy + 4 * 136 + 95  # zone under the options
    # countdown
    if CD0 - .4 <= t < c1 + .4:
        a = eo(prog(t, CD0 - .4, CD0)) * (1 - prog(t, c1, c1 + .4))
        cx, cy, R = W / 2 + ax, by + 40, 92
        frac = clamp((c1 - t) / (c1 - CD0))
        cr.new_path(); cr.set_line_width(20); cr.set_source_rgba(1, 1, 1, .15 * a); cr.arc(cx, cy, R, 0, 2 * math.pi); cr.stroke()
        cc = YEL if frac > .4 else RED
        cr.new_path(); cr.set_source_rgba(*cc, a); cr.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); cr.stroke()
        n = max(1, math.ceil(c1 - t)) if t >= CD0 else int(c1 - CD0)
        sub = (t - CD0) % 1.0 if t >= CD0 else 1
        text(cr, str(n), cx, cy + 4, 105, cc, alpha=a, scale=1 + .35 * math.exp(-sub * 9))
        if t < c1:
            pa = eo(prog(t, CD0 - .2, CD0 + .2))
            msg = "MISS IT? LOSE A LIFE" if qi else "COMMENT YOUR ANSWER BEFORE THE REVEAL"
            text(cr, msg, W / 2 + ax, by + 190, 40, YEL, font="Inter", weight=BOLD, alpha=pa)
    # reveal
    if t >= c1 + .15:
        a = eo(prog(t, c1 + .15, c1 + .45))
        s = back(prog(t, c1 + .15, c1 + .5)) if t < c1 + .5 else 1
        asz = fit(cr, q["ans"], "Anton", cairo.FONT_WEIGHT_NORMAL, 140, 900)
        text(cr, q["ans"], W / 2 + ax, by + 30, asz, GRN, alpha=a, scale=s)
        a2 = eo(prog(t, c1 + .5, c1 + .8))
        for li, ln in enumerate(q["why"]):
            text(cr, ln, W / 2 + ax, by + 150 + li * 58, 42, WHT, font="Inter", weight=BOLD, alpha=a2)
        if not last:
            a3 = eo(prog(t, c1 + 1.0, c1 + 1.3)) * (1 - prog(t, ql - .5, ql - .3))
            text(cr, f"STILL ALIVE? → LEVEL {qi + 2}" if qi < 4 else "ONE LEVEL LEFT", W / 2 + ax, by + 240, 54, LVCOL[qi + 1], alpha=a3)
    # shake-up flashes at the start of level 4 and level 5
    if qi in (3, 4) and t < 1.3:
        f = eo(prog(t, 0, .15)) * (1 - prog(t, 1.0, 1.3))
        cr.set_source_rgba(0, 0, 0, .55 * f); cr.paint()
        big, small, c = ("HALFWAY", "STILL ALIVE?", YEL) if qi == 3 else ("DANGER ZONE", "THIS IS WHERE IT GETS HARD", RED)
        sc = back(prog(t, 0, .3)) if t < .3 else 1 + .02 * math.sin(t * 20)
        text(cr, big, W / 2, 860, 190, c, alpha=f, scale=sc)
        text(cr, small, W / 2, 1020, 70, WHT, alpha=f)

def gate(cr, t):
    """Right before Level 6: follow first. A 3-2-1 countdown, then the level comes by itself."""
    a = eo(prog(t, 0, .22)); out = eo(prog(t, GATE - .25, GATE)); ax = (1 - a) * W - out * W
    text(cr, "STILL ALIVE?", W / 2 + ax, 330, 84, (.8, .85, .95))
    text(cr, "LAST LEVEL", W / 2 + ax, 520, 190, WHT, scale=max(.01, back(prog(t, .1, .45)) if t < .45 else 1))
    text(cr, "FOLLOW BEFORE IT STARTS", W / 2 + ax, 700, 96, YEL, scale=max(.01, back(prog(t, .3, .65)) if t < .65 else 1))
    b = eo(prog(t, .5, .75))
    if b > 0:
        done = t > 1.75; tap = prog(t, 1.55, 1.7) - prog(t, 1.7, 1.9)
        sc = b * (1 + .04 * math.sin(t * 9)) * (1 - .08 * tap); cx, cy, bw, bh = W / 2 + ax, 930, 680, 170
        cr.save(); cr.translate(cx, cy); cr.scale(sc, sc)
        cr.set_source_rgba(*((.18, .9, .42) if done else (1, .17, .33)), 1); rrect(cr, -bw / 2, -bh / 2, bw, bh, bh / 2); cr.fill()
        text(cr, "FOLLOWING" if done else "+ FOLLOW", 0, 4, 96, DARK if done else WHT, shadow=False); cr.restore()
        if 1.55 < t < 2.2:
            rp = prog(t, 1.65, 2.2)
            cr.new_path(); cr.set_line_width(8); cr.set_source_rgba(1, 1, 1, .8 * (1 - rp)); cr.arc(cx + 170, cy + 24, 30 + 100 * rp, 0, 2 * math.pi); cr.stroke()
    cx, cy, rr = W / 2 + ax, 1260, 120; fr = clamp(1 - t / GATE)
    cr.new_path(); cr.set_line_width(24); cr.set_source_rgba(1, 1, 1, .15); cr.arc(cx, cy, rr, 0, 2 * math.pi); cr.stroke()
    cr.new_path(); cr.set_source_rgba(*YEL, 1); cr.arc(cx, cy, rr, -math.pi / 2, -math.pi / 2 + 2 * math.pi * fr); cr.stroke()
    text(cr, str(max(1, math.ceil(GATE - t))), cx, cy + 4, 140, YEL, scale=1 + .35 * math.exp(-(t % 1.0) * 9))
    text(cr, "NEW LEVELS EVERY DAY", W / 2 + ax, 1470, 48, WHT, font="Inter", weight=BOLD, alpha=b)

def ending(cr, t):
    a = eo(prog(t, 0, .3)); s1 = back(prog(t, 0, .35)) if t < .35 else 1
    text(cr, "HOW MANY", W / 2, 300, 130, WHT, alpha=a, scale=s1)
    text(cr, "LEVELS DID YOU BEAT?", W / 2, 445, 100, YEL, alpha=a, scale=s1)
    a2 = eo(prog(t, .3, .6))
    for k in range(6):
        x = 90 + k * 155
        cr.set_source_rgba(*LVCOL[k], a2); rrect(cr, x, 560, 140, 110, 30); cr.fill()
        text(cr, f"{k + 1}/6", x + 70, 615, 54, DARK, alpha=a2, shadow=False)
    text(cr, "Comment your score. 6/6 = genius", W / 2, 740, 46, WHT, font="Inter", weight=BOLD, alpha=a2)
    h = eo(prog(t, .9, 1.2)); hs = back(prog(t, .9, 1.3)) if t < 1.3 else 1
    text(cr, "BEAT ALL 6? FOLLOW.", W / 2, 900, 104, WHT, alpha=h, scale=hs)
    h2 = eo(prog(t, 1.3, 1.6))
    text(cr, "NEW LEVELS EVERY DAY", W / 2, 1020, 72, CYA, alpha=h2)
    bt = eo(prog(t, 1.7, 2.0))
    if bt > 0:
        pulse = 1 + .05 * math.sin((t - 1.7) * 9)
        cx, cy, bw, bh = W / 2, 1200, 600, 140
        cr.save(); cr.translate(cx, cy); cr.scale(bt * pulse, bt * pulse)
        cr.set_source_rgba(1, .17, .33, 1); rrect(cr, -bw / 2, -bh / 2, bw, bh, bh / 2); cr.fill()
        text(cr, "+ FOLLOW", 0, 4, 80, WHT, shadow=False)
        cr.restore()
    # last 1.4 s: cross-fade back into the opening teaser so the replay is seamless
    lf = eo(prog(t, END - 1.4, END - .8))
    if lf > 0:
        cr.save(); cr.identity_matrix(); cr.push_group(); background(cr, 0.0, RED); _safe(cr); teaser(cr, 2.0); cr.restore(); cr.pop_group_to_source(); cr.paint_with_alpha(lf); cr.restore()

SAFE_S, SAFE_X, SAFE_Y = 0.80, 495, 94   # keep clear of TikTok/Shorts buttons (right), tabs (top) and caption (bottom)
def _safe(cr):
    cr.save(); cr.translate(SAFE_X - W / 2 * SAFE_S, SAFE_Y); cr.scale(SAFE_S, SAFE_S)

def frame(cr, t):
    if t < INTRO:
        background(cr, t, RED); _safe(cr); teaser(cr, t); cr.restore()
        ex = prog(t, INTRO - .25, INTRO)
        if ex > 0: cr.set_source_rgba(1, 1, 1, .8 * (1 - abs(ex * 2 - 1))); cr.paint()  # white flash cut
        return
    if STARTS[5] - GATE <= t < STARTS[5]:
        background(cr, t, YEL); _safe(cr); gate(cr, t - STARTS[5] + GATE); cr.restore()
        return
    if t < STARTS[5] + LAST:
        qi = 5 if t >= STARTS[5] else int((t - INTRO) // QLEN); lt = t - STARTS[qi]
        c1 = CD1L if qi == 5 else CD1
        pulse = math.exp(-((lt - CD0) % 1.0) * 6) if CD0 <= lt < c1 else 0
        danger = 1 if qi >= 4 else 0
        background(cr, t, LVCOL[qi], pulse, danger)
        _safe(cr); question(cr, lt, qi); cr.restore()
        return
    background(cr, t, None)
    _safe(cr); ending(cr, t - STARTS[5] - LAST); cr.restore()

def sfx(path="sfx_levels.wav"):
    sr = 44100; buf = [0.0] * int(sr * DUR)
    def add(t0, dur, fn):
        s0 = int(t0 * sr)
        for i in range(int(dur * sr)):
            if 0 <= s0 + i < len(buf): buf[s0 + i] += fn(i / sr)
    for k in range(int(DUR * 2)):
        add(k * .5, .18, lambda x: .28 * math.sin(2 * math.pi * (120 - 300 * x) * x) * math.exp(-x * 22))
    add(0, .5, lambda x: .5 * math.sin(2 * math.pi * (160 + 500 * x) * x) * math.exp(-x * 6))
    for qi in range(6):
        b = STARTS[qi]; c1 = CD1L if qi == 5 else CD1
        add(b, .35, lambda x, q=qi: .45 * math.sin(2 * math.pi * (300 + 120 * q + 900 * x) * x) * math.exp(-x * 9))
        for k in range(int(c1 - CD0)):
            f = 1500 if qi < 4 else 1900
            add(b + CD0 + k, .08, lambda x, f=f: .45 * math.sin(2 * math.pi * f * x) * math.exp(-x * 60))
        if qi == 5:  # heartbeat under the genius timer
            for k in range(int(c1 - CD0)):
                add(b + CD0 + k + .35, .12, lambda x: .5 * math.sin(2 * math.pi * 55 * x) * math.exp(-x * 25))
        add(b + c1, .9, lambda x: .35 * (math.sin(2 * math.pi * 880 * x) + math.sin(2 * math.pi * 1320 * x)) * math.exp(-x * 4))
        if qi in (3, 4):
            add(b, .8, lambda x: .5 * math.sin(2 * math.pi * (90 - 40 * x) * x) * math.exp(-x * 3))
    add(STARTS[5] + LAST, .4, lambda x: .4 * math.sin(2 * math.pi * (300 + 900 * x) * x) * math.exp(-x * 9))
    peak = max(abs(v) for v in buf) or 1
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(v / peak * .85 * 32767)) for v in buf))

def run(out, stills=None):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    if stills:
        for f in stills: frame(cr, f); surf.write_to_png(f"lv_{f:05.1f}.png")
        return 0
    tmp = out[:-4] + ".part.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", "sfx_viral.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for f in range(N):
        frame(cr, f / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, out)
    return rc

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ts = [float(x) for x in sys.argv[2:]] or [1.5, 5.0, 9.6, 30.2, 34.0, 44.0, 52.0, 60.5, 65.0]
        run(None, ts)
    else:
        import runpy; runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "viral_sfx.py"))  # the Smarty or Not sound
        sys.exit(run(os.environ.get("LEVELS_OUT", "levels_sample.mp4")))
