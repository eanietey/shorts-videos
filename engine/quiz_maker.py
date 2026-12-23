import cairocffi as cairo, subprocess, math, sys, struct, wave, random
from collections import namedtuple
Ext = namedtuple('Ext', 'x_bearing y_bearing width height x_advance y_advance')
def ext(cr, s): return Ext(*cr.text_extents(s))

W, H, FPS = 1080, 1920, 30
BG1, BG2 = (0.07, 0.03, 0.13), (0.20, 0.04, 0.24)
MAG, YEL, GRN, RED, WHT, CYA = (1, .18, .53), (1, .82, .25), (.18, .9, .42), (1, .27, .3), (1, 1, 1), (.2, .8, 1)
DARK = (0.05, 0.03, 0.1)

import json, os
_qpath = os.environ.get("QUIZ_JSON", "questions.json")
_COLS = [GRN, CYA, YEL, MAG, (1, .55, .2)]
QS = json.load(open(_qpath))
for _i, _q in enumerate(QS):
    _q["color"] = _COLS[_i % len(_COLS)]
HOOK, QLEN, CTA = 0.0, 10.0, 5.0
EP = os.environ.get("QUIZ_EP", "").strip()
TEASER = os.environ.get("QUIZ_TEASER", "").strip().upper()
HOOKTXT = (os.environ.get("QUIZ_HOOK", "").strip() or "ONLY 1% GET ALL 3 RIGHT").upper()
# science quizzes can reach TikTok's fact-checked STEM feed: no made-up statistics on screen there
STEM = {"SCIENCE","SPACE","BODY","HUMAN BODY","ANIMALS","BIOLOGY","PHYSICS","CHEMISTRY","OCEANS","OCEAN","NATURE","PLANTS","EARTH","WEATHER","TECH","TECHNOLOGY","ENGINEERING","MATHS","MATH","EVERYDAY SCIENCE"}
if sum(q["field"].upper() in STEM for q in QS) >= 2:
    import re
    _n = re.search(r"#(\d)", HOOKTXT)
    if "%" in HOOKTXT or "NOBODY" in HOOKTXT: HOOKTXT = f"BET YOU MISS #{_n.group(1)}" if _n else "CAN YOU GET ALL 3?"
CD0, CD1 = 2.6, 6.6          # countdown window inside each question (4 s)
GATE = 3.0 if len(QS) > 1 else 0.0      # "follow before the last question" screen
QST = [HOOK + i * QLEN + (GATE if i == len(QS) - 1 else 0) for i in range(len(QS))]   # start of each question
GT0 = QST[-1] - GATE
QEND = QST[-1] + QLEN
DUR = QEND + CTA
N = int(DUR * FPS)

def clamp(x, a=0, b=1): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a))
def eo(x): return 1 - (1 - x) ** 3
def back(x, s=1.9): x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2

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
    ox = -e.width / 2 - e.x_bearing if align == "c" else -e.x_bearing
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

random.seed(4)
DOTS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(3, 9), random.uniform(.2, 1)) for _ in range(60)]
BOLD = cairo.FONT_WEIGHT_BOLD

def background(cr, t, tint=None, pulse=0):
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, *BG1); g.add_color_stop_rgb(1, *BG2)
    cr.set_source(g); cr.paint()
    if tint:
        rg = cairo.RadialGradient(W / 2, 0, 50, W / 2, 0, 1100)
        rg.add_color_stop_rgba(0, *tint, .22); rg.add_color_stop_rgba(1, *tint, 0)
        cr.set_source(rg); cr.paint()
    for x, y, r, sp in DOTS:
        cr.new_path(); cr.set_source_rgba(1, 1, 1, .06 + .05 * sp)
        cr.arc(x, (y - t * 60 * sp) % H, r, 0, 2 * math.pi); cr.fill()
    if pulse: cr.set_source_rgba(*MAG, .10 * pulse); cr.paint()

def hook(cr, t):
    out = eo(prog(t, 2.2, 2.6))
    s1 = back(prog(t, 0, .35)) if t < .35 else 1 + .03 * math.sin(t * 9)
    dy = -out * 900
    text(cr, "ONLY 1%", W / 2, 700 + dy, 250, YEL, scale=s1)
    a2 = eo(prog(t, .45, .8))
    text(cr, "GET ALL 3 RIGHT", W / 2 - (1 - a2) * 700, 910 + dy, 112, WHT, alpha=a2)
    a3 = eo(prog(t, .9, 1.2))
    if a3 > 0:
        for k, q in enumerate(QS):
            x = 100 + k * 300
            cr.set_source_rgba(*q["color"], a3); rrect(cr, x, 1040 + dy, 280, 84, 42); cr.fill()
            text(cr, q["field"], x + 140, 1082 + dy, 44, DARK, font="Inter", weight=BOLD, alpha=a3, shadow=False)

