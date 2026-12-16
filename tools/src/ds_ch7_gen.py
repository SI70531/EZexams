"""Writes tools/src/ds-final/ch7.html (Ch7 Introduction to Trees) for the data-structures final page.
The tree figures are drawn here so their animation order follows the tree: a parent first, then the branch, then the child.
Run: python3 tools/src/ds_ch7_gen.py && python3 tools/src/ds_final_build.py"""
import os, math

HERE = os.path.dirname(os.path.abspath(__file__))
INK, MUT, RED, GRN = "#1d2433", "#8a93a6", "#d64933", "#2f8a5b"
FILL = {"n": "#dbe8fb", "op": "#ffffff", "leaf": "#e3e6ec", "hit": "#cfe9d4", "hf": "#7fc8d8", "warn": "#fbe3df", "pale": "#eef1f7"}
FONT = 'font-family="Noto Sans TC, Liberation Sans, sans-serif" font-size="13"'


def zh(s):
    return '<span class="zhn">%s</span>' % s


class Fig:
    """A tree drawing. node(id, label, x, y, kind); edge(parent, child); steps are worked out from depth unless given."""
    def __init__(self, fid, w, h, width=None):
        self.fid, self.w, self.h, self.width = fid, w, h, width or w
        self.nodes, self.edges, self.extra = {}, [], []
        self.rx, self.ry = 22, 13

    def node(self, i, label, x, y, kind="n", shape=None, step=None):
        self.nodes[i] = dict(label=label, x=x, y=y, kind=kind, shape=shape or ("rect" if kind == "leaf" else "circle" if kind in ("op", "hf") else "ell"), step=step)
        return self

    def edge(self, p, c, arrow=False, label=None, color=INK, dash=False, step=None, curve=None):
        self.edges.append(dict(p=p, c=c, arrow=arrow, label=label, color=color, dash=dash, step=step, curve=curve))
        return self

    def add(self, svg, step):
        self.extra.append((step, svg))
        return self

    def _r(self, n, dx, dy):
        # point on the node's outline towards (dx, dy)
        L = math.hypot(dx, dy) or 1
        if n["shape"] == "circle":
            r = 14
            return n["x"] + dx / L * r, n["y"] + dy / L * r
        if n["shape"] == "rect":
            hw, hh = 15, 13
            t = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
            return n["x"] + dx * t, n["y"] + dy * t
        rx, ry = self.rx, self.ry
        t = 1 / math.sqrt((dx / rx) ** 2 + (dy / ry) ** 2)
        return n["x"] + dx * t, n["y"] + dy * t

    def depths(self):
        par = {}
        for e in self.edges:
            if not e["dash"]:
                par.setdefault(e["c"], e["p"])
        d = {}
        def dep(i, seen=()):
            if i in d:
                return d[i]
            if i not in par or i in seen:
                d[i] = 0
            else:
                d[i] = dep(par[i], seen + (i,)) + 1
            return d[i]
        for i in self.nodes:
            dep(i)
        return d

    def svg(self, cap_en, cap_zh, base=0):
        d = self.depths()
        mk = self.fid
        out = ['<figure class="fig"><svg viewBox="0 0 %d %d" width="%d" xmlns="http://www.w3.org/2000/svg" %s role="img">' % (self.w, self.h, self.width, FONT),
               '<defs><marker id="%sa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="%s"/></marker>'
               '<marker id="%sr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="%s"/></marker></defs>' % (mk, INK, mk, RED)]
        items = []
        for e in self.edges:
            p, c = self.nodes[e["p"]], self.nodes[e["c"]]
            st = e["step"] if e["step"] is not None else base + 2 * d[e["p"]] + 1
            dx, dy = c["x"] - p["x"], c["y"] - p["y"]
            x1, y1 = self._r(p, dx, dy)
            x2, y2 = self._r(c, -dx, -dy)
            col = e["color"]
            m = ' marker-end="url(#%s%s)"' % (mk, "r" if col == RED else "a") if e["arrow"] else ""
            da = ' stroke-dasharray="5 4"' if e["dash"] else ""
            if e["curve"]:
                cx, cy = (x1 + x2) / 2 + e["curve"][0], (y1 + y2) / 2 + e["curve"][1]
                items.append((st, '<path data-step="%d" d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="1.6"%s%s/>' % (st, x1, y1, cx, cy, x2, y2, col, da, m)))
            else:
                items.append((st, '<line data-step="%d" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.6"%s%s/>' % (st, x1, y1, x2, y2, col, da, m)))
            if e["label"]:
                lx, ly = (x1 + x2) / 2, (y1 + y2) / 2
                off = -9 if dx < 0 else 9
                items.append((st, '<text data-step="%d" x="%.1f" y="%.1f" text-anchor="middle" font-size="12" font-weight="700" fill="%s">%s</text>' % (st, lx + off, ly - 2, RED, e["label"])))
        for i, n in self.nodes.items():
            st = n["step"] if n["step"] is not None else base + 2 * d[i]
            f = FILL[n["kind"]]
            if n["shape"] == "circle":
                items.append((st, '<circle data-step="%d" cx="%d" cy="%d" r="14" fill="%s" stroke="%s" stroke-width="1.4"/>' % (st, n["x"], n["y"], f, INK)))
            elif n["shape"] == "rect":
                items.append((st, '<rect data-step="%d" x="%d" y="%d" width="30" height="26" rx="2" fill="%s" stroke="%s" stroke-width="1.4"/>' % (st, n["x"] - 15, n["y"] - 13, f, INK)))
            else:
                items.append((st, '<ellipse data-step="%d" cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" stroke="%s" stroke-width="1.4"/>' % (st, n["x"], n["y"], self.rx, self.ry, f, INK)))
            if n["label"]:
                fs = 13 if len(n["label"]) < 4 else 10
                items.append((st, '<text data-step="%d" x="%d" y="%.1f" text-anchor="middle" font-size="%d" font-weight="600" fill="%s">%s</text>' % (st, n["x"], n["y"] + 4.5, fs, INK, n["label"])))
        items += self.extra
        items.sort(key=lambda t: t[0])
        out += [s for _, s in items]
        out.append('</svg><figcaption class="cap">%s%s</figcaption></figure>' % (cap_en, zh(cap_zh)))
        return "".join(out)


def T(x, y, s, step, size=12, color=INK, anchor="middle", weight="400", fam=""):
    f = ' font-family="%s"' % fam if fam else ""
    return '<text data-step="%d" x="%s" y="%s" text-anchor="%s" font-size="%d" font-weight="%s" fill="%s"%s>%s</text>' % (step, x, y, anchor, size, weight, color, f, s)


def tri(x, y, w, h, step, fill="#eef1f7"):
    return '<path data-step="%d" d="M%d,%d L%d,%d L%d,%d Z" fill="%s" stroke="%s" stroke-width="1.2"/>' % (step, x, y, x - w / 2, y + h, x + w / 2, y + h, fill, MUT)


# ---------------- figures ----------------
def fig_tree():
    """Figure 7-1/7-2: A(B(C D) E F(G H I)) with levels, arrows (directed branches) and the nomenclature."""
    f = Fig("f7t", 640, 250, 620)
    P = dict(A=(300, 40), B=(170, 115), E=(300, 115), F=(430, 115), C=(110, 190), D=(230, 190), G=(360, 190), H=(430, 190), I=(500, 190))
    for k, (x, y) in P.items():
        f.node(k, k, x, y)
    for p, c in [("A", "B"), ("A", "E"), ("A", "F"), ("B", "C"), ("B", "D"), ("F", "G"), ("F", "H"), ("F", "I")]:
        f.edge(p, c, arrow=True)
    for lv, y in [(0, 40), (1, 115), (2, 190)]:
        f.add('<path data-step="0" d="M14,%d H70" stroke="%s" stroke-dasharray="4 4"/>' % (y, MUT), 0)
        f.add(T(16, y - 6, "Level %d" % lv, 0, 11, MUT, "start"), 0)
    f.add(T(345, 34, "root: indegree 0", 1, 11, RED, "start"), 1)
    f.add(T(565, 112, "F: indegree 1,", 5, 11, RED, "middle"), 5)
    f.add(T(565, 126, "outdegree 3, degree 4", 5, 11, RED, "middle"), 5)
    f.add(T(300, 236, "leaves: C, D, E, G, H, I　internal nodes: B, F　height = 3", 6, 12, INK), 6)
    return f.svg("Figures 7-1 and 7-2: a tree and its nomenclature. Parents: A, B, F. Children: B, E, F, C, D, G, H, I. Siblings: {B, E, F}, {C, D}, {G, H, I}. Leaves: C, D, E, G, H, I. Internal nodes: B, F.",
                 "圖 7-1、7-2：一棵樹和它的名詞。父節點：A、B、F。子節點：B、E、F、C、D、G、H、I。兄弟：{B, E, F}、{C, D}、{G, H, I}。葉：C、D、E、G、H、I。內部節點：B、F。")


def fig_subtree():
    f = Fig("f7s", 600, 210, 560)
    f.add(tri(165, 95, 190, 100, 0), 0).add(tri(300, 95, 70, 60, 0), 0).add(tri(440, 95, 230, 100, 0), 0)
    P = dict(A=(300, 30), B=(165, 110), E=(300, 110), F=(440, 110), C=(120, 175), D=(210, 175), G=(370, 175), H=(440, 175), I=(510, 175))
    for k, (x, y) in P.items():
        f.node(k, k, x, y, step=1 if k == "A" else 3 if k in "BEF" else 5)
    for p, c in [("A", "B"), ("A", "E"), ("A", "F"), ("B", "C"), ("B", "D"), ("F", "G"), ("F", "H"), ("F", "I")]:
        f.edge(p, c)
    f.add(T(70, 110, "subtree B", 6, 12, RED, "middle", "700"), 6)
    f.add(T(560, 150, "root of", 6, 11, RED), 6).add(T(560, 163, "subtree I", 6, 11, RED), 6)
    return f.svg("Figure 7-3: subtrees. Every node below the root starts a subtree and names it: subtree B holds B, C and D; a single node (I) is also a subtree.",
                 "圖 7-3：子樹。根以下每個節點都是一棵子樹的根，並用它命名：子樹 B 含 B、C、D；單一節點（I）也是子樹。")


