"""Builds statistics/final/ (index.html, app.js, quiz.js) from tools/src/stats-final/chN.html (the notes), the figures and
written Problems below, and stats_final_widgets.js (the interactive figures). Page frame, styles and page logic come from
statistics/midterm. Run: python3 tools/src/stats_final_build.py, then python3 tools/stamp.py"""
import re, os, json, html, math

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
MID = REPO + "/statistics/midterm"
OUT = REPO + "/statistics/final"
os.makedirs(OUT, exist_ok=True)
lines = open(MID + "/index.html", encoding="utf-8").read().split("\n")
CHAPTERS = ["ch5", "ch6", "ch7"]


def zh(en, z): return '%s<span class="zhn">%s</span>' % (en, z)
def fig(svg, cap_en, cap_zh, wide=True):
    # wrapped in .two (display:block) so assets/ezsidefig.js leaves it on its own row
    return '<div class="two" style="display:block"><figure class="fg%s">%s<figcaption>%s</figcaption></figure></div>' % (" wide" if wide else "", svg, zh(cap_en, cap_zh))
def marker(i): return '<defs><marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ahd"/></marker></defs>' % i

# ---------- Ch5 figures ----------
def bar_fig(xs, ps, hit, xl, yl, w=640, h=250):
    L, B, T = 56, 40, 18
    mx = max(ps) * 1.15
    X = lambda i: L + 20 + i * (w - L - 40) / len(xs)
    bw = min(56, (w - L - 40) / len(xs) * 0.62)
    Y = lambda p: h - B - p / mx * (h - B - T)
    s = ['<svg viewBox="0 0 %d %d" role="img">' % (w, h),
         '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/><line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (L, h - B, w - 8, h - B, L, T - 6, L, h - B)]
    for k in range(5):
        p = mx / 1.15 * k / 4
        s.append('<text x="%d" y="%.1f" text-anchor="end">%.2f</text>' % (L - 6, Y(p) + 4, p))
    for i, (x, p) in enumerate(zip(xs, ps)):
        cx = X(i) + ((w - L - 40) / len(xs) - bw) / 2
        s.append('<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f"/>' % ("bar2" if hit(x) else "bar", cx, Y(p), bw, h - B - Y(p)))
        s.append('<text x="%.1f" y="%d" text-anchor="middle">%s</text>' % (cx + bw / 2, h - B + 16, x))
        s.append('<text class="t-ink" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (cx + bw / 2, Y(p) - 5, (("%.3f" if len(xs) > 6 else "%.4f") % p).rstrip("0").rstrip(".")))
    s.append('<text class="axl" x="%d" y="%d" text-anchor="end">%s</text><text class="axl" x="%d" y="12">%s</text></svg>' % (w - 8, h - 6, xl, L + 6, yl))
    return "".join(s)

def fig_jsl():
    return fig(bar_fig([0, 1, 2, 3, 4], [.40, .25, .20, .05, .10], lambda x: False, "x = TVs sold in a day", "f(x)"),
               "Graph of the JSL Appliances distribution: one bar per value of x, its height is f(x). The heights add up to 1.",
               "JSL 家電機率分配圖：每個 x 一根長條，高度就是 f(x)，全部加起來等於 1。")

def fig_tree():
    """Evans Electronics, 3 employees. Flow order: root, arrows, level-1 nodes, arrows, level-2, arrows, leaves, outcome text."""
    s = ['<svg viewBox="0 0 640 340" role="img">' + marker("ah_tree")]
    def node(x, y, t, step, cls=""):
        return ('<circle data-step="%d" cx="%d" cy="%d" r="13" fill="var(--paper2)" stroke="var(--ink)" stroke-width="1.4"/>' % (step, x, y) +
                '<text data-step="%d" x="%d" y="%d" text-anchor="middle" class="%s">%s</text>' % (step, x, y + 4, cls or "t-ink", t))
    def arr(x1, y1, x2, y2, step, p):
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        ax, ay, bx, by = x1 + dx / L * 15, y1 + dy / L * 15, x2 - dx / L * 16, y2 - dy / L * 16
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        return ('<line data-step="%d" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--ink)" stroke-width="1.3" marker-end="url(#ah_tree)"/>' % (step, ax, ay, bx, by) +
                '<text data-step="%d" x="%.1f" y="%.1f" text-anchor="middle" class="tk">%s</text>' % (step + 1, mx - 6, my - 9 if dy < 0 else my + 16, p))
    s.append('<text data-step="0" x="30" y="13" text-anchor="middle" class="axl">Start</text>')
    s.append(node(30, 165, "", 0))
    xs = [30, 150, 270, 390]
    levels = [[165], [90, 240], [52, 128, 202, 278], [33, 71, 109, 147, 183, 221, 259, 297]]
    for d in range(1, 4):
        s.append('<text data-step="%d" x="%d" y="13" text-anchor="middle" class="axl">Employee %d</text>' % (2 * d, xs[d], d))
        for j, y in enumerate(levels[d]):
            py = levels[d - 1][j // 2]
            lab = "S" if j % 2 == 0 else "F"
            s.append(arr(xs[d - 1], py, xs[d], y, 2 * d - 1, "p = .1" if lab == "S" else ".9") if d < 3 else arr(xs[d - 1], py, xs[d], y, 2 * d - 1, ""))
            s.append(node(xs[d], y, lab, 2 * d, "t-seal" if lab == "S" else "t-ink"))
    seqs = ["SSS", "SSF", "SFS", "SFF", "FSS", "FSF", "FFS", "FFF"]
    for y, q in zip(levels[3], seqs):
        k = q.count("S")
        pr = 0.1 ** k * 0.9 ** (3 - k)
        cls = "t-seal" if k == 1 else ""
        s.append('<text data-step="7" x="418" y="%d" class="%s">(%s)  x = %d  %s</text>' % (y + 4, cls, ", ".join(q), k, ("%.3f" % pr)))
    s.append('<text data-step="8" x="636" y="330" text-anchor="end" class="t-seal">P(x = 1) = .081 + .081 + .081 = .243</text></svg>')
    return fig("".join(s), "Tree diagram for Evans Electronics (S = the employee leaves, p = .1; F = stays, .9). The three outcomes with exactly one S each have probability (.1)(.9)² = .081.",
               "Evans 電子的樹狀圖（S = 離職，p = .1；F = 留下，.9）。恰好一個 S 的三種結果，每種機率都是 (.1)(.9)² = .081。")

def fig_pois():
    ps = [3 ** x * math.exp(-3) / math.factorial(x) for x in range(10)]
    return fig(bar_fig(list(range(10)), ps, lambda x: x == 4, "x = arrivals in 30 minutes", "f(x)"),
               "Poisson distribution with μ = 3 arrivals per half-hour (Mercy Hospital). The highlighted bar is f(4) = .1680; the bars go on without end but soon become negligible.",
               "μ = 每半小時 3 人的卜瓦松分配（Mercy 醫院）。標色的是 f(4) = .1680；長條無限延伸，但很快就小到可以忽略。")

# ---------- Ch6 figures ----------
class Curve:
    """A density figure: data x-range [lo, hi], height range [0, ym]."""
    def __init__(self, lo, hi, ym, w=640, h=250, L=40, R=20, B=46, T=20):
        self.lo, self.hi, self.ym, self.w, self.h, self.L, self.R, self.B, self.T = lo, hi, ym, w, h, L, R, B, T
        self.s = ['<svg viewBox="0 0 %d %d" role="img">' % (w, h)]
    def X(self, v): return self.L + (v - self.lo) / (self.hi - self.lo) * (self.w - self.L - self.R)
    def Y(self, v): return self.h - self.B - v / self.ym * (self.h - self.B - self.T)
    def axis(self):
        self.s.append('<line class="ax" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (self.L - 10, self.Y(0), self.w - self.R + 6, self.Y(0)))
    def area(self, f, a, b, cls="soft", n=160):
        pts = ["%.1f,%.1f" % (self.X(a), self.Y(0))] + ["%.1f,%.1f" % (self.X(a + (b - a) * i / n), self.Y(f(a + (b - a) * i / n))) for i in range(n + 1)] + ["%.1f,%.1f" % (self.X(b), self.Y(0))]
        self.s.append('<polygon class="%s" points="%s"/>' % (cls, " ".join(pts)))
    def line(self, f, a=None, b=None, n=240):
        a = self.lo if a is None else a; b = self.hi if b is None else b
        self.s.append('<polyline class="line" points="%s"/>' % " ".join("%.1f,%.1f" % (self.X(a + (b - a) * i / n), self.Y(f(a + (b - a) * i / n))) for i in range(n + 1)))
    def tick(self, v, t, t2=None, cls=""):
        self.s.append('<line class="ax" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><text class="%s" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (self.X(v), self.Y(0), self.X(v), self.Y(0) + 5, cls, self.X(v), self.Y(0) + 18, t))
        if t2: self.s.append('<text class="tk" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (self.X(v), self.Y(0) + 33, t2))
    def vline(self, v, y, cls="gl"):
        self.s.append('<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, self.X(v), self.Y(0), self.X(v), self.Y(y)))
    def text(self, v, y, t, cls="t-seal", anchor="middle"):
        self.s.append('<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, self.X(v), self.Y(y), anchor, t))
    def raw(self, t): self.s.append(t)
    def out(self): return "".join(self.s) + "</svg>"

def npdf(mu, sd): return lambda x: math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))

def fig_unif():
    c = Curve(2, 18, 0.13)
    c.axis()
    f = lambda x: 0.1
    c.area(f, 12, 15, "warnf", 4)
    c.raw('<polyline class="line" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (c.X(5), c.Y(0), c.X(5), c.Y(.1), c.X(15), c.Y(.1), c.X(15), c.Y(0)))
    c.raw('<line class="gl" x1="%d" y1="%.1f" x2="%.1f" y2="%.1f"/><text x="%d" y="%.1f" text-anchor="end">.1</text>' % (c.L, c.Y(.1), c.X(5), c.Y(.1), c.L - 4, c.Y(.1) + 4))
    for v in (5, 10, 12, 15): c.tick(v, str(v))
    c.raw('<line class="ax" x1="%d" y1="%.1f" x2="%d" y2="%d"/>' % (c.L, c.Y(0), c.L, c.T - 4))
    c.text(13.5, .108, "P = 3 × .1 = .30")
    c.text(7.5, .108, "f(x) = 1/10 = .1", "t-ink")
    c.raw('<text class="axl" x="%d" y="%d" text-anchor="end">x = salad (ounces)</text>' % (c.w - c.R, c.h - 4))
    return fig(c.out(), "Slater's Buffet: f(x) = .1 between 5 and 15 ounces. The shaded rectangle from 12 to 15 has area 3 × .1 = .30, which is P(12 ≤ x ≤ 15).",
               "Slater 自助餐：5 到 15 盎司之間 f(x) = .1。12 到 15 的長方形面積 = 3 × .1 = .30，就是 P(12 ≤ x ≤ 15)。")

def fig_er():
    f = npdf(0, 1)
    c = Curve(-3.6, 3.6, 0.62, h=300, B=40, T=16)
    c.area(f, -3, 3, "soft")
    c.area(f, -2, 2, "soft")
    c.area(f, -1, 1, "soft")
    c.line(f)
    c.axis()
    for k in range(-3, 4):
        c.tick(k, ("μ" if k == 0 else "μ %s %sσ" % ("+" if k > 0 else "−", "" if abs(k) == 1 else abs(k))))
    for k, lab, y in ((1, "68.26%", .47), (2, "95.44%", .53), (3, "99.72%", .59)):
        c.raw('<line class="gl2" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" marker-start="url(#ah_er)" marker-end="url(#ah_er)"/>' % (c.X(-k), c.Y(y), c.X(k), c.Y(y)))
        c.text(0, y + .015, lab)
    c.s[0] += marker("ah_er")
    return fig(c.out(), "Empirical rule: about 68.26% of the values lie within μ ± 1σ, 95.44% within μ ± 2σ and 99.72% within μ ± 3σ. The curve is symmetric, so half of the area is on each side of μ.",
               "經驗法則：約 68.26% 落在 μ ± 1σ、95.44% 在 μ ± 2σ、99.72% 在 μ ± 3σ。曲線對稱，μ 兩邊各一半面積。")

def fig_pep():
    f = npdf(15, 6)
    c = Curve(-5, 35, f(15) * 1.18)
    c.area(f, 20, 35, "warnf")
    c.line(f)
    c.axis()
    c.vline(15, f(15))
    c.vline(20, f(20), "mk-mean")
    c.tick(15, "15", "z = 0")
    c.tick(20, "20", "z = .83", "t-seal")
    c.text(34.5, f(15) * .88, "P(x &gt; 20) = 1 − .7967 = .2033", "t-seal", "end")
    c.text(11.5, f(15) * .3, ".7967", "t-ink")
    c.raw('<text class="axl" x="%d" y="%d" text-anchor="end">x = demand (liters)</text>' % (c.w - c.R, 14))
    return fig(c.out(), "Pep Zone: demand during the lead time is normal with μ = 15 and σ = 6. The table gives the area left of z = .83 (.7967); the stockout probability is the right tail, .2033.",
               "Pep Zone：補貨期間需求為常態，μ = 15、σ = 6。查表得到 z = .83 左邊面積 .7967；缺貨機率是右尾 .2033。")

def fig_reorder():
    f = npdf(15, 6)
    c = Curve(-5, 35, f(15) * 1.18)
    c.area(f, 24.87, 35, "warnf")
    c.line(f)
    c.axis()
    c.vline(15, f(15))
    c.vline(24.87, f(24.87), "mk-mean")
    c.tick(15, "15", "z = 0")
    c.tick(24.87, "24.87 → 25", "z = 1.645", "t-seal")
    c.text(27.5, f(15) * .3, "area .05", "t-seal", "start")
    c.text(11.5, f(15) * .3, ".95", "t-ink")
    c.raw('<text class="axl" x="%d" y="%d" text-anchor="end">x = demand (liters)</text>' % (c.w - c.R, 14))
    return fig(c.out(), "Reorder point: the right tail must be .05, so look up .95 inside the table (z = 1.645); x = 15 + 1.645 × 6 = 24.87, rounded up to 25 liters.",
               "再訂購點：右尾要 .05，所以在表內找 .95（z = 1.645）；x = 15 + 1.645 × 6 = 24.87，進位到 25 公升。")

def fig_exp():
    f = lambda x: math.exp(-x / 3) / 3
    c = Curve(0, 15, 0.38)
    c.area(f, 0, 2, "warnf")
    c.line(f)
    c.axis()
    c.raw('<line class="ax" x1="%d" y1="%.1f" x2="%d" y2="%d"/>' % (c.L, c.Y(0), c.L, c.T - 4))
    for v in (0, 2, 3, 6, 9, 12, 15): c.tick(v, str(v), cls="t-seal" if v == 2 else "")
    c.vline(2, f(2), "mk-mean")
    c.text(1, f(1) * .3, ".4866", "t-ink")
    c.text(6, f(4) + .02, "f(x) = (1/3) e^(−x/3)", "t-ink", "start")
    c.raw('<text x="%d" y="%.1f" text-anchor="end">1/3</text>' % (c.L - 4, c.Y(1 / 3) + 4))
    c.raw('<text class="axl" x="%d" y="%d" text-anchor="end">x = minutes between arrivals</text>' % (c.w - c.R, c.h - 4))
    return fig(c.out(), "Alan's pump: exponential with μ = 3 minutes. The curve starts at 1/μ and falls to the right (right-skewed). The shaded area from 0 to 2 is 1 − e^(−2/3) = .4866.",
               "Alan 加油站：μ = 3 分鐘的指數分配。曲線從 1/μ 開始往右下降（右偏）。0 到 2 的面積 = 1 − e^(−2/3) = .4866。")

def fig_pe():
    """Timeline: arrival ticks first, then the gap arrows (from one arrival to the next, in time order), then the labels."""
    arr_t = [3, 5.5, 11, 12.5, 18, 24, 25.5, 31, 37, 42, 43.5, 50, 55, 58.5]
    X = lambda t: 40 + t * 560 / 60
    s = ['<svg viewBox="0 0 660 200" role="img">' + marker("ah_pe"),
         '<line data-step="0" class="ax" x1="40" y1="110" x2="600" y2="110"/>']
    for t in (0, 15, 30, 45, 60):
        s.append('<line data-step="0" class="ax" x1="%.1f" y1="110" x2="%.1f" y2="116"/><text data-step="0" x="%.1f" y="131" text-anchor="middle">%d min</text>' % (X(t), X(t), X(t), t))
    for t in arr_t:
        s.append('<circle data-step="1" cx="%.1f" cy="110" r="5" fill="var(--seal)" stroke="var(--ink)"/>' % X(t))
    for i, (a, b) in enumerate(zip(arr_t, arr_t[1:])):
        if b - a >= 2.5:
            s.append('<line data-step="%d" x1="%.1f" y1="92" x2="%.1f" y2="92" stroke="var(--ink)" stroke-width="1.3" marker-end="url(#ah_pe)"/>' % (2 + i // 5, X(a) + 3, X(b) - 3))
    s.append('<text data-step="5" x="320" y="70" text-anchor="middle" class="t-ink">Exponential: the time between one car and the next (mean 3 min)</text>')
    s.append('<path data-step="6" d="M40,150 Q40,162 52,162 L308,162 Q320,162 320,174 Q320,162 332,162 L588,162 Q600,162 600,150" fill="none" stroke="var(--ink)" stroke-width="1.3"/>')
    s.append('<text data-step="7" x="320" y="192" text-anchor="middle" class="t-seal">Poisson: the number of cars in the hour (here 14; mean 20 per hour)</text></svg>')
    return fig("".join(s), "One process, two questions. Each dot is a car arriving. The Poisson counts the dots in a fixed hour; the exponential measures each gap from one dot to the next. 20 cars per hour on average ↔ 3 minutes between cars on average.",
               "同一個過程、兩種問題。每個點是一輛車抵達。卜瓦松數一小時內有幾個點；指數量相鄰兩點之間的間隔。平均每小時 20 輛 ↔ 平均每 3 分鐘一輛。")

# ---------- Ch7 figures ----------
def ov(h):
    """x̄ / p̄ inside SVG text (monospace): an overlined x / p, since the combining macron drifts in mono fonts. Captions stay as they are."""
    i, j = h.index("<svg"), h.index("</svg>")
    return h[:i] + re.sub(r"([xp])\u0304", r'<tspan text-decoration="overline">\1</tspan>', h[i:j]) + h[j:]

def fig_infer():
    """Process of statistical inference, in flow order: each box, then the arrow out of it, then the next box."""
    s = ['<svg viewBox="0 0 640 260" role="img">' + marker("ah_inf")]
    def box(x, y, w, h, lines, step, oval=False):
        shape = ('<ellipse data-step="%d" cx="%d" cy="%d" rx="%d" ry="%d" fill="var(--paper2)" stroke="var(--ink)" stroke-width="1.4"/>' % (step, x + w / 2, y + h / 2, w / 2, h / 2) if oval else
                 '<rect data-step="%d" x="%d" y="%d" width="%d" height="%d" rx="6" fill="var(--paper2)" stroke="var(--ink)" stroke-width="1.4"/>' % (step, x, y, w, h))
        t = "".join('<text data-step="%d" x="%d" y="%d" text-anchor="middle" class="t-ink">%s</text>' % (step, x + w / 2, y + h / 2 + 5 + (i - (len(lines) - 1) / 2) * 17, l) for i, l in enumerate(lines))
        return shape + t
    def arr(x1, y1, x2, y2, step):
        return '<line data-step="%d" x1="%d" y1="%d" x2="%d" y2="%d" stroke="var(--ink)" stroke-width="1.4" marker-end="url(#ah_inf)"/>' % (step, x1, y1, x2, y2)
    s.append(box(40, 20, 200, 76, ["Population", "mean μ = ?"], 0, True))
    s.append(arr(240, 58, 386, 58, 1))
    s.append(box(390, 20, 220, 76, ["A simple random sample", "of n elements is selected"], 2))
    s.append(arr(500, 96, 500, 156, 3))
    s.append(box(390, 160, 220, 76, ["The sample data give", "a value for x̄"], 4))
    s.append(arr(390, 198, 244, 198, 5))
    s.append(box(40, 160, 200, 76, ["x̄ is used to make", "inferences about μ"], 6))
    s.append(arr(140, 160, 140, 100, 7))
    s.append("</svg>")
    return fig("".join(s), "The process of statistical inference: μ is unknown, a simple random sample is drawn, its data give x̄, and x̄ is used to make inferences about μ. A different sample would give a different x̄, so x̄ has a probability distribution of its own.",
               "統計推論的流程：μ 未知 → 抽出簡單隨機樣本 → 樣本資料算出 x̄ → 用 x̄ 推論 μ。換一組樣本 x̄ 就不同，所以 x̄ 自己也有機率分配。")

def fig_sat30():
    se = 15.96
    f = npdf(1697, se)
    c = Curve(1697 - 3.6 * se, 1697 + 3.6 * se, f(1697) * 1.18)
    c.area(f, 1687, 1707, "warnf")
    c.line(f)
    c.axis()
    c.vline(1687, f(1687), "mk-mean"); c.vline(1707, f(1707), "mk-mean")
    c.tick(1687, "1687", "z = −.63"); c.tick(1697, "1697"); c.tick(1707, "1707", "z = .63")
    c.text(1697, f(1697) * .45, ".4714", "t-seal")
    c.text(1697 + 3.5 * se, f(1697) * .95, "σx̄ = 87.4/√30 = 15.96", "t-ink", "end")
    c.text(1697 - 2.6 * se, f(1697) * .2, ".2643", "t-ink")
    c.raw('<text class="axl" x="%d" y="%d" text-anchor="end">x̄ = sample mean SAT score</text>' % (c.w - c.R, 14))
    return fig(c.out(), "Sampling distribution of x̄ for n = 30: normal, centred at E(x̄) = 1697 with standard error 15.96. The shaded area between 1687 and 1707 is .7357 − .2643 = .4714.",
               "n = 30 時 x̄ 的抽樣分配：常態，中心 E(x̄) = 1697，標準誤 15.96。1687 到 1707 之間的面積 = .7357 − .2643 = .4714。")

def fig_n100():
    f30, f100 = npdf(1697, 15.96), npdf(1697, 8.2)
    c = Curve(1645, 1749, f100(1697) * 1.15)
    c.area(f100, 1687, 1707, "warnf")
    c.raw('<polyline class="line2" points="%s"/>' % " ".join("%.1f,%.1f" % (c.X(1645 + 104 * i / 240), c.Y(f30(1645 + 104 * i / 240))) for i in range(241)))
    c.line(f100)
    c.axis()
    c.tick(1687, "1687"); c.tick(1697, "1697", "E(x̄)"); c.tick(1707, "1707")
    c.text(1748, f100(1697) * .92, "n = 100 (solid): σx̄ = 8.2", "t-seal", "end")
    c.text(1748, f100(1697) * .82, "area .7776", "t-seal", "end")
    c.text(1646, f100(1697) * .92, "n = 30 (dashed): σx̄ = 15.96", "t-ink", "start")
    c.text(1646, f100(1697) * .82, "area .4714", "t-ink", "start")
    return fig(c.out(), "Both sampling distributions are centred at 1697. With n = 100 the standard error is 8.2 instead of 15.96, so the curve is narrower and more of its area (.7776, shaded) lies within ±10 of μ.",
               "兩個抽樣分配中心都在 1697。n = 100 時標準誤 8.2（n = 30 是 15.96），曲線更窄，±10 以內的面積（標色）從 .4714 變成 .7776。")

def fig_pbar():
    se = .082
    f = npdf(.72, se)
    c = Curve(.72 - 3.6 * se, .72 + 3.6 * se, f(.72) * 1.18)
    c.area(f, .67, .77, "warnf")
    c.line(f)
    c.axis()
    c.vline(.67, f(.67), "mk-mean"); c.vline(.77, f(.77), "mk-mean")
    c.tick(.67, ".67", "z = −.61"); c.tick(.72, ".72"); c.tick(.77, ".77", "z = .61")
    c.text(.72, f(.72) * .45, ".4582", "t-seal")
    c.text(.72 + 3.5 * se, f(.72) * .95, "σp̄ = √(.72 × .28/30) = .082", "t-ink", "end")
    c.raw('<text class="axl" x="%d" y="%d" text-anchor="end">p̄ = sample proportion wanting housing</text>' % (c.w - c.R, 14))
    return fig(c.out(), "Sampling distribution of p̄ for n = 30: approximately normal (np = 21.6, n(1 − p) = 8.4), centred at p = .72 with standard error .082. The area between .67 and .77 is .7291 − .2709 = .4582.",
               "n = 30 時 p̄ 的抽樣分配：近似常態（np = 21.6、n(1 − p) = 8.4），中心 p = .72，標準誤 .082。.67 到 .77 的面積 = .7291 − .2709 = .4582。")

FIGS = {"FIG_JSL": fig_jsl, "FIG_TREE": fig_tree, "FIG_POIS": fig_pois, "FIG_UNIF": fig_unif, "FIG_ER": fig_er,
        "FIG_PEP": fig_pep, "FIG_REORDER": fig_reorder, "FIG_EXP": fig_exp, "FIG_PE": fig_pe,
        "FIG_INFER": lambda: ov(fig_infer()), "FIG_SAT30": lambda: ov(fig_sat30()), "FIG_N100": lambda: ov(fig_n100()), "FIG_PBAR": lambda: ov(fig_pbar())}

# ---------- written Problems: (title, data html, [(pts, question, english answer, chinese answer, [(weight, regex, label)])]) ----------
N = r"(?<![\d.])"
W = {
"ch5": [
 ("Discrete Probability Distribution (12 pts)", "<p>A random variable x has the probability distribution below.</p><table><tr><th>x</th><td>1</td><td>2</td><td>3</td><td>4</td></tr><tr><th>f(x)</th><td>0.2</td><td>0.3</td><td>0.4</td><td>?</td></tr></table>", [
  (2, "Find f(4). Explain which required condition you used.", "f(4) = 1 − (0.2 + 0.3 + 0.4) = 0.1, because the probabilities must sum to 1 (and each f(x) ≥ 0).", "機率總和必須為 1：f(4) = 1 − 0.9 = 0.1。", [(1.5, N + r"0?\.1(?!\d)", "f(4) = 0.1"), (0.5, r"sum|add|total|總和|加起來|= ?1\b", "sum to 1")]),
  (3, "Compute the expected value E(x).", "E(x) = Σx f(x) = 1(0.2) + 2(0.3) + 3(0.4) + 4(0.1) = 0.2 + 0.6 + 1.2 + 0.4 = 2.4.", "E(x) = 0.2 + 0.6 + 1.2 + 0.4 = 2.4。", [(3, N + r"2\.4(?!\d)", "E(x) = 2.4")]),
  (4, "Compute the variance and the standard deviation of x.", "Var(x) = Σ(x − μ)² f(x) = (1.96)(0.2) + (0.16)(0.3) + (0.36)(0.4) + (2.56)(0.1) = 0.392 + 0.048 + 0.144 + 0.256 = 0.84; σ = √0.84 = 0.9165.", "Var(x) = 0.84（或 E(x²) − μ² = 6.6 − 5.76）；σ = 0.9165。", [(2, N + r"0?\.84(?!\d)", "Var = 0.84"), (2, N + r"0?\.91[67]", "σ = 0.9165")]),
  (3, "Is f(x) = x/10 for x = 1, 2, 3, 4 a valid probability function? Explain.", "Yes. f(1) = .1, f(2) = .2, f(3) = .3, f(4) = .4: every value is ≥ 0 and they sum to 1.", "是：每個 f(x) ≥ 0，且 .1 + .2 + .3 + .4 = 1。", [(1, r"\byes\b|valid|是|有效|可以", "yes"), (1, r"≥ ?0|>= ?0|non-?negative|nonnegative|不為負|大於等於 ?0|非負", "f(x) ≥ 0"), (1, r"sum|total|= ?1\b|總和|加起來", "sum = 1")]),
 ]),
 ("Binomial Distribution (14 pts)", "<p>30% of the customers who enter a store make a purchase. Ten customers enter, and their decisions are independent. Let x = the number who make a purchase.</p>", [
  (3, "Explain why x has a binomial distribution.", "There are n = 10 identical trials, each with two outcomes (buy or not), the probability of success p = 0.3 is the same on every trial, and the trials are independent.", "n = 10 次相同試驗、每次兩種結果、p = 0.3 不變、彼此獨立，所以是二項分配。", [(0.75, r"10|identical|相同", "n identical trials"), (0.75, r"two outcomes|success|兩種|成功", "two outcomes"), (0.75, r"0?\.3|same|constant|不變|相同", "p constant"), (0.75, r"independ|獨立", "independent")]),
  (4, "Compute P(x = 2).", "f(2) = C(10, 2)(0.3)²(0.7)⁸ = 45 × 0.09 × 0.05765 = 0.2335.", "f(2) = 45 × 0.09 × 0.05765 = 0.2335。", [(1, r"\b45\b|C\(10, ?2\)", "C(10, 2) = 45"), (3, N + r"0?\.233|0?\.2335", "0.2335")]),
  (3, "Compute the probability that at least one customer makes a purchase.", "P(x ≥ 1) = 1 − P(x = 0) = 1 − (0.7)¹⁰ = 1 − 0.0282 = 0.9718.", "至少一人：1 − 0.7¹⁰ = 1 − 0.0282 = 0.9718。", [(1, r"1 ?[-−] ?|complement|補|0?\.028", "1 − P(0)"), (2, N + r"0?\.971[78]?|0?\.972", "0.9718")]),
  (4, "Compute the expected value, the variance and the standard deviation of x.", "E(x) = np = 10(0.3) = 3; Var(x) = np(1 − p) = 10(0.3)(0.7) = 2.1; σ = √2.1 = 1.449.", "E(x) = 3、Var(x) = 2.1、σ = 1.449。", [(1, r"\b3\b", "E = 3"), (1.5, N + r"2\.1(?!\d)", "Var = 2.1"), (1.5, N + r"1\.449|1\.45", "σ = 1.449")]),
 ]),
 ("Poisson Distribution (12 pts)", "<p>Calls arrive at a help desk at an average rate of 4 per hour, following a Poisson distribution.</p>", [
  (4, "What is the probability of exactly 2 calls in one hour?", "μ = 4: f(2) = 4² e⁻⁴ / 2! = 16(0.0183)/2 = 0.1465.", "μ = 4：f(2) = 16 × 0.0183 / 2 = 0.1465。", [(1, r"μ ?= ?4|mu ?= ?4|\b16\b", "μ = 4"), (3, N + r"0?\.146|0?\.1465", "0.1465")]),
  (4, "What is the probability of no calls in a 30-minute period?", "Rescale: μ = 4/2 = 2 per 30 minutes. f(0) = 2⁰ e⁻² / 0! = e⁻² = 0.1353.", "先換區間：30 分鐘 μ = 2。f(0) = e⁻² = 0.1353。", [(1.5, r"μ ?= ?2|mu ?= ?2|e\^?\(?[-−]2|e⁻²", "μ = 2 for 30 minutes"), (2.5, N + r"0?\.135", "0.1353")]),
  (4, "Give the mean, the variance and the standard deviation of the number of calls in 30 minutes.", "For a Poisson distribution the mean equals the variance: mean = 2, variance = 2, σ = √2 = 1.414.", "卜瓦松平均數＝變異數＝2，σ = 1.414。", [(1, r"mean|平均", "mean"), (1.5, r"variance ?= ?2|變異數 ?=? ?2|\b2\b", "variance = 2"), (1.5, N + r"1\.41", "σ = 1.414")]),
 ]),
 ("Hypergeometric Distribution (12 pts)", "<p>A box holds 10 parts, 3 of which are defective. An inspector selects 4 parts at random without replacement. Let x = the number of defective parts selected.</p>", [
  (4, "Compute P(x = 1).", "N = 10, r = 3, n = 4: f(1) = C(3, 1)C(7, 3)/C(10, 4) = 3 × 35 / 210 = 0.5.", "f(1) = 3 × 35 / 210 = 0.5。", [(1, r"\b210\b", "C(10, 4) = 210"), (1, r"\b35\b", "C(7, 3) = 35"), (2, N + r"0?\.5(?!\d)|1/2", "0.5")]),
  (3, "Compute P(x = 0).", "f(0) = C(3, 0)C(7, 4)/C(10, 4) = 1 × 35 / 210 = 0.1667.", "f(0) = 35 / 210 = 0.1667。", [(3, N + r"0?\.1667?|1/6|0?\.167", "0.1667")]),
  (5, "Compute E(x) and Var(x). Why is this not a binomial distribution?", "E(x) = n(r/N) = 4(0.3) = 1.2; Var(x) = n(r/N)(1 − r/N)(N − n)/(N − 1) = 4(0.3)(0.7)(6/9) = 0.56. Sampling is without replacement from a small population, so the trials are not independent and p changes from trial to trial.", "E(x) = 1.2；Var(x) = 4(0.3)(0.7)(6/9) = 0.56。抽出不放回、母體小，試驗不獨立、p 會改變，所以不是二項。", [(1.5, N + r"1\.2(?!\d)", "E = 1.2"), (2, N + r"0?\.56(?!\d)", "Var = 0.56"), (1.5, r"without replacement|not independent|不放回|不獨立|changes|改變", "without replacement / not independent")]),
 ]),
],
"ch6": [
 ("Uniform Distribution (12 pts)", "<p>The flight time between two cities is uniformly distributed between 120 and 140 minutes.</p>", [
  (3, "Give the probability density function of the flight time x.", "f(x) = 1/(140 − 120) = 1/20 = 0.05 for 120 ≤ x ≤ 140, and 0 elsewhere.", "f(x) = 1/20 = 0.05（120 ≤ x ≤ 140），其他為 0。", [(2, N + r"0?\.05(?!\d)|1/20", "f(x) = 1/20"), (1, r"120[^\n]{0,20}140", "120 ≤ x ≤ 140")]),
  (3, "What is the probability that the flight takes no more than 125 minutes?", "P(x ≤ 125) = (125 − 120)(0.05) = 0.25.", "P(x ≤ 125) = 5 × 0.05 = 0.25。", [(3, N + r"0?\.25(?!\d)", "0.25")]),
  (3, "What is the probability that the flight takes between 128 and 136 minutes?", "P(128 ≤ x ≤ 136) = (136 − 128)(0.05) = 8 × 0.05 = 0.40.", "P = 8 × 0.05 = 0.40。", [(3, N + r"0?\.40?(?!\d)", "0.40")]),
  (3, "Compute the expected flight time and its variance.", "E(x) = (120 + 140)/2 = 130 minutes; Var(x) = (140 − 120)²/12 = 400/12 = 33.33.", "E(x) = 130 分鐘；Var(x) = 400/12 = 33.33。", [(1.5, r"\b130\b", "E = 130"), (1.5, N + r"33\.3", "Var = 33.33")]),
 ]),
 ("Normal Distribution (20 pts)", "<p>Exam scores are normally distributed with μ = 70 and σ = 8.</p>", [
  (2, "What is P(x &gt; 70)?", "0.5, because the normal curve is symmetric and half of the area lies to the right of the mean.", "0.5：常態曲線對稱，平均數右邊占一半面積。", [(2, N + r"0?\.5(?!\d)|50 ?%|half|一半", "0.5")]),
  (4, "What is the probability that a score is below 82?", "z = (82 − 70)/8 = 1.5; P(x &lt; 82) = P(z &lt; 1.5) = 0.9332.", "z = 1.5，查表 0.9332。", [(1.5, N + r"1\.5(?!\d)", "z = 1.5"), (2.5, N + r"0?\.9332", "0.9332")]),
  (4, "What is the probability that a score is between 62 and 82?", "z = (62 − 70)/8 = −1 and z = 1.5: P = 0.9332 − 0.1587 = 0.7745.", "z = −1 與 1.5：0.9332 − 0.1587 = 0.7745。", [(1, r"[-−] ?1(?![\d.])|0?\.1587", "z = −1 (0.1587)"), (3, N + r"0?\.774", "0.7745")]),
  (4, "Using the empirical rule, what percentage of scores lie between 54 and 86?", "54 and 86 are μ ± 2σ (70 ± 16), so about 95.44% of the scores.", "54 到 86 是 μ ± 2σ，所以約 95.44%（約 95%）。", [(1.5, r"2 ?σ|2 ?sigma|two standard|兩個標準差|± ?2|±16", "μ ± 2σ"), (2.5, r"95(\.4)?", "95.44%")]),
  (6, "What score is needed to be in the top 10% of the class?", "The right tail is 0.10, so find 0.90 inside the table: z ≈ 1.28. x = μ + zσ = 70 + 1.28 × 8 = 80.24, so a score of about 80.24 or more.", "右尾 0.10 → 表內找 0.90，z ≈ 1.28；x = 70 + 1.28 × 8 = 80.24。", [(1, r"0?\.90?\b|0?\.8997|0?\.9015", "look up 0.90"), (2, N + r"1\.28", "z = 1.28"), (3, N + r"80\.2", "x = 80.24")]),
 ]),
 ("Exponential Distribution (12 pts)", "<p>The service time at a bank teller is exponentially distributed with a mean of 4 minutes.</p>", [
  (3, "Write the probability density function of the service time x.", "f(x) = (1/4) e^(−x/4) for x ≥ 0.", "f(x) = (1/4)e^(−x/4)，x ≥ 0。", [(1.5, r"1/4|0?\.25", "1/μ = 1/4"), (1.5, r"e\^?\(?[-−] ?x ?/ ?4|e[-−]x/4|x/4", "e^(−x/4)")]),
  (3, "What is the probability that a customer is served within 2 minutes?", "P(x ≤ 2) = 1 − e^(−2/4) = 1 − 0.6065 = 0.3935.", "P(x ≤ 2) = 1 − e^(−0.5) = 0.3935。", [(3, N + r"0?\.393", "0.3935")]),
  (3, "What is the probability that the service takes more than 6 minutes?", "P(x &gt; 6) = e^(−6/4) = e^(−1.5) = 0.2231.", "P(x > 6) = e^(−1.5) = 0.2231。", [(3, N + r"0?\.223", "0.2231")]),
  (3, "What is the standard deviation of the service time? On average, how many customers per hour can the teller serve, and which distribution describes that number?", "σ = μ = 4 minutes. On average 60/4 = 15 customers per hour; the number served per hour follows a Poisson distribution.", "σ = μ = 4 分鐘；平均每小時 60/4 = 15 人，人數服從卜瓦松分配。", [(1, r"σ ?= ?4|\b4\b", "σ = 4"), (1, r"\b15\b", "15 per hour"), (1, r"poisson|卜瓦松", "Poisson")]),
 ]),
 ("Standard Normal Table (6 pts)", "<p>z is a standard normal random variable.</p>", [
  (3, "Compute P(z ≥ −0.5).", "P(z ≥ −0.5) = 1 − P(z &lt; −0.5) = 1 − 0.3085 = 0.6915 (or, by symmetry, P(z ≤ 0.5) = 0.6915).", "1 − 0.3085 = 0.6915（或用對稱 P(z ≤ 0.5)）。", [(3, N + r"0?\.6915", "0.6915")]),
  (3, "Find the z value that cuts off an area of 0.025 in the upper tail.", "Look up 1 − 0.025 = 0.975 inside the table: z = 1.96.", "表內找 0.975：z = 1.96。", [(1, r"0?\.975", "look up 0.975"), (2, N + r"1\.96", "z = 1.96")]),
 ]),
],
"ch7": [
 ("Point Estimation (10 pts)", "<p>A simple random sample of 5 accounts has these balances (in $100s): 94, 100, 85, 94, 92. In a separate sample of 40 customers, 14 said they would buy a new product.</p>", [
  (3, "Compute the point estimate of the population mean balance.", "x̄ = Σx/n = (94 + 100 + 85 + 94 + 92)/5 = 465/5 = 93.", "x̄ = 465/5 = 93。", [(3, r"(?<![\d.])93(?!\d)", "x̄ = 93")]),
  (4, "Compute the point estimate of the population standard deviation.", "s = √[Σ(x − x̄)²/(n − 1)]: deviations 1, 7, −8, 1, −1; squares sum to 1 + 49 + 64 + 1 + 1 = 116; s² = 116/4 = 29; s = √29 = 5.385.", "Σ(x − x̄)² = 116，s² = 116/4 = 29，s = 5.385（除以 n − 1）。", [(1, r"\b116\b|\b29\b", "s² = 116/4 = 29"), (3, N + r"5\.38", "s = 5.385")]),
  (3, "Give the point estimate of the proportion of all customers who would buy, and name the parameter it estimates.", "p̄ = x/n = 14/40 = 0.35, the point estimate of the population proportion p.", "p̄ = 14/40 = 0.35，估計母體比例 p。", [(2, N + r"0?\.35(?!\d)", "p̄ = 0.35"), (1, r"proportion|\bp\b|比例", "population proportion p")]),
 ]),
 ("Standard Error and the Correction Factor (10 pts)", "<p>A population of N = 2000 has standard deviation σ = 10.</p>", [
  (5, "Compute the standard error of the mean for n = 50. Is the finite population correction factor needed?", "n/N = 50/2000 = .025 ≤ .05, so no correction is needed: σx̄ = σ/√n = 10/√50 = 1.414.", "n/N = .025 ≤ .05，不用校正：σx̄ = 10/√50 = 1.414。", [(1.5, N + r"0?\.025|≤ ?0?\.05|<= ?0?\.05|not needed|不需|不用", "n/N = .025 ≤ .05"), (3.5, N + r"1\.41", "σx̄ = 1.414")]),
  (5, "Compute the standard error of the mean for n = 500.", "n/N = 500/2000 = .25 &gt; .05, so use the correction: σx̄ = √[(2000 − 500)/(2000 − 1)] × 10/√500 = .8663 × .4472 = .3874.", "n/N = .25 &gt; .05，要校正：√(1500/1999) × 10/√500 = .8663 × .4472 = .3874。", [(1.5, N + r"0?\.866|1500 ?/ ?1999|0?\.25(?!\d)", "correction factor .8663"), (3.5, N + r"0?\.387", "σx̄ = .3874")]),
 ]),
 ("Sampling Distribution of x̄ (16 pts)", "<p>A population has mean μ = 200 and standard deviation σ = 50. A simple random sample of n = 100 is taken (treat the population as infinite).</p>", [
  (4, "Give E(x̄) and σx̄, and explain why x̄ is approximately normal.", "E(x̄) = μ = 200; σx̄ = σ/√n = 50/√100 = 5. By the central limit theorem, with n = 100 ≥ 30 the sampling distribution of x̄ is approximately normal.", "E(x̄) = 200，σx̄ = 50/10 = 5；n = 100 ≥ 30，依中央極限定理近似常態。", [(1, r"\b200\b", "E(x̄) = 200"), (1.5, r"σx̄ ?= ?5\b|= ?5(?![\d.])|\b5\b", "σx̄ = 5"), (1.5, r"central limit|中央極限|CLT|≥ ?30|>= ?30", "central limit theorem")]),
  (4, "What is the probability that x̄ is within ±5 of μ?", "z = 5/5 = 1: P(195 ≤ x̄ ≤ 205) = .8413 − .1587 = .6826.", "z = ±1：.8413 − .1587 = .6826。", [(1, r"z ?= ?1\b|±1|0?\.8413", "z = ±1"), (3, N + r"0?\.682", ".6826")]),
  (4, "What is the probability that x̄ is 210 or more?", "z = (210 − 200)/5 = 2: P(x̄ ≥ 210) = 1 − .9772 = .0228.", "z = 2：1 − .9772 = .0228。", [(1, r"z ?= ?2\b|0?\.9772", "z = 2"), (3, N + r"0?\.0228", ".0228")]),
  (4, "If the sample size is increased to 400, what is the probability that x̄ is within ±5 of μ? Explain the change.", "σx̄ = 50/√400 = 2.5, z = 5/2.5 = 2: P = .9772 − .0228 = .9544. A larger n gives a smaller standard error, so x̄ is more likely to be close to μ.", "σx̄ = 2.5，z = ±2：.9772 − .0228 = .9544。n 變大，標準誤變小，x̄ 更可能接近 μ。", [(1, N + r"2\.5(?!\d)", "σx̄ = 2.5"), (2, N + r"0?\.954", ".9544"), (1, r"smaller|decreas|變小|減少", "smaller standard error")]),
 ]),
 ("Sampling Distribution of p̄ (14 pts)", "<p>40% of a large population of voters support a proposal (p = .40). A simple random sample of n = 200 voters is taken.</p>", [
  (4, "Give E(p̄) and σp̄, and check that the normal approximation can be used.", "E(p̄) = p = .40; σp̄ = √[p(1 − p)/n] = √(.40 × .60/200) = √.0012 = .0346. np = 80 ≥ 5 and n(1 − p) = 120 ≥ 5, so p̄ is approximately normal.", "E(p̄) = .40；σp̄ = √(.4 × .6/200) = .0346；np = 80、n(1 − p) = 120 都 ≥ 5，可用常態近似。", [(1, N + r"0?\.40?(?!\d)", "E(p̄) = .40"), (2, N + r"0?\.034[56]|0?\.035", "σp̄ = .0346"), (1, r"\b80\b|\b120\b", "np = 80, n(1 − p) = 120")]),
  (5, "What is the probability that p̄ is within ±.03 of p?", "z = .03/.0346 = .87: P(.37 ≤ p̄ ≤ .43) = .8078 − .1922 = .6156.", "z = ±.87：.8078 − .1922 = .6156。", [(1.5, N + r"0?\.87(?!\d)|0?\.8078", "z = .87"), (3.5, N + r"0?\.615|0?\.616", ".6156")]),
  (5, "What is the probability that p̄ is .45 or more?", "z = (.45 − .40)/.0346 = 1.44: P(p̄ ≥ .45) = 1 − .9251 = .0749.", "z = 1.44：1 − .9251 = .0749。", [(1.5, N + r"1\.44|0?\.9251", "z = 1.44"), (3.5, N + r"0?\.07[45]", ".0749")]),
 ]),
],
}

KEYS_MORE = {}
def plain(s): return html.unescape(re.sub(r"<[^>]+>", "", s))
def chw(ch):
    key = ch + "w"
    total = sum(q[0] for t, d, qs in W[ch] for q in qs)
    out = ['<div class="exam chw noshuf" data-exam="%s">' % key, "<h2>Problems (%d pts)</h2>" % total,
           '<div class="examtools"><span class="score"></span><span class="timer" hidden></span><button class="btn tbtn" type="button" hidden>Start timer</button><button class="btn primary gradeall" type="button">Grade all</button><button class="btn reset" type="button">Clear answer</button><span class="gmsg"></span></div><p class="box tip nogradenote">Grading is done by AI against the reference answer, so it needs a connection to the grading server. The score is only a reference; always open the reference answer to compare.</p>']
    for qi, (title, data, qs) in enumerate(W[ch], 1):
        out.append("<h3>Question %d　%s</h3>" % (qi, title))
        out.append(data)
        for j, (pts, q, en, zhs, keys) in enumerate(qs, 1):
            qid = "%s-%d-%d" % (key, qi, j)
            out.append('<div class="exq" id="%s" data-pts="%g"><div class="qtext"><p class="q"><span class="pts">%d-%d</span>%s (%g points)</p></div><label class="small" for="%s-a">Your answer</label><textarea id="%s-a" rows="4" placeholder="Write your answer here (English or Chinese is fine)"></textarea><div class="gradebar"><button class="btn grade" type="button">Grade this question</button><span class="gstat"></span></div><div class="gres" hidden></div><details class="qa"><summary>Show reference answer</summary><div class="inner">' % (qid, pts, qi, j, q, pts, qid, qid))
            out.append('<div class="box en"><span class="lbl">ENGLISH ANSWER</span>%s<div class="zhtr"><span>中文</span>%s</div></div>' % (en, zhs))
            out.append("</div></details></div>")
            tw = sum(k[0] for k in keys)
            KEYS_MORE[qid] = [{"w": round(k[0] * pts / tw, 4), "re": k[1], "k": plain(k[2])} for k in keys]
    out.append("</div>")
    return "\n".join(out)

# ---------- last year's final assignment (hw tab): (title, chapter, data html, [(question, english answer, chinese answer, keys)]) ----------
HW_PTS = 2.5
HW = [
 ("Repair Times", "Ch5", "<p>A service engineer is responsible for maintaining vending machines in the Dallas area. For each service call, the repair time can be 1, 2, 3, or 5 hours, and each of these repair times occurs with approximately equal frequency.</p>", [
  ("Verify that this probability distribution satisfies the conditions of a discrete probability function.", "Each value has f(x) = 1/4 = .25: f(1) = f(2) = f(3) = f(5) = .25. (1) f(x) ≥ 0 for every x; (2) Σf(x) = .25 + .25 + .25 + .25 = 1. Both required conditions hold, so it is a valid discrete probability function.", "四個值機率相同，各 .25。f(x) ≥ 0，且總和 = 1，兩個條件都成立。", [(1, r"0?\.25|1/4", "f(x) = .25"), (1, r"≥ ?0|>= ?0|non-?negative|nonnegative|不為負|非負|大於等於 ?0", "f(x) ≥ 0"), (1, r"sum|total|= ?1\b|總和|加起來", "Σf(x) = 1")]),
  ("What is the probability that a service call will take exactly 3 hours?", "P(x = 3) = f(3) = .25.", "P(x = 3) = .25。", [(1, r"0?\.25|1/4|25 ?%", ".25")]),
  ("Suppose a new service call comes in at 2:00 p.m., and the engineer’s shift ends at 5:00 p.m. What is the probability that the engineer will have to work overtime?", "From 2:00 to 5:00 p.m. there are 3 hours, so overtime happens only if the repair takes more than 3 hours: P(x &gt; 3) = P(x = 5) = .25.", "2 點到 5 點有 3 小時，超過 3 小時才加班：P(x &gt; 3) = P(x = 5) = .25。", [(0.5, r"x ?(&gt;|>) ?3|more than 3|x ?= ?5|超過 ?3", "x > 3, i.e. x = 5"), (1, r"0?\.25|1/4|25 ?%", ".25")]),
 ]),
 ("XYZ Company Profit", "Ch5", "<p>The table below shows a partial probability distribution for the projected first-year profit at XYZ Company (x represents profit in thousands of dollars; negative values indicate losses).</p><table><tr><th>x</th><td>−80</td><td>0</td><td>40</td><td>80</td><td>120</td></tr><tr><th>f(x)</th><td>.15</td><td>.25</td><td>.20</td><td>.30</td><td>?</td></tr></table>", [
  ("Determine the missing probability value for f(120).", "f(120) = 1 − (.15 + .25 + .20 + .30) = 1 − .90 = .10, because the probabilities must sum to 1.", "f(120) = 1 − .90 = .10。", [(2, r"(?<![\d.])0?\.10?(?!\d)", "f(120) = .10"), (0.5, r"sum|1 ?[-−]|總和|= ?1\b", "sum to 1")]),
  ("What is the probability that XYZ Company will be profitable in its first year?", "Profitable means x &gt; 0 (x = 0 is no profit): P(x &gt; 0) = f(40) + f(80) + f(120) = .20 + .30 + .10 = .60.", "獲利是 x &gt; 0（x = 0 不算獲利）：.20 + .30 + .10 = .60。", [(2.5, r"(?<![\d.])0?\.60?(?!\d)|60 ?%", ".60")]),
 ]),
 ("Power Outages", "Ch5", "<p>The table below summarizes data on the number of power outages lasting 5 hours or more in owner-occupied homes over the past 3 months. Round your answers to three decimal places.</p><table><tr><th>Number of outages</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4 or more</td></tr><tr><th>Frequency</th><td>460</td><td>950</td><td>310</td><td>140</td><td>140</td></tr></table>", [
  ("Define a random variable x = number of times that owner-occupied units had a power outage lasting 5 hours or more in the past 3 months and develop a probability distribution for the random variable.", "Total = 460 + 950 + 310 + 140 + 140 = 2000 homes. Relative frequencies: f(0) = 460/2000 = .230, f(1) = .475, f(2) = .155, f(3) = .070, f(4) = .070 (x = 4 stands for “4 or more”). Every f(x) ≥ 0 and they sum to 1.", "總數 2000；f(0) = .230、f(1) = .475、f(2) = .155、f(3) = .070、f(4) = .070（4 代表 4 次以上）。", [(0.5, r"\b2000\b|2,000", "total 2000"), (0.5, r"0?\.230?\b", "f(0) = .230"), (0.5, r"0?\.475", "f(1) = .475"), (0.5, r"0?\.155", "f(2) = .155"), (0.5, r"0?\.070?\b", "f(3) = f(4) = .070")]),
  ("Compute the expected value of x.", "E(x) = Σx f(x) = 0(.230) + 1(.475) + 2(.155) + 3(.070) + 4(.070) = 0 + .475 + .310 + .210 + .280 = 1.275.", "E(x) = .475 + .310 + .210 + .280 = 1.275。", [(2.5, r"1\.275|1\.28", "E(x) = 1.275")]),
  ("Compute the variance of x.", "Var(x) = Σ(x − μ)² f(x) = (−1.275)²(.230) + (−.275)²(.475) + (.725)²(.155) + (1.725)²(.070) + (2.725)²(.070) = .374 + .036 + .081 + .208 + .520 = 1.219 (check: E(x²) − μ² = 2.845 − 1.626 = 1.219).", "Var(x) = 1.219（或 E(x²) − μ² = 2.845 − 1.6256）。", [(2.5, r"1\.219|1\.22(?!\d)", "Var(x) = 1.219")]),
 ]),
 ("Bachelor’s Degrees", "Ch5", "<p>A 2024 national survey reported that 42% of adults aged 25–64 hold at least a bachelor’s degree. Suppose a random sample of 60 adults is selected.</p>", [
  ("What is the expected number of adults in the sample who hold a bachelor’s degree or higher?", "Binomial with n = 60, p = .42: E(x) = np = 60(.42) = 25.2 adults.", "二項分配：E(x) = np = 60 × .42 = 25.2 人。", [(0.5, r"np|binomial|二項", "binomial, np"), (2, r"25\.2", "25.2")]),
  ("What are the variance and standard deviation for the number of such adults? Round your answers to three decimal places.", "Var(x) = np(1 − p) = 60(.42)(.58) = 14.616; σ = √14.616 = 3.823.", "Var(x) = 60 × .42 × .58 = 14.616；σ = 3.823。", [(1.25, r"14\.616|14\.62", "Var = 14.616"), (1.25, r"3\.823|3\.82(?!\d)", "σ = 3.823")]),
 ]),
 ("Hotline Calls", "Ch5", "<p>Calls arrive randomly and independently at a customer service hotline, with an average rate of four calls per minute. Round your answers to four decimal places.</p>", [
  ("What is the probability that exactly four calls arrive in a one-minute interval?", "Poisson with μ = 4: f(4) = 4⁴e⁻⁴/4! = 256(.018316)/24 = .1954.", "卜瓦松 μ = 4：f(4) = 256 × .018316 / 24 = .1954。", [(0.5, r"poisson|卜瓦松|e\^?\(?[-−]4|e⁻⁴|μ ?= ?4", "Poisson, μ = 4"), (2, r"0?\.195[34]", ".1954")]),
  ("What is the probability that at least four calls arrive in a one-minute interval?", "P(x ≥ 4) = 1 − [f(0) + f(1) + f(2) + f(3)], with f(0) = e⁻⁴ = .0183, f(1) = 4e⁻⁴ = .0733, f(2) = 4²e⁻⁴/2! = .1465, f(3) = 4³e⁻⁴/3! = .1954 (the same as f(4), since 4/4 = 1). P(x ≥ 4) = 1 − .4335 = .5665.", "P(x ≥ 4) = 1 − P(x ≤ 3) = 1 − (.0183 + .0733 + .1465 + .1954) = .5665。", [(0.5, r"1 ?[-−]|complement|補", "1 − P(x ≤ 3)"), (2, r"0?\.566[45]", ".5665")]),
 ]),
 ("Kings in a Five-Card Hand", "Ch5", "<p>A standard 52-card deck contains four kings. If a player draws five cards, determine the probability of obtaining each of the following outcomes. Round your answers to four decimal places.</p>", [
  ("A pair of kings", "Hypergeometric with N = 52, r = 4, n = 5; C(52, 5) = 2,598,960. A pair = exactly 2 kings: f(2) = C(4, 2)C(48, 3)/C(52, 5) = 6(17,296)/2,598,960 = .0399.", "超幾何 N = 52、r = 4、n = 5。恰 2 張 K：6 × 17,296 / 2,598,960 = .0399。", [(0.5, r"2,?598,?960|hypergeometric|超幾何", "hypergeometric, C(52, 5)"), (2, r"0?\.0399", ".0399")]),
  ("Exactly one king", "f(1) = C(4, 1)C(48, 4)/C(52, 5) = 4(194,580)/2,598,960 = .2995.", "f(1) = 4 × 194,580 / 2,598,960 = .2995。", [(2.5, r"0?\.299[45]", ".2995")]),
  ("No kings", "f(0) = C(4, 0)C(48, 5)/C(52, 5) = 1,712,304/2,598,960 = .6588.", "f(0) = 1,712,304 / 2,598,960 = .6588。", [(2.5, r"0?\.6588", ".6588")]),
  ("At least one king", "P(x ≥ 1) = 1 − f(0) = 1 − .6588 = .3412.", "1 − f(0) = 1 − .6588 = .3412。", [(0.5, r"1 ?[-−]|complement|補", "1 − f(0)"), (2, r"0?\.341[12]", ".3412")]),
 ]),
 ("Bus Travel Time", "Ch6", "<p>A bus company advertises a scheduled travel time of 1 hour 30 minutes. In reality, the actual travel time is uniformly distributed between 1 hour 25 minutes and 1 hour 45 minutes.</p>", [
  ("What is the probability that the bus arrives within 5 minutes of the scheduled time?", "In minutes, x is uniform from 85 to 105: f(x) = 1/20 = .05. Within 5 minutes of 90 means 85 ≤ x ≤ 95 (x cannot be below 85): P = (95 − 85)(.05) = .50.", "以分鐘計，x 在 85 到 105 均勻，f(x) = 1/20。90 ± 5 → 85 ≤ x ≤ 95：10 × .05 = .50。", [(0.5, r"1/20|0?\.05(?!\d)", "f(x) = 1/20"), (2, r"(?<![\d.])0?\.50?(?!\d)|50 ?%", ".50")]),
  ("What is the probability that the bus is more than 10 minutes late?", "More than 10 minutes late means x &gt; 100: P(100 &lt; x ≤ 105) = (105 − 100)(.05) = .25.", "晚超過 10 分鐘 → x &gt; 100：5 × .05 = .25。", [(0.5, r"\b100\b", "x > 100"), (2, r"0?\.25|25 ?%", ".25")]),
  ("What is the expected travel time?", "E(x) = (85 + 105)/2 = 95 minutes = 1 hour 35 minutes.", "E(x) = (85 + 105)/2 = 95 分鐘 = 1 小時 35 分。", [(2.5, r"\b95\b|1 ?h(ou)?r?s? ?35|1 小時 ?35", "95 minutes")]),
 ]),
 ("Household Income", "Ch6", "<p>In 2022, the annual household income in Washington State had a median of $78,500, a standard deviation of $29,200, and was approximately normally distributed. Round your answers to four decimal places.</p>", [
  ("What is the probability that a household earns $100,000 or more?", "For a normal distribution the median equals the mean, so μ = 78,500, σ = 29,200. z = (100,000 − 78,500)/29,200 = .74; P(x ≥ 100,000) = 1 − .7704 = .2296.", "常態分配中位數＝平均數。z = 21,500/29,200 = .74；1 − .7704 = .2296。", [(0.5, r"(?<![\d.])0?\.74(?!\d)|0?\.7704", "z = .74"), (2, r"0?\.2296", ".2296")]),
  ("What is the probability that a household earns between $60,000 and $85,000?", "z = (60,000 − 78,500)/29,200 = −.63 and z = (85,000 − 78,500)/29,200 = .22: P = .5871 − .2643 = .3228.", "z = −.63 與 .22：.5871 − .2643 = .3228。", [(0.5, r"0?\.5871|0?\.2643", "table values .5871 and .2643"), (2, r"0?\.3228", ".3228")]),
  ("What is the income level corresponding to the 90th percentile?", "Look up .90 inside the table: z = 1.28. x = μ + zσ = 78,500 + 1.28(29,200) = $115,876.", "表內找 .90：z = 1.28；x = 78,500 + 1.28 × 29,200 = 115,876。", [(0.5, r"1\.28", "z = 1.28"), (2, r"115,?8[0-9]{2}|115,?9[0-2][0-9]|115\.9|115\.8", "$115,876")]),
 ]),
 ("Multiple-Choice Examination", "Ch5–6", "<p>Consider a multiple-choice examination with 50 questions. Each question has four possible answers. Assume that a student who has done the homework and attended lectures has probability .75 of answering any question correctly.</p>", [
  ("A student must answer 43 or more questions correctly to obtain a grade of A. What percentage of the students who have done their homework and attended lectures will obtain a grade of A on this multiple-choice examination?", "x is binomial with n = 50, p = .75; np = 37.5 ≥ 5 and n(1 − p) = 12.5 ≥ 5, so use the normal approximation with μ = np = 37.5 and σ = √[np(1 − p)] = √9.375 = 3.0619. With the continuity correction (textbook method), P(x ≥ 43) ≈ P(x ≥ 42.5): z = (42.5 − 37.5)/3.0619 = 1.63, P = 1 − .9484 = .0516, about 5.16%. (Without the correction: z = (43 − 37.5)/3.0619 = 1.80, P = .0359.)", "二項 n = 50、p = .75，用常態近似：μ = 37.5、σ = 3.0619。課本做法加連續性校正：P(x ≥ 42.5)，z = 1.63，約 5.16%。（不加校正：z = 1.80，3.59%。）", [(1, r"37\.5|3\.06", "μ = 37.5, σ = 3.0619"), (1.5, r"0?\.0516|5\.16|0?\.0359|3\.59", "≈ 5.16% (3.59% without correction)")]),
  ("A student who answers 35 to 39 questions correctly will receive a grade of C. What percentage of students who have done their homework and attended lectures will obtain a grade of C on this multiple-choice examination?", "With the continuity correction, P(35 ≤ x ≤ 39) ≈ P(34.5 ≤ x ≤ 39.5): z = (34.5 − 37.5)/3.0619 = −.98 and z = (39.5 − 37.5)/3.0619 = .65; P = .7422 − .1635 = .5787, about 57.87%. (Without the correction: z = −.82 and .49, P = .6879 − .2061 = .4818.)", "加連續性校正：34.5 到 39.5，z = −.98 與 .65，.7422 − .1635 = .5787，約 57.87%。（不加校正：48.18%。）", [(0.5, r"34\.5|39\.5|0?\.98|0?\.65|0?\.82|0?\.49", "z values"), (2, r"0?\.5787|57\.87|0?\.4818|48\.18", "≈ 57.87% (48.18% without correction)")]),
  ("Assume that a student has not attended class and has not done the homework for the course. Furthermore, assume that the student will simply guess at the answer to each question. What is the probability that this student will answer 30 or more questions correctly and pass the examination?", "Guessing gives p = 1/4 = .25: μ = 50(.25) = 12.5, σ = √[50(.25)(.75)] = 3.0619. z = (29.5 − 12.5)/3.0619 = 5.55 (5.71 without the correction), far beyond the table, so P(x ≥ 30) ≈ 0 (.0000). The student essentially cannot pass by guessing.", "亂猜 p = .25：μ = 12.5、σ = 3.0619，z = (29.5 − 12.5)/3.0619 = 5.55，遠超出表格，機率約 0。", [(1, r"12\.5|0?\.25", "p = .25, μ = 12.5"), (1.5, r"(?<![\d.])0(\.0+)?(?![\d.])|(?<![\d.])\.0000|≈ ?0|約 ?0|almost (zero|0)|essentially|virtually|接近 ?0|幾乎|5\.55|5\.71", "≈ 0")]),
 ]),
 ("Kroger Waiting Times", "Ch6", "<p>Kroger reduced the average customer waiting time to 26 seconds.</p>", [
  ("Assume that Kroger waiting times are exponentially distributed. Show the probability density function of waiting time at Kroger.", "f(x) = (1/μ)e^(−x/μ) = (1/26)e^(−x/26) for x ≥ 0 (x in seconds).", "f(x) = (1/26)e^(−x/26)，x ≥ 0（秒）。", [(1.25, r"1/26", "1/26"), (1.25, r"x ?/ ?26", "e^(−x/26)")]),
  ("What is the probability that a customer will have to wait between 15 and 30 seconds?", "P(15 ≤ x ≤ 30) = P(x ≤ 30) − P(x ≤ 15) = (1 − e^(−30/26)) − (1 − e^(−15/26)) = e^(−15/26) − e^(−30/26) = .5616 − .3154 = .2462.", "e^(−15/26) − e^(−30/26) = .5616 − .3154 = .2462。", [(2.5, r"0?\.246", ".2462")]),
  ("What is the probability that a customer will have to wait more than 2 minutes?", "2 minutes = 120 seconds: P(x &gt; 120) = e^(−120/26) = e^(−4.615) = .0099.", "2 分鐘 = 120 秒：e^(−120/26) = .0099。", [(0.5, r"\b120\b", "120 seconds"), (2, r"0?\.0099|0?\.010(?!\d)", ".0099")]),
 ]),
 ("Coffee Ratings", "Ch7", "<p>A new coffee brand received the following quality ratings (out of 100) from professional tasters: 84, 92, 88, 79, 73, 94, 67, 81, 85, 90, 77, 89.</p>", [
  ("Provide a point estimate of the population mean rating.", "x̄ = Σx/n = 999/12 = 83.25.", "x̄ = 999/12 = 83.25。", [(2.5, r"83\.25|83\.3", "x̄ = 83.25")]),
  ("Provide a point estimate of the population standard deviation.", "s = √[Σ(x − x̄)²/(n − 1)] = √(728.25/11) = √66.2045 = 8.137.", "Σ(x − x̄)² = 728.25；s² = 728.25/11 = 66.2045；s = 8.137（除以 n − 1）。", [(0.5, r"728\.25|66\.20", "Σ(x − x̄)² = 728.25"), (2, r"8\.13[0-9]|8\.14(?!\d)", "s = 8.137")]),
 ]),
 ("Employee Ages", "Ch7", "<p>A company of 5,000 employees is being studied. A simple random sample of 50 employees is selected to estimate the mean age.</p>", [
  ("If the population standard deviation is 7.6 years, compute the standard error with and without the finite population correction factor.", "Without: σx̄ = σ/√n = 7.6/√50 = 1.0748. With: σx̄ = √[(N − n)/(N − 1)] (σ/√n) = √(4950/4999)(1.0748) = .9951(1.0748) = 1.0695.", "不校正：7.6/√50 = 1.0748；校正：√(4950/4999) × 1.0748 = 1.0695。", [(1.25, r"1\.07(48|5)", "1.0748"), (1.25, r"1\.069|1\.07(?!\d)", "1.0695")]),
  ("Should the finite population correction factor be used? Explain.", "No. n/N = 50/5000 = .01 ≤ .05, so the population can be treated as infinite; the correction factor (.9951) is so close to 1 that it barely changes the standard error.", "不用。n/N = .01 ≤ .05，可視為無限母體，校正因子 .9951 接近 1。", [(1, r"\bno\b|not (necessary|needed)|不(需|用)|不必", "no"), (1.5, r"0?\.01(?!\d)|≤ ?0?\.05|<= ?0?\.05|5 ?%", "n/N = .01 ≤ .05")]),
  ("What is the probability the sample mean is within ±1.5 years of the population mean?", "z = 1.5/1.0748 = 1.40: P = .9192 − .0808 = .8384.", "z = ±1.40：.9192 − .0808 = .8384。", [(0.5, r"1\.4(0|0?\b)|0?\.9192", "z = 1.40"), (2, r"0?\.838", ".8384")]),
 ]),
 ("Smokers in Canada", "Ch7", "<p>Health Canada reports that 13% of adults are smokers, and the government aims to reduce this rate to 10%. Based on a random sample of 300 adults:</p>", [
  ("Specify the sampling distribution of p̂, including its expected value and standard deviation.", "E(p̂) = p = .13; σp̂ = √[p(1 − p)/n] = √(.13 × .87/300) = .0194. np = 39 ≥ 5 and n(1 − p) = 261 ≥ 5, so the sampling distribution of p̂ is approximately normal.", "E(p̂) = .13；σ = √(.13 × .87/300) = .0194；np = 39、n(1 − p) = 261 都 ≥ 5，近似常態。", [(0.75, r"(?<![\d.])0?\.13(?!\d)", "E = .13"), (1, r"0?\.0194", "σ = .0194"), (0.75, r"normal|常態", "approximately normal")]),
  ("What is the probability that the sample proportion is within ±0.03 of the population proportion?", "z = .03/.0194 = 1.55: P = .9394 − .0606 = .8788.", "z = ±1.55：.9394 − .0606 = .8788。", [(0.5, r"1\.5[45]|0?\.9394", "z = 1.55"), (2, r"0?\.878|0?\.877", ".8788")]),
 ]),
 ("Survey Response Rate", "Ch7", "<p>A market research firm reports a 35% historical online survey response rate.</p>", [
  ("In a new study of 500 participants, what is the probability that at least 180 respondents complete the survey?", "180/500 = .36, so find P(p̂ ≥ .36). σp̂ = √(.35 × .65/500) = .0213 (np = 175, n(1 − p) = 325, normal). z = (.36 − .35)/.0213 = .47; P = 1 − .6808 = .3192.", "180/500 = .36；σ = .0213；z = .47；1 − .6808 = .3192。", [(0.5, r"(?<![\d.])0?\.36(?!\d)", "p̂ = .36"), (0.5, r"0?\.0213", "σ = .0213"), (1.5, r"0?\.319", ".3192")]),
 ]),
 ("Speeding Tickets", "Ch7", "<p>An insurance company finds that 18% of its clients have received at least one speeding ticket within the past five years.</p>", [
  ("Specify the sampling distribution of the sample proportion, p̂, for a sample size of n = 200.", "E(p̂) = .18; σp̂ = √(.18 × .82/200) = .0272; np = 36 ≥ 5 and n(1 − p) = 164 ≥ 5, so p̂ is approximately normal.", "E(p̂) = .18；σ = .0272；np = 36、n(1 − p) = 164，近似常態。", [(0.75, r"(?<![\d.])0?\.18(?!\d)", "E = .18"), (1, r"0?\.027[12]", "σ = .0272"), (0.75, r"normal|常態", "approximately normal")]),
  ("What is the probability that the sample proportion is within ±0.025 of the population proportion?", "z = .025/.0272 = .92: P = .8212 − .1788 = .6424.", "z = ±.92：.8212 − .1788 = .6424。", [(0.5, r"0?\.92(?!\d)|0?\.8212", "z = .92"), (2, r"0?\.642", ".6424")]),
 ]),
 ("Delayed Parcels", "Ch7", "<p>In 2023, 3.5% of parcels delivered by a major courier service were delayed. A random sample of 90,000 packages is inspected.</p>", [
  ("Describe the sampling distribution of the sample proportion of delayed parcels, p̂, and provide a rationale for your answer.", "E(p̂) = .035; σp̂ = √(.035 × .965/90,000) = .000613. The distribution is approximately normal because np = 3150 ≥ 5 and n(1 − p) = 86,850 ≥ 5.", "E(p̂) = .035；σ = .000613；np = 3150、n(1 − p) = 86,850 都 ≥ 5，所以近似常態。", [(0.5, r"0?\.035(?!\d)", "E = .035"), (1, r"0?\.00061", "σ = .000613"), (1, r"3,?150|86,?850", "np = 3150, n(1 − p) = 86,850")]),
  ("What is the probability that p̂ is within ±0.1% of the true population proportion?", "±0.1% = ±.001: z = .001/.000613 = 1.63; P = .9484 − .0516 = .8968.", "±0.1% = ±.001：z = 1.63；.9484 − .0516 = .8968。", [(0.5, r"1\.63|0?\.9484", "z = 1.63"), (2, r"0?\.896", ".8968")]),
 ]),
]

# ---------- this year's (2026) final assignment: parts are (points, question, english answer, chinese answer, keys) ----------
HW26 = [
 ("Service Calls", "Ch5", "<p>A technician provides maintenance for mailing machines at companies in the Phoenix area. Depending on the type of malfunction, the service call can take 1, 2, 3, or 4 hours. The different types of malfunctions occur at about the same frequency.</p>", [
  (4, "Show that your probability distribution satisfies the conditions required for a discrete probability function.", "x = 1, 2, 3, 4 hours, each with f(x) = 1/4 = .25. (1) f(x) ≥ 0 for every x; (2) Σf(x) = .25 + .25 + .25 + .25 = 1. Both required conditions hold, so it is a valid discrete probability function.", "x = 1、2、3、4 小時，機率各 .25。f(x) ≥ 0 且總和 = 1，兩個條件都成立。", [(1.5, r"0?\.25|1/4", "f(x) = .25"), (1.25, r"≥ ?0|>= ?0|non-?negative|nonnegative|不為負|非負|大於等於 ?0", "f(x) ≥ 0"), (1.25, r"sum|total|= ?1\b|總和|加起來", "Σf(x) = 1")]),
  (2, "What is the probability a service call will take three hours?", "P(x = 3) = f(3) = .25.", "P(x = 3) = .25。", [(1, r"0?\.25|1/4|25 ?%", ".25")]),
  (2, "A service call has just come in, but the type of malfunction is unknown. It is 3:00 p.m. and service technicians usually get off at 5:00 p.m. What is the probability the service technician will have to work overtime to fix the machine today?", "From 3:00 to 5:00 p.m. there are 2 hours, so overtime happens if the call takes more than 2 hours: P(x &gt; 2) = f(3) + f(4) = .25 + .25 = .50.", "3 點到 5 點只有 2 小時，超過 2 小時就要加班：P(x &gt; 2) = .25 + .25 = .50。", [(0.5, r"x ?(&gt;|>) ?2|more than 2|超過 ?2|x ?= ?3", "x > 2"), (1.5, r"(?<![\d.])0?\.50?(?!\d)|50 ?%|1/2", ".50")]),
 ]),
 ("Cups of Coffee", "Ch5", "<p>In Gallup’s Annual Consumption Habits Poll, telephone interviews were conducted for a random sample of 1014 adults aged 18 and over. One of the questions was, “How many cups of coffee, if any, do you drink on an average day?” Define a random variable x = number of cups of coffee consumed on an average day. Let x = 4 represent four or more cups.</p><table><tr><th>Number of cups per day</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4 or more</td></tr><tr><th>Number of responses</th><td>365</td><td>264</td><td>193</td><td>91</td><td>101</td></tr></table>", [
  (2, "Compute the expected value of x.", "Probability distribution (relative frequencies out of 1014): f(0) = .3600, f(1) = .2604, f(2) = .1903, f(3) = .0897, f(4) = .0996. E(x) = Σx f(x) = [0(365) + 1(264) + 2(193) + 3(91) + 4(101)]/1014 = 1327/1014 = 1.3087 cups.", "先算相對次數：f(0) = .3600、f(1) = .2604、f(2) = .1903、f(3) = .0897、f(4) = .0996。E(x) = 1327/1014 = 1.3087 杯。", [(0.5, r"1014|0?\.3600?|0?\.260", "f(x) = responses/1014"), (1.5, r"1\.30[89]|1\.31(?!\d)", "E(x) = 1.3087")]),
  (2, "Compute the variance of x.", "E(x²) = [1(264) + 4(193) + 9(91) + 16(101)]/1014 = 3471/1014 = 3.4231. Var(x) = E(x²) − μ² = 3.4231 − 1.3087² = 3.4231 − 1.7127 = 1.7104 (Σ(x − μ)² f(x) gives the same).", "E(x²) = 3471/1014 = 3.4231；Var(x) = 3.4231 − 1.3087² = 1.7104。", [(2, r"1\.710|1\.71(?!\d)", "Var(x) = 1.7104")]),
  (2, "Suppose we are only interested in adults who drink at least one cup of coffee on an average day. For this group, let y = the number of cups of coffee consumed on an average day. Compute the expected value of y.", "Drop the 365 who drink none: 1014 − 365 = 649 adults. f(1) = 264/649 = .4068, f(2) = 193/649 = .2974, f(3) = 91/649 = .1402, f(4) = 101/649 = .1556. E(y) = [1(264) + 2(193) + 3(91) + 4(101)]/649 = 1327/649 = 2.0447 cups.", "只看至少喝一杯的 649 人：f(1) = .4068、f(2) = .2974、f(3) = .1402、f(4) = .1556；E(y) = 1327/649 = 2.0447 杯。", [(0.5, r"\b649\b", "649 adults"), (1.5, r"2\.04[45]|2\.05(?!\d)", "E(y) = 2.0447")]),
 ]),
 ("Two-Stock Portfolio", "Ch5", "<p>A person is interested in constructing a portfolio. Two stocks are being considered. Let x = percent return for an investment in stock 1, and y = percent return for an investment in stock 2. The expected return and variance for stock 1 are E(x) = 8.45% and Var(x) = 25. The expected return and variance for stock 2 are E(y) = 3.20% and Var(y) = 1. The covariance between the returns is σ<sub>xy</sub> = −3.</p>", [
  (2, "Using the standard deviation as a measure of risk, which of these stocks is the riskier investment?", "σx = √25 = 5% and σy = √1 = 1%. Stock 1 has the larger standard deviation, so stock 1 is the riskier investment (it also has the higher expected return).", "σx = 5%、σy = 1%，股票 1 標準差較大，風險較高。", [(0.5, r"(?<![\d.])5(?![\d.])", "σx = 5"), (1.5, r"stock ?1|股票 ?1|第一|x is riskier", "stock 1")]),
  (4, "Compute the correlation coefficient for x and y and comment on the relationship between the returns for the two stocks.", "ρxy = σxy/(σxσy) = −3/(5 × 1) = −.6. The returns have a moderately strong negative linear relationship: when one stock's return is above its mean, the other's tends to be below its mean. Combining the two stocks in a portfolio therefore reduces risk (diversification).", "ρ = −3/(5 × 1) = −.6，中度偏強的負相關：一支報酬高時另一支傾向較低，組合起來可以分散風險。", [(2.5, r"[-−] ?0?\.6(?!\d)|[-−] ?0?\.60(?!\d)", "ρ = −.6"), (1.5, r"negative|inverse|負", "negative relationship")]),
 ]),
 ("Two-Year College Degrees", "Ch5", "<p>PBS News Hour reported in 2014 that 39.4% of Americans between the ages of 25 and 64 have at least a two-year college degree. Assume that 50 Americans between the ages of 25 and 64 are selected randomly.</p>", [
  (2, "What is the expected number of people with at least a two-year college degree?", "Binomial with n = 50, p = .394: E(x) = np = 50(.394) = 19.7 people.", "二項分配：E(x) = 50 × .394 = 19.7 人。", [(0.5, r"np|binomial|二項", "binomial, np"), (1.5, r"19\.7", "19.7")]),
  (4, "What are the variance and standard deviation for the number of people with at least a two-year college degree?", "Var(x) = np(1 − p) = 50(.394)(.606) = 11.9382; σ = √11.9382 = 3.4552.", "Var(x) = 50 × .394 × .606 = 11.9382；σ = 3.4552。", [(2, r"11\.938|11\.94(?!\d)", "Var = 11.9382"), (2, r"3\.455|3\.46(?!\d)", "σ = 3.4552")]),
 ]),
 ("Bank Arrivals", "Ch5", "<p>Customer arrivals at a bank are random and independent; the probability of an arrival in any one-minute period is the same as the probability of an arrival in any other one-minute period. Answer the following questions, assuming a mean arrival rate of three customers per minute.</p>", [
  (2, "What is the probability of exactly three arrivals in a one-minute period?", "Poisson with μ = 3: f(3) = 3³e⁻³/3! = 27(.049787)/6 = .2240.", "卜瓦松 μ = 3：f(3) = 27 × .049787 / 6 = .2240。", [(0.5, r"poisson|卜瓦松|e\^?\(?[-−]3|e⁻³|μ ?= ?3", "Poisson, μ = 3"), (1.5, r"0?\.224", ".2240")]),
  (2, "What is the probability of at least three arrivals in a one-minute period?", "P(x ≥ 3) = 1 − [f(0) + f(1) + f(2)] = 1 − (.0498 + .1494 + .2240) = 1 − .4232 = .5768.", "P(x ≥ 3) = 1 − (.0498 + .1494 + .2240) = .5768。", [(0.5, r"1 ?[-−]|complement|補", "1 − P(x ≤ 2)"), (1.5, r"0?\.576[78]", ".5768")]),
 ]),
 ("Aces in a Poker Hand", "Ch5", "<p>A deck of playing cards contains 52 cards, four of which are aces. What is the probability that the deal of a five-card poker hand provides:</p>", [
  (2, "A pair of aces?", "Hypergeometric with N = 52, r = 4, n = 5; C(52, 5) = 2,598,960. A pair = exactly 2 aces: f(2) = C(4, 2)C(48, 3)/C(52, 5) = 6(17,296)/2,598,960 = .0399.", "超幾何 N = 52、r = 4、n = 5。恰 2 張 A：6 × 17,296 / 2,598,960 = .0399。", [(0.5, r"2,?598,?960|hypergeometric|超幾何", "hypergeometric, C(52, 5)"), (1.5, r"0?\.0399", ".0399")]),
  (2, "Exactly one ace?", "f(1) = C(4, 1)C(48, 4)/C(52, 5) = 4(194,580)/2,598,960 = .2995.", "f(1) = 4 × 194,580 / 2,598,960 = .2995。", [(2, r"0?\.299[45]", ".2995")]),
  (2, "No aces?", "f(0) = C(48, 5)/C(52, 5) = 1,712,304/2,598,960 = .6588.", "f(0) = 1,712,304 / 2,598,960 = .6588。", [(2, r"0?\.6588", ".6588")]),
  (2, "At least one ace?", "P(x ≥ 1) = 1 − f(0) = 1 − .6588 = .3412.", "1 − f(0) = .3412。", [(0.5, r"1 ?[-−]|complement|補", "1 − f(0)"), (1.5, r"0?\.341[12]", ".3412")]),
 ]),
 ("Delta Flight Time", "Ch6", "<p>Delta Airlines quotes a flight time of 2 hours, 5 minutes for its flights from Cincinnati to Tampa. Suppose we believe that actual flight times are uniformly distributed between 2 hours and 2 hours, 20 minutes.</p>", [
  (2, "What is the probability that the flight will be no more than 5 minutes late?", "In minutes, x is uniform from 120 to 140: f(x) = 1/20 = .05. No more than 5 minutes late means x ≤ 125 + 5 = 130: P(120 ≤ x ≤ 130) = 10(.05) = .50.", "以分鐘計 x 在 120 到 140 均勻，f(x) = 1/20。晚不超過 5 分鐘 → x ≤ 130：10 × .05 = .50。", [(0.5, r"\b130\b|1/20|0?\.05(?!\d)", "x ≤ 130, f(x) = 1/20"), (1.5, r"(?<![\d.])0?\.50?(?!\d)|50 ?%", ".50")]),
  (2, "What is the probability that the flight will be more than 10 minutes late?", "More than 10 minutes late means x &gt; 135: P(135 &lt; x ≤ 140) = 5(.05) = .25.", "晚超過 10 分鐘 → x &gt; 135：5 × .05 = .25。", [(0.5, r"\b135\b", "x > 135"), (1.5, r"0?\.25|25 ?%", ".25")]),
  (2, "What is the expected flight time?", "E(x) = (120 + 140)/2 = 130 minutes = 2 hours 10 minutes.", "E(x) = (120 + 140)/2 = 130 分鐘 = 2 小時 10 分。", [(2, r"\b130\b|2 ?h(ou)?r?s?,? ?10|2 小時 ?10", "130 minutes")]),
 ]),
 ("Maryland Household Income", "Ch6", "<p>According to Money magazine, Maryland had the highest median annual household income of any state in 2018 at $75,847. Assume that annual household income in Maryland follows a normal distribution with a median of $75,847 and standard deviation of $33,800.</p>", [
  (2, "What is the probability that a household in Maryland has an annual income of $100,000 or more?", "For a normal distribution the median equals the mean: μ = 75,847, σ = 33,800. z = (100,000 − 75,847)/33,800 = .71; P(x ≥ 100,000) = 1 − .7611 = .2389.", "常態分配中位數＝平均數。z = 24,153/33,800 = .71；1 − .7611 = .2389。", [(0.5, r"(?<![\d.])0?\.71(?!\d)|0?\.7611", "z = .71"), (1.5, r"0?\.2389", ".2389")]),
  (2, "What is the probability that a household in Maryland has an annual income between $50,000 and $70,000?", "z = (50,000 − 75,847)/33,800 = −.76 and z = (70,000 − 75,847)/33,800 = −.17: P = .4325 − .2236 = .2089.", "z = −.76 與 −.17：.4325 − .2236 = .2089。", [(0.5, r"0?\.4325|0?\.2236", "table values .4325 and .2236"), (1.5, r"0?\.2089", ".2089")]),
  (2, "What is the annual income of a household in the 90th percentile of annual household income in Maryland?", "Look up .90 inside the table: z = 1.28. x = μ + zσ = 75,847 + 1.28(33,800) = $119,111.", "表內找 .90：z = 1.28；x = 75,847 + 1.28 × 33,800 = 119,111。", [(0.5, r"1\.28", "z = 1.28"), (1.5, r"119,?1[0-9]{2}|119\.1", "$119,111")]),
 ]),
 ("Examination Scores", "Ch6", "<p>Consider a multiple-choice examination with 50 questions. Assume that the examination scores of students who have done their homework and attended lectures are normally distributed with a mean of 37.5 and a standard deviation of 3.06.</p>", [
  (2, "A student must obtain a score of 43 or higher to receive a grade of A. What percentage of these students will receive a grade of A?", "z = (43 − 37.5)/3.06 = 1.80; P(x ≥ 43) = 1 − .9641 = .0359, about 3.59%.", "z = 5.5/3.06 = 1.80；1 − .9641 = .0359，約 3.59%。", [(0.5, r"1\.8(0|0?\b)|0?\.9641", "z = 1.80"), (1.5, r"0?\.0359|3\.59", "3.59%")]),
  (2, "A student who obtains a score between 35 and 39 will receive a grade of C. What percentage of these students will receive a grade of C?", "z = (35 − 37.5)/3.06 = −.82 and z = (39 − 37.5)/3.06 = .49: P = .6879 − .2061 = .4818, about 48.18%.", "z = −.82 與 .49：.6879 − .2061 = .4818，約 48.18%。", [(0.5, r"0?\.6879|0?\.2061", "table values"), (1.5, r"0?\.4818|48\.18", "48.18%")]),
  (2, "Assume that the examination scores of students who have neither attended lectures nor completed their homework are normally distributed with a mean of 12.5 and a standard deviation of 3.06. What is the probability that such a student will obtain a score of 30 or higher and pass the examination?", "z = (30 − 12.5)/3.06 = 5.72, far beyond the table (which ends near 3.5), so P(x ≥ 30) ≈ 0 (.0000). Such a student essentially cannot pass.", "z = 17.5/3.06 = 5.72，遠超出表格，機率約 0。", [(0.5, r"5\.7[12]", "z = 5.72"), (1.5, r"(?<![\d.])0(\.0+)?(?![\d.])|(?<![\d.])\.0000|≈ ?0|約 ?0|almost (zero|0)|essentially|virtually|接近 ?0|幾乎", "≈ 0")]),
 ]),
 ("Kroger Waiting Times", "Ch6", "<p>The supermarket chain Kroger has implemented computer simulation and information technology to minimize the average wait time for customers across its 2300 stores. Through a system named Que-Vision, the company reduced the average customer waiting time to a mere 26 seconds.</p>", [
  (2, "Assume that Kroger waiting times are exponentially distributed. Show the probability density function of waiting time at Kroger.", "f(x) = (1/μ)e^(−x/μ) = (1/26)e^(−x/26) for x ≥ 0 (x in seconds).", "f(x) = (1/26)e^(−x/26)，x ≥ 0（秒）。", [(1, r"1/26", "1/26"), (1, r"x ?/ ?26", "e^(−x/26)")]),
  (2, "What is the probability that a customer will have to wait between 15 and 30 seconds?", "P(15 ≤ x ≤ 30) = e^(−15/26) − e^(−30/26) = .5616 − .3154 = .2462.", "e^(−15/26) − e^(−30/26) = .5616 − .3154 = .2462。", [(2, r"0?\.246", ".2462")]),
  (2, "What is the probability that a customer will have to wait more than 2 minutes?", "2 minutes = 120 seconds: P(x &gt; 120) = e^(−120/26) = e^(−4.615) = .0099.", "2 分鐘 = 120 秒：e^(−120/26) = .0099。", [(0.5, r"\b120\b", "120 seconds"), (1.5, r"0?\.0099|0?\.010(?!\d)", ".0099")]),
 ]),
 ("Pinot Noir Ratings", "Ch7", "<p>Wine scores range from 0 to 100 (95–100 great, 90–94 outstanding, 85–89 very good, 80–84 good, 75–79 mediocre, below 75 not recommended). Random ratings of a pinot noir recently produced by a newly established vineyard in 2018 follow:</p><table><tr><td>87</td><td>91</td><td>86</td><td>82</td><td>72</td><td>91</td></tr><tr><td>60</td><td>77</td><td>80</td><td>79</td><td>83</td><td>96</td></tr></table>", [
  (2, "Develop a point estimate of mean wine score for this pinot noir.", "x̄ = Σx/n = 984/12 = 82.", "x̄ = 984/12 = 82。", [(2, r"(?<![\d.])82(\.0+)?(?!\.?\d)", "x̄ = 82")]),
  (2, "Develop a point estimate of the standard deviation for wine scores received by this pinot noir.", "s = √[Σ(x − x̄)²/(n − 1)] = √(1022/11) = √92.909 = 9.639.", "Σ(x − x̄)² = 1022；s² = 1022/11 = 92.909；s = 9.639（除以 n − 1）。", [(0.5, r"1,?022|92\.9", "Σ(x − x̄)² = 1022"), (1.5, r"9\.63[89]|9\.64(?!\d)", "s = 9.639")]),
 ]),
 ("Employee Ages", "Ch7", "<p>To estimate the mean age for a population of 4000 employees, a simple random sample of 40 employees is selected.</p>", [
  (4, "If the population standard deviation is 8.2 years, compute the standard error both with and without the finite population correction factor.", "Without: σx̄ = σ/√n = 8.2/√40 = 1.2965. With: σx̄ = √[(N − n)/(N − 1)] (σ/√n) = √(3960/3999)(1.2965) = .9951(1.2965) = 1.2902.", "不校正：8.2/√40 = 1.2965；校正：√(3960/3999) × 1.2965 = 1.2902。", [(2, r"1\.296|1\.30(?!\d)", "1.2965"), (2, r"1\.290|1\.29(?!\d)", "1.2902")]),
  (4, "Would you use the finite population correction factor in calculating the standard error of the mean? Explain.", "No. n/N = 40/4000 = .01 ≤ .05, so the population can be treated as infinite; the correction factor (.9951) is so close to 1 that it barely changes the standard error (1.2902 vs 1.2965).", "不用。n/N = .01 ≤ .05，可視為無限母體，校正因子 .9951 接近 1。", [(1.5, r"\bno\b|not (necessary|needed)|wouldn.?t|不(需|用)|不必", "no"), (2.5, r"0?\.01(?!\d)|≤ ?0?\.05|<= ?0?\.05|5 ?%", "n/N = .01 ≤ .05")]),
  (2, "What is the probability that the sample mean age of the employees will be within ±2 years of the population mean age?", "z = 2/1.2965 = 1.54: P = .9382 − .0618 = .8764.", "z = ±1.54：.9382 − .0618 = .8764。", [(0.5, r"1\.54|0?\.9382", "z = 1.54"), (1.5, r"0?\.876", ".8764")]),
 ]),
 ("Smokers in Australia", "Ch7", "<p>Reuters reports that 15 percent of Australians smoke. By introducing tough laws banning brand labels on cigarette packages, Australia hopes to ultimately reduce the percentage of people smoking to 10%. Answer the following questions based on a sample of 240 Australians.</p>", [
  (6, "Show the sampling distribution of p̄, the proportion of Australians who are smokers. (Show the expected value and standard deviation.)", "E(p̄) = p = .15; σp̄ = √[p(1 − p)/n] = √(.15 × .85/240) = .0230. np = 36 ≥ 5 and n(1 − p) = 204 ≥ 5, so the sampling distribution of p̄ is approximately normal with mean .15 and standard deviation .0230.", "E(p̄) = .15；σ = √(.15 × .85/240) = .0230；np = 36、n(1 − p) = 204 都 ≥ 5，近似常態。", [(1.5, r"(?<![\d.])0?\.15(?!\d)", "E = .15"), (2.5, r"0?\.023(?!\d)|0?\.0230|0?\.0231", "σ = .0230"), (1, r"\b36\b|\b204\b", "np = 36, n(1 − p) = 204"), (1, r"normal|常態", "approximately normal")]),
  (2, "What is the probability the sample proportion will be within ±.04 of the population proportion?", "z = .04/.0230 = 1.74: P = .9591 − .0409 = .9182.", "z = ±1.74：.9591 − .0409 = .9182。", [(0.5, r"1\.7[34]|0?\.9591", "z = 1.74"), (1.5, r"0?\.918|0?\.917", ".9182")]),
 ]),
 ("Telephone Surveys", "Ch7", "<p>A market research firm conducts telephone surveys with a 40% historical response rate.</p>", [
  (2, "What is the probability that in a new sample of 400 telephone numbers, at least 150 individuals will cooperate and respond to the questions? In other words, what is the probability that the sample proportion will be at least 150/400 = .375?", "σp̄ = √(.40 × .60/400) = .0245 (np = 160, n(1 − p) = 240, normal). z = (.375 − .40)/.0245 = −1.02; P(p̄ ≥ .375) = 1 − .1539 = .8461.", "σ = .0245；z = −1.02；1 − .1539 = .8461。", [(0.5, r"0?\.0245", "σ = .0245"), (1.5, r"0?\.846", ".8461")]),
 ]),
 ("Traffic Tickets", "Ch7", "<p>The proportion of individuals insured by the All-Driver Automobile Insurance Company who received at least one traffic ticket during a five-year period is .15.</p>", [
  (2, "Show the sampling distribution of p̄ if a random sample of 150 insured individuals is used to estimate the proportion having received at least one ticket.", "E(p̄) = .15; σp̄ = √(.15 × .85/150) = .0292; np = 22.5 ≥ 5 and n(1 − p) = 127.5 ≥ 5, so p̄ is approximately normal.", "E(p̄) = .15；σ = .0292；np = 22.5、n(1 − p) = 127.5，近似常態。", [(0.5, r"(?<![\d.])0?\.15(?!\d)", "E = .15"), (1, r"0?\.029[12]", "σ = .0292"), (0.5, r"normal|常態", "approximately normal")]),
  (2, "What is the probability that the sample proportion will be within ±.03 of the population proportion?", "z = .03/.0292 = 1.03: P = .8485 − .1515 = .6970.", "z = ±1.03：.8485 − .1515 = .6970。", [(0.5, r"1\.03|0?\.8485", "z = 1.03"), (1.5, r"0?\.697", ".6970")]),
 ]),
 ("Undeliverable Mail", "Ch7", "<p>Of the 155 billion mailpieces the U.S. Postal Service (USPS) processed and delivered in 2017, 4.3% were undeliverable as addressed. Suppose that a brief questionnaire about USPS service is attached to each mailpiece in a random sample of 114,250 mailpieces.</p>", [
  (4, "What is the sampling distribution of the sample proportion of undeliverable mailpieces p̄ for this study? (Please also provide the rationale.)", "E(p̄) = .043; σp̄ = √(.043 × .957/114,250) = .000600. n/N = 114,250/155 billion is far below .05, so no correction factor is needed. The distribution is approximately normal because np = 4912.75 ≥ 5 and n(1 − p) = 109,337.25 ≥ 5.", "E(p̄) = .043；σ = .000600（母體 1550 億，不用校正）；np = 4912.75、n(1 − p) = 109,337.25 都 ≥ 5，所以近似常態。", [(1, r"0?\.043(?!\d)", "E = .043"), (1.5, r"0?\.0006", "σ = .000600"), (1.5, r"4,?912|109,?337|normal|常態", "np ≥ 5, n(1 − p) ≥ 5 → normal")]),
  (2, "What is the probability that the sample proportion of undeliverable mailpieces p̄ will be within .1% of the population proportion of undeliverable mailpieces?", ".1% = .001: z = .001/.000600 = 1.67; P = .9525 − .0475 = .9050.", ".1% = .001：z = 1.67；.9525 − .0475 = .9050。", [(0.5, r"1\.67|0?\.9525", "z = 1.67"), (1.5, r"0?\.905", ".9050")]),
 ]),
]

Q9_NOTE = '<div class="box warn"><span class="lbl">About Question 9</span>Question 9 uses the normal approximation of a binomial distribution. The textbook adds a <b>continuity correction</b> (±0.5), which the slides do not cover; the reference answers give both results, and either is accepted here.<span class="zhn">第 9 題用常態近似二項分配。課本會加<b>連續性校正</b>（±0.5），投影片沒教；參考答案兩種結果都列出，自動批改兩種都給分。</span></div>'

def hw_view(sid, sets, title_en, title_zh, note=""):
    """One assignment tab. A part is (question, en, zh, keys) worth HW_PTS, or (points, question, en, zh, keys)."""
    parts = [(q if len(q) == 5 else (HW_PTS,) + tuple(q)) for t, c, d, qs in sets for q in qs]
    total = sum(q[0] for q in parts)
    same = len({q[0] for q in parts}) == 1
    each = ("%g points each" % parts[0][0]) if same else "points as marked"
    each_zh = ("每小題 %g 分" % parts[0][0]) if same else "配分照原卷"
    out = ['<section role="tabpanel" class="view exam" id="%s" data-exam="%s" hidden><div class="vhead"><div class="pcb" data-pcb="%s" role="img"></div><h1>%s<span class="zhn">%s</span></h1><p>%d questions, %d parts, %s (%g in total), covering Ch5 to Ch7. Answer in the boxes first, then press "Grade this question" or "Grade all" above, and finally expand the reference answers to compare.<span class="zhn">共 %d 大題、%d 小題，%s，合計 %g 分。先在框內作答，再按批改，最後展開參考答案對照。</span></p></div>' % (sid, sid, sid, title_en, title_zh, len(sets), len(parts), each, total, len(sets), len(parts), each_zh, total),
           '<div class="examtools"><span class="score"></span><span class="timer"></span><button class="btn tbtn" type="button">Start timer</button><button class="btn primary gradeall" type="button">Grade all</button><button class="btn reset" type="button">Clear answer</button><span class="gmsg"></span></div><p class="box tip nogradenote">Grading is done by AI against the reference answer, so it needs a connection to the grading server. The score is only a reference; always open the reference answer to compare.</p>', note]
    for qi, (title, ch, data, qs) in enumerate(sets, 1):
        out.append('<h3>Question %d　%s<span class="zhn">%s</span></h3>' % (qi, title, ch))
        out.append(data)
        for j, q in enumerate(qs, 1):
            pts, q, en, zhs, keys = q if len(q) == 5 else (HW_PTS,) + tuple(q)
            qid = "%s-%d-%d" % (sid, qi, j)
            out.append('<div class="exq" id="%s" data-pts="%g"><div class="qtext"><p class="q"><span class="pts">%d-%d</span>%s (%g points)</p></div><label class="small" for="%s-a">Your answer</label><textarea id="%s-a" rows="4" placeholder="Write your answer here (English or Chinese is fine; use English when handing in homework)"></textarea><div class="gradebar"><button class="btn grade" type="button">Grade this question</button><span class="gstat"></span></div><div class="gres" hidden></div><details class="qa"><summary>Show reference answer</summary><div class="inner">' % (qid, pts, qi, j, q, pts, qid, qid))
            out.append('<div class="box en"><span class="lbl">ENGLISH ANSWER</span>%s<div class="zhtr"><span>中文</span>%s</div></div>' % (en, zhs))
            out.append("</div></details></div>")
            tw = sum(k[0] for k in keys)
            KEYS_MORE[qid] = [{"w": round(k[0] * pts / tw, 4), "re": k[1], "k": plain(k[2])} for k in keys]
    out.append("</section>")
    return "\n".join(out)

chapters = []
for c in CHAPTERS:
    t = open(os.path.join(HERE, "stats-final", c + ".html"), encoding="utf-8").read()
    t = re.sub(r"\{\{(FIG_\w+)\}\}", lambda m: FIGS[m.group(1)](), t)
    t = t.replace("<!--CHW-->", chw(c))
    chapters.append(t)

# ---------- head ----------
mi = lines.index("<main>")
head = "\n".join(lines[:mi + 1])
desc = "統計學期末考衝刺（12/16）：Anderson 14e Ch5 離散機率分配、Ch6 連續機率分配、Ch7 抽樣與抽樣分配 講義（含圖形解析）、互動圖、選擇題與計算題。"
head = head.replace("<title>Statistics midterm prep｜EZexams</title>", "<title>Statistics final prep｜EZexams</title>")
head = head.replace('content="Statistics midterm prep｜EZexams"', 'content="Statistics final prep｜EZexams"')
head = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*"', lambda m: m.group(1) + desc + '"', head)
head = head.replace("statistics/midterm/", "statistics/final/")
extra_css = """<style>
.scope{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:12px 0 20px}
.scope .c{border:1px solid var(--line);border-radius:10px;padding:12px 14px;background:var(--paper)}
.scope .c b{display:block;font-size:calc(16px*var(--ts,1));margin-bottom:4px}
.fg{margin:20px 0}
.fg svg{display:block;width:100%;height:auto;margin:0 auto}
.fg.wide,.fg.wide svg{max-width:none;width:100%}
.fg svg text{font-family:var(--f-mono);font-size:calc(12px*var(--ts,1));fill:var(--ink70)}
.fg svg .ax{stroke:var(--ink);stroke-width:1.2}
.fg svg .bar{fill:var(--indigo);fill-opacity:.75;stroke:var(--ink);stroke-width:1}
.fg svg .bar2{fill:var(--seal);fill-opacity:.7;stroke:var(--ink);stroke-width:1}
.fg svg .soft{fill:var(--indigo-mid)}
.fg svg .warnf{fill:var(--warn);fill-opacity:.4}
.fg svg .line{fill:none;stroke:var(--ink);stroke-width:1.8}
.fg svg .line2{fill:none;stroke:var(--muted);stroke-width:1.6;stroke-dasharray:6 4}
.ilab svg .line2{fill:none;stroke:var(--muted);stroke-width:1.6;stroke-dasharray:6 4}
.ilab .cl-svg svg,.ilab .xb-svg svg,.ilab .pb-svg svg{display:block;width:100%;height:auto}
.fg svg .gl{stroke:var(--line-strong);stroke-width:1;stroke-dasharray:4 3}
.fg svg .gl2{stroke:var(--ink);stroke-width:1.2}
.fg svg .mk-mean{stroke:var(--seal);stroke-width:2}
.fg svg .ahd{fill:var(--ink)}
.fg svg .t-seal{fill:var(--seal);font-weight:600}
.fg svg .t-ink{fill:var(--ink)}
.fg svg .axl{fill:var(--ink);font-weight:600}
.fg svg .tk{fill:var(--muted);font-size:calc(11px*var(--ts,1))}
.fg figcaption{font-size:calc(14px*var(--ts,1));color:var(--ink70);margin-top:8px;line-height:1.6}
.ilab .calc{white-space:pre-line;font-family:var(--f-mono);font-size:calc(13px*var(--ts,1))}
.ilab input[type=number]{width:90px}
</style>"""
head = head.replace("</head>", extra_css + "\n</head>", 1)

home = """<section role="tabpanel" class="view" id="home">
  <div class="vhead"><div class="pcb" data-pcb="home" role="img"></div><p class="vmeta">Final: <span data-examdate>TBA</span></p><h1>Statistics final prep</h1>
  <p>Anderson, Statistics for Business and Economics, 14e. For now the page covers Ch5 to Ch7; the exam is on 12/16, and more chapters will be added when they are available. Each chapter follows the teacher's slides (every example worked through, every figure explained, interactive figures for the distributions), then has 15 multiple-choice questions and a Problems section of calculations like the exam. This year's (2026) and last year's (2025) final assignments are in their own tabs with reference answers.</p></div>
  <div class="next" id="nextStep"></div>
  <h3>Chapters so far</h3>
  <div class="scope">
  <div class="c"><b>Ch5 Discrete Probability Distributions</b>Random variables, f(x), expected value and variance, bivariate distributions, covariance and correlation, binomial, Poisson, hypergeometric.<br><button class="btn" data-go="ch5">Ch5</button></div>
  <div class="c"><b>Ch6 Continuous Probability Distributions</b>Area as probability, uniform, normal and standard normal (z, table look-ups both ways, reorder point), exponential, Poisson vs exponential.<br><button class="btn" data-go="ch6">Ch6</button></div>
  <div class="c"><b>Ch7 Sampling and Sampling Distributions</b>Population, sample and frame, simple random samples, point estimators, sampling distribution of x̄ (standard error, correction factor, central limit theorem) and of p̄.<br><button class="btn" data-go="ch7">Ch7</button></div>
  </div>
  <h3>7-day study plan</h3>
<div class="plan" data-exam="2026-12-16">
<div class="day"><div class="d">Day</div><div class="t">Ch5 discrete distributions: expected value and variance, then binomial, Poisson and hypergeometric. Do the chapter questions.<br><button class="btn" data-go="ch5">Ch5</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch6 continuous distributions: uniform, normal and the z table (both directions), the normal approximation, exponential.<br><button class="btn" data-go="ch6">Ch6</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch7 sampling distributions: x̄ and p̄, standard error, the finite population correction and the central limit theorem.<br><button class="btn" data-go="ch7">Ch7</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">The 2025 final assignment under exam conditions, then check every part against the worked answers.<br><button class="btn" data-go="hw">2025 assignment</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">The 2026 final assignment the same way; note which formulas you had to look up.<br><button class="btn" data-go="hw26">2026 assignment</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Summary &amp; traps, then redo the questions you got wrong in Ch5 to Ch7.<br><button class="btn" data-go="traps">Summary &amp; traps</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Last pass: redo the assignment parts you missed and recite the formulas once more. Then sleep.<br><button class="btn" data-go="hw26">2026 assignment</button><button class="btn" data-go="hw">2025 assignment</button></div></div>
</div>
<h3>Progress</h3>
  <table class="prog" id="progTable"></table>
  <p class="small" id="storeNote">Scores are stored only in this device's browser. Switching devices or clearing browsing data resets them to zero.</p>
  <h3>How to use these notes</h3>
  <div class="box zh"><span class="lbl">Box types</span><b>Blue boxes</b> hold the formulas and English answers to memorize (Chinese below). Black “Interactive” boxes let you change the numbers and see the distribution and the working. <b>Yellow boxes</b> are answer tips; <b>red boxes</b> mark mistakes in the slides or common traps.</div>
  <div class="box tip"><span class="lbl">Answer tips</span><ul>
  <li>Show your work: name the distribution, write the formula, plug in the numbers, then give the answer.</li>
  <li>Poisson: rescale μ to the interval in the question first. Hypergeometric: sampling without replacement from a small population.</li>
  <li>The z-table gives the area to the left. Right tail = 1 − table value; to find z from an area, look the area up inside the table.</li>
  <li>Round a reorder point (or any “at most 5%” cut-off) up, not down.</li>
  <li>Sampling distributions: check n/N (≤ .05 → σ/√n, otherwise use the correction factor), then z = e / standard error.</li></ul></div>
  <p><button class="btn zhbtn" type="button"></button></p>
</section>"""

traps = '<section role="tabpanel" class="view" id="traps" hidden><div class="vhead"><h1>Summary &amp; Common Traps<span class="zhn">各章總結與易錯點</span></h1><p>Every chapter\'s summary and common traps on one page, in chapter order. Read this the night before.<span class="zhn">把每一章的總結和易錯點集中在同一頁，照章節順序排列，考前一晚看這頁。</span></p></div><div id="trapsBody"></div></section>'

ti = lines.index("</main>")
tail = "\n".join(lines[ti:]).replace('data-key="stats-midterm-v1"', 'data-key="stats-final-v1"')
assert 'data-key="stats-final-v1"' in tail
page = head + "\n" + home + "\n" + "\n".join(chapters) + "\n" + traps + "\n" + hw_view("hw26", HW26, "2026 final assignment", "今年（2026）的期末作業") + "\n" + hw_view("hw", HW, "Last year’s final assignment (2025)", "去年的期末作業", Q9_NOTE) + "\n" + tail
open(OUT + "/index.html", "w", encoding="utf-8").write(page)

# ---------- quiz.js ----------
open(OUT + "/quiz.js", "w", encoding="utf-8").write("""/* statistics final question bank (QUIZ).
   The chapter exercises are AI practice: questions are made one at a time from the chapter notes by the Worker and each answer is
   revealed only after you answer. Here each set only keeps how many slots it has (progress is saved by slot position, so these
   counts must not change). Built by tools/src/stats_final_build.py. */
const EZSTUB=n=>Array.from({length:n},()=>({}));
const QUIZ = {
%s
};

/* Keyword rules for each chapter's Problems (merged into KEYS in app.js). */
const KEYS_MORE=%s;
""" % (",\n".join(' "%s":EZSTUB(15)' % c for c in CHAPTERS), json.dumps(KEYS_MORE, ensure_ascii=False)))

# ---------- app.js ----------
a = open(MID + "/app.js", encoding="utf-8").read()
def rep(old, new):
    global a
    assert old in a, old[:80]
    a = a.replace(old, new, 1)
rep("/* statistics midterm page logic", "/* statistics final page logic (built by tools/src/stats_final_build.py from statistics/midterm/app.js)")
a = re.sub(r"const VIEWS=\[.*?\];", 'const VIEWS=[["home","Home"],["ch5","Ch5 Discrete distributions"],["ch6","Ch6 Continuous distributions"],["ch7","Ch7 Sampling distributions"],["traps","Summary & traps"],["|"],["hw26","2026 assignment"],["hw","2025 assignment"]];', a, count=1)
rep('const KEY="stats-midterm-v1";', 'const KEY="stats-final-v1";')
a = re.sub(r'window\.EZLAST=\{[^}]*\};', 'window.EZLAST={ch:"ch7",label:"Start the 2026 final assignment",go:"hw26"};', a, count=1)
rep("const PID={home:0,ch1:1,ch2:2,ch3:3,ch4:4,confuse:5,hw:6,review:7};", "const PID={home:0,ch5:1,ch6:2,ch7:3,traps:4,hw26:5,hw:6};")
rep('const c=["ch1","ch2","ch3","ch4"].filter(c=>procState(c).state==="terminated").length;return {state:"running",done:c,n:4};',
    'const c=["ch5","ch6","ch7"].filter(c=>procState(c).state==="terminated").length;return {state:"running",done:c,n:3};')
rep('EZGEN.attach({course:"Statistics",s:"stats",ai:["ch1","ch2","ch3","ch4"]', 'EZGEN.attach({course:"Statistics",s:"statsf",ai:["ch5","ch6","ch7"]')
a, n = re.subn(r"const KEYS=\{\n.*?\n\};", "const KEYS={};", a, count=1, flags=re.S)
assert n == 1
rep("Business Statistics midterm assignment (Anderson et al., Statistics for Business and Economics 14e, Chapters 1-4)", "Business Statistics final exam practice problems (Anderson et al., Statistics for Business and Economics 14e, Chapters 5-7)")
rep('[["ch1","Ch1 chapter exercises"],["ch2","Ch2 chapter exercises"],["ch3","Ch3 chapter exercises"],["ch4","Ch4 chapter exercises"]]', '[["ch5","Ch5 chapter exercises"],["ch6","Ch6 chapter exercises"],["ch7","Ch7 chapter exercises"]]')
rep('[["hw","Midterm assignment"]].forEach(', '[["hw26","2026 final assignment"],["hw","2025 final assignment"]].forEach(')
rep('if(id==="hw"){', 'if(id==="hw"||id==="hw26"){')
rep('p.textContent="All done. Review the 32 confusable-concept groups once more before the exam, then get some sleep.";', 'p.textContent="All done. Before the exam, read Summary & traps and redo the questions you got wrong.";')
a, n = re.subn(r'EZgenw\.attach\(\{course:"Statistics",subject:"statistics",s:"stats",get:\(\)=>S,save:\(\)=>save\(\),blocks:\[.*?\]\.filter',
              'EZgenw.attach({course:"Statistics",subject:"statistics",s:"statsf",get:()=>S,save:()=>save(),blocks:[\n    blk("ch5w","ch5",["ch5"],document.querySelector(\'[data-exam="ch5w"]\')),\n    blk("ch6w","ch6",["ch6"],document.querySelector(\'[data-exam="ch6w"]\')),\n    blk("ch7w","ch7",["ch7"],document.querySelector(\'[data-exam="ch7w"]\'))\n  ].filter', a, count=1, flags=re.S)
assert n == 1
i = a.index("/* ---------- interactive labs ---------- */")
a = a[:i] + open(os.path.join(HERE, "stats_final_widgets.js"), encoding="utf-8").read()
for bad in ('"ch1"', "confuse", "midterm assignment"):
    if bad in a: print("note: app.js still mentions", bad)
open(OUT + "/app.js", "w", encoding="utf-8").write(a)
print("built", OUT)