def question(cr, t, qi):
    q = QS[qi]
    exit_ = eo(prog(t, QLEN - .35, QLEN))
    ax = -exit_ * W  # slide whole question off to the left at the end
    # series tag (always) + dare banner on Q1
    tag = f"SMARTY OR NOT · DAILY #{EP}" if EP else "SMARTY OR NOT · DAILY"
    text(cr, tag, W / 2 + ax, 70, 38, (.8, .85, .95), font="Inter", weight=BOLD, alpha=.9, shadow=False)
    if qi == 0:
        ha = 1 - prog(t, 3.6, 4.0)
        if ha > 0:
            hs = fit(cr, HOOKTXT, "Anton", cairo.FONT_WEIGHT_NORMAL, 64, 880)
            cr.select_font_face("Anton"); cr.set_font_size(hs); bw = ext(cr, HOOKTXT).x_advance + 70
            cr.set_source_rgba(*YEL, ha); rrect(cr, W / 2 - bw / 2 + ax, 108, bw, 82, 41); cr.fill()
            text(cr, HOOKTXT, W / 2 + ax, 150, hs, DARK, alpha=ha, shadow=False)
    # badge
    a = eo(prog(t, 0, .3)) if qi else 1
    cr.set_source_rgba(*q["color"], a); rrect(cr, 300 + ax, 200, 480, 84, 42); cr.fill()
    text(cr, f"Q{qi + 1}/3 · {q['field']}", W / 2 + ax, 242, 42, DARK, font="Inter", weight=BOLD, alpha=a, shadow=False)
    # question lines, word pop
    size = min(fit(cr, ln, "Anton", cairo.FONT_WEIGHT_NORMAL, 130, 940) for ln in q["lines"])
    i = 0
    for li, ln in enumerate(q["lines"]):
        cr.select_font_face("Anton"); cr.set_font_size(size)
        words = ln.split(" ")
        sp = ext(cr, " ").x_advance
        widths = [ext(cr, w).x_advance for w in words]
        x = W / 2 - (sum(widths) + sp * (len(words) - 1)) / 2
        for w, wd in zip(words, widths):
            st = .15 + i * .12
            p = 1 if qi == 0 else (back(prog(t, st, st + .3)) if t < st + .3 else 1)
            hi = w in q["hi"].split(" ")
            text(cr, w, x + wd / 2 + ax, 380 + li * size * 1.22, size, q["color"] if hi else WHT, scale=p)
            x += wd + sp; i += 1
    # options
    rev = prog(t, CD1, CD1 + .35)
    for k, val in enumerate(q["opts"]):
        o0 = .35 if qi == 0 else 1.0
        p = eo(prog(t, o0 + k * .13, o0 + .4 + k * .13))
        if p <= 0: continue
        y = 700 + k * 170
        x = 120 + (1 - p) * (W + 200) * (1 if k % 2 == 0 else -1) + ax
        ok = k == q["ok"]
        if rev > 0 and ok:
            fill = tuple(WHT[c] * (1 - rev) + GRN[c] * rev for c in range(3)); fa = 1
        else:
            fill = WHT; fa = 1 - .65 * rev if rev > 0 else 1
        bump = 1 + .06 * math.sin(prog(t, CD1, CD1 + .5) * math.pi) if ok else 1
        cr.save(); cr.translate(x + 420, y + 68); cr.scale(bump, bump); cr.translate(-(x + 420), -(y + 68))
        cr.set_source_rgba(*fill, .95 if (ok and rev) else .14 * fa); rrect(cr, x, y, 840, 136, 32); cr.fill()
        cr.set_line_width(5); cr.set_source_rgba(*fill, .9 * fa); rrect(cr, x, y, 840, 136, 32); cr.stroke()
        cr.new_path(); cr.set_source_rgba(*((0.05, .3, .12) if (ok and rev) else MAG), fa); cr.arc(x + 75, y + 68, 46, 0, 2 * math.pi); cr.fill()
        text(cr, "ABCD"[k], x + 75, y + 68, 54, WHT, font="Inter", weight=BOLD, alpha=fa, shadow=False)
        vs = fit(cr, val, "Inter", cairo.FONT_WEIGHT_BOLD, 62, 560)
        text(cr, val, x + 150, y + 70, vs, (0.04, .18, .08) if (ok and rev) else WHT, font="Inter", weight=BOLD, alpha=fa, align="l", shadow=False)
        cx, cy = x + 770, y + 68
        if rev > 0 and not ok:
            cr.new_path(); cr.set_source_rgba(*RED, rev * .9); cr.set_line_width(10)
            cr.move_to(cx - 24, cy - 24); cr.line_to(cx + 24, cy + 24); cr.move_to(cx + 24, cy - 24); cr.line_to(cx - 24, cy + 24); cr.stroke()
        if rev > 0 and ok:
            cr.new_path(); cr.set_source_rgba(.04, .2, .08, rev); cr.set_line_width(14)
            cr.move_to(cx - 30, cy); cr.line_to(cx - 8, cy + 24); cr.line_to(cx + 32, cy - 26); cr.stroke()
        cr.restore()
    # countdown
    if CD0 - .4 <= t < CD1 + .4:
        a = eo(prog(t, CD0 - .4, CD0)) * (1 - prog(t, CD1, CD1 + .4))
        cx, cy, R = W / 2 + ax, 1475, 100
        frac = clamp((CD1 - t) / (CD1 - CD0))
        cr.new_path(); cr.set_line_width(22); cr.set_source_rgba(1, 1, 1, .15 * a); cr.arc(cx, cy, R, 0, 2 * math.pi); cr.stroke()
        col = YEL if frac > .4 else RED
        cr.new_path(); cr.set_source_rgba(*col, a); cr.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); cr.stroke()
        n = max(1, math.ceil(CD1 - t)) if t >= CD0 else int(CD1 - CD0)
        sub = (t - CD0) % 1.0 if t >= CD0 else 1
        text(cr, str(n), cx, cy + 4, 115, col, alpha=a, scale=1 + .35 * math.exp(-sub * 9))
    # comment-before-reveal prompt
    if CD0 - .2 <= t < CD1:
        pa = eo(prog(t, CD0 - .2, CD0 + .2))
        text(cr, "COMMENT YOUR ANSWER BEFORE THE REVEAL", W / 2 + ax, 1640, 40, YEL, font="Inter", weight=BOLD, alpha=pa)
    # reveal
    if t >= CD1 + .2:
        a = eo(prog(t, CD1 + .2, CD1 + .5))
        s = back(prog(t, CD1 + .2, CD1 + .55)) if t < CD1 + .55 else 1
        asz = fit(cr, q["ans"], "Anton", cairo.FONT_WEIGHT_NORMAL, 150, 900)
        text(cr, q["ans"], W / 2 + ax, 1440, asz, GRN, alpha=a, scale=s)
        a2 = eo(prog(t, CD1 + .6, CD1 + .9))
        for li, ln in enumerate(q["why"]):
            text(cr, ln, W / 2 + ax, 1560 + li * 62, 44, WHT, font="Inter", weight=BOLD, alpha=a2)
    # like prompt, right after Q1's answer (when they feel smart)
    if qi == 0 and t >= CD1 + 1.1:
        n = eo(prog(t, CD1 + 1.1, CD1 + 1.4)) * (1 - prog(t, QLEN - .45, QLEN - .2))
        beat = 1 + .12 * max(0.0, math.sin((t - CD1) * 7)) ** 8
        sc = max(.02, back(prog(t, CD1 + 1.1, CD1 + 1.45)) if t < CD1 + 1.45 else 1)
        cx, cy, bw, bh = W / 2 + ax, 1765, 820, 118
        cr.save(); cr.translate(cx, cy); cr.scale(sc, sc)
        cr.set_source_rgba(1, 1, 1, .96 * n); rrect(cr, -bw / 2, -bh / 2, bw, bh, bh / 2); cr.fill()
        # heart icon
        cr.save(); cr.translate(-bw / 2 + 78, 2); cr.scale(beat * 1.5, beat * 1.5)
        cr.new_path(); cr.move_to(0, 18); cr.curve_to(-30, -4, -22, -30, 0, -14); cr.curve_to(22, -30, 30, -4, 0, 18); cr.close_path()
        cr.set_source_rgba(1, .17, .33, n); cr.fill(); cr.restore()
        text(cr, "GOT IT RIGHT? TAP THE LIKE", 40, 4, 50, (1, .17, .33), alpha=n, shadow=False)
        cr.restore()
    # like prompt right after Q1's answer (when viewers feel smart)
    if qi == 0 and t >= CD1 + 1.0:
        n = eo(prog(t, CD1 + 1.0, CD1 + 1.3)) * (1 - prog(t, QLEN - .45, QLEN - .2))
        sc = back(prog(t, CD1 + 1.0, CD1 + 1.35)) if t < CD1 + 1.35 else 1 + .03 * math.sin((t - CD1) * 8)
        sc = max(sc, .02)
        cx, cy, bw, bh = W / 2 + ax, 1765, 760, 112
        cr.save(); cr.translate(cx, cy); cr.scale(sc, sc)
        cr.set_source_rgba(1, 1, 1, .96 * n); rrect(cr, -bw / 2, -bh / 2, bw, bh, bh / 2); cr.fill()
        # heart
        hx, hy, hr = -bw / 2 + 70, 2, 22
        cr.new_path(); cr.set_source_rgba(1, .17, .33, n)
        cr.move_to(hx, hy + hr * 1.1)
        cr.curve_to(hx - hr * 2.0, hy - hr * .2, hx - hr * .9, hy - hr * 1.6, hx, hy - hr * .55)
        cr.curve_to(hx + hr * .9, hy - hr * 1.6, hx + hr * 2.0, hy - hr * .2, hx, hy + hr * 1.1)
        cr.close_path(); cr.fill()
        text(cr, "GOT IT RIGHT? TAP LIKE", 40, 4, 50, DARK, alpha=n, shadow=False)
        cr.restore()