def bt_fig(fid, caption_en, caption_zh, marks=None, width=430):
    """Figure 7-9 tree: A(B(C D) E(- F))."""
    f = Fig(fid, 440, 200, width)
    P = dict(A=(220, 30), B=(130, 95), E=(310, 95), C=(80, 160), D=(180, 160), F=(360, 160))
    for k, (x, y) in P.items():
        f.node(k, k, x, y)
    for p, c in [("A", "B"), ("A", "E"), ("B", "C"), ("B", "D"), ("E", "F")]:
        f.edge(p, c)
    if marks:
        marks(f, P)
    return f.svg(caption_en, caption_zh)


def fig_binary():
    def m(f, P):
        f.extra.insert(0, (0, tri(130, 70, 170, 115, 0)))
        f.extra.insert(0, (0, tri(310, 70, 150, 115, 0)))
        f.add(T(130, 196, "Left subtree", 6, 12, MUT), 6).add(T(310, 196, "Right subtree", 6, 12, MUT), 6)
    f = Fig("f7b", 440, 205, 430)
    P = dict(A=(220, 30), B=(130, 100), E=(310, 100), C=(85, 165), D=(175, 165), F=(355, 165))
    for k, (x, y) in P.items():
        f.node(k, k, x, y)
    for p, c in [("A", "B"), ("A", "E"), ("B", "C"), ("B", "D"), ("E", "F")]:
        f.edge(p, c)
    m(f, P)
    return f.svg("Figure 7-5: a binary tree. No node has more than two subtrees; the two are named left and right (E has only a right subtree, F).",
                 "圖 7-5：二元樹。每個節點最多兩棵子樹，分別叫左子樹和右子樹（E 只有右子樹 F）。")


