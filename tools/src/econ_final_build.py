"""Builds economics/final/ (index.html, app.js, quiz.js) from tools/src/econ-final/chN.html (the notes),
the figures drawn below and econ_final_widgets.js (the interactive figures). Page frame, styles and page logic come from
economics/midterm. Run: python3 tools/src/econ_final_build.py, then python3 tools/stamp.py"""
import re, os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
MID = REPO + "/economics/midterm"
OUT = REPO + "/economics/final"
os.makedirs(OUT, exist_ok=True)
lines = open(MID + "/index.html", encoding="utf-8").read().split("\n")
CHAPTERS = ["ch13", "ch21", "ch10", "ch11", "ch12", "ch19", "ch20", "ch28", "ch22"]  # recommended reading order (tabs, sections, progress)
TITLES = {"ch10": "Ch10 Externalities", "ch11": "Ch11 Public goods", "ch13": "Ch13 Costs", "ch19": "Ch19 Earnings", "ch20": "Ch20 Inequality", "ch21": "Ch21 Consumer choice", "ch12": "Ch12 Tax system", "ch22": "Ch22 Micro frontiers", "ch28": "Ch28 Unemployment"}
import sys, json
sys.path.insert(0, HERE)
from econ_final_hw import HW
from econ_final_mc import MC
import econ_final_quick

# ---------- figures (same frame and classes as the midterm figures) ----------
MK = [0]
def X(q): return 44 + 278 * q / 100
def Y(p): return 214 - 198 * p / 100