def gate(cr, t):
    """Right before the last question: follow first. A 3-2-1 countdown, then the question comes by itself."""
    a = eo(prog(t, 0, .22)); out = eo(prog(t, GATE - .25, GATE)); ax = (1 - a) * W - out * W
    n = len(QS) - 1
    text(cr, f"GOT {n}/{n} SO FAR?", W / 2 + ax, 330, 84, (.8, .85, .95))
    s1 = back(prog(t, .1, .45)) if t < .45 else 1
    text(cr, "LAST QUESTION", W / 2 + ax, 520, 172, WHT, scale=max(s1, .01))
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
    text(cr, "NEW QUIZ EVERY DAY", W / 2 + ax, 1470, 48, WHT, font="Inter", weight=BOLD, alpha=b)

def cta(cr, t):
    # 1) score call-out
    a = eo(prog(t, 0, .3)); s1 = back(prog(t, 0, .35)) if t < .35 else 1
    text(cr, "HOW MANY", W / 2, 330, 130, WHT, alpha=a, scale=s1)
    text(cr, "DID YOU GET?", W / 2, 480, 130, YEL, alpha=a, scale=s1)
    a2 = eo(prog(t, .3, .6))
    for k, lab in enumerate(["0", "1", "2", "3"]):
        x = 150 + k * 200
        col = [RED, MAG, CYA, GRN][k]
        cr.set_source_rgba(*col, a2); rrect(cr, x, 590, 180, 120, 34); cr.fill()
        text(cr, lab + "/3", x + 90, 650, 60, DARK, alpha=a2, shadow=False)
    text(cr, "Drop your score in the comments", W / 2, 780, 46, WHT, font="Inter", weight=BOLD, alpha=a2)
    # 2) the follow hook
    h = eo(prog(t, .9, 1.25)); hs = back(prog(t, .9, 1.3)) if t < 1.3 else 1
    text(cr, "GOT 3/3? FOLLOW.", W / 2, 950, 112, WHT, alpha=h, scale=hs)
    h2 = eo(prog(t, 1.4, 1.7))
    text(cr, "GOT 0/3? FOLLOW HARDER.", W / 2, 1075, 84, YEL, alpha=h2, scale=back(prog(t, 1.4, 1.75)) if t < 1.75 else 1)
    # 3) pulsing follow button with a tap
    bt = eo(prog(t, 1.8, 2.1))
    if bt > 0:
        pulse = 1 + .05 * math.sin((t - 1.8) * 9)
        tap = prog(t, 2.6, 2.75) - prog(t, 2.75, 2.95)
        sc = bt * pulse * (1 - .08 * tap)
        cx, cy, bw, bh = W / 2, 1250, 600, 150
        cr.save(); cr.translate(cx, cy); cr.scale(sc, sc)
        glow = cairo.RadialGradient(0, 0, 40, 0, 0, 420); glow.add_color_stop_rgba(0, 1, .17, .33, .45); glow.add_color_stop_rgba(1, 1, .17, .33, 0)
        cr.set_source(glow); cr.paint_with_alpha(bt)
        done = t > 2.8
        cr.set_source_rgba(*((.18, .9, .42) if done else (1, .17, .33)), 1); rrect(cr, -bw / 2, -bh / 2, bw, bh, bh / 2); cr.fill()
        text(cr, "FOLLOWING" if done else "+ FOLLOW", 0, 4, 84, WHT if not done else DARK, shadow=False)
        cr.restore()
        if 2.5 < t < 3.2:  # finger tap ring
            rp = prog(t, 2.7, 3.2)
            cr.new_path(); cr.set_line_width(8); cr.set_source_rgba(1, 1, 1, .8 * (1 - rp)); cr.arc(cx + 150, cy + 20, 30 + 90 * rp, 0, 2 * math.pi); cr.stroke()
    a4 = eo(prog(t, 3.0, 3.3))
    if TEASER:
        cr.set_source_rgba(1, 1, 1, .08 * a4); rrect(cr, 90, 1400, W - 180, 230, 36); cr.fill()
        cr.set_line_width(4); cr.set_source_rgba(*CYA, .8 * a4); rrect(cr, 90, 1400, W - 180, 230, 36); cr.stroke()
        text(cr, "NEXT QUIZ: CAN YOU GET THIS ONE?", W / 2, 1460, 42, CYA, font="Inter", weight=BOLD, alpha=a4, shadow=False)
        ts = fit(cr, TEASER, "Anton", cairo.FONT_WEIGHT_NORMAL, 86, 840)
        text(cr, TEASER, W / 2, 1550, ts, WHT, alpha=a4, scale=back(prog(t, 3.0, 3.4)) if t < 3.4 else 1)
        f = eo(prog(t, 3.5, 3.8)); fs = back(prog(t, 3.5, 3.85)) if t < 3.85 else 1 + .04 * math.sin((t - 3.5) * 9)
        cr.set_source_rgba(1, .17, .33, .95 * f); rrect(cr, W / 2 - 400, 1665, 800, 96, 48); cr.fill()
        text(cr, "ANSWER DROPS TOMORROW · FOLLOW", W / 2, 1713, 44, WHT, alpha=f, scale=fs, shadow=False)
    else:
        text(cr, "New quiz every day. Tomorrow's is harder.", W / 2, 1400, 44, WHT, font="Inter", weight=BOLD, alpha=a4)