def fig_six():
    """Figure 7-6: eight binary trees (a) to (h)."""
    W, H = 640, 260
    out = ['<figure class="fig"><svg viewBox="0 0 %d %d" width="620" xmlns="http://www.w3.org/2000/svg" %s role="img">' % (W, H, FONT)]
    boxes = [("a", []), ("b", [("A", 0, 0)]), ("c", [("A", 0, 0), ("B", -1, 1)]), ("d", [("A", 0, 0), ("B", 1, 1)]),
             ("e", [("A", 0, 0), ("B", -1, 1), ("C", 1, 1)]), ("f", [("A", 0, 0), ("B", -1, 1), ("C", 1, 1), ("D", -1.5, 2), ("E", -.5, 2)]),
             ("g", [("A", 0, 0), ("B", 1, 1), ("C", 2, 2)]), ("h", [("A", 0, 0), ("B", -1, 1), ("C", -2, 2)])]
    edges = {"c": [(0, 1)], "d": [(0, 1)], "e": [(0, 1), (0, 2)], "f": [(0, 1), (0, 2), (1, 3), (1, 4)], "g": [(0, 1), (1, 2)], "h": [(0, 1), (1, 2)]}
    for k, (name, ns) in enumerate(boxes):
        cx, cy = 80 + (k % 4) * 160, 14 + (k // 4) * 128
        out.append('<rect data-step="0" x="%d" y="%d" width="146" height="96" rx="4" fill="#ffffff" stroke="%s"/>' % (cx - 73, cy, MUT))
        out.append(T(cx, cy + 112, "(%s)%s" % (name, " null tree" if name == "a" else " H = N = 3" if name in "gh" else ""), 0, 11, MUT))
        pos = [(cx + dx * 26, cy + 18 + dy * 30) for _, dx, dy in ns]
        for a, b in edges.get(name, []):
            out.append('<line data-step="%d" x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.4"/>' % (2 + 2 * ns[a][2], pos[a][0], pos[a][1] + 9, pos[b][0], pos[b][1] - 9, INK))
        for (lab, dx, dy), (x, y) in zip(ns, pos):
            out.append('<ellipse data-step="%d" cx="%d" cy="%d" rx="13" ry="9" fill="#dbe8fb" stroke="%s" stroke-width="1.2"/>' % (1 + 2 * dy, x, y, INK))
            out.append(T(x, y + 4, lab, 1 + 2 * dy, 11, INK, weight="600"))
    out.append('</svg><figcaption class="cap">Figure 7-6: eight binary trees. (a) is the null tree (no nodes). (c) and (d) are different trees: B is a left child in one and a right child in the other. (g) and (h) are built in one direction, so their height equals the number of nodes.%s</figcaption></figure>' %
               zh("圖 7-6：八棵二元樹。(a) 是空樹（沒有節點）。(c) 和 (d) 是不同的樹：B 一個是左子、一個是右子。(g)、(h) 往單一方向長，所以高度等於節點數。"))
    return "".join(out)


def fig_complete():
    W, H = 640, 250
    out = ['<figure class="fig"><svg viewBox="0 0 %d %d" width="620" xmlns="http://www.w3.org/2000/svg" %s role="img">' % (W, H, FONT)]
    def tree(cx, cy, labels, st0, mark=False):
        pos = {0: (cx, cy), 1: (cx - 46, cy + 36), 2: (cx + 46, cy + 36), 3: (cx - 69, cy + 72), 4: (cx - 23, cy + 72), 5: (cx + 23, cy + 72), 6: (cx + 69, cy + 72)}
        s = []
        for i, lab in enumerate(labels):
            if i:
                p = (i - 1) // 2
                s.append('<line data-step="%d" x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.3"/>' % (st0 + 1, pos[p][0], pos[p][1] + 9, pos[i][0], pos[i][1] - 9, INK))
        for i, lab in enumerate(labels):
            lv = 0 if i == 0 else 1 if i < 3 else 2
            s.append('<ellipse data-step="%d" cx="%d" cy="%d" rx="14" ry="9" fill="%s" stroke="%s" stroke-width="1.2"/>' % (st0 + lv, pos[i][0], pos[i][1], "#cfe9d4" if mark and lv == 2 else "#dbe8fb", INK))
            s.append(T(pos[i][0], pos[i][1] + 4, lab, st0 + lv, 11, INK, weight="600"))
        return s
    for k, labs in enumerate(["A", "ABC", "ABCDEFG"]):
        out += tree(110 + k * 210, 16, labs, 0)
    out.append(T(320, 116, "(a) Complete trees: the maximum number of nodes for the height (last level full)", 0, 12, INK, weight="600"))
    for k, labs in enumerate(["ABCD", "ABCDE", "ABCDEF"]):
        out += tree(110 + k * 210, 140, labs, 3, True)
    out.append(T(320, 240, "(b) Nearly complete: minimum height, and the last level's nodes are all on the left", 3, 12, INK, weight="600"))
    out.append('</svg><figcaption class="cap">Figure 7-7: complete and nearly complete trees. A complete tree is called a "full tree" in other books, and a nearly complete tree is called a "complete tree" there: check which naming a question uses.%s</figcaption></figure>' %
               zh("圖 7-7：完整樹與近乎完整樹。完整樹在別的書叫 full tree（滿樹），近乎完整樹在別的書叫 complete tree：看題目用哪一套名稱。"))
    return "".join(out)


def fig_orders():
    """Figure 7-8: where the root goes in each depth-first order."""
    W, H = 600, 150
    out = ['<figure class="fig"><svg viewBox="0 0 %d %d" width="580" xmlns="http://www.w3.org/2000/svg" %s role="img">' % (W, H, FONT)]
    for k, (name, nums, nlr) in enumerate([("(a) Preorder NLR", (1, 2, 3), "N L R"), ("(b) Inorder LNR", (2, 1, 3), "L N R"), ("(c) Postorder LRN", (3, 1, 2), "L R N")]):
        cx = 100 + k * 200
        out.append(tri(cx - 40, 70, 56, 40, 0) + tri(cx + 40, 70, 56, 40, 0))
        out.append('<line data-step="1" x1="%d" y1="38" x2="%d" y2="70" stroke="%s" stroke-width="1.3"/><line data-step="1" x1="%d" y1="38" x2="%d" y2="70" stroke="%s" stroke-width="1.3"/>' % (cx - 10, cx - 40, INK, cx + 10, cx + 40, INK))
        out.append('<circle data-step="1" cx="%d" cy="28" r="13" fill="#dbe8fb" stroke="%s"/>' % (cx, INK))
        out.append(T(cx, 33, str(nums[0]), 2, 13, RED, weight="700"))
        out.append(T(cx - 40, 100, str(nums[1]), 2, 13, RED, weight="700"))
        out.append(T(cx + 40, 100, str(nums[2]), 2, 13, RED, weight="700"))
        out.append(T(cx - 40, 125, "Left", 0, 10, MUT) + T(cx + 40, 125, "Right", 0, 10, MUT))
        out.append(T(cx, 145, name, 0, 12, INK, weight="600"))
    out.append('</svg><figcaption class="cap">Figure 7-8: the three depth-first orders. The name says where the <b>root (N)</b> goes: pre = before the subtrees, in = between them, post = after them. The left subtree always comes before the right one.%s</figcaption></figure>' %
               zh("圖 7-8：三種深度優先順序。名稱說的是根（N）放哪裡：pre＝在子樹之前，in＝在兩棵子樹中間，post＝在子樹之後。左子樹永遠在右子樹前面。"))
    return "".join(out)


def fig_euler():
    """One walk around the tree gives all three orders: a node is printed when the walk passes its left (pre), bottom (in) or right (post) mark."""
    def m(f, P):
        for k, (x, y) in P.items():
            f.add('<circle data-step="8" cx="%d" cy="%d" r="3.5" fill="%s"/>' % (x - 27, y, "#2a6fd6"), 8)
            f.add('<rect data-step="8" x="%d" y="%d" width="6" height="6" fill="%s"/>' % (x - 3, y + 15, GRN), 8)
            f.add('<path data-step="8" d="M%d,%d l4,-7 l4,7 z" fill="%s"/>' % (x + 23, y + 3, INK), 8)
    f = Fig("f7e", 440, 200, 430)
    P = dict(A=(220, 30), B=(130, 95), E=(310, 95), C=(80, 160), D=(180, 160), F=(360, 160))
    for k, (x, y) in P.items():
        f.node(k, k, x, y)
    for p, c in [("A", "B"), ("A", "E"), ("B", "C"), ("B", "D"), ("E", "F")]:
        f.edge(p, c)
    m(f, P)
    return f.svg("Figure 7-9 with the walk of Figures 7-10 to 7-13: go round the tree from the left of the root. Print a node when you pass its <b>left dot</b> for preorder (A B C D E F), its <b>bottom square</b> for inorder (C B D A E F) and its <b>right triangle</b> for postorder (C D B F E A).",
                 "圖 7-9 加上圖 7-10～7-13 的「繞行」：從根的左邊開始沿著樹繞一圈。經過節點左邊的圓點就印出＝前序（A B C D E F）；經過下方方塊＝中序（C B D A E F）；經過右邊三角＝後序（C D B F E A）。")


def fig_bfs():
    def m(f, P):
        for y, lab in [(30, "A"), (95, "B E"), (160, "C D F")]:
            f.add('<path data-step="7" d="M40,%d H420" stroke="%s" stroke-width="1.3" stroke-dasharray="6 5" marker-end="url(#f7qa)"/>' % (y - 20, RED), 7)
        f.add(T(30, 194, "queue: A → B E → E C D → C D F → D F → F → empty", 8, 11, RED, "start", fam="Liberation Mono, monospace"), 8)
    f = Fig("f7q", 440, 200, 430)
    P = dict(A=(220, 30), B=(130, 95), E=(310, 95), C=(80, 160), D=(180, 160), F=(360, 160))
    for k, (x, y) in P.items():
        f.node(k, k, x, y)
    for p, c in [("A", "B"), ("A", "E"), ("B", "C"), ("B", "D"), ("E", "F")]:
        f.edge(p, c)
    m(f, P)
    return f.svg("Figure 7-14: breadth-first traversal, level by level, left to right: A B E C D F. A depth-first traversal uses a stack (recursion); breadth-first uses a queue.",
                 "圖 7-14：廣度優先走訪，一層一層、由左到右：A B E C D F。深度優先用堆疊（遞迴），廣度優先用佇列。")


def fig_expr():
    f = Fig("f7x", 560, 230, 520)
    P = {"p1": (170, 30, "+", "op"), "m": (110, 85, "*", "op"), "d": (235, 85, "d", "leaf"), "a": (60, 140, "a", "leaf"), "p2": (165, 140, "+", "op"), "b": (120, 195, "b", "leaf"), "c": (210, 195, "c", "leaf")}
    for k, (x, y, lab, kind) in P.items():
        f.node(k, lab, x, y, kind)
    for p, c in [("p1", "m"), ("p1", "d"), ("m", "a"), ("m", "p2"), ("p2", "b"), ("p2", "c")]:
        f.edge(p, c)
    rows = [("Expression", "a * (b + c) + d"), ("Infix (inorder)", "((a * (b + c)) + d)"), ("Postfix (postorder)", "a b c + * d +"), ("Prefix (preorder)", "+ * a + b c d")]
    for i, (k, v) in enumerate(rows):
        y = 50 + i * 44
        f.add(T(300, y, k, 8 + i, 11, MUT, "start"), 8 + i)
        f.add(T(300, y + 18, v, 8 + i, 14, RED if i else INK, "start", "700", "Liberation Mono, monospace"), 8 + i)
    return f.svg("Figure 7-15: the expression a * (b + c) + d and its tree. Leaves (squares) are operands; the root and the internal nodes (circles) are operators; each subtree is a subexpression. The three traversals give the three formats.",
                 "圖 7-15：運算式 a * (b + c) + d 和它的運算式樹。葉（方塊）是運算元；根和內部節點（圓圈）是運算子；每棵子樹是一個子運算式。三種走訪得到三種格式。")


def fig_gen2bin():
    f = Fig("f7g", 640, 250, 620)
    P = dict(A=(150, 30), B=(60, 100), E=(150, 100), F=(240, 100), C=(30, 170), D=(90, 170), G=(190, 170), H=(240, 170), I=(290, 170))
    for k, (x, y) in P.items():
        f.node(k, k, x, y, step=0)
    for p, c in [("A", "B"), ("A", "E"), ("A", "F"), ("B", "C"), ("B", "D"), ("F", "G"), ("F", "H"), ("F", "I")]:
        f.edge(p, c, step=0)
    f.add(T(160, 210, "(a) the general tree", 0, 12, MUT), 0)
    Q = dict(A=(400, 24), B=(380, 62), C=(350, 100), D=(390, 138), E=(440, 100), F=(480, 138), G=(450, 176), H=(500, 206), I=(550, 236))
    Q = {k: (x + 40, y) for k, (x, y) in Q.items()}
    for k, (x, y) in Q.items():
        f.node("b" + k, k, x, y, step=None)
    left = [("A", "B"), ("B", "C"), ("F", "G")]
    right = [("C", "D"), ("B", "E"), ("E", "F"), ("G", "H"), ("H", "I")]
    for p, c in left:
        f.edge("b" + p, "b" + c, arrow=True, label="L")
    for p, c in right:
        f.edge("b" + p, "b" + c, arrow=True, color=RED, label="R")
    f.add(T(470, 246, "(e) the binary tree", 2, 12, MUT), 2)
    f.add('<path data-step="2" d="M300,110 H345" stroke="%s" stroke-width="2" marker-end="url(#f7ga)"/>' % INK, 2)
    # depths for the binary part: steps run along the conversion order
    order = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
    for i, k in enumerate(order):
        f.nodes["b" + k]["step"] = 3 + 2 * i
    for e in f.edges:
        if e["p"].startswith("b"):
            e["step"] = 2 + 2 * order.index(e["c"][1:])
    return f.svg("Figure 7-17: converting a general tree to a binary tree. Each node's <b>leftmost child</b> becomes its left subtree (black L); its <b>next sibling</b> becomes its right subtree (red R); every other branch is deleted.",
                 "圖 7-17：一般樹轉成二元樹。每個節點的「最左邊的孩子」變成左子樹（黑色 L）；它的「下一個兄弟」變成右子樹（紅色 R）；其他分支全部刪掉。")


def fig_insert():
    W, H = 640, 175
    out = ['<figure class="fig"><svg viewBox="0 0 %d %d" width="620" xmlns="http://www.w3.org/2000/svg" %s role="img">' % (W, H, FONT)]
    def gt(cx, kids_top, kids_b, new, title, st):
        s = []
        xs = [cx - 70 + i * (140 / max(1, len(kids_top) - 1)) for i in range(len(kids_top))]
        s.append('<ellipse data-step="%d" cx="%d" cy="24" rx="15" ry="10" fill="#dbe8fb" stroke="%s"/>' % (st, cx, INK) + T(cx, 28, "A", st, 11, INK, weight="600"))
        for x, k in zip(xs, kids_top):
            nw = k in new
            s.append('<line data-step="%d" x1="%d" y1="34" x2="%d" y2="62" stroke="%s" stroke-width="1.3"%s/>' % (st + 1, cx, x, RED if nw else INK, ' stroke-dasharray="4 3"' if nw else ""))
            s.append('<ellipse data-step="%d" cx="%d" cy="72" rx="15" ry="10" fill="%s" stroke="%s"/>' % (st + 2, x, "#cfe9d4" if nw else "#dbe8fb", RED if nw else INK) + T(x, 76, k, st + 2, 11, INK, weight="600"))
        bx = xs[kids_top.index("B")]
        sp = 45 if len(kids_b) <= 3 else 72
        ys = [bx - sp + i * (2 * sp / max(1, len(kids_b) - 1)) for i in range(len(kids_b))]
        for x, k in zip(ys, kids_b):
            nw = k in new
            s.append('<line data-step="%d" x1="%d" y1="82" x2="%d" y2="110" stroke="%s" stroke-width="1.3"%s/>' % (st + 3, bx, x, RED if nw else INK, ' stroke-dasharray="4 3"' if nw else ""))
            s.append('<ellipse data-step="%d" cx="%d" cy="120" rx="15" ry="10" fill="%s" stroke="%s"/>' % (st + 4, x, "#cfe9d4" if nw else "#dbe8fb", RED if nw else INK) + T(x, 124, k, st + 4, 10, INK, weight="600"))
        s.append(T(cx, 160, title, st, 12, INK, weight="600"))
        return s
    out += gt(125, ["B", "E", "F", "N"], ["C", "D", "M"], {"N", "M"}, "FIFO: at the end", 0)
    out += gt(320, ["N", "B", "E", "F"], ["M", "C", "D"], {"N", "M"}, "LIFO: at the beginning", 5)
    out += gt(520, ["B", "E", "F"], ["BA", "C", "CA", "D", "DA"], {"BA", "CA", "DA"}, "Key-sequenced", 10)
    out.append('</svg><figcaption class="cap">Figures 7-18 to 7-20: inserting into a general tree (the user supplies the parent). FIFO adds N under A and M under B at the <b>end</b> of the sibling list, like a queue; LIFO adds them at the <b>beginning</b>; key-sequenced puts BA, CA and DA in key order among B\'s children.%s</figcaption></figure>' %
               zh("圖 7-18～7-20：一般樹的插入（使用者要給父節點）。FIFO 把 N 加在 A 底下、M 加在 B 底下兄弟串列的「最後」，像佇列；LIFO 加在「最前面」；依鍵值插入則把 BA、CA、DA 依鍵值順序放進 B 的孩子之間。"))
    return "".join(out)


def huff_tree():
    """Figure 7-24, the textbook's final Huffman tree with 0/1 branches."""
    f = Fig("f7h", 640, 290, 620)
    leaves = "A O S U I D E R N M C G K T".split()
    x0 = 30
    X = {k: x0 + i * 44 for i, k in enumerate(leaves)}
    Y = 250
    # internal nodes (x, y): built bottom up as in the slide
    N = {}
    def mid(a, b, y):
        return ((N[a][0] if a in N else X[a]) + (N[b][0] if b in N else X[b])) / 2, y
    N["AO"] = mid("A", "O", 210); N["SU"] = mid("S", "U", 210); N["ID"] = mid("I", "D", 210)
    N["SUID"] = mid("SU", "ID", 170); N["AOSUID"] = mid("AO", "SUID", 130)
    N["RN"] = mid("R", "N", 210); N["ERN"] = mid("E", "RN", 170)
    N["MC"] = mid("M", "C", 210); N["GK"] = mid("G", "K", 210); N["MCGK"] = mid("MC", "GK", 170); N["MCGKT"] = mid("MCGK", "T", 130)
    N["R1"] = mid("ERN", "MCGKT", 90); N["ROOT"] = mid("AOSUID", "R1", 40)
    kids = {"AO": "A O", "SU": "S U", "ID": "I D", "SUID": "SU ID", "AOSUID": "AO SUID", "RN": "R N", "ERN": "E RN", "MC": "M C", "GK": "G K",
            "MCGK": "MC GK", "MCGKT": "MCGK T", "R1": "ERN MCGKT", "ROOT": "AOSUID R1"}
    W = dict(E=15, T=12, A=10, O=8, R=7, N=6, S=5, U=5, I=4, D=4, M=3, C=3, G=2, K=2)
    def w(k):
        return W[k] if k in W else sum(w(c) for c in kids[k].split())
    for k in leaves:
        f.node(k, k, X[k], Y, "op")
    for k, (x, y) in N.items():
        f.node(k, str(w(k)), round(x), y, "hf")
    for p, cs in kids.items():
        l, r = cs.split()
        f.edge(p, l, label="0")
        f.edge(p, r, label="1")
    # draw top-down: root first, children after their branch
    return f, W


def fig_huff():
    f, W = huff_tree()
    codes = dict(A="000", O="001", S="0100", U="0101", I="0110", D="0111", E="100", R="1010", N="1011", M="11000", C="11001", G="11010", K="11011", T="111")
    f.h = 330
    items = list(codes.items())
    for i, (k, c) in enumerate(items):
        x = 40 + (i % 7) * 86
        y = 290 + (i // 7) * 20
        f.add(T(x, y, "%s = %s" % (k, c), 12, 12, INK, "start", "600", "Liberation Mono, monospace"), 12)
    return f.svg("Figure 7-24: Huffman code assignment for the weights of Table 7-2 (the number in each node is its total weight, 86 at the root). Left branch 0, right branch 1; a character's code is the bits on the path from the root, e.g. A = 000, G = 11010.",
                 "圖 7-24：用表 7-2 的權重建出的霍夫曼碼（節點裡的數字是總權重，根是 86）。左分支 0、右分支 1；一個字元的編碼就是從根走到它路上的位元，例如 A = 000、G = 11010。")


# ---------------- page ----------------
def alg(id_, menu, num, name, zh_name, slide, body):
    return ('<div class="algp" data-alg="%s" data-menu="%s" hidden>\n<h4 class="alg"><span class="an">Algorithm %s</span>%s<span class="sl">Slide %s</span><span class="zhn">%s</span></h4>\n%s\n'
            '<div class="algback"><button class="btn" type="button" data-alg-back>↑ Back to menu</button></div>\n</div>\n') % (id_, menu, num, name, slide, zh_name, body)


def card(id_, num, name, zh_name, slide):
    return '<button type="button" class="algcard" role="listitem" data-alg-open="%s"><span class="an">Algorithm %s</span><b>%s</b><span class="zhn2">%s</span><span class="sl">Slide %s</span></button>' % (id_, num, name, zh_name, slide)


def pre(code, cap):
    return "<pre>%s\n<span class=\"c\">%s</span></pre>" % (code, cap)


H = []
add = H.append
add('<section role="tabpanel" class="view" id="ch7" hidden><div class="vhead"><div class="pcb" data-pcb="ch7" role="img"></div><h1>Ch7 Introduction to Trees<span class="zhn">樹的介紹</span></h1>'
    '<p>Tree terms (degree, root, leaf, level, height, subtree), binary trees and their height and balance, the four traversals, expression trees, general trees and the Huffman code. After reading, do the multiple choice and the written part at the bottom. (Ch6 is not on the exam.)'
    + zh("樹的名詞（分支度、根、葉、層級、高度、子樹）、二元樹的高度與平衡、四種走訪、運算式樹、一般樹、霍夫曼編碼。讀完做最下面的選擇題和手寫題。（第六章不考。）") + '</p></div>')
add('<div class="box slmap"><span class="lbl">Slide map</span><a class="slk" href="#s7-1" data-sec-link="s7-1">7-1 Basic Tree Concepts</a> (3 to 17) → <a class="slk" href="#s7-2" data-sec-link="s7-2">7-2 Binary Trees</a> (18 to 27) → '
    '<a class="slk" href="#s7-3" data-sec-link="s7-3">7-3 Binary Tree Traversals</a> (28 to 48) → <a class="slk" href="#s7-4" data-sec-link="s7-4">7-4 Expression Trees</a> (49 to 59) → '
    '<a class="slk" href="#s7-5" data-sec-link="s7-5">7-5 General Trees</a> (60 to 67) → <a class="slk" href="#s7-6" data-sec-link="s7-6">7-6 Huffman Code</a> (68 to 76).</div>')
add('<div class="box zh"><span class="lbl">In plain words</span>Lists, stacks and queues are lines: each item has one next item. A tree branches: one item can lead to several. Think of a family tree or a folder tree, drawn upside down with the root at the top.'
    + zh("<b>白話</b> 串列、堆疊、佇列都是一直線：每個元素只有一個下一個。樹會分岔：一個元素可以接到好幾個。想成族譜或資料夾樹，倒過來畫，根在最上面。") + '</div>')

# 7-1
add('<h3 id="s7-1" data-sec="7-1">7-1 Basic Tree Concepts <span class="star">★★★</span>' + zh("樹的基本概念") + '</h3>')
add('<h4>Nodes, branches and degree <span class="sl">Slides 3 to 5</span>' + zh("節點、分支與分支度") + '</h4>')
add('<p><i>A tree consists of a finite set of elements, called <mark>nodes</mark>, and a finite set of directed lines, called <mark>branches</mark>, that connect the nodes.</i>'
    + zh("樹由有限個元素（節點）和連接節點的有限條有方向的線（分支）組成。") + '</p>')
add('<div class="tbl"><table><tr><th>Term</th><th class="l">Meaning</th></tr>'
    '<tr><td><b>Degree</b>' + zh("分支度") + '</td><td class="l"><i>The number of branches associated with a node.</i> <mark>degree = indegree + outdegree</mark>.' + zh("和一個節點相連的分支數；分支度 = 入分支度 + 出分支度。") + '</td></tr>'
    '<tr><td><b>Indegree</b>' + zh("入分支度") + '</td><td class="l">Branches <i>directed toward</i> the node.' + zh("指向這個節點的分支數。") + '</td></tr>'
    '<tr><td><b>Outdegree</b>' + zh("出分支度") + '</td><td class="l">Branches <i>directed away from</i> the node.' + zh("從這個節點指出去的分支數。") + '</td></tr>'
    '<tr><td><b>Root</b>' + zh("根") + '</td><td class="l">The first node (if the tree is not empty). <mark>The indegree of the root is zero</mark>; <mark>every other node has an indegree of exactly one</mark>. Any node can have an outdegree of zero, one or more.'
    + zh("第一個節點（樹不是空的時）。根的入分支度是 0；其他每個節點的入分支度剛好是 1。任何節點的出分支度可以是 0、1 或更多。") + '</td></tr></table></div>')
add(fig_tree())
add('<div class="box tip"><span class="lbl">Worked example</span>In Figure 7-1: A has indegree 0, outdegree 3, <b>degree 3</b>. F has indegree 1, outdegree 3, <b>degree 4</b>. C has indegree 1, outdegree 0, <b>degree 1</b>. Sum of all outdegrees = 8 = number of branches = number of nodes − 1.'
    + zh("<b>算一次</b> 圖 7-1：A 入 0、出 3，分支度 3。F 入 1、出 3，分支度 4。C 入 1、出 0，分支度 1。所有出分支度加起來 = 8 = 分支數 = 節點數 − 1。") + '</div>')
add('<h4>Terminology <span class="sl">Slides 7 to 14</span>' + zh("名詞") + '</h4>')
rows = [
    ("Leaf", "葉", "<i>Any node with an outdegree of zero.</i>", "出分支度為 0 的節點。", "C, D, E, G, H, I"),
    ("Internal node", "內部節點", "<i>A node that is not a root or a leaf</i> (in the middle of the tree).", "既不是根也不是葉的節點。", "B, F"),
    ("Parent", "父節點", "<i>Has successor nodes</i>: outdegree greater than zero.", "有後繼節點，出分支度大於 0。", "A, B, F"),
    ("Child", "子節點", "<i>A node with a predecessor</i>: indegree of one.", "有前驅節點，入分支度為 1。", "B, E, F, C, D, G, H, I"),
    ("Siblings", "兄弟", "<i>Two or more nodes with the same parent.</i>", "有同一個父節點的兩個以上節點。", "{B, E, F}, {C, D}, {G, H, I}"),
    ("Ancestor", "祖先", "<i>Any node in the path from the root to the node.</i>", "從根到該節點路徑上的節點。", "of G: A, F"),
    ("Descendant", "子孫", "<i>All nodes in the paths from a given node to a leaf.</i>", "從某節點往下到葉的路徑上所有節點。", "of F: G, H, I"),
    ("Path", "路徑", "A sequence of nodes, each adjacent to the next. <mark>Every node is reached by a unique path from the root.</mark>", "一串相鄰的節點；每個節點從根出發只有唯一一條路徑。", "A, F, H"),
    ("Level", "層級", "<i>Its distance from the root.</i> <mark>The root is at level 0</mark>, its children at level 1. Siblings are always at the same level, but nodes at the same level are not necessarily siblings.", "和根的距離；根在第 0 層。兄弟一定同層，但同層不一定是兄弟。", "D and G: level 2, not siblings"),
    ("Height", "高度", "<mark>The level of the leaf in the longest path from the root, plus 1.</mark> The height of an empty tree is −1 (some books: 0). Some texts call it <b>depth</b>.", "最長路徑上那片葉的層級 + 1。空樹的高度是 −1（有的書說 0）。有些書叫它深度。", "2 + 1 = 3"),
    ("Subtree", "子樹", "<i>Any connected structure below the root.</i> Its first node is its root and names it; <mark>a single node is a subtree</mark>.", "根以下任何相連的結構；第一個節點是子樹的根並用來命名；單一節點也是子樹。", "subtree B = B, C, D"),
]
add('<div class="tbl"><table><tr><th>Term</th><th class="l">Definition</th><th class="l">In Figure 7-1</th></tr>' + "".join(
    '<tr><td><b>%s</b>%s</td><td class="l">%s%s</td><td class="l">%s</td></tr>' % (a, zh(b), c, zh(d), e) for a, b, c, d, e in rows) + '</table></div>')
add(fig_subtree())
add('<p><b>Recursive definition</b> <span class="sl">Slide 14</span>: <i>a tree is a set of nodes that either <mark>is empty</mark>, or has a designated node, called the root, from which hierarchically descend <mark>zero or more subtrees, which are also trees</mark>.</i>'
    + zh("遞迴定義：樹是一組節點，要嘛是空的，要嘛有一個指定的節點叫根，根底下有零或多棵子樹，而子樹本身也是樹。") + '</p>')
add('<h4>Tree representation <span class="sl">Slides 15 to 17</span>' + zh("樹的表示法") + '</h4>')
add('<p>The slides show two of the book\'s formats. <b>General tree</b> (organization chart), e.g. Figure 7-4: Computer → Case, CPU, 3.5" Disk, …, CD-ROM; CPU → Controller, ALU, …, ROM. <b>Parenthetical listing</b>, the format used for algebraic expressions: <mark>each open parenthesis starts a new level; each closing parenthesis completes the current level and moves up one level</mark>. Figure 7-1 is'
    + zh("投影片列出書上的兩種格式。一般樹（組織圖），例如圖 7-4 電腦零件表。括號表示法，用在代數式：每個左括號開始新的一層；每個右括號結束目前這層、往上回一層。圖 7-1 寫成") + '</p>')
add('<div class="calc">A (B (C D) E F (G H I))</div>')
add(pre('<b>algorithm</b> ConvertToParen (val root &lt;node pointer&gt;,\n                       ref output &lt;string&gt;)\n   Convert a general tree to parenthetical notation.\n   <b>Pre</b>    root is a pointer to a tree node\n   <b>Post</b>   output contains parenthetical notation\n1 Place root in output\n2 <mark>if (root is a parent)</mark>\n   1 <mark>Place an open parenthesis in the output</mark>\n   2 ConvertToParen (root\'s first child)\n   3 loop (more siblings)\n      1 ConvertToParen (root\'s next child)\n   4 end loop\n   5 <mark>Place close parenthesis in the output</mark>\n3 end if\n4 return\n<b>end</b> ConvertToParen',
        "Algorithm 7-1　Convert general tree to parenthetical notation"))
add('<p>A leaf gets <b>no</b> parentheses: only a parent opens and closes one around its children.' + zh("葉不加括號：只有父節點才會在它的孩子外面加一對括號。") + '</p>')
add('<div class="lab" data-lab="gtree"></div>')

# 7-2
add('<h3 id="s7-2" data-sec="7-2">7-2 Binary Trees <span class="star">★★★</span>' + zh("二元樹") + '</h3>')
add('<p><mark><i>A binary tree is a tree in which no node can have more than two subtrees</i></mark>: a node can have zero, one or two subtrees, designated the <b>left subtree</b> and the <b>right subtree</b>. <i>A tree with no nodes</i> is the <b>null tree</b>.'
    + zh("二元樹：每個節點最多兩棵子樹（0、1 或 2 棵），分別叫左子樹和右子樹。沒有節點的樹叫空樹（null tree）。") + '</p>')
add(fig_binary())
add(fig_six())
add('<h4>Height and number of nodes <span class="sl">Slides 21 to 22</span>' + zh("高度與節點數") + '</h4>')
add('<div class="tbl"><table><tr><th>Given</th><th>Formula</th><th class="l">Why</th></tr>'
    '<tr><td>N nodes</td><td><mark><b>H<sub>max</sub> = N</b></mark></td><td class="l">The whole tree is built in one direction (Figure 7-6 g, h): one node per level.' + zh("整棵樹往同一方向長，每層一個節點。") + '</td></tr>'
    '<tr><td>N nodes</td><td><mark><b>H<sub>min</sub> = ⌊log<sub>2</sub>N⌋ + 1</b></mark></td><td class="l">Every level is as full as possible; level k holds at most 2<sup>k</sup> nodes.' + zh("每一層盡量填滿；第 k 層最多 2<sup>k</sup> 個節點。") + '</td></tr>'
    '<tr><td>height H</td><td><mark><b>N<sub>min</sub> = H</b></mark></td><td class="l">One node per level.' + zh("每層一個節點。") + '</td></tr>'
    '<tr><td>height H</td><td><mark><b>N<sub>max</sub> = 2<sup>H</sup> − 1</b></mark></td><td class="l">1 + 2 + 4 + … + 2<sup>H−1</sup>.' + zh("每層都滿。") + '</td></tr></table></div>')
add('<div class="box tip"><span class="lbl">Worked example</span>N = 8: H<sub>max</sub> = 8, H<sub>min</sub> = ⌊log<sub>2</sub>8⌋ + 1 = 3 + 1 = <b>4</b>. N = 7: H<sub>min</sub> = ⌊2.81⌋ + 1 = <b>3</b>. H = 4: N<sub>min</sub> = 4, N<sub>max</sub> = 2<sup>4</sup> − 1 = <b>15</b>.'
    + zh("<b>算一次</b> N = 8：最大高度 8，最小高度 ⌊log₂8⌋ + 1 = 4。N = 7：最小高度 ⌊2.81⌋ + 1 = 3。H = 4：最少 4 個節點，最多 2⁴ − 1 = 15 個。") + '</div>')
add('<div class="lab" data-lab="hcalc"></div>')
add('<h4>Balance <span class="sl">Slides 23 to 24</span>' + zh("平衡") + '</h4>')
add('<p>The <b>balance factor</b> is the difference in height between the left and right subtrees: <mark><b>B = H<sub>L</sub> − H<sub>R</sub></b></mark>. A tree is <b>balanced</b> (definition 1) if its balance factor is <b>0</b> and its subtrees are also balanced. The more common definition 2: <mark>balance factor −1, 0 or +1, and its subtrees are also balanced</mark>. The slide asks "what is <i>it</i>?": <b>every node</b>, because the rule is checked again on every subtree.'
    + zh("平衡因子 B = 左子樹高度 − 右子樹高度。定義 1：B 為 0 且子樹也平衡。較常用的定義 2：B 為 −1、0 或 +1，且子樹也平衡。投影片問「it 是什麼？」：是每一個節點，因為每棵子樹都要再檢查一次。") + '</p>')
add('<div class="box tip"><span class="lbl">Worked example</span>Figure 7-5: H<sub>L</sub> (subtree B) = 2, H<sub>R</sub> (subtree E) = 2, so B = 0 at A. At E: H<sub>L</sub> = 0 (empty), H<sub>R</sub> = 1, so B = −1. At B, C, D, F: 0. Every node is in {−1, 0, +1}, so the tree is balanced by definition 2 but <b>not</b> by definition 1 (E is −1).'
    + zh("<b>算一次</b> 圖 7-5：A 的左高 2、右高 2，B = 0。E 的左高 0（空）、右高 1，B = −1。B、C、D、F 都是 0。每個節點都在 {−1, 0, +1}，所以依定義 2 平衡，依定義 1 不平衡（E 是 −1）。") + '</div>')
add('<h4>Complete and nearly complete trees <span class="sl">Slides 25 to 26</span>' + zh("完整樹與近乎完整樹") + '</h4>')
add('<p>A <b>complete tree</b> ("full tree" in other books) <mark>has the maximum number of nodes for its height</mark>: the last level is full, N = 2<sup>H</sup> − 1. A tree is <b>nearly complete</b> ("complete tree" in other books) if <mark>it has the minimum height for its nodes and all nodes in the last level are found on the left</mark>.'
    + zh("完整樹（別的書叫 full tree）：以它的高度來說節點數最多，最後一層是滿的，N = 2ᴴ − 1。近乎完整樹（別的書叫 complete tree）：以它的節點數來說高度最小，而且最後一層的節點都靠左。") + '</p>')
add(fig_complete())
add('<h4>Binary tree structure <span class="sl">Slide 27</span>' + zh("二元樹的結構") + '</h4>')
add(pre("<b>Node</b>\n   leftSubTree    &lt;pointer to Node&gt;\n   data           &lt;dataType&gt;\n   rightSubTree   &lt;pointer to Node&gt;\n<b>End</b> Node", "Each node holds the data and two pointers"))

# 7-3
add('<h3 id="s7-3" data-sec="7-3">7-3 Binary Tree Traversals <span class="star">★★★</span>' + zh("二元樹的走訪") + '</h3>')
add('<p><i>A binary tree traversal requires that <mark>each node of the tree be processed once and only once</mark>.</i> Two approaches: <b>depth-first</b>, which <i>processes all descendants of a child before going on to the next child</i>, and <b>breadth-first</b>, where <i>each level is completely processed before the next level is started</i>.'
    + zh("二元樹走訪：每個節點都要處理，而且只處理一次。兩種方式：深度優先（先把一個孩子的所有子孫處理完，再換下一個孩子）和廣度優先（一層處理完再開始下一層）。") + '</p>')
add(fig_orders())
add('<p>N = node (root), L = left subtree, R = right subtree. For the tree of Figure 7-9:' + zh("N 是節點（根），L 是左子樹，R 是右子樹。用圖 7-9 這棵樹：") + '</p>')
add('<div class="tbl"><table><tr><th>Traversal</th><th>Order</th><th class="l">Result for Figure 7-9</th><th class="l">Uses</th></tr>'
    '<tr><td><b>Preorder</b>' + zh("前序") + '</td><td>N L R</td><td class="l mono"><mark><b>A B C D E F</b></mark></td><td class="l">recursion (stack)</td></tr>'
    '<tr><td><b>Inorder</b>' + zh("中序") + '</td><td>L N R</td><td class="l mono"><mark><b>C B D A E F</b></mark></td><td class="l">recursion (stack)</td></tr>'
    '<tr><td><b>Postorder</b>' + zh("後序") + '</td><td>L R N</td><td class="l mono"><mark><b>C D B F E A</b></mark></td><td class="l">recursion (stack)</td></tr>'
    '<tr><td><b>Breadth-first</b>' + zh("廣度優先") + '</td><td>level by level</td><td class="l mono"><mark><b>A B E C D F</b></mark></td><td class="l"><b>queue</b></td></tr></table></div>')
add(fig_euler())
add('<div class="box warn"><span class="lbl">Watch out</span>Inorder: E has <b>no left subtree</b>, so after A comes E (its empty left part prints nothing), then F. That is why inorder ends "A E F", not "A F E". In postorder E comes after F for the same reason.'
    + zh("中序：E 沒有左子樹，所以 A 之後是 E（空的左邊什麼都不印），再來才是 F，結尾是「A E F」不是「A F E」。後序同理，F 在 E 前面。") + '</div>')
add('<div class="algmenu" role="list" data-menu="m73">' + card("m73-1", "7-2", "preOrder", "前序走訪", "33") + card("m73-2", "7-3", "inOrder", "中序走訪", "37 to 38") + card("m73-3", "7-4", "postOrder", "後序走訪", "42") + card("m73-4", "7-5", "breadthFirst", "廣度優先走訪", "46") + '</div>')
add(alg("m73-1", "m73", "7-2", "preOrder", "前序走訪", "31 to 36",
        '<p><i>The root node is processed first, followed by the left subtree and then the right subtree.</i> Trees are recursive, so the traversal is recursive.' + zh("先處理根，再走左子樹，最後走右子樹。樹是遞迴的，所以走訪也寫成遞迴。") + '</p>' +
        pre("<b>algorithm</b> preOrder (val root &lt;node pointer&gt;)\n   Traverse a binary tree in node-left-right sequence.\n   <b>Pre</b>    root is the entry node of a tree or subtree\n   <b>Post</b>   each node has been processed in order\n1 if (root is not null)\n   1 <mark>process (root)</mark>\n   2 preOrder (root-&gt;leftSubtree)\n   3 preOrder (root-&gt;rightSubtree)\n2 end if\n3 return\n<b>end</b> preOrder", "Algorithm 7-2　Preorder traversal of a binary tree") +
        '<p>Processing order (Figure 7-10): A [B C D] [E ( ) F]. The recursion stops at a null pointer: <code>if (root is not null)</code> is the base case.' + zh("處理順序（圖 7-10）：A [B C D] [E ( ) F]。遇到 null 指標遞迴就停：if (root is not null) 是基本情況。") + '</p>'))
add(alg("m73-2", "m73", "7-3", "inOrder", "中序走訪", "37 to 40",
        '<p><i>The inorder traversal processes the left subtree first, then the root, and finally the right subtree.</i>' + zh("先走左子樹，再處理根，最後走右子樹。") + '</p>' +
        pre("<b>algorithm</b> inOrder (val root &lt;node pointer&gt;)\n   Traverse a binary tree in left-node-right sequence.\n   <b>Pre</b>    root is the entry node of a tree or subtree\n   <b>Post</b>   each node has been processed in order\n1 if (root is not null)\n   1 inOrder (root-&gt;leftSubtree)\n   2 <mark>process (root)</mark>\n   3 inOrder (root-&gt;rightSubtree)\n2 end if\n3 return\n<b>end</b> inOrder", "Algorithm 7-3　Inorder traversal of a binary tree") +
        '<p>Figure 7-12: C B D A E F.' + zh("圖 7-12：C B D A E F。") + '</p>'))
add(alg("m73-3", "m73", "7-4", "postOrder", "後序走訪", "41 to 44",
        '<p><i>It processes the left subtree first, then its right subtree, and finally the root node.</i> <mark>The root is processed after the subtrees.</mark>' + zh("先走左子樹，再走右子樹，最後處理根：根在子樹之後。") + '</p>' +
        pre("<b>algorithm</b> postOrder (val root &lt;node pointer&gt;)\n   Traverse a binary tree in left-right-node sequence.\n   <b>Pre</b>    root is the entry node of a tree or subtree\n   <b>Post</b>   each node has been processed in order\n1 if (root is not null)\n   1 postOrder (root-&gt;leftSubtree)\n   2 postOrder (root-&gt;rightSubtree)\n   3 <mark>process (root)</mark>\n2 end if\n3 return\n<b>end</b> postOrder", "Algorithm 7-4　Postorder traversal of a binary tree") +
        '<p>Figure 7-13: [C D B] [( ) F E] A = C D B F E A. In the three algorithms only the place of <code>process (root)</code> changes.' + zh("圖 7-13：[C D B] [( ) F E] A。三個演算法只差在 process (root) 放在第幾行。") + '</p>'))
add(alg("m73-4", "m73", "7-5", "breadthFirst", "廣度優先走訪", "45 to 48",
        '<p><i>Process all of the children of a node before proceeding with the next level.</i> <mark>Depth-first uses a stack (recursion uses a stack); breadth-first uses a queue.</mark>' + zh("先處理一個節點的所有孩子，再往下一層。深度優先用堆疊（遞迴就是用堆疊）；廣度優先用佇列。") + '</p>' +
        pre("<b>algorithm</b> breadthFirst (val root &lt;node pointer&gt;)\n   Process tree using breadth-first traversal.\n   <b>Pre</b>    root is a pointer to a tree node\n   <b>Post</b>   tree has been processed\n1 pointer = root\n2 loop (pointer not null)\n   1 process (pointer)\n   2 if (pointer-&gt;left not null)\n      1 <mark>enqueue (pointer-&gt;left)</mark>\n   3 end if\n   4 if (pointer-&gt;right not null)\n      1 <mark>enqueue (pointer-&gt;right)</mark>\n   5 end if\n   6 if (not emptyQueue)\n      1 <mark>dequeue (pointer)</mark>\n   7 else\n      1 pointer = null\n   8 end if\n3 end loop\n4 return\n<b>end</b> breadthFirst", "Algorithm 7-5　Breadth-first tree traversal") +
        '<div class="tbl"><table><tr><th>Process</th><th class="l">Enqueue</th><th class="l">Queue after (front → rear)</th><th class="l">Dequeue → pointer</th></tr>'
        '<tr><td>A</td><td class="l">B, E</td><td class="l">B E</td><td class="l">B</td></tr><tr><td>B</td><td class="l">C, D</td><td class="l">E C D</td><td class="l">E</td></tr>'
        '<tr><td>E</td><td class="l">F (no left child)</td><td class="l">C D F</td><td class="l">C</td></tr><tr><td>C</td><td class="l">—</td><td class="l">D F</td><td class="l">D</td></tr>'
        '<tr><td>D</td><td class="l">—</td><td class="l">F</td><td class="l">F</td></tr><tr><td>F</td><td class="l">—</td><td class="l">empty</td><td class="l">pointer = null, stop</td></tr></table></div>'))
add(fig_bfs())
add('<div class="lab" data-lab="travlab"></div>')

# 7-4
add('<h3 id="s7-4" data-sec="7-4">7-4 Expression Trees <span class="star">★★</span>' + zh("運算式樹") + '</h3>')
add('<p><i>An expression is a sequence of tokens</i>; a <b>token</b> is either an operand or an operator. We consider only binary arithmetic operators (<b>+ − * /</b>) in the form <b>operand-operator-operand</b>. <b>Properties of an expression tree</b>: it is a binary tree; <mark>each leaf is an operand</mark>; <mark>the root and internal nodes are operators</mark>; <mark>subtrees are subexpressions</mark> with the root being an operator.'
    + zh("運算式是一串 token，token 可以是運算元或運算子。只考慮二元運算子（+ − * /），形式是「運算元 運算子 運算元」。運算式樹的性質：是二元樹；每個葉是運算元；根和內部節點是運算子；子樹是子運算式，子樹的根是運算子。") + '</p>')
add('<div class="tbl"><table><tr><th>Traversal</th><th>Gives</th><th class="l">Parentheses</th></tr>'
    '<tr><td>Inorder</td><td><b>Infix</b></td><td class="l"><mark>Needed</mark>: an open parenthesis at the beginning and a close parenthesis at the end of each expression (each operator).' + zh("需要：每個子運算式（每個運算子）的前後加一對括號。") + '</td></tr>'
    '<tr><td>Postorder</td><td><b>Postfix</b></td><td class="l"><mark>Not required</mark>' + zh("不需要") + '</td></tr>'
    '<tr><td>Preorder</td><td><b>Prefix</b></td><td class="l"><mark>Not necessary</mark>' + zh("不需要") + '</td></tr></table></div>')
add(fig_expr())
add('<div class="algmenu" role="list" data-menu="m74">' + card("m74-1", "7-6", "infix", "中序（中置式）", "53 to 55") + card("m74-2", "7-7", "postfix", "後序（後置式）", "56 to 57") + card("m74-3", "7-8", "prefix", "前序（前置式）", "58 to 59") + '</div>')
add(alg("m74-1", "m74", "7-6", "infix", "中置式走訪", "53 to 55",
        '<p>An operand (leaf) is printed alone; an operator prints <mark>( left operator right )</mark>. Figure 7-16 walks the tree and prints <b>((a*(b+c))+d)</b>: the outer pair belongs to the root +, which the original expression did not need.' + zh("運算元（葉）直接印；運算子印成「( 左 運算子 右 )」。圖 7-16 印出 ((a*(b+c))+d)：最外面那對屬於根 +，原本的式子不需要它。") + '</p>' +
        pre("<b>algorithm</b> infix (val tree &lt;tree pointer&gt;)\n   Print the infix expression for an expression tree.\n   <b>Pre</b>    tree is a pointer to an expression tree\n   <b>Post</b>   the infix expression has been printed\n1 if (tree not empty)\n   1 <mark>if (tree-&gt;token is an operand)</mark>\n      1 print (tree-&gt;token)\n   2 else\n      1 <mark>print (open parenthesis)</mark>\n      2 infix (tree-&gt;left)\n      3 print (tree-&gt;token)\n      4 infix (tree-&gt;right)\n      5 <mark>print (close parenthesis)</mark>\n   3 end if\n2 end if\n3 return\n<b>end</b> infix", "Algorithm 7-6　Infix expression tree traversal")))
add(alg("m74-2", "m74", "7-7", "postfix", "後置式走訪", "56 to 57",
        '<p>Postorder: <b>a b c + * d +</b>. No parentheses: the order of the operators already says which is done first (Ch4 postfix evaluation).' + zh("後序：a b c + * d +。不用括號：運算子的位置已經決定先算哪個（第四章的後置式求值）。") + '</p>' +
        pre("<b>algorithm</b> postfix (val tree &lt;tree pointer&gt;)\n   Print the postfix expression for an expression tree.\n   <b>Pre</b>    tree is a pointer to an expression tree\n   <b>Post</b>   the postfix expression has been printed\n1 if (tree not empty)\n   1 postfix (tree-&gt;left)\n   2 postfix (tree-&gt;right)\n   3 <mark>print (tree-&gt;token)</mark>\n2 end if\n3 return\n<b>end</b> postfix", "Algorithm 7-7　Postfix traversal of an expression tree")))
add(alg("m74-3", "m74", "7-8", "prefix", "前置式走訪", "58 to 59",
        '<p>Preorder: <b>+ * a + b c d</b>. No parentheses are necessary.' + zh("前序：+ * a + b c d，不需要括號。") + '</p>' +
        pre("<b>algorithm</b> prefix (val tree &lt;tree pointer&gt;)\n   Print the prefix expression for an expression tree.\n   <b>Pre</b>    tree is a pointer to an expression tree\n   <b>Post</b>   the prefix expression has been printed\n1 if (tree not empty)\n   1 <mark>print (tree-&gt;token)</mark>\n   2 prefix (tree-&gt;left)\n   3 prefix (tree-&gt;right)\n2 end if\n3 return\n<b>end</b> prefix", "Algorithm 7-8　Prefix traversal of an expression tree")))
add('<div class="lab" data-lab="exprlab"></div>')

# 7-5
add('<h3 id="s7-5" data-sec="7-5">7-5 General Trees <span class="star">★★</span>' + zh("一般樹") + '</h3>')
add('<p><i>A general tree is a tree in which <mark>each node can have an unlimited outdegree</mark></i>: each node may have as many children as necessary. A general tree uses two relationships, <b>parent to child</b> and <b>sibling to sibling</b>, so it can be stored as a binary tree:'
    + zh("一般樹：每個節點的出分支度沒有限制，要幾個孩子都可以。一般樹用兩種關係：父到子、兄弟到兄弟，所以可以存成二元樹：") + '</p>')
add('<div class="tbl"><table><tr><th>Step</th><th class="l">Figure 7-17</th></tr><tr><td>(b)</td><td class="l"><mark>Identify the leftmost child</mark> of each node: it becomes the <b>left</b> pointer.' + zh("找出每個節點最左邊的孩子：變成左指標。") + '</td></tr>'
    '<tr><td>(c)</td><td class="l"><mark>Connect the siblings</mark> from left to right: each next sibling becomes the <b>right</b> pointer.' + zh("把兄弟由左到右連起來：下一個兄弟變成右指標。") + '</td></tr>'
    '<tr><td>(d)</td><td class="l"><mark>Delete the unneeded branches</mark> from a parent to its other children.' + zh("刪掉父節點到其他孩子的分支。") + '</td></tr>'
    '<tr><td>(e)</td><td class="l">The resulting binary tree, redrawn.' + zh("重畫後得到的二元樹。") + '</td></tr></table></div>')
add(fig_gen2bin())
add('<div class="box tip"><span class="lbl">Check</span>In the binary tree, the root A has <b>no right subtree</b> (the root has no siblings). Going right from a node lists its siblings (B → E → F); going left goes down one level.'
    + zh("<b>檢查</b> 轉出來的二元樹，根 A 一定沒有右子樹（根沒有兄弟）。往右走是在列兄弟（B → E → F）；往左走是往下一層。") + '</div>')
add('<div class="lab" data-lab="gtree" data-mode="bin"></div>')
add('<h4>Insertions and deletions <span class="sl">Slides 62 to 67</span>' + zh("插入與刪除") + '</h4>')
add('<p>To insert, <mark>the user must supply the parent</mark> of the new node. Given the parent, three rules:' + zh("插入時，使用者必須給新節點的父節點。給了父節點後有三種規則：") + '</p>')
add('<div class="tbl"><table><tr><th>Rule</th><th class="l">Where the new node goes</th></tr>'
    '<tr><td><b>FIFO</b></td><td class="l">At the <mark>end</mark> of the sibling list, like inserting at the rear of a queue.' + zh("兄弟串列的最後面，像佇列從尾端加入。") + '</td></tr>'
    '<tr><td><b>LIFO</b></td><td class="l">At the <mark>beginning</mark> of the sibling list, to process siblings in the opposite order in which they were created.' + zh("兄弟串列的最前面，讓兄弟的處理順序和建立順序相反。") + '</td></tr>'
    '<tr><td><b>Key-sequenced</b></td><td class="l"><mark>In key sequence</mark> among the siblings: start at the parent\'s first child, follow the sibling (right) pointers to the insertion point, then link the predecessor and successor (if any).' + zh("依鍵值順序放進兄弟之間：從父節點的第一個孩子開始，沿兄弟（右）指標找到插入點，再接好前後節點。") + '</td></tr></table></div>')
add(fig_insert())
add('<p><b>Deletion</b>: <mark>a node may be deleted only if it is a leaf</mark>. If it has children, the program gives an error and the node cannot be deleted until its children are deleted (the user\'s job). Alternatively, the application could delete the children first and then the node.'
    + zh("刪除：只有葉節點能刪。有孩子的節點，程式會給錯誤訊息，要等它的孩子都刪掉才能刪（使用者的責任）。另一種做法是程式先刪孩子再刪該節點。") + '</p>')

# 7-6
add('<h3 id="s7-6" data-sec="7-6">7-6 Huffman Code <span class="star">★★★</span>' + zh("霍夫曼編碼") + '</h3>')
add('<p><b>ASCII</b> (American Standard Code for Information Interchange) uses <b>7 bits</b> per character; <b>EBCDIC</b> (Extended Binary Coded Decimal Interchange Code) uses <b>8 bits</b>. <mark>Every character uses the same number of bits</mark>, although "E" occurs far more often than "Z". The <b>Huffman code</b> <mark>assigns shorter codes to characters that occur more frequently and longer codes to those that occur less frequently</mark>, so the whole transmission is shorter than with fixed-length codes: a popular data compression.'
    + zh("ASCII 每個字元 7 位元，EBCDIC 8 位元：每個字元位元數一樣，雖然 E 比 Z 常出現得多。霍夫曼碼讓常出現的字元用短碼、少出現的用長碼，整體傳輸比固定長度短，是常用的資料壓縮法。") + '</p>')
add('<div class="tbl"><table><tr><th colspan="7">Table 7-2　Character weights (frequency of use)</th></tr><tr>' + "".join('<td><b>%s</b> = %02d</td>' % kv for kv in [("E", 15), ("T", 12), ("A", 10), ("O", 8), ("R", 7), ("N", 6), ("S", 5)]) + '</tr><tr>' + "".join('<td><b>%s</b> = %02d</td>' % kv for kv in [("U", 5), ("I", 4), ("D", 4), ("M", 3), ("C", 3), ("G", 2), ("K", 2)]) + '</tr></table></div>')
add('<p><b>Building the tree</b> (Figures 7-21 to 7-23):' + zh("建樹（圖 7-21～7-23）：") + '</p><ol>'
    '<li>Organize the whole character set into a row, ordered by frequency (highest to lowest, or the reverse).' + zh("把所有字元排成一列，依頻率由高到低（或反過來）。") + '</li>'
    '<li><mark>Find the two nodes with the smallest combined weights and join them into a third node</mark>, whose weight is the sum of the two.' + zh("找出權重最小的兩個節點，合併成一個新節點，新節點的權重是兩者相加。") + '</li>'
    '<li>Repeat step 2 until all nodes are combined into a single tree (the root weighs 86, the sum of all weights).' + zh("重複第 2 步，直到全部合成一棵樹（根的權重 86 = 所有權重的和）。") + '</li></ol>')
add('<div class="lab" data-lab="huffslide"></div>')
add('<div class="calc">G+K = 4 → M+C = 6 → I+D = 8 → S+U = 10 → (M C)+(G K) = 10 → R+N = 13 → A+O = 18 → (S U)+(I D) = 18 → (M C G K)+T = 22 → E+(R N) = 28 → (A O)+(S U I D) = 36 → (E R N)+(M C G K T) = 50 → 36+50 = 86</div>')
add(fig_huff())
add('<p><b>Assigning the codes</b> (Figure 7-24): <mark>0 on the left branch, 1 on the right branch</mark>, at every node. A character\'s code is the bits on the path from the root to it: <b>A = 000</b>, <b>G = 11010</b>.'
    + zh("給碼（圖 7-24）：每個節點的左分支給 0、右分支給 1。字元的編碼就是從根走到它的路上的位元：A = 000、G = 11010。") + '</p>')
add('<div class="box tip"><span class="lbl">Worked example</span>Total bits for the 86 characters of Table 7-2 = Σ weight × code length = 10·3 + 8·3 + (5+5+4+4)·4 + 15·3 + (7+6)·4 + (3+3+2+2)·5 + 12·3 = <b>309 bits</b>, about 3.6 bits per character. A fixed-length code for 14 characters needs 4 bits each: 344 bits; ASCII needs 7 × 86 = 602 bits.<br>'
    'Decoding 000100111: read from the root until you reach a leaf: 000 = A, 100 = E, 111 = T → <b>AET</b>. This works because <mark>no code is the beginning (prefix) of another</mark>: every character is a leaf.'
    + zh("<b>算一次</b> 表 7-2 共 86 個字元，總位元 = Σ 權重 × 碼長 = 309 位元，平均約 3.6 位元。14 個字元的固定長度碼要 4 位元：344 位元；ASCII 要 7 × 86 = 602 位元。解碼 000100111：從根往下走到葉就是一個字元：000 = A、100 = E、111 = T → AET。能這樣解是因為沒有任何一個碼是另一個碼的開頭（前綴）：每個字元都在葉上。") + '</div>')
add('<div class="box warn"><span class="lbl">Watch out</span>When two weights tie, a different choice gives a different tree and different codes, but the <b>total length stays the same</b> (309 here). In an exam, follow the slide\'s rule and its left/right placement, and check that the root weight equals the sum of all weights.'
    + zh("權重一樣時，選不同的節點會得到不同的樹和不同的碼，但總長度不變（這裡是 309）。考試照投影片的規則和左右放法，最後檢查根的權重等於全部權重的和。") + '</div>')
add('<div class="lab" data-lab="hufflab"></div>')

# summary & traps
add('<div class="sum"><b class="t">Chapter summary</b>' + zh("<b>Summary 本章總結</b>") + '<ul>'
    '<li>A tree is nodes + directed branches. Degree = indegree + outdegree. The root has indegree 0; every other node has indegree 1.' + zh("樹＝節點＋有方向的分支。分支度＝入＋出。根的入分支度 0，其他節點都是 1。") + '</li>'
    '<li>Leaf: outdegree 0. Internal node: not root, not leaf. Level: distance from the root (root = 0). Height = level of the deepest leaf + 1 (empty tree −1).' + zh("葉：出分支度 0。內部節點：非根非葉。層級：和根的距離（根是 0）。高度＝最深葉的層級 + 1（空樹 −1）。") + '</li>'
    '<li>Parenthetical listing: A (B (C D) E F (G H I)); only parents open and close parentheses.' + zh("括號表示法：A (B (C D) E F (G H I))；只有父節點加括號。") + '</li>'
    '<li>Binary tree: at most two subtrees, left and right. H<sub>max</sub> = N, H<sub>min</sub> = ⌊log<sub>2</sub>N⌋ + 1, N<sub>min</sub> = H, N<sub>max</sub> = 2<sup>H</sup> − 1.' + zh("二元樹：最多兩棵子樹（左、右）。最大高度 N、最小高度 ⌊log₂N⌋ + 1、最少節點 H、最多節點 2ᴴ − 1。") + '</li>'
    '<li>Balance factor B = H<sub>L</sub> − H<sub>R</sub>; balanced if every node has B in {−1, 0, +1}. Complete: last level full. Nearly complete: minimum height, last level filled from the left.' + zh("平衡因子 B = 左高 − 右高；每個節點都在 {−1, 0, +1} 就平衡。完整樹：最後一層滿。近乎完整：最小高度、最後一層從左邊填。") + '</li>'
    '<li>Preorder NLR, inorder LNR, postorder LRN (recursion, a stack); breadth-first level by level (a queue). Figure 7-9: ABCDEF, CBDAEF, CDBFEA, ABECDF.' + zh("前序 NLR、中序 LNR、後序 LRN（遞迴，用堆疊）；廣度優先一層一層（用佇列）。圖 7-9：ABCDEF、CBDAEF、CDBFEA、ABECDF。") + '</li>'
    '<li>Expression tree: leaves are operands, internal nodes operators. Inorder → infix (needs parentheses), postorder → postfix, preorder → prefix.' + zh("運算式樹：葉是運算元，內部節點是運算子。中序→中置式（要括號）、後序→後置式、前序→前置式。") + '</li>'
    '<li>General tree → binary tree: leftmost child = left pointer, next sibling = right pointer. Insert FIFO (end), LIFO (beginning) or by key; delete only leaves.' + zh("一般樹轉二元樹：最左孩子＝左指標，下一個兄弟＝右指標。插入有 FIFO（最後）、LIFO（最前）、依鍵值；只能刪葉。") + '</li>'
    '<li>Huffman: join the two smallest weights until one tree; left 0, right 1; frequent characters get short codes; no code is a prefix of another.' + zh("霍夫曼：一直合併最小的兩個權重直到剩一棵樹；左 0 右 1；常出現的字元碼短；沒有碼是別的碼的前綴。") + '</li></ul></div>')
add('<div class="trap"><b class="t">Common trap</b>' + zh("<b>易錯點</b>") + '<ul>'
    '<li>Degree is indegree <b>plus</b> outdegree, not just the number of children. For the root, degree = outdegree.' + zh("分支度是入＋出，不是只算孩子數。根的分支度＝出分支度。") + '</li>'
    '<li>Level starts at <b>0</b> at the root, but height counts nodes: a tree with levels 0 to 2 has height <b>3</b>.' + zh("層級從根的 0 開始，高度要再 + 1：有第 0 到 2 層的樹高度是 3。") + '</li>'
    '<li>Nodes on the same level are not necessarily siblings (D and G in Figure 7-1).' + zh("同一層不一定是兄弟（圖 7-1 的 D 和 G）。") + '</li>'
    '<li>H<sub>min</sub> uses the <b>floor</b> of log<sub>2</sub>N plus 1: N = 8 gives 4, not 3.' + zh("最小高度是 log₂N 取下整再 + 1：N = 8 是 4 不是 3。") + '</li>'
    '<li>"Complete" in these slides means every level full; other books call that "full" and use "complete" for nearly complete.' + zh("投影片的 complete 是每層都滿；別的書把它叫 full，而 complete 指近乎完整。") + '</li>'
    '<li>A missing child still has its place in the order: E in Figure 7-9 has no left child, so inorder gives A <b>E F</b> and postorder <b>F E</b> A.' + zh("缺的孩子在順序中還是占一個位置：圖 7-9 的 E 沒有左孩子，中序是 A E F，後序是 F E A。") + '</li>'
    '<li>Breadth-first uses a <b>queue</b>, depth-first a <b>stack</b>: don\'t swap them.' + zh("廣度優先用佇列，深度優先用堆疊，不要弄反。") + '</li>'
    '<li>Infix printing adds a pair of parentheses around <b>every</b> operator, including the root; postfix and prefix need none.' + zh("中置式每個運算子（含根）都加一對括號；後置式、前置式都不用。") + '</li>'
    '<li>In the binary form of a general tree, the right pointer is the next <b>sibling</b>, not the second child; the root never has a right subtree.' + zh("一般樹轉成二元樹後，右指標是下一個兄弟，不是第二個孩子；根一定沒有右子樹。") + '</li>'
    '<li>Huffman joins the two <b>smallest</b> weights, not the two largest or two neighbours; the root weight must equal the total weight.' + zh("霍夫曼合併的是最小的兩個權重，不是最大的或相鄰的；根的權重要等於總權重。") + '</li></ul></div>')
add('<div class="quiz" data-quiz="ch7"></div>\n<!--CHW7-->\n</section>')

open(os.path.join(HERE, "ds-final", "ch7.html"), "w", encoding="utf-8").write("\n".join(H) + "\n")
print("ch7.html", sum(len(x) for x in H))
