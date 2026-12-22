"""The 3 short questions of each OS final chapter part, as fill-in-the-blank: two in sentences, one on a figure.
Blank answers accept English or Chinese. Used by os_final_build.py (which also appends os_final_fill.js)."""
import json, html

def A(show, *alt): return [show, *alt]

def T(lines, blanks): return dict(lines=lines, b=blanks)

# figure helpers: viewBox width 640; blanks are [left, top, width] in viewBox units
def box(x, y, w, h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#d8a5d0" fill-opacity=".22" stroke="#9a5a8f" stroke-width="1.5"/>'
def tx(x, y, s, a="middle", size=14): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{size}" fill="currentColor">{s}</text>'
def ar(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#9a5a8f" stroke-width="1.8" marker-end="url(#{{m}})"/>'
def F(h, parts, blanks): return dict(h=h, svg="".join(parts), b=blanks)

INT = A("internal", "internal fragmentation", "內部", "內部碎片", "內部破碎", "內部碎裂", "內部斷裂")
EXT = A("external", "external fragmentation", "外部", "外部碎片", "外部破碎", "外部碎裂", "外部斷裂")

FILL = {
"ch6": [
 F(170, [box(10, 50, 110, 56), tx(65, 83, "CPU"), box(265, 50, 120, 56), tx(325, 83, "MMU"), box(520, 50, 110, 56), tx(575, 83, "memory unit"),
         ar(120, 78, 265, 78), ar(385, 78, 520, 78), tx(192, 104, "address"), tx(452, 104, "address")],
   [dict(at=[132, 36, 120], a=A("logical", "virtual", "logical address", "virtual address", "邏輯", "虛擬", "邏輯位址", "虛擬位址")),
    dict(at=[392, 36, 120], a=A("physical", "physical address", "實體", "物理", "實體位址", "物理位址"))]),
 T(["Allocated memory may be larger than requested; the unused part inside a partition is {0} fragmentation.",
    "Enough total free memory exists but it is not contiguous: this is {1} fragmentation."], [INT, EXT]),
 T(["A {0} is a small, fast associative memory that caches page-number-to-{1}-number translations.",
    "Without it, every data or instruction access needs {2} memory accesses."],
   [A("TLB", "translation look-aside buffer", "translation lookaside buffer", "轉譯後備緩衝區", "轉換旁觀緩衝區", "快表"),
    A("frame", "frames", "page frame", "框", "頁框", "欄", "frame number"), A("two", "2", "兩", "二", "兩次", "2次")]),
],
"ch7": [
 T(["Demand paging brings a page into memory only when it is {0}.",
    "A {1} swapper never swaps a page into memory unless that page will be needed; a swapper that deals with pages is called a {2}."],
   [A("needed", "referenced", "required", "accessed", "demanded", "需要", "需要時", "被需要", "被參考", "參考", "被存取", "用到"),
    A("lazy", "懶惰", "懶惰的", "惰性", "延遲"), A("pager", "分頁器", "分頁程式", "尋頁器", "呼叫器")]),
 T(["With some algorithms, the page-fault rate may {0} as the number of allocated frames increases. This is {1} anomaly.",
    "An example of such an algorithm is {2}."],
   [A("increase", "increases", "rise", "go up", "增加", "上升", "變高", "提高", "變多"),
    A("Belady's", "belady", "bélády", "bélády's", "belady’s", "貝拉迪", "畢雷地", "畢拉迪"), A("FIFO", "first in first out", "先進先出", "先進先出法")]),
 F(250, ['<path d="M60,190 C160,110 230,55 330,50 C400,48 425,68 445,108 C470,160 510,178 600,184" fill="none" stroke="#9a5a8f" stroke-width="3"/>',
         '<line x1="405" y1="42" x2="405" y2="196" stroke="#b3341f" stroke-dasharray="5 4" stroke-width="1.5"/>',
         ar(60, 196, 620, 196), ar(60, 196, 60, 25), tx(68, 28, "CPU utilization", "start", 12),
         tx(440, 225, "degree of", "end", 13), tx(520, 80, "(right of the line)", "middle", 12)],
   [dict(at=[450, 38, 140], a=A("thrashing", "thrash", "輾轉現象", "輾轉", "顛簸", "猛移")),
    dict(at=[448, 208, 180], a=A("multiprogramming", "multi-programming", "多元程式", "多元程式規劃", "多工程度", "多程式", "多元程式規畫"))]),
],
"ch8": [
 F(250, ['<circle cx="200" cy="125" r="105" fill="#d8a5d0" fill-opacity=".18" stroke="#9a5a8f" stroke-width="1.5"/>',
         '<circle cx="200" cy="125" r="68" fill="none" stroke="#9a5a8f" stroke-width="1.5" stroke-dasharray="5 4"/>',
         '<circle cx="200" cy="125" r="12" fill="#9a5a8f"/>', '<circle cx="200" cy="57" r="8" fill="#b3341f"/>', tx(200, 42, "target sector", size=12),
         box(330, 114, 60, 22), tx(360, 154, "head / arm", size=12), ar(330, 125, 270, 125),
         '<path d="M118,108 A84,84 0 0 1 170,48" fill="none" stroke="#9a5a8f" stroke-width="1.8" marker-end="url(#{m})"/>',
         tx(455, 70, "arm moves to the cylinder:", "start", 13), tx(455, 180, "disk turns to the sector:", "start", 13)],
   [dict(at=[455, 80, 175], a=A("seek time", "seek", "尋軌時間", "尋找時間", "搜尋時間", "尋道時間", "尋軌", "找軌時間")),
    dict(at=[455, 190, 175], a=A("rotational latency", "rotational delay", "latency", "rotation latency", "旋轉延遲", "旋轉延遲時間", "旋轉時間", "轉動延遲"))]),
 T(["{0} provides file access over an ordinary network, using protocols such as NFS and CIFS.",
    "A {1} is a separate network of storage arrays and hosts that gives {2}-level access."],
   [A("NAS", "網路附接儲存", "網路儲存裝置", "網路附加儲存"), A("SAN", "儲存區域網路", "儲存區域網絡"), A("block", "區塊", "塊")]),
 T(["An SSD is {0} memory with no moving parts.",
    "So it has no {1} time (no arm to move) and no {2} latency (no platter to spin)."],
   [A("nonvolatile", "non-volatile", "非揮發性", "非揮發", "非易失性", "非依電性"), A("seek", "尋軌", "尋找", "搜尋", "尋道"),
    A("rotational", "rotation", "旋轉", "轉動")]),
],
}

def render(ch, i, spec):
    """the inner HTML of one fill-in question and the accepted answers of its blanks"""
    def box_(j, style=""):
        return '<input class="fb%s" data-b="%d" aria-label="blank %d" placeholder="(%s)" autocomplete="off" autocapitalize="off" spellcheck="false"%s>' % (
            "" if style else " il", j, j + 1, "ABCDEFGH"[j], style)
    if "svg" in spec:
        m = "fm-%s-%d" % (ch, i)
        ans = [b["a"] for b in spec["b"]]
        svg = ('<svg viewBox="0 0 640 %d" role="img" aria-label="figure"><defs><marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="#9a5a8f"/></marker></defs>%s</svg>'
               % (spec["h"], m, spec["svg"].replace("{m}", m)))
        inputs = "".join(box_(j, ' style="left:%.2f%%;top:%.2f%%;width:%.2f%%"' % (b["at"][0] / 6.4, b["at"][1] / spec["h"] * 100, b["at"][2] / 6.4))
                         for j, b in enumerate(spec["b"]))
        return '<div class="ffwrap"><div class="ffig">%s%s</div></div>' % (svg, inputs), ans
    lines = []
    for l in spec["lines"]:
        for j in range(len(spec["b"])):
            l = l.replace("{%d}" % j, box_(j))
        lines.append('<p class="fl-line">%s</p>' % l)
    return "".join(lines), spec["b"]

def attr(ans):
    return html.escape(json.dumps(ans, ensure_ascii=False), quote=True)