def frame(cr, t):
    qi = next((k for k, b in enumerate(QST) if b <= t < b + QLEN), None)
    ingate = GATE and GT0 <= t < QST[-1]
    lt = t - QST[qi] if qi is not None else 0
    pulse = math.exp(-((lt - CD0) % 1.0) * 6) if qi is not None and CD0 <= lt < CD1 else 0
    background(cr, t, QS[qi]["color"] if qi is not None else YEL if ingate else None, pulse)
    cr.save(); cr.translate(495 - W / 2 * .80, 94); cr.scale(.80, .80)   # safe frame: clear of the app's buttons and caption
    if t < HOOK: hook(cr, t)
    if qi is not None: question(cr, lt, qi)
    elif ingate: gate(cr, t - GT0)
    else: cta(cr, t - QEND)
    cr.restore()
    fl = prog(t, DUR - .25, DUR)
    if fl > 0: cr.set_source_rgba(*BG1, fl); cr.paint()

def sfx():
    """The Smarty or Not tune under the whole Short, plus a soft piano pluck on each reveal."""
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    # this file often travels alone: fetch the tune's two companion files when they are missing
    for name in ("son_music.py", "son_loop.wav"):
        dst = os.path.join(here, name)
        if not os.path.exists(dst):
            subprocess.run(["curl", "-fsSL", "--retry", "3", "-o", dst,
                            "https://raw.githubusercontent.com/eanietey/shorts-videos/main/engine/" + name], check=True)
    import son_music
    son_music.mix(DUR, "sfx3.wav", reveals=[b + CD1 for b in QST])

def run(out, stills=None):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    if stills:
        for f in stills: frame(cr, f); surf.write_to_png(f"s3_{f:05.1f}.png")
        return 0
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", "sfx3.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        frame(cr, f / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); return p.wait()

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        run(None, [0.0, 4.5, 8.6, 14.5, 18.6, 21.4, 22.4, 34.0, 37.2])
    else:
        sfx(); sys.exit(run(os.environ.get("QUIZ_OUT", "tmp_quiz3.mp4")))