class Fig:
    def __init__(self, xl, yl, top=None, vb="-22 -22 362 290"):
        MK[0] += 1
        self.id = "ahf_%d" % MK[0]
        self.s = ['<svg viewBox="%s" role="img"><defs><marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ahd"/></marker></defs>' % (vb, self.id),
                  '<line class="ax" x1="44" y1="214" x2="328" y2="214"/><line class="ax" x1="44" y1="214" x2="44" y2="10"/>',
                  '<text class="axl" x="328" y="253" text-anchor="end">%s</text><text class="axl" x="50" y="14">%s</text>' % (xl, yl)]
        if top:
            self.s.append('<text class="lb" x="322.0" y="-6" text-anchor="end">%s</text>' % top)
    def curve(self, cls, q1, p1, q2, p2, lab):
        w = len(re.sub(r"<[^>]+>", "", lab)) * 7.2
        if X(q2) + 2.8 + w <= 338:
            t = '<text class="lb" x="%.1f" y="%.1f" text-anchor="start">%s</text>' % (X(q2) + 2.8, Y(p2), lab)
        else:   # too long for the space on the right: end it at the curve's end, above the line
            t = '<text class="lb" x="%.1f" y="%.1f" text-anchor="end">%s</text>' % (X(q2), Y(p2) - 9, lab)
        self.s.append('<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>%s' % (cls, X(q1), Y(p1), X(q2), Y(p2), t))
    def guide(self, q, p, plab=None, qlab=None, cls="gl"):
        self.s.append('<line class="%s" x1="44.0" y1="%.1f" x2="%.1f" y2="%.1f"/><line class="%s" x1="%.1f" y1="214.0" x2="%.1f" y2="%.1f"/>' % (cls, Y(p), X(q), Y(p), cls, X(q), X(q), Y(p)))
        if plab: self.s.append('<text class="tk" x="40" y="%.1f" text-anchor="end">%s</text>' % (Y(p) + 4, plab))
        if qlab: self.s.append('<text class="tk" x="%.1f" y="229" text-anchor="middle">%s</text>' % (X(q), qlab))
    def dot(self, q, p): self.s.append('<circle class="dot" cx="%.1f" cy="%.1f" r="3.5"/>' % (X(q), Y(p)))
    def hline(self, p, lab):
        self.s.append('<line class="cv4" x1="44.0" y1="%.1f" x2="322.0" y2="%.1f"/><text class="tk" x="40" y="%.1f" text-anchor="end">%s</text>' % (Y(p), Y(p), Y(p) + 4, lab))
    def gap(self, q1, q2, p, lab, dy=-8):
        self.s.append('<line class="gapl" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><text class="lb2" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (X(q1), Y(p), X(q2), Y(p), X((q1 + q2) / 2), Y(p) + dy, lab))
    def arrow(self, q1, p1, q2, p2):
        self.s.append('<line class="gl2" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" marker-end="url(#%s)"/>' % (X(q1), Y(p1), X(q2), Y(p2), self.id))
    def text(self, q, p, t, anchor="middle"):
        self.s.append('<text class="lb2" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (X(q), Y(p), anchor, t))
    def poly(self, cls, pts):
        self.s.append('<polygon class="%s" points="%s"/>' % (cls, " ".join("%.1f,%.1f" % (X(q), Y(p)) for q, p in pts)))
    def fn(self, cls, f, q0, q1, lab=None, n=60, lq=None):
        """a curve p = f(q) from q0 to q1, clipped to the plot; label at its end (or at lq)"""
        pts = [(q0 + (q1 - q0) * i / n, f(q0 + (q1 - q0) * i / n)) for i in range(n + 1)]
        pts = [(q, p) for q, p in pts if 0 <= p <= 100]
        self.s.append('<polyline class="%s" points="%s"/>' % (cls, " ".join("%.1f,%.1f" % (X(q), Y(p)) for q, p in pts)))
        if lab:
            q, p = (lq, f(lq)) if lq is not None else pts[-1]
            self.s.append('<text class="lb" x="%.1f" y="%.1f" text-anchor="start">%s</text>' % (X(q) + 3, Y(p) - 3, lab))
    def tick(self, q=None, p=None, lab=""):
        if q is not None: self.s.append('<text class="tk" x="%.1f" y="229" text-anchor="middle">%s</text>' % (X(q), lab))
        if p is not None: self.s.append('<text class="tk" x="40" y="%.1f" text-anchor="end">%s</text>' % (Y(p) + 4, lab))
    def out(self, cap=None):
        c = "<figcaption>%s</figcaption>" % cap if cap else ""
        return '<figure class="fg">' + "".join(self.s) + "</svg>" + c + "</figure>"

def zh(en, z): return '%s<span class="zhn">%s</span>' % (en, z)

# labor force: boxes and arrows, played in flow order (box → arrow → box)
def fig_lf():
    def box(x, y, w, h, t, sub, step):
        return ('<rect data-step="%d" x="%d" y="%d" width="%d" height="%d" rx="10" fill="var(--paper2)" stroke="var(--ink)" stroke-width="1.4"/>' % (step, x, y, w, h) +
                '<text data-step="%d" x="%d" y="%d" text-anchor="middle" class="lb">%s</text>' % (step, x + w / 2, y + h / 2 - 2, t) +
                '<text data-step="%d" x="%d" y="%d" text-anchor="middle" class="tk">%s</text>' % (step, x + w / 2, y + h / 2 + 15, sub))
    def arr(x1, y1, x2, y2, step):
        return '<line data-step="%d" class="gl2" x1="%d" y1="%d" x2="%d" y2="%d" stroke="var(--ink)" stroke-width="1.6" marker-end="url(#ahf_lf)"/>' % (step, x1, y1, x2, y2)
    s = ('<svg viewBox="0 0 640 250" role="img"><defs><marker id="ahf_lf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ahd"/></marker></defs>' +
         box(220, 8, 200, 52, "Adult population (16+)", "253.4 million", 0) +
         arr(280, 60, 165, 100, 1) + arr(360, 60, 475, 100, 1) +
         box(60, 102, 200, 52, "Labor force", "158.9 million", 2) +
         box(380, 102, 200, 52, "Not in the labor force", "94.5 million", 2) +
         arr(125, 154, 85, 190, 3) + arr(195, 154, 245, 190, 3) +
         box(0, 192, 160, 52, "Employed", "151.1 million", 4) +
         box(180, 192, 160, 52, "Unemployed", "7.8 million", 4) +
         '<text data-step="5" x="500" y="205" text-anchor="middle" class="lb2">u-rate = 7.8 ÷ 158.9 = 4.9%</text>' +
         '<text data-step="5" x="500" y="230" text-anchor="middle" class="lb2">LF part. = 158.9 ÷ 253.4 = 62.7%</text></svg>')
    return '<div class="two" style="display:block"><figure class="fg wide">' + s + "<figcaption>" + zh("The three groups, with the June 2016 numbers of Active Learning 1. The u-rate uses the labor force; the participation rate uses the adult population.",
            "三組人口，用 Active Learning 1 的 2016 年 6 月數字。失業率的分母是勞動力，勞參率的分母是成年人口。") + "</figcaption></figure></div>"

# natural vs actual u-rate (annual averages, approximate)
U = [5.5,6.7,5.5,5.7,5.2,4.5,3.8,3.8,3.6,3.5,4.9,5.9,5.6,4.9,5.6,8.5,7.7,7.1,6.1,5.8,7.1,7.6,9.7,9.6,7.5,7.2,7.0,6.2,5.5,5.3,5.6,6.8,7.5,6.9,6.1,5.6,5.4,4.9,4.5,4.2,4.0,4.7,5.8,6.0,5.5,5.1,4.6,4.6,5.8,9.3,9.6,8.9,8.1,7.4,6.2,5.3,4.9]
NAT = {1960: 5.5, 1970: 5.9, 1978: 6.2, 1990: 5.8, 2000: 5.1, 2008: 5.0, 2016: 4.8}
def nat(y):
    ks = sorted(NAT)
    for a, b in zip(ks, ks[1:]):
        if a <= y <= b: return NAT[a] + (NAT[b] - NAT[a]) * (y - a) / (b - a)
def fig_unat():
    x = lambda y: 50 + (y - 1960) * 560 / 56
    yv = lambda u: 200 - u * 18
    s = ['<svg viewBox="0 0 640 250" role="img">',
         '<line class="ax" x1="50" y1="200" x2="616" y2="200"/><line class="ax" x1="50" y1="200" x2="50" y2="14"/>']
    for u in (2, 4, 6, 8, 10):
        s.append('<line class="gl" x1="50" y1="%.1f" x2="610" y2="%.1f"/><text class="tk" x="44" y="%.1f" text-anchor="end">%d%%</text>' % (yv(u), yv(u), yv(u) + 4, u))
    for y in range(1960, 2017, 10):
        s.append('<text class="tk" x="%.1f" y="216" text-anchor="middle">%d</text>' % (x(y), y))
    s.append('<polyline class="cv2" fill="none" points="%s"/>' % " ".join("%.1f,%.1f" % (x(1960 + i), yv(nat(1960 + i))) for i in range(57)))
    s.append('<polyline class="cv" fill="none" points="%s"/>' % " ".join("%.1f,%.1f" % (x(1960 + i), yv(u)) for i, u in enumerate(U)))
    s.append('<text class="lb" x="%.1f" y="%.1f">Actual u-rate</text>' % (x(1982) + 6, yv(9.7) - 2))
    s.append('<text class="lb" x="%.1f" y="%.1f" text-anchor="middle">Natural rate u*</text>' % (x(1999), yv(5.1) + 34))
    s.append('<text class="lb2" x="%.1f" y="%.1f" text-anchor="middle">recession: u − u* &gt; 0</text>' % (x(2010), yv(10.6)))
    s.append('<text class="lb2" x="%.1f" y="%.1f" text-anchor="middle">boom: u − u* &lt; 0</text>' % (x(1968), yv(2.4)))
    s.append('<text class="axl" x="616" y="240" text-anchor="end">year</text><text class="axl" x="56" y="12">% of labor force</text></svg>')
    return '<div class="two" style="display:block"><figure class="fg wide">' + "".join(s) + "<figcaption>" + zh("U.S. unemployment, 1960–2016 (annual averages, approximate). The actual rate moves above the natural rate in recessions and below it in booms; the gap is cyclical unemployment.",
            "美國失業率 1960–2016（年平均，約略值）。衰退時實際失業率高於自然失業率，繁榮時低於；兩者的差距就是週期性失業。") + "</figcaption></figure></div>"

def fig_struct():
    f = Fig("L labor", "W wage", vb="-22 0 362 268")
    f.curve("cv", 0, 100, 100, 0, "D")
    f.curve("cv2", 0, 0, 100, 100, "S")
    f.guide(50, 50, "W<tspan baseline-shift='sub' font-size='10'>E</tspan>", "L<tspan baseline-shift='sub' font-size='10'>E</tspan>")
    f.dot(50, 50)
    f.hline(70, "W₁")
    f.guide(30, 70, None, "L<tspan baseline-shift='sub' font-size='10'>D</tspan>")
    f.guide(70, 70, None, "L<tspan baseline-shift='sub' font-size='10'>S</tspan>")
    f.gap(30, 70, 70, "unemployment")
    return '<div class="two">' + f.out(zh("At the actual wage W₁ above the equilibrium WE, labor supplied LS exceeds labor demanded LD: the gap is structural unemployment.",
                 "實際工資 W₁ 高於均衡工資 WE 時，勞動供給量 LS 大於勞動需求量 LD，差距就是結構性失業。")) + \
        '<div class="box zh"><span class="lbl">Why the wage stays above WE</span><b>1. Minimum-wage laws</b>: the law sets the floor.<br><b>2. Unions</b>: collective bargaining pushes the wage up.<br><b>3. Efficiency wages</b>: the firm itself chooses to pay more.<br>In all three the wage cannot fall to clear the market, so the surplus of labor stays.<span class="zhn">1. 最低工資法：法律訂下限。2. 工會：集體議價把工資推高。3. 效率工資：廠商自己選擇多付。三種情況工資都降不下來讓市場結清，勞動過剩就一直存在。</span></div></div>'

def fig_union():
    a = Fig("L manufacturing", "W", "Manufacturing: union", vb="-22 -22 362 290")
    a.curve("cv", 0, 100, 100, 0, "D")
    a.curve("cv2", 0, 0, 100, 100, "S")
    a.guide(50, 50, "W₀", "L₀")
    a.dot(50, 50)
    a.hline(70, "W<tspan baseline-shift='sub' font-size='10'>union</tspan>")
    a.guide(30, 70, None, "L₁")
    a.gap(30, 70, 70, "outsiders")
    b = Fig("L services", "W", "Services: outsiders arrive", vb="-22 -22 362 290")
    b.curve("cv", 0, 100, 100, 0, "D")
    b.curve("cv2", 0, 0, 100, 100, "S₁")
    b.guide(50, 50, "W₀", "L₀")
    b.dot(50, 50)
    b.arrow(62, 62, 76, 56)
    b.curve("cv3 dash", 20, 0, 100, 80, "S₂")
    b.guide(60, 40, "W₁", "L₁", "gl2")
    b.dot(60, 40)
    return '<div class="two">' + a.out(zh("The union raises the manufacturing wage to W<sub>union</sub>: employment falls from L₀ to L₁. Insiders gain; outsiders lose their jobs.",
                                       "工會把製造業工資拉到 W<sub>union</sub>：就業從 L₀ 降到 L₁。局內人得利，局外人失業。")) + \
        b.out(zh("Outsiders move to the non-union service market: supply shifts right from S₁ to S₂, the service wage falls and service employment rises.",
                 "局外人移到沒有工會的服務業：供給從 S₁ 右移到 S₂，服務業工資下降、就業增加。")) + "</div>"

def fig_mandate():
    a = Fig("L labor", "W", "(c) workers value the benefit at $4", vb="-22 -22 362 290")
    a.curve("cv", 0, 100, 100, 0, "D₁")
    a.curve("cv2", 0, 0, 100, 100, "S₁")
    a.guide(50, 50, "W₁", "L₁ = L₂")
    a.dot(50, 50)
    a.arrow(25, 75, 25, 57)
    a.arrow(80, 80, 80, 62)
    a.curve("cv3 dash", 0, 80, 80, 0, "D₂")
    a.curve("cv3 dash", 20, 0, 100, 80, "S₂")
    a.guide(50, 30, "W₁ − 4", None, "gl2")
    a.dot(50, 30)
    b = Fig("L labor", "W", "(e) workers do not value it", vb="-22 -22 362 290")
    b.curve("cv", 0, 100, 100, 0, "D₁")
    b.curve("cv2", 0, 0, 100, 100, "S")
    b.guide(50, 50, "W₁", "L₁")
    b.dot(50, 50)
    b.arrow(25, 75, 25, 57)
    b.curve("cv3 dash", 0, 80, 80, 0, "D₂")
    b.guide(40, 40, "W₂", "L₂", "gl2")
    b.dot(40, 40)
    return '<div class="two">' + a.out(zh("Both curves shift down by $4: the wage falls by $4 and employment stays the same.",
                                       "兩條線都下移 $4：工資降 $4，就業不變。")) + \
        b.out(zh("Only demand shifts down: the wage falls by less than $4 and employment falls.",
                 "只有需求下移：工資降不到 $4，就業下降。")) + "</div>"


# ---------- Ch12 / Ch22 figures ----------
def _mk(i): return '<defs><marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ahd"/></marker></defs>' % i
def _box(x, y, w, h, t, sub, step, hl=False):
    st = ' stroke="var(--seal)" stroke-width="1.8"' if hl else ' stroke="var(--ink)" stroke-width="1.4"'
    s = '<rect data-step="%d" x="%d" y="%d" width="%d" height="%d" rx="10" fill="var(--paper2)"%s/>' % (step, x, y, w, h, st)
    if sub:
        s += '<text data-step="%d" x="%d" y="%d" text-anchor="middle" class="lb">%s</text>' % (step, x + w / 2, y + h / 2 - 3, t)
        s += '<text data-step="%d" x="%d" y="%d" text-anchor="middle" class="tk">%s</text>' % (step, x + w / 2, y + h / 2 + 14, sub)
    else:
        s += '<text data-step="%d" x="%d" y="%d" text-anchor="middle" class="lb">%s</text>' % (step, x + w / 2, y + h / 2 + 4, t)
    return s
def _arr(mid, x1, y1, x2, y2, step, lab=None, lx=None, ly=None):
    s = '<line data-step="%d" class="gl2" x1="%d" y1="%d" x2="%d" y2="%d" stroke="var(--ink)" stroke-width="1.6" marker-end="url(#%s)"/>' % (step, x1, y1, x2, y2, mid)
    if lab:
        s += '<text data-step="%d" x="%d" y="%d" text-anchor="middle" class="lb2">%s</text>' % (step, lx if lx is not None else (x1 + x2) / 2, ly if ly is not None else (y1 + y2) / 2 - 6, lab)
    return s
def _wide(svg, en, z):
    return '<div class="two" style="display:block"><figure class="fg wide">' + svg + "<figcaption>" + zh(en, z) + "</figcaption></figure></div>"

def fig_intl():
    data = [("Denmark", 49), ("France", 45), ("Sweden", 43), ("Italy", 43), ("Germany", 37), ("Greece", 34), ("U.K.", 33), ("Spain", 33),
            ("Canada", 31), ("Japan", 29), ("Australia", 27), ("U.S.", 25), ("Chile", 20), ("Mexico", 20)]
    s = ['<svg viewBox="0 0 640 260" role="img">', '<line class="ax" x1="50" y1="210" x2="626" y2="210"/><line class="ax" x1="50" y1="210" x2="50" y2="14"/>']
    yv = lambda v: 210 - v * 3.6
    for v in (10, 20, 30, 40, 50):
        s.append('<line class="gl" x1="50" y1="%.1f" x2="620" y2="%.1f"/><text class="tk" x="44" y="%.1f" text-anchor="end">%d%%</text>' % (yv(v), yv(v), yv(v) + 4, v))
    for i, (c, v) in enumerate(data):
        x = 60 + i * 40.5
        us = c == "U.S."
        s.append('<rect x="%.1f" y="%.1f" width="28" height="%.1f" fill="%s" fill-opacity="%s"/>' % (x, yv(v), v * 3.6, "var(--seal)" if us else "var(--indigo)", ".85" if us else ".55"))
        s.append('<text class="tk" x="%.1f" y="%.1f" text-anchor="middle">%d%%</text>' % (x + 14, yv(v) - 4, v))
        s.append('<text class="tk" x="%.1f" y="228" text-anchor="end" transform="rotate(-35 %.1f 228)">%s</text>' % (x + 18, x + 18, c))
    s.append('<text class="axl" x="56" y="12">total tax revenue, % of GDP</text></svg>')
    return _wide("".join(s), "Total government tax revenue as a percentage of GDP in OECD countries. The U.S. (red) is near the bottom, at about 25%.",
                 "OECD 國家政府總稅收佔 GDP 的比例。美國（紅色）約 25%，排在後段。")

def fig_pizza():
    # demand steps: Jack 8, Jane 6; price 5 → 7 with a $2 tax. q 0..2 → 0..100, p 0..10 → 0..100
    X2 = lambda q: X(q * 40 + 5)
    Y2 = lambda p: Y(p * 9)
    def r(cls, q1, q2, p1, p2):
        return '<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f"/>' % (cls, X2(q1), Y2(p2), X2(q2) - X2(q1), Y2(p1) - Y2(p2))
    def panel(title, after):
        s = ['<svg viewBox="-22 -22 362 290" role="img">', '<line class="ax" x1="44" y1="214" x2="328" y2="214"/><line class="ax" x1="44" y1="214" x2="44" y2="10"/>',
             '<text class="axl" x="328" y="253" text-anchor="end">pizzas</text><text class="axl" x="50" y="14">$</text>',
             '<text class="lb" x="322.0" y="-6" text-anchor="end">%s</text>' % title]
        if not after:
            s += [r("csf", 0, 1, 5, 8), r("csf", 1, 2, 5, 6)]
        else:
            s += [r("csf", 0, 1, 7, 8), r("revf", 0, 1, 5, 7), r("dwlf", 1, 2, 5, 6)]
        s.append('<polyline class="cv" fill="none" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (
            X2(0), Y2(8), X2(1), Y2(8), X2(1), Y2(6), X2(2), Y2(6), X2(2), Y2(0)))
        s.append('<line class="cv2" x1="44" y1="%.1f" x2="%.1f" y2="%.1f"/><text class="tk" x="40" y="%.1f" text-anchor="end">$5</text>' % (Y2(5), X2(2.5), Y2(5), Y2(5) + 4))
        if after:
            s.append('<line class="cv4" x1="44" y1="%.1f" x2="%.1f" y2="%.1f"/><text class="tk" x="40" y="%.1f" text-anchor="end">$7</text>' % (Y2(7), X2(2.5), Y2(7), Y2(7) + 4))
        s.append('<text class="tk" x="40" y="%.1f" text-anchor="end">$8</text><text class="tk" x="40" y="%.1f" text-anchor="end">$6</text>' % (Y2(8) + 4, Y2(6) + 4))
        s.append('<text class="tk" x="%.1f" y="229" text-anchor="middle">Jack</text><text class="tk" x="%.1f" y="229" text-anchor="middle">Jane</text>' % ((X2(0) + X2(1)) / 2, (X2(1) + X2(2)) / 2))
        if not after:
            s.append('<text class="lb2" x="%.1f" y="%.1f" text-anchor="middle">CS $3</text><text class="lb2" x="%.1f" y="%.1f" text-anchor="middle">CS $1</text>' % ((X2(0) + X2(1)) / 2, Y2(6.5) + 4, (X2(1) + X2(2)) / 2, Y2(5.5) + 4))
        else:
            s.append('<text class="lb2" x="%.1f" y="%.1f" text-anchor="middle">CS $1</text><text class="lb2" x="%.1f" y="%.1f" text-anchor="middle">tax $2</text><text class="lb2" x="%.1f" y="%.1f" text-anchor="middle">DWL $1</text>' % (
                (X2(0) + X2(1)) / 2, Y2(7.5) + 4, (X2(0) + X2(1)) / 2, Y2(6) + 4, (X2(1) + X2(2)) / 2, Y2(5.5) + 4))
        s.append("</svg>")
        return "".join(s)
    return ('<div class="two"><figure class="fg">' + panel("No tax: price $5", False) + "<figcaption>" + zh("Both buy. Total surplus = 3 + 1 = $4.", "兩人都買，總剩餘 = 3 + 1 = $4。") + "</figcaption></figure>" +
            '<figure class="fg">' + panel("$2 tax: price $7", True) + "<figcaption>" + zh("Jane stops buying. Jack's surplus $1 + tax $2 = $3; the lost $1 is the deadweight loss.", "Jane 不買了。Jack 剩餘 $1 + 稅收 $2 = $3；消失的 $1 就是無謂損失。") + "</figcaption></figure></div>")

def fig_three():
    f = Fig("income ($1,000)", "average tax rate", vb="-22 -22 362 290")
    xi = lambda inc: (inc - 25) / 270 * 100
    yr = lambda r: (r - 10) / 25 * 100
    for r in (20, 25, 30):
        f.s.append('<line class="gl" x1="44" y1="%.1f" x2="322" y2="%.1f"/><text class="tk" x="40" y="%.1f" text-anchor="end">%d%%</text>' % (Y(yr(r)), Y(yr(r)), Y(yr(r)) + 4, r))
    for inc in (50, 100, 200):
        f.s.append('<text class="tk" x="%.1f" y="229" text-anchor="middle">%d</text>' % (X(xi(inc)), inc))
    for cls, pts, lab in (("cv2", (30, 25, 20), "regressive"), ("cv", (25, 25, 25), "proportional"), ("cv3", (20, 25, 30), "progressive")):
        P = [(X(xi(i)), Y(yr(r))) for i, r in zip((50, 100, 200), pts)]
        f.s.append('<polyline class="%s" fill="none" points="%s"/>' % (cls, " ".join("%.1f,%.1f" % p for p in P)))
        for p in P:
            f.s.append('<circle class="dot" cx="%.1f" cy="%.1f" r="3.5"/>' % p)
        f.s.append('<text class="lb" x="%.1f" y="%.1f" text-anchor="start">%s</text>' % (P[-1][0] + 6, P[-1][1] + 4, lab))
    return '<div class="two">' + f.out(zh("Average tax rate as income rises: it falls for a regressive tax, stays flat for a proportional tax and rises for a progressive tax.",
                                          "所得上升時的平均稅率：累退稅下降、比例稅不變、累進稅上升。")) + \
        '<div class="box zh"><span class="lbl">How to tell them apart</span>Look at the <b>% of income</b> column, not the dollar amounts.<br>% falls as income rises → <b>regressive</b> (a lump-sum tax is an extreme case).<br>% stays the same → <b>proportional</b> (flat tax).<br>% rises → <b>progressive</b> (U.S. federal income tax).<span class="zhn">看<b>佔所得的比例</b>那欄，不要看金額。比例隨所得下降 → 累退（定額稅是極端例子）；比例不變 → 比例稅；比例上升 → 累進（美國聯邦所得稅）。</span></div></div>'

def fig_corp():
    m = "ahf_corp"
    s = ('<svg viewBox="0 0 640 210" role="img">' + _mk(m) +
         _box(225, 6, 190, 44, "Tax on automakers", None, 0, True) +
         _arr(m, 270, 50, 110, 84, 1) + _arr(m, 320, 50, 320, 84, 1) + _arr(m, 370, 50, 530, 84, 1) +
         _box(10, 86, 200, 52, "Owners: less profit", "move wealth out", 2) +
         _box(220, 86, 200, 52, "Supply of cars falls", "car prices rise", 2) +
         _box(430, 86, 200, 52, "Demand for auto workers", "falls, wages fall", 2) +
         _arr(m, 320, 138, 320, 164, 3) + _arr(m, 530, 138, 530, 164, 3) +
         _box(220, 166, 200, 38, "Car buyers worse off", None, 4) +
         _box(430, 166, 200, 38, "Workers worse off", None, 4) + "</svg>")
    return _wide(s, "Who pays a tax on automakers? Over time the burden spreads from the owners to car buyers and auto workers: people pay all taxes.",
                 "誰負擔對汽車廠的稅？隨時間經過，負擔從股東擴散到買車的人和汽車工人：所有的稅最後都是人在繳。")

def fig_asym():
    m = "ahf_asym"
    s = ('<svg viewBox="0 0 640 300" role="img">' + _mk(m) +
         _box(210, 6, 220, 46, "Asymmetric information", "one side knows more", 0, True) +
         _arr(m, 270, 52, 165, 84, 1) + _arr(m, 370, 52, 475, 84, 1) +
         _box(40, 86, 250, 50, "Hidden action", "what the agent does", 2) +
         _box(350, 86, 250, 50, "Hidden characteristic", "what the good is like", 2) +
         _arr(m, 165, 136, 165, 160, 3) + _arr(m, 475, 136, 475, 160, 3) +
         _box(40, 162, 250, 50, "Moral hazard", "workers shirk, insured are careless", 4) +
         _box(350, 162, 250, 50, "Adverse selection", "lemons, sick buyers of insurance", 4) +
         _arr(m, 165, 212, 165, 236, 5) + _arr(m, 475, 212, 475, 236, 5) +
         _box(40, 238, 250, 56, "Monitoring, higher wages,", "delayed payment, board of directors", 6) +
         _box(350, 238, 250, 56, "Signaling (informed side)", "screening (uninformed side)", 6) + "</svg>")
    return _wide(s, "The two kinds of asymmetric information, the problem each one causes, and how the market responds.",
                 "兩種資訊不對稱、各自造成的問題，以及市場怎麼回應。")

def fig_lemon():
    m = "ahf_lemon"
    s = ('<svg viewBox="0 0 640 230" role="img">' + _mk(m) +
         _box(20, 20, 270, 52, "Price set for the average buyer", "insurer can't tell who is sick", 0) +
         _arr(m, 290, 46, 345, 46, 1) +
         _box(350, 20, 270, 52, "Healthy people find it too dear", "they drop out", 2) +
         _arr(m, 485, 72, 485, 140, 3) +
         _box(350, 142, 270, 52, "The pool is sicker", "average claims rise", 4, True) +
         _arr(m, 345, 168, 290, 168, 5) +
         _box(20, 142, 270, 52, "The price rises again", "", 6) +
         _arr(m, 155, 142, 155, 76, 7) + "</svg>")
    return _wide(s, "Adverse selection in insurance feeds on itself: each price rise drives out the healthiest buyers that are left, so some mutually beneficial trades never happen.",
                 "保險的逆選擇會自我強化：每次漲價都把剩下最健康的人趕走，一些對雙方有利的交易就做不成。")

def fig_cycle():
    m = "ahf_cyc"
    s = ('<svg viewBox="0 0 640 230" role="img">' + _mk(m) +
         '<circle data-step="0" cx="320" cy="40" r="28" fill="var(--paper2)" stroke="var(--ink)" stroke-width="1.4"/><text data-step="0" x="320" y="46" text-anchor="middle" class="lb">A</text>' +
         _arr(m, 345, 58, 440, 160, 1, "A beats B 55%", 450, 100) +
         '<circle data-step="2" cx="460" cy="185" r="28" fill="var(--paper2)" stroke="var(--ink)" stroke-width="1.4"/><text data-step="2" x="460" y="191" text-anchor="middle" class="lb">B</text>' +
         _arr(m, 430, 190, 212, 190, 3, "B beats C 80%", 320, 182) +
         '<circle data-step="4" cx="182" cy="185" r="28" fill="var(--paper2)" stroke="var(--seal)" stroke-width="1.8"/><text data-step="4" x="182" y="191" text-anchor="middle" class="lb">C</text>' +
         _arr(m, 200, 160, 295, 58, 5, "C beats A 65%", 190, 100) + "</svg>")
    return _wide(s, "Majority rule goes round in a circle: A beats B, B beats C, yet C beats A. Whatever is voted on last decides the winner.",
                 "多數決繞成一個圈：A 贏 B、B 贏 C，C 卻贏 A。最後才表決的那一場決定贏家。")

MED = [(20, 5), (30, 10), (40, 20), (50, 25), (60, 20), (70, 10), (80, 10)]
def fig_median():
    s = ['<svg viewBox="0 0 640 272" role="img">', '<line class="ax" x1="60" y1="200" x2="620" y2="200"/><line class="ax" x1="60" y1="200" x2="60" y2="14"/>']
    yv = lambda v: 200 - v * 5.4
    for v in (10, 20, 30):
        s.append('<line class="gl" x1="60" y1="%.1f" x2="614" y2="%.1f"/><text class="tk" x="54" y="%.1f" text-anchor="end">%d%%</text>' % (yv(v), yv(v), yv(v) + 4, v))
    for i, (b, v) in enumerate(MED):
        x = 80 + i * 76
        s.append('<rect x="%d" y="%.1f" width="52" height="%.1f" fill="%s" fill-opacity="%s"/>' % (x, yv(v), v * 5.4, "var(--seal)" if b == 50 else "var(--indigo)", ".8" if b == 50 else ".5"))
        s.append('<text class="tk" x="%d" y="%.1f" text-anchor="middle">%d%%</text><text class="tk" x="%d" y="218" text-anchor="middle">$%d</text>' % (x + 26, yv(v) - 4, v, x + 26, b))
    s.append('<text class="lb2" x="%d" y="%.1f" text-anchor="middle">median voter: $50</text>' % (80 + 3 * 76 + 26, yv(25) - 20))
    s.append('<text class="lb2" x="340" y="266" text-anchor="middle">cumulative: $20–40 = 35%, $20–50 = 60% → the 50th percentile falls at $50</text>')
    s.append('<text class="axl" x="66" y="12">% of voters</text><text class="axl" x="620" y="242" text-anchor="end">preferred budget (billions)</text></svg>')
    return _wide("".join(s), "Voters' preferred government budget (an example distribution). The median voter wants $50 billion: in a vote between $40 and $70, everyone at $50 or below picks $40 (60%), so $40 wins.",
                 "選民理想的政府預算（示範分配）。中位選民要 500 億：$40 對 $70 時，偏好 $50 以下的人都選 $40（60%），所以 $40 勝。")

# ---------- Ch10 / Ch11 / Ch13 / Ch21 figures ----------
def fig_gas():
    """gasoline (p10–12): D P = 5 − Q/10, S P = Q/10, social cost = S + $1 (Q 0–30 → 0–96, P 0–5 → 0–90)"""
    q = lambda Q: Q * 3.2
    pp = lambda P: P * 18
    a = Fig("Q (gallons)", "P", "The market for gasoline")
    a.curve("cv", q(0), pp(5), q(30), pp(2), "D")
    a.curve("cv2", q(0), pp(0), q(30), pp(3), "S")
    a.curve("cv4", q(0), pp(1), q(30), pp(4), "SC")
    a.poly("dwlf", [(q(20), pp(3)), (q(25), pp(3.5)), (q(25), pp(2.5))])
    a.guide(q(25), pp(2.5), "$2.50", "25")
    a.guide(q(20), pp(3), "$3", "20", "gl2")
    a.dot(q(25), pp(2.5)); a.dot(q(20), pp(3))
    a.gap(q(27.5), q(27.5), pp(2.75), "")
    a.text(q(4), pp(4.55), "external cost = $1", "start")
    a.text(q(29.5), pp(0.35), "SC = social cost", "end")
    a.text(q(23.5), pp(4.15), "DWL")
    a.tick(p=pp(5), lab="$5")
    return a.out(zh("Each gallon harms bystanders by $1, so social cost lies $1 above supply. The market stops at 25 gallons (D = S); the social optimum is 20 (D = social cost). The red triangle is the deadweight loss from the 5 extra gallons: each costs society more than it is worth. A $1 tax per gallon shifts S up to social cost and moves the market to 20.",
                    "每加侖傷害旁人 $1，所以社會成本在供給上方 $1。市場停在 25（D = S），社會最適是 20（D = 社會成本）。紅色三角形是多出 5 加侖的無謂損失：每一加侖對社會的成本都高於它的價值。每加侖課 $1 稅，供給上移到社會成本，市場就回到 20。"))

def fig_flu():
    """flu shots (p17–22): D P = 40 − Q, S P = Q, social value = D + $10 (Q 0–40 → 0–96, P 0–50 → 0–90).
    (a) the market: CS = PS = $200 at Q = 20; (b) with the $10 subsidy: Pc = 15, Ps = 25 at Q = 25, CS = PS = $312.50"""
    q = lambda Q: Q * 2.4
    pp = lambda P: P * 1.8
    # (a) no subsidy
    a = Fig("Q (shots)", "P", "(a) No subsidy: the market")
    a.poly("csf", [(q(0), pp(40)), (q(20), pp(20)), (q(0), pp(20))])
    a.poly("psf", [(q(0), pp(20)), (q(20), pp(20)), (q(0), pp(0))])
    a.poly("dwlf", [(q(20), pp(20)), (q(20), pp(30)), (q(25), pp(25))])
    a.curve("cv", q(0), pp(40), q(40), pp(0), "D")
    a.curve("cv2", q(0), pp(0), q(40), pp(40), "S")
    a.curve("cv3", q(0), pp(50), q(40), pp(10), "SV")
    a.guide(q(20), pp(20), "$20", "20")
    a.guide(q(25), pp(25), "$25", "25", "gl2")
    a.dot(q(20), pp(20)); a.dot(q(25), pp(25))
    a.tick(p=pp(50), lab="$50"); a.tick(p=pp(40), lab="$40")
    a.text(q(2), pp(27), "CS", "start")
    a.text(q(2), pp(14), "PS", "start")
    a.text(q(39.5), pp(46), "CS = ½×20×20 = $200", "end")
    a.text(q(39.5), pp(41.5), "PS = ½×20×20 = $200", "end")
    a.text(q(27), pp(17), "DWL $25", "start")
    a.text(q(4), pp(54), "external benefit = $10", "start")
    # (b) $10 subsidy: consumers pay 15, producers get 25
    b = Fig("Q (shots)", "P", "(b) $10 subsidy: Q = 25")
    b.poly("csf", [(q(0), pp(40)), (q(25), pp(15)), (q(0), pp(15))])
    b.poly("psf", [(q(0), pp(25)), (q(25), pp(25)), (q(0), pp(0))])
    b.curve("cv", q(0), pp(40), q(40), pp(0), "D")
    b.curve("cv2", q(0), pp(0), q(40), pp(40), "S")
    b.curve("cv3", q(0), pp(50), q(40), pp(10), "SV")
    b.guide(q(25), pp(15), "$15 (P<tspan baseline-shift='sub' font-size='9'>c</tspan>)", "25")
    b.guide(q(25), pp(25), "$25 (P<tspan baseline-shift='sub' font-size='9'>s</tspan>)", None, "gl2")
    b.dot(q(25), pp(15)); b.dot(q(25), pp(25))
    b.text(q(2), pp(32), "CS", "start")
    b.text(q(2), pp(5), "PS", "start")
    b.text(q(39.5), pp(46), "CS = ½×25×25 = $312.50", "end")
    b.text(q(39.5), pp(41.5), "PS = ½×25×25 = $312.50", "end")
    # (c) method 1: TS = the triangle between SV and S up to Q = 25
    c = Fig("Q (shots)", "P", "(c) Method 1: total surplus")
    c.poly("tsf", [(q(0), pp(50)), (q(25), pp(25)), (q(0), pp(0))])
    c.curve("cv", q(0), pp(40), q(40), pp(0), "D")
    c.curve("cv2", q(0), pp(0), q(40), pp(40), "S")
    c.curve("cv3", q(0), pp(50), q(40), pp(10), "SV")
    c.guide(q(25), pp(25), "$25", "25", "gl2")
    c.dot(q(25), pp(25))
    c.tick(p=pp(50), lab="$50")
    c.s.append('<line class="gl2" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(q(1.5)), Y(pp(1.5)), X(q(1.5)), Y(pp(48.5))))
    c.text(q(4), pp(14), "base 50", "start")
    c.text(q(39.5), pp(46), "TS = ½×25×50 = $625", "end")
    box = ('<div class="box en"><span class="lbl">Two methods, one answer</span>'
           'Method 1 is the whole triangle between SV and S: ½ × 25 × 50 = <b>$625</b>. '
           'Method 2 adds the areas in (b): CS $312.50 + PS $312.50 + external benefit $250 − subsidy $250 = <b>$625</b>. '
           'CS and PS overlap in the $250 subsidy band, and the strip between D and SV (the $250 external benefit) fills the rest of the triangle: '
           '312.50 + 312.50 − 250 + 250 = 625.<span class="zhn">兩種方法，同一個答案。方法 1 是 SV 和 S 之間整個三角形：½ × 25 × 50 = <b>$625</b>。方法 2 把 (b) 的面積加起來：CS 312.50 + PS 312.50 + 外部效益 250 − 補貼 250 = <b>$625</b>。CS 和 PS 在 $250 補貼那一帶重疊，D 和 SV 之間那條帶（$250 外部效益）補上三角形剩下的部分：312.50 + 312.50 − 250 + 250 = 625。</span></div>')
    cap = zh("The shaded triangle between social value (SV) and S, from Q = 0 to Q = 25, is the total surplus: base 50 at Q = 0 (SV is $50 and S is $0), height 25. The $250 subsidy is a transfer, so it is not subtracted again.",
             "社會價值（SV）和 S 之間、從 Q = 0 到 Q = 25 的三角形就是總剩餘：Q = 0 時底邊 50（SV 是 $50、S 是 $0），高 25。$250 補貼是移轉支付，不用再扣一次。")
    return '<div class="two">' + a.out(zh("SV is social value (demand + $10 external benefit). Without a subsidy the market gives 20 shots at $20. Consumer surplus is the triangle below D and above the price: ½ × 20 × 20 = $200. Producer surplus is the triangle above S and below the price: ½ × 20 × 20 = $200. The small triangle is the $25 deadweight loss from the 5 missing shots (½ × 5 × 10); the social optimum is 25 (social value = S).",
                                        "SV 是社會價值（需求 + $10 外部效益）。沒補貼時，市場以 $20 打 20 劑。消費者剩餘是 D 下方、價格上方的三角形：½ × 20 × 20 = $200。生產者剩餘是 S 上方、價格下方的三角形：½ × 20 × 20 = $200。小三角形是少打 5 劑的無謂損失 $25（½ × 5 × 10）；社會最適是 25（社會價值 = S）。")) + \
        b.out(zh("A $10 subsidy moves the market to 25 shots. Consumers now pay P<sub>c</sub> = $15 and producers receive P<sub>s</sub> = $25. CS = ½ × 25 × (40 − 15) = $312.50; PS = ½ × 25 × 25 = $312.50. The two shaded areas overlap in the band between $15 and $25: that band is the $250 subsidy (25 × $10), paid by the government.",
                 "補貼 $10 之後，市場到 25 劑。消費者付 P<sub>c</sub> = $15，生產者收到 P<sub>s</sub> = $25。CS = ½ × 25 × (40 − 15) = $312.50；PS = ½ × 25 × 25 = $312.50。兩塊色塊在 $15 到 $25 之間重疊，這一帶就是 $250 的補貼（25 × $10），由政府支付。")) + "</div>" + '<div class="two">' + c.out(cap) + box + "</div>"

def fig_alc():
    """alcohol (p13, the teacher's worked answer): social value = demand (p = 90 − q), supply p = 10 + 0.8q, social cost p = 30 + 0.8q"""
    a = Fig("Q of alcohol", "P", "The market for alcohol")
    qm, qo = 80 / 1.8, 60 / 1.8
    a.curve("cv", 0, 90, 90, 0, "D")
    a.curve("cv2", 0, 10, 100, 90, "S")
    a.curve("cv4", 0, 30, 75, 90, "SC")
    a.poly("dwlf", [(qo, 90 - qo), (qm, 30 + 0.8 * qm), (qm, 90 - qm)])
    a.guide(qm, 90 - qm, None, "Q<tspan baseline-shift='sub' font-size='10'>mkt</tspan>")
    a.guide(qo, 90 - qo, None, "Q*", "gl2")
    a.dot(qm, 90 - qm); a.dot(qo, 90 - qo)
    a.text(qm + 3, 62, "DWL", "start")
    return a.out(zh("Drunk driving harms people who neither drink nor drive, so the social cost curve (SC) lies above supply; nobody else benefits, so social value (SV) = demand. The market (D = S) gives Q<sub>mkt</sub>, more than the efficient level Q* (D = SC); the shaded triangle between SC and D, from Q* to Q<sub>mkt</sub>, is the deadweight loss.",
                    "酒駕傷害不喝酒也不開車的人，所以社會成本曲線（SC）在供給上方；別人沒得到好處，所以社會價值（SV）= 需求。市場（D = S）的產量 Q<sub>mkt</sub> 大於效率產量 Q*（D = SC）；從 Q* 到 Q<sub>mkt</sub>、SC 和 D 之間的三角形就是無謂損失。"))

def fig_permit():
    """corrective tax sets the price, permits set the quantity; a better abatement technology shifts the demand for pollution rights left (p48)"""
    a = Fig("Q of pollution", "P of pollution", "(a) Corrective tax")
    a.curve("cv", 0, 92, 92, 0, "D₁")
    a.hline(40, "tax")
    a.guide(52, 40, None, "Q₁")
    a.dot(52, 40)
    a.arrow(44, 58, 30, 52)
    a.curve("cv dash", 0, 70, 70, 0, "D₂")
    a.guide(30, 40, None, "Q₂", "gl2")
    a.dot(30, 40)
    b = Fig("Q of pollution", "P of pollution", "(b) Pollution permits")
    b.curve("cv", 0, 92, 92, 0, "D₁")
    b.curve("cv2", 52, 0, 52, 96, "S of permits")
    b.guide(52, 40, "P₁", None)
    b.dot(52, 40)
    b.arrow(44, 58, 30, 52)
    b.curve("cv dash", 0, 70, 70, 0, "D₂")
    b.guide(52, 18, "P₂", None, "gl2")
    b.dot(52, 18)
    return '<div class="two">' + a.out(zh("A corrective tax fixes the price of polluting. When cleaner technology lowers the demand for pollution rights (D₁ → D₂), the price stays at the tax and pollution falls from Q₁ to Q₂.",
                                       "矯正稅固定污染的價格。更乾淨的技術讓污染權需求下降（D₁ → D₂），價格仍是稅額，污染量從 Q₁ 降到 Q₂。")) + \
        b.out(zh("Permits fix the quantity (a vertical supply). The same fall in demand leaves pollution unchanged and lowers the permit price from P₁ to P₂.",
                 "污染許可固定數量（垂直的供給）。同樣的需求下降，污染量不變，許可價格從 P₁ 降到 P₂。")) + "</div>"

def fig_bridge():
    """bridges (Eye on the U.S. infrastructure): MSB and MSC, efficient 6,000 bridges at $3m, only 4,000 funded"""
    q = lambda n: n * 12          # thousand bridges 0–8 → 0–96
    pp = lambda m: m * 18         # $ million 0–5 → 0–90
    a = Fig("Bridges repaired (thousand / year)", "$ million per bridge")
    a.curve("cv", q(0), pp(4.5), q(7.5), pp(2.625), "MSB")   # slope -0.25 through (4, 3.5) and (6, 3)
    a.curve("cv2", q(0), pp(1.5), q(7.5), pp(3.375), "MSC")
    a.poly("dwlf", [(q(4), pp(2.5)), (q(4), pp(3.5)), (q(6), pp(3))])
    a.guide(q(6), pp(3), "3", "6", "gl2")
    a.guide(q(4), pp(2.5), "2.5", "4")
    a.dot(q(6), pp(3)); a.dot(q(4), pp(2.5))
    a.text(q(4.6), pp(3.6), "DWL", "start")
    return a.out(zh("Efficient: repair 6,000 bridges a year where MSB = MSC ($3 million each, $18 billion in all). With only $10 billion a year, 4,000 bridges are repaired at $2.5 million each; every bridge between 4,000 and 6,000 is worth more than it costs, so the shaded area is a deadweight loss. (The curves are drawn through the slide's numbers.)",
                    "效率點：MSB = MSC，每年修 6,000 座（每座 $300 萬，共 $180 億）。每年只有 $100 億時只能修 4,000 座、每座 $250 萬；4,000 到 6,000 座之間每一座的效益都高於成本，所以陰影是無謂損失。（曲線依投影片的數字畫出。）"))

def fig_prod():
    """Farmer Jack: production function (L → Q) and total cost (Q → TC)"""
    Lq = [(0, 0), (1, 1000), (2, 1800), (3, 2400), (4, 2800), (5, 3000)]
    a = Fig("L (workers)", "Q (bushels)", "Production function")
    a.s.append('<polyline class="cv" points="%s"/>' % " ".join("%.1f,%.1f" % (X(l * 18), Y(qq / 3200 * 92)) for l, qq in Lq))
    for l, qq in Lq:
        a.dot(l * 18, qq / 3200 * 92); a.tick(q=l * 18, lab=str(l))
    for qq in (1000, 2000, 3000):
        a.tick(p=qq / 3200 * 92, lab="{:,}".format(qq))
    a.text(40, 22, "MPL: 1000, 800, 600, 400, 200", "start")
    b = Fig("Q (bushels)", "Total cost", "Total cost curve")
    b.s.append('<polyline class="cv2" points="%s"/>' % " ".join("%.1f,%.1f" % (X(qq / 3200 * 92), Y((1000 + 2000 * l) / 12000 * 92)) for l, qq in Lq))
    for l, qq in Lq:
        b.dot(qq / 3200 * 92, (1000 + 2000 * l) / 12000 * 92)
    for qq in (1000, 2000, 3000):
        b.tick(q=qq / 3200 * 92, lab="{:,}".format(qq))
    for c in (1000, 5000, 9000):
        b.tick(p=c / 12000 * 92, lab="$%d" % (c // 1000) + "k")
    b.text(8, 80, "MC: $2, 2.5, 3.33, 5, 10", "start")
    return '<div class="two">' + a.out(zh("Each extra worker adds less output (diminishing marginal product), so the production function gets flatter.",
                                       "每多一個工人，增加的產量越來越少（邊際產量遞減），所以生產函數越來越平。")) + \
        b.out(zh("Each worker costs $2,000 but adds less wheat, so each extra bushel costs more: the total cost curve gets steeper (rising MC).",
                 "每個工人成本 $2,000，但多產的小麥越來越少，所以每多一蒲式耳的成本越來越高：總成本曲線越來越陡（MC 上升）。")) + "</div>"

COST2 = [(1, 170, 70), (2, 220, 120), (3, 260, 160), (4, 310, 210), (5, 380, 280), (6, 480, 380), (7, 620, 520)]
def fig_costs():
    """Example 2: FC = $100; ATC, AVC, AFC and MC (Q 0–7 → 0–98, $0–200 → 0–92)"""
    q = lambda Q: Q * 13.5
    pp = lambda c: c / 200 * 92
    a = Fig("Q", "Costs", "Example 2: the cost curves together")
    def pl(cls, pts, lab):
        a.s.append('<polyline class="%s" points="%s"/>' % (cls, " ".join("%.1f,%.1f" % (X(q(Q)), Y(pp(c))) for Q, c in pts)))
        Q, c = pts[-1]; a.s.append('<text class="lb" x="%.1f" y="%.1f">%s</text>' % (X(q(Q)) + 4, Y(pp(c)) + 4, lab))
    pl("cv4", [(Q, 100 / Q) for Q, tc, vc in COST2], "AFC")
    pl("cv3", [(Q, vc / Q) for Q, tc, vc in COST2], "AVC")
    pl("cv", [(Q, tc / Q) for Q, tc, vc in COST2], "ATC")
    mc = [(0.5, 70), (1.5, 50), (2.5, 40), (3.5, 50), (4.5, 70), (5.5, 100), (6.5, 140)]
    pl("cv2", mc, "MC")
    for Q in range(1, 8): a.tick(q=q(Q), lab=str(Q))
    for c in (50, 100, 150, 200): a.tick(p=pp(c), lab="$%d" % c)
    a.guide(q(5), pp(76), None, None, "gl2")
    a.dot(q(5), pp(76))
    a.text(q(2.6), pp(185), "efficient scale: Q = 5", "start")
    return a.out(zh("AFC keeps falling (fixed cost spread over more units). AVC and ATC are U-shaped. MC is plotted between quantities (MC from Q = 4 to 5 is $70). While MC is below ATC, ATC falls; once MC is above ATC, ATC rises, so MC crosses ATC at its minimum, Q = 5 ($76): the efficient scale.",
                    "AFC 一直下降（固定成本攤到更多單位）。AVC 和 ATC 是 U 形。MC 畫在兩個產量中間（Q 從 4 到 5 的 MC 是 $70）。MC 低於 ATC 時 ATC 下降，高於 ATC 時 ATC 上升，所以 MC 穿過 ATC 的最低點 Q = 5（$76）：效率規模。"))

def fig_lratc():
    """three factory sizes and the long-run envelope; economies / constant returns / diseconomies of scale"""
    a = Fig("Q", "Average total cost", "Three factory sizes")
    u = lambda c, w, m: (lambda x: m + ((x - c) / w) ** 2 * 30)
    S, M, L = u(20, 20, 50), u(50, 22, 34), u(80, 20, 46)
    sub = lambda t: "ATC<tspan baseline-shift='sub' font-size='10'>%s</tspan>" % t
    a.fn("cv4", S, 2, 46, None); a.text(4, 84, sub("S"), "start")
    a.fn("cv3", M, 22, 78, None); a.text(50, 86, sub("M"), "middle")
    a.fn("cv2", L, 54, 98, None); a.text(96, 84, sub("L"), "end")
    cross = lambda f, g, lo, hi: min((abs(f(x / 10) - g(x / 10)), x / 10) for x in range(int(lo * 10), int(hi * 10)))[1]
    qa, qb = cross(S, M, 25, 45), cross(M, L, 55, 75)
    env = lambda x: min(S(x), M(x), L(x))
    a.fn("cv", env, 4, 96, None, n=200)
    a.guide(qa, S(qa), None, "Q<tspan baseline-shift='sub' font-size='10'>A</tspan>")
    a.guide(qb, M(qb), None, "Q<tspan baseline-shift='sub' font-size='10'>B</tspan>")
    a.text(50, 14, "LRATC = the lowest of the three (dark)", "middle")
    b = Fig("Q", "Average total cost", "A typical LRATC")
    lr = lambda x: 30 + 26 * ((x - 38) / 30) ** 2 if x < 38 else (30 + 26 * ((x - 62) / 30) ** 2 if x > 62 else 30)
    b.fn("cv", lr, 6, 84, "LRATC", n=180)
    b.s.append('<line class="gl" x1="%.1f" y1="18" x2="%.1f" y2="214"/><line class="gl" x1="%.1f" y1="18" x2="%.1f" y2="214"/>' % (X(38), X(38), X(62), X(62)))
    b.text(20, 90, "economies", "middle"); b.text(20, 83, "of scale", "middle")
    b.text(50, 90, "constant", "middle"); b.text(50, 83, "returns", "middle")
    b.text(80, 90, "diseconomies", "middle"); b.text(80, 83, "of scale", "middle")
    return '<div class="two">' + a.out(zh("Each factory size has its own short-run ATC. In the long run the firm picks the size with the lowest ATC for its output: S below Q<sub>A</sub>, M between Q<sub>A</sub> and Q<sub>B</sub>, L above Q<sub>B</sub>. The lowest parts of the three form the LRATC (dark line).",
                                       "每種廠房大小都有自己的短期 ATC。長期廠商會依產量選 ATC 最低的規模：Q<sub>A</sub> 以下選 S，Q<sub>A</sub> 到 Q<sub>B</sub> 選 M，Q<sub>B</sub> 以上選 L。三條最低的部分連起來就是 LRATC（深色線）。")) + \
        b.out(zh("With many factory sizes the LRATC is a smooth U: falling at low Q (economies of scale: specialization), flat in the middle (constant returns), rising at high Q (diseconomies of scale: coordination problems).",
                 "廠房大小很多時，LRATC 是平滑的 U 形：產量低時下降（規模經濟：分工），中間持平（固定規模報酬），產量高時上升（規模不經濟：協調問題）。")) + "</div>"

# Hurley: fish F 0–650 → 0–96, mangos M 0–1250 → 0–96
_F = lambda F: F / 650 * 96
_M = lambda M: M / 1250 * 96
def fig_budget():
    a = Fig("Quantity of fish", "Quantity of mangos", "Hurley's budget constraint")
    a.curve("cv", _F(0), _M(1200), _F(300), _M(0), "")
    a.dot(_F(300), _M(0)); a.dot(_F(0), _M(1200)); a.dot(_F(100), _M(800))
    a.text(_F(300) + 2, _M(0) + 9, "A", "start"); a.text(_F(0) + 3, _M(1200) - 2, "B", "start"); a.text(_F(100) + 3, _M(800) + 2, "C", "start")
    a.curve("cv2 dash", _F(0), _M(800), _F(200), _M(0), "")
    a.text(_F(196), _M(40), "income $800", "end")
    a.curve("cv3 dash", _F(0), _M(600), _F(300), _M(0), "")
    a.text(_F(330), _M(260), "P<tspan baseline-shift='sub' font-size='10'>M</tspan> = $2", "start")
    for F in (100, 200, 300): a.tick(q=_F(F), lab=str(F))
    for M in (600, 800, 1200): a.tick(p=_M(M), lab=str(M))
    return a.out(zh("Income $1200, P<sub>F</sub> = $4, P<sub>M</sub> = $1: all fish 300 (A), all mangos 1200 (B), or 100 fish + 800 mangos (C). Slope = −P<sub>F</sub>/P<sub>M</sub> = −4. A fall in income to $800 shifts the line in parallel (red); a rise in P<sub>M</sub> to $2 pivots it down around A (green).",
                    "所得 $1200、魚 $4、芒果 $1：全買魚 300（A）、全買芒果 1200（B），或 100 魚＋800 芒果（C）。斜率 = −P<sub>F</sub>/P<sub>M</sub> = −4。所得降到 $800，預算線平行內移（紅）；芒果漲到 $2，預算線以 A 為軸心向下轉（綠）。"))

def fig_optimum():
    a = Fig("Quantity of fish", "Quantity of mangos", "The optimum")
    for k, cls, lab, lq in ((45000, "cv3 dash", "I₀", _F(560)), (90000, "cv2", "I₁", _F(420)), (160000, "cv3 dash", "I₂", _F(300))):
        a.fn(cls, lambda x, k=k: _M(k / (x / 96 * 650)), _F(40), _F(640), lab, n=90, lq=lq)
    a.curve("cv", _F(0), _M(1200), _F(300), _M(0), "")
    a.dot(_F(150), _M(600))
    a.guide(_F(150), _M(600), "600", "150", "gl2")
    a.text(_F(150) + 2, _M(600) + 4, "A", "start")
    a.tick(p=_M(1200), lab="1200"); a.tick(q=_F(300), lab="300")
    a.text(_F(330), _M(1000), "MRS = P<tspan baseline-shift='sub' font-size='10'>F</tspan>/P<tspan baseline-shift='sub' font-size='10'>M</tspan> = 4 at A", "start")
    return a.out(zh("Higher indifference curves are better. Hurley picks A (150 fish, 600 mangos), where the budget line just touches the highest curve it can reach, I₁: there the slope of the indifference curve (MRS) equals the slope of the budget line (P<sub>F</sub>/P<sub>M</sub> = 4). I₂ is out of reach; points on I₀ are affordable but worse.",
                    "越高的無異曲線越好。Hurley 選 A（150 魚、600 芒果）：預算線剛好碰到能達到的最高曲線 I₁，這裡無異曲線的斜率（MRS）等於預算線斜率（P<sub>F</sub>/P<sub>M</sub> = 4）。I₂ 買不起；I₀ 上的點買得起但比較差。"))

def fig_price():
    a = Fig("Quantity of fish", "Quantity of mangos", "P<tspan baseline-shift='sub' font-size='10'>F</tspan> falls from $4 to $2")
    a.curve("cv", _F(0), _M(1200), _F(300), _M(0), "")
    a.fn("cv2", lambda x: _M(90000 / (x / 96 * 650)), _F(60), _F(600), "I₁", n=90, lq=_F(260))
    a.dot(_F(150), _M(600)); a.text(_F(150) + 3, _M(600) + 3, "A", "start")
    a.curve("cv", _F(0), _M(1200), _F(600), _M(0), "")
    a.fn("cv3", lambda x: _M(-300 + 320000 / (x / 96 * 650 + 50)), _F(150), _F(640), "I₂", n=90)
    a.curve("gl2", _F(0), _M(424 + 2 * 212), _F(424), _M(0), "")
    a.dot(_F(212), _M(424)); a.text(_F(212) - 3, _M(424) - 6, "B", "end")
    a.dot(_F(350), _M(500)); a.text(_F(350) + 3, _M(500) + 4, "C", "start")
    for F in (150, 350, 600): a.tick(q=_F(F), lab=str(F))
    a.tick(p=_M(600), lab="600"); a.tick(p=_M(500), lab="500"); a.tick(p=_M(1200), lab="1200")
    b = Fig("Quantity of fish", "Price of fish", "Hurley's demand for fish")
    x1, y1, x2, y2 = 28, 72, 64, 36          # (150 fish, $4) and (350 fish, $2)
    k = (y2 - y1) / (x2 - x1)
    b.curve("cv", 10, y1 + k * (10 - x1), 90, y1 + k * (90 - x1), "D<tspan baseline-shift='sub' font-size='10'>fish</tspan>")
    b.guide(x1, y1, "$4", "150"); b.dot(x1, y1)
    b.guide(x2, y2, "$2", "350"); b.dot(x2, y2)
    return '<div class="two">' + a.out(zh("The budget line pivots out around 1200 mangos. Substitution effect A → B: along I₁ to the point with the new slope (−2): more fish, fewer mangos. Income effect B → C: up to I₂ with the same relative prices: more of both. Net: fish 150 → 350, mangos 600 → 500.",
                                       "預算線以 1200 芒果為軸心向外轉。替代效果 A → B：沿 I₁ 移到斜率等於新價格比（−2）的點：魚多、芒果少。所得效果 B → C：相對價格不變、跳到更高的 I₂：兩樣都多。淨效果：魚 150 → 350，芒果 600 → 500。")) + \
        b.out(zh("Each price of fish with its optimal quantity is a point on the demand curve: $4 → 150, $2 → 350.",
                 "每個魚價配上當時的最適數量，就是需求曲線上的一點：$4 → 150，$2 → 350。")) + "</div>"

def fig_subcomp():
    a = Fig("Nickels", "Dimes", "Perfect substitutes")
    for k, lab in ((30, "I₁"), (55, "I₂"), (80, "I₃")):
        a.curve("cv", 0, k, k * 2 * 0.98 if k * 2 < 98 else 98, k - (k * 2 * 0.98 if k * 2 < 98 else 98) / 2, lab)
    b = Fig("Left shoes", "Right shoes", "Perfect complements")
    for k, lab in ((25, "I₁"), (45, "I₂"), (65, "I₃")):
        b.s.append('<polyline class="cv2" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (X(k), Y(96), X(k), Y(k), X(96), Y(k)))
        b.text(98, k + 2, lab, "end")
        b.dot(k, k)
    return '<div class="two">' + a.out(zh("Two nickels always trade for one dime: straight-line indifference curves, constant MRS.",
                                       "兩個 5 分錢永遠換一個 10 分錢：無異曲線是直線，MRS 固定。")) + \
        b.out(zh("Extra left shoes add nothing without right shoes: right-angle indifference curves; {7 left, 5 right} is as good as {5, 5}.",
                 "沒有右腳鞋，多的左腳鞋沒用：無異曲線是直角；{7 左, 5 右} 和 {5, 5} 一樣好。")) + "</div>"

# ---------- Ch19 / Ch20 figures ----------
def fig_disc():
    """Ch19 slide 39: some employers discriminate against women; then non-discriminating firms enter."""
    a = Fig("L men", "W", "Male workers", vb="-22 -22 362 290")
    a.curve("cv2", 0, 0, 100, 100, "S<tspan baseline-shift='sub' font-size='10'>M</tspan>")
    a.curve("cv", 0, 100, 100, 0, "D<tspan baseline-shift='sub' font-size='10'>M</tspan>")
    a.guide(50, 50, "W", None)
    a.dot(50, 50)
    a.arrow(30, 70, 40, 80)
    a.curve("cv3 dash", 20, 100, 100, 20, "D'<tspan baseline-shift='sub' font-size='10'>M</tspan>")
    a.guide(60, 60, "W<tspan baseline-shift='sub' font-size='10'>M</tspan>", None, "gl2")
    a.dot(60, 60)
    b = Fig("L women", "W", "Female workers", vb="-22 -22 362 290")
    b.curve("cv2", 0, 0, 100, 100, "S<tspan baseline-shift='sub' font-size='10'>F</tspan>")
    b.curve("cv", 0, 100, 100, 0, "D<tspan baseline-shift='sub' font-size='10'>F</tspan>")
    b.guide(50, 50, "W", None)
    b.dot(50, 50)
    b.arrow(70, 30, 60, 20)
    b.curve("cv3 dash", 0, 80, 80, 0, "D'<tspan baseline-shift='sub' font-size='10'>F</tspan>")
    b.guide(40, 40, "W<tspan baseline-shift='sub' font-size='10'>F</tspan>", None, "gl2")
    b.dot(40, 40)
    return '<div class="two">' + a.out(zh("Discriminating firms hire more men: demand for male workers shifts right, the male wage rises to W<sub>M</sub>.",
                                       "歧視的廠商多雇男性：男性勞動需求右移，男性工資升到 W<sub>M</sub>。")) + \
        b.out(zh("They hire fewer women: demand for female workers shifts left, the female wage falls to W<sub>F</sub>. The gap W<sub>M</sub> − W<sub>F</sub> is the discriminatory wage differential. Non-discriminating firms can now hire women more cheaply, earn profits and attract entry: D<sub>F</sub> moves back right, D<sub>M</sub> back left, until the wages are equal again.",
                 "女性雇得少：女性勞動需求左移，女性工資降到 W<sub>F</sub>。W<sub>M</sub> − W<sub>F</sub> 就是歧視造成的工資差距。不歧視的廠商可以用較低工資雇女性、賺到利潤，吸引更多這種廠商進入：D<sub>F</sub> 移回右邊、D<sub>M</sub> 移回左邊，直到工資又相等。")) + "</div>"

def fig_abovew():
    a = Fig("L labor", "W", "Above-equilibrium wage", vb="-22 -22 362 290")
    a.curve("cv", 0, 100, 100, 0, "D")
    a.curve("cv2", 0, 0, 90, 90, "S")
    a.guide(50, 50, "W₀", "L₀")
    a.dot(50, 50)
    a.hline(70, "W₁")
    a.guide(30, 70, None, "L<tspan baseline-shift='sub' font-size='10'>D</tspan>")
    a.guide(70, 70, None, "L<tspan baseline-shift='sub' font-size='10'>S</tspan>")
    a.gap(30, 70, 70, "unemployment", dy=14)
    return a.out(zh("A wage W₁ above the equilibrium W₀ (from a minimum-wage law, a union or an efficiency wage): firms hire only L<sub>D</sub>, but L<sub>S</sub> people want to work. The gap L<sub>S</sub> − L<sub>D</sub> is a surplus of labor, i.e. unemployment.",
                    "工資 W₁ 高於均衡 W₀（來自最低工資法、工會或效率工資）：廠商只雇 L<sub>D</sub>，卻有 L<sub>S</sub> 人想工作。L<sub>S</sub> − L<sub>D</sub> 就是勞動過剩，也就是失業。"))

def fig_minw():
    """Ch20 slide 28: D: W = 10 − L/1000, S: W = L/1000; minimum wage $7."""
    def base(t):
        f = Fig("L (work-hours/day)", "W ($/hour)", t, vb="-22 -22 362 290")
        return f
    a = base("No minimum wage")
    a.poly("csf", [(0, 100), (50, 50), (0, 50)])
    a.poly("psf", [(0, 50), (50, 50), (0, 0)])
    a.curve("cv", 0, 100, 100, 0, "D")
    a.curve("cv2", 0, 0, 90, 90, "S")
    a.guide(50, 50, "5", "5,000")
    a.tick(p=100, lab="10")
    a.dot(50, 50)
    a.text(14, 62, "employer $12.5K", "start")
    a.text(14, 36, "worker $12.5K", "start")
    b = base("Minimum wage $7")
    b.poly("csf", [(0, 100), (30, 70), (0, 70)])
    b.poly("psf", [(0, 70), (30, 70), (30, 30), (0, 0)])
    b.poly("dwlf", [(30, 70), (50, 50), (30, 30)])
    b.curve("cv", 0, 100, 100, 0, "D")
    b.curve("cv2", 0, 0, 90, 90, "S")
    b.hline(70, "7")
    b.guide(30, 30, "3", "3,000")
    b.tick(q=50, lab="5,000")
    b.tick(p=100, lab="10")
    b.text(8, 80, "employer $4.5K", "start")
    b.text(8, 48, "worker $16.5K", "start")
    b.text(53, 62, "lost $4K", "start")
    return '<div class="two">' + a.out(zh("Without a minimum wage: W = $5, L = 5,000. Employer surplus = ½ × 5,000 × (10 − 5) = $12.5K; worker surplus = ½ × 5,000 × 5 = $12.5K; total $25K.",
                                       "沒有最低工資：W = $5、L = 5,000。雇主剩餘 = ½ × 5,000 × (10 − 5) = $12.5K；勞工剩餘 = ½ × 5,000 × 5 = $12.5K；總剩餘 $25K。")) + \
        b.out(zh("Minimum wage $7: firms hire only 3,000 hours. Employer surplus = ½ × 3,000 × 3 = $4.5K; worker surplus = 3,000 × (7 − 3) + ½ × 3,000 × 3 = $16.5K; total $21K, so $4K of surplus is lost (½ × 2,000 × 4). Workers who keep their jobs gain; 2,000 hours of work disappear.",
                 "最低工資 $7：廠商只雇 3,000 小時。雇主剩餘 = ½ × 3,000 × 3 = $4.5K；勞工剩餘 = 3,000 × (7 − 3) + ½ × 3,000 × 3 = $16.5K；總剩餘 $21K，損失 $4K（½ × 2,000 × 4）。保住工作的人得利；少了 2,000 小時的工作。")) + "</div>"

def fig_nit():
    """Ch20 slide 32: negative income tax, guarantee $8K, rate 40%, break-even $20K (units: $1,000; q = income/30*100)."""
    a = Fig("Pre-tax income ($1,000s)", "After-tax income ($1,000s)", "Negative income tax", vb="-22 -22 362 290")
    k = lambda v: v / 30 * 100
    a.curve("gl", 0, 0, 88, 88, "no tax")
    a.poly("gainf", [(0, 0), (0, k(8)), (k(20), k(20))])
    a.curve("cv", 0, k(8), 100, k(8 + 0.6 * 30), "NIT")
    a.guide(k(20), k(20), "20", "20")
    a.dot(k(20), k(20))
    a.tick(p=k(8), lab="8")
    a.guide(k(10), k(14), "14", "10", "gl2")
    a.text(k(1.5), k(6.2), "transfer", "start")
    a.text(k(25), k(20), "tax", "start")
    return a.out(zh("A family with no income receives $8,000; each extra dollar earned cuts the transfer by 40 cents, so after-tax income = 8 + 0.6 × income. Below $20,000 (the break-even income) the family receives a transfer (green area); above it the family pays tax. Earning $10,000 leaves $14,000.",
                    "沒有收入的家庭拿到 $8,000；每多賺 1 元，補助少 0.4 元，所以稅後所得 = 8 + 0.6 × 所得。$20,000（損益兩平所得）以下拿補助（綠色區域），以上就要繳稅。賺 $10,000 時稅後有 $14,000。"))

FIGS = {"FIG_LF": fig_lf, "FIG_UNAT": fig_unat, "FIG_STRUCT": fig_struct, "FIG_UNION": fig_union, "FIG_MANDATE": fig_mandate,
        "FIG_INTL": fig_intl, "FIG_PIZZA": fig_pizza, "FIG_THREE": fig_three, "FIG_CORP": fig_corp,
        "FIG_ASYM": fig_asym, "FIG_LEMON": fig_lemon, "FIG_CYCLE": fig_cycle, "FIG_MEDIAN": fig_median,
        "FIG_GAS": fig_gas, "FIG_FLU": fig_flu, "FIG_ALC": fig_alc, "FIG_PERMIT": fig_permit, "FIG_BRIDGE": fig_bridge,
        "FIG_PROD": fig_prod, "FIG_COSTS": fig_costs, "FIG_LRATC": fig_lratc, "FIG_BUDGET": fig_budget, "FIG_OPT": fig_optimum, "FIG_PRICE": fig_price, "FIG_SUBCOMP": fig_subcomp,
        "FIG_DISC": fig_disc, "FIG_ABOVEW": fig_abovew, "FIG_MINW": fig_minw, "FIG_NIT": fig_nit}
chapters = []
for c in CHAPTERS:
    t = open(os.path.join(HERE, "econ-final", c + ".html"), encoding="utf-8").read()
    t = re.sub(r"\{\{(FIG_\w+)\}\}", lambda m: FIGS[m.group(1)](), t)
    chapters.append(t)

# ---------- head ----------
mi = lines.index("<main>")
head = "\n".join(lines[:mi + 1])
desc = "經濟學期末考衝刺：Mankiw Ch10 外部性、Ch11 公共財與共有資源、Ch12 稅制設計、Ch13 生產成本、Ch19 所得與歧視、Ch20 所得不均與貧窮、Ch21 消費者選擇、Ch22 個體經濟學新領域、Ch28 失業 詳細講義（含圖形解析）、互動圖、作業原題、題解與英文選擇題。"
head = head.replace("<title>Economics midterm prep｜EZexams</title>", "<title>Economics final prep｜EZexams</title>")
head = head.replace('content="Economics midterm prep｜EZexams"', 'content="Economics final prep｜EZexams"')
head = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*"', lambda m: m.group(1) + desc + '"', head)
head = head.replace("economics/midterm/", "economics/final/")
head = head.replace("</style>", ".fg svg tspan{fill:inherit}\n.fg svg .tsf{fill:var(--ink);fill-opacity:.13}\n</style>", 1)

home = """<section role="tabpanel" class="view" id="home"><div class="vhead"><div class="pcb" data-pcb="home" role="img"></div><p class="vmeta">Final: <span data-examdate>TBA</span></p><h1>Economics final prep</h1><p>Mankiw, Principles of Economics. The page covers the exam scope (Ch10 to 13, 19 to 22 and 28) in the recommended reading order: tools first (Ch13 The Costs of Production, Ch21 The Theory of Consumer Choice), then market failure and government (Ch10 Externalities, Ch11 Public Goods and Common Resources, Ch12 The Design of the Tax System), then labor and income (Ch19 Earnings and Discrimination, Ch20 Income Inequality and Poverty, Ch28 Unemployment), and last Ch22 Frontiers of Microeconomics, which ties the earlier ideas together. Each chapter follows the teacher's lecture PDF (technical terms in English, every figure explained, interactive figures where needed) and ends with the teacher's homework questions (where there is a homework sheet) plus multiple-choice practice (15 questions in all per chapter); the teacher's worked solutions are inside the chapters, in English with explanations in Chinese.</p></div>
<div class="next" id="nextStep"></div>
<h3>7-day study plan</h3>
<div class="plan" data-exam="2026-12-21">
<div class="day"><div class="d">Day</div><div class="t">Ch10 externalities and Ch11 public goods and common resources, with their homework sheets.<br><button class="btn" data-go="ch10">Ch10</button><button class="btn" data-go="ch11">Ch11</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch12 the tax system and Ch13 the costs of production: redraw the cost curves yourself.<br><button class="btn" data-go="ch12">Ch12</button><button class="btn" data-go="ch13">Ch13</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch19 earnings and discrimination and Ch20 inequality and poverty: the minimum-wage surplus and the negative income tax.<br><button class="btn" data-go="ch19">Ch19</button><button class="btn" data-go="ch20">Ch20</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch21 consumer choice: budget lines, indifference curves, income and substitution effects, then the homework.<br><button class="btn" data-go="ch21">Ch21</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch22 frontiers of microeconomics and Ch28 unemployment.<br><button class="btn" data-go="ch22">Ch22</button><button class="btn" data-go="ch28">Ch28</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Review only, nothing new: redo the homework sheets and the chapter questions you got wrong, and redraw each chapter's key graph.<br><button class="btn" data-go="ch10">Ch10</button><button class="btn" data-go="ch11">Ch11</button><button class="btn" data-go="ch12">Ch12</button><button class="btn" data-go="ch13">Ch13</button><button class="btn" data-go="ch19">Ch19</button><button class="btn" data-go="ch20">Ch20</button><button class="btn" data-go="ch21">Ch21</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Review only: Summary &amp; traps and the questions you still get wrong. Then sleep.<br><button class="btn" data-go="traps">Summary &amp; traps</button></div></div>
</div>
<h3>Progress</h3>
<table class="prog" id="progTable"></table>
<p class="small" id="storeNote">Scores are stored only in this device's browser. Switching devices or clearing browsing data resets them to zero.</p>
<h3>How to use these notes</h3>
<div class="box zh"><span class="lbl">How to read</span>Questions are in <b>English</b>; the small grey text is the <b>Chinese translation</b>, shown after you check answers together with the English answer and its Chinese meaning. To simulate the real exam, press “Hide Chinese translation”. <b>Black “Interactive” boxes</b> let you drag sliders to explore the graphs; <b>red boxes</b> mark common mistakes.</div>
<p><button class="btn zhbtn" type="button"></button></p>
</section>"""
scope_css = """<style>
.scope{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;margin:12px 0 20px}
.scope .c{border:1px solid var(--line);border-radius:10px;padding:12px 14px;background:var(--paper)}
.scope .c b{display:block;font-size:calc(16px*var(--ts,1));margin-bottom:4px}
.ilab .lab-row input[type=number]{width:6.5em}
.fg.wide,.fg.wide svg{max-width:none!important;width:100%!important;height:auto!important}
</style>"""
head = head.replace("</head>", scope_css + "\n</head>", 1)

traps = '<section role="tabpanel" class="view" id="traps" hidden><div class="vhead"><h1>Summary &amp; Common Traps<span class="zhn">各章總結與易錯點</span></h1><p>Every chapter\'s summary and common traps on one page, in chapter order. Read this the night before.<span class="zhn">把每一章的總結和易錯點集中在同一頁，照章節順序排列，考前一晚看這頁。</span></p></div><div id="trapsBody"></div></section>'

ti = lines.index("</main>")
tail = "\n".join(lines[ti:]).replace('data-key="econ-midterm-v2"', 'data-key="econ-final-v1"')
page = head + "\n" + home + "\n" + "\n".join(chapters) + "\n" + traps + "\n" + tail
import re as _re  # answer boxes of the AI written questions (assets/ezfill.js); the mock exams are side-panel pages now
page, _n = _re.subn(r'(<script src="app\.js[^"]*"></script>)', r'<script src="../../assets/ezfill.js"></script>\n\1', page, count=1)
assert _n == 1, "app.js script tag not found"
page = econ_final_quick.apply(page, CHAPTERS)
open(OUT + "/index.html", "w", encoding="utf-8").write(page)

# ---------- quiz.js ----------
# pre-written explanations for every option (tools/src/econ_final_why.py): w = why each option is right or wrong, pt = key point
from econ_final_why import WHY
for _k, _qs in list(HW.items()) + list(MC.items()):
    for _i, _q in enumerate(_qs, 1):
        _wk = _q.get("hw") or "%s-%d" % (_k, _i)
        if _wk in WHY:
            _q["w"], _q["pt"] = WHY[_wk]
            assert len(_q["w"]) == len(_q["o"]), _wk
            assert _q["w"][_q["a"]].startswith(("對", "這句對", "對，")), _wk
def _chset(c):
    if c in MC:
        return json.dumps(MC[c], ensure_ascii=False)
    return "[]"   # chapters with a homework/practice sheet have no extra chapter questions
open(OUT + "/quiz.js", "w", encoding="utf-8").write("""/* economics final question bank (QUIZ).
   hwNN = the teacher's homework / practice-sheet questions (fixed, from tools/src/econ_final_hw.py).
   chNN = fixed chapter questions for the chapters without a sheet (Ch19, Ch20; tools/src/econ_final_mc.py), empty for the others.
   No AI questions and no AI explanations: each option's explanation (w) and the key point (pt) are written here. */
window.EZ_NOAI=true;
const QUIZ = {
%s
};
const MOCK={};
""" % ",\n".join((' "hw%s":%s,\n' % (c[2:], json.dumps(HW["hw" + c[2:]], ensure_ascii=False)) if "hw" + c[2:] in HW else "") + ' "%s":%s' % (c, _chset(c)) for c in CHAPTERS))

# ---------- app.js ----------
a = open(MID + "/app.js", encoding="utf-8").read()
def rep(old, new):
    global a
    assert old in a, old[:80]
    a = a.replace(old, new, 1)
rep("/* economics midterm page logic", "/* economics final page logic (built by tools/src/econ_final_build.py from economics/midterm/app.js)")
a = re.sub(r"const CHN=\{.*?\};", lambda m: "const CHN=" + json.dumps(dict([("traps", "Summary & traps")] + [(c, TITLES[c]) for c in CHAPTERS]), ensure_ascii=False) + ";", a, count=1)
a = re.sub(r"const VIEWS=\[.*?\];", lambda m: "const VIEWS=" + json.dumps([["home", "Home"]] + [[c, TITLES[c]] for c in CHAPTERS] + [["traps", "Summary & traps"]], ensure_ascii=False) + ";", a, count=1)
a = re.sub(r'const KEY="econ-midterm-v2";[^\n]*\n', 'const KEY="econ-final-v1";\n', a, count=1)
a, n = re.subn(r"\n  else\{const o=JSON\.parse\(localStorage\.getItem\(\"econ-midterm-v1\"\).*?\}catch\(e\)\{\}", "}catch(e){}", a, count=1, flags=re.S)
assert n == 1
rep("return {state:\"running\",done:c,n:9};", "return {state:\"running\",done:c,n:CHS.length};")
rep('const EQ=Object.assign({},QUIZ,{mock1mc:MOCK["mock-1"],y110mc:MOCK.y110,y112mc:MOCK.y112,y113mc:MOCK.y113});', "const EQ=Object.assign({},QUIZ);")
rep("const MOCKSET={mock1mc:\"mock-1\"};", "const MOCKSET={};")
a = re.sub(r'EZGEN\.attach\(\{course:"Economics",s:"econ",ai:\[[^\]]*\],batch:\["mock1mc"\],mock:\["mock1mc"\],fixed:\[\],scope:\{mock1mc:CHS\},titles:\{mock1mc:"Economics \(mixed chapters\)"\}',
           'EZGEN.attach({course:"Economics",s:"econf",ai:[],batch:[],mock:[],fixed:[],scope:{},titles:{}', a, count=1)
assert 's:"econf"' in a
rep('const EXORD=["y110","y112","y113","mock-1"]', "const EXORD=[]")
rep('else{nb.textContent="Start mock exam 1";nb.dataset.go="mock-1";}', 'else{nb.textContent="Summary & traps";nb.dataset.go="traps";}')
rep('p.textContent="All done. Before the exam, go over Review and clear the top mistakes first.";', 'p.textContent="All done. Before the exam, read Summary & traps and redo the questions you got wrong.";')
rep('const CHS=Object.keys(QUIZ).filter(k=>/^ch\\d+$/.test(k));', 'const CHS=VIEWS.map(v=>v[0]).filter(k=>/^ch\\d+$/.test(k)&&QUIZ[k]); /* recommended reading order, same as the tabs */\n/* 2026-12-19: the AI chapter questions were removed (Ch19 and Ch20 now have fixed questions); answers saved for the old AI slots no longer match, so they are cleared once */\nif(!S.noAi1219){CHS.forEach(c=>{if(S.quiz)delete S.quiz[c];if(S.gen)delete S.gen[c];});S.noAi1219=1;try{save();}catch(e){}}')
rep("const c=CHS.filter(c=>quizStat(c).k>=QUIZ[c].length).length;", "const c=CHS.filter(c=>{const p=procState(c);return p.n>0&&p.done>=p.n;}).length;")
rep("+'<span>MC '+s.r+'/'+s.k+' correct</span>'+", "+(s.n?'<span>MC '+s.r+'/'+s.k+' correct</span>':'')+")
rep("if(!next&&s.k<s.n)next=", "if(!next&&(s.k<s.n||(h&&h.k<h.n)))next=")
rep("'<div class=\"stem\"><span class=\"num\">'+(i+1)+'.</span>'", "'<div class=\"stem\"><span class=\"num\">'+(it.hw&&/#(\\S+)$/.test(it.hw)?it.hw.match(/#(\\S+)$/)[1]:(i+1))+'.</span>'")  # homework questions keep the sheet's numbers (6-1, 9-2, ...)
rep('if(isHw&&s.k>=s.n){', 'if(isHw&&s.k>=s.n&&(QUIZ["ch"+ch.slice(2)]||[]).length){')
a += "\n" + open(os.path.join(HERE, "econ_final_widgets.js"), encoding="utf-8").read()
a += "\n" + open(os.path.join(HERE, "econ_final_quick.js"), encoding="utf-8").read()
open(OUT + "/app.js", "w", encoding="utf-8").write(a)
print("built", OUT)
