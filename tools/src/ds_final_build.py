"""Builds data-structures/final/ (index.html, app.js, quiz.js) from tools/src/ds-final/chN.html (the notes) and
ds_labs.js (the interactive figures), using data-structures/midterm/ as the page template.
Run: python3 tools/src/ds_final_build.py
Add a chapter: write tools/src/ds-final/chN.html (end it with <!--CHWN--> after its quiz div) and add it to CHAPTERS below."""
import re, os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
MID = REPO + "/data-structures/midterm"
OUT = REPO + "/data-structures/final"
os.makedirs(OUT, exist_ok=True)

# (id, tab label, card title, card text)
CHAPTERS = [
    ("ch3", "Ch3 Lists (3-4+)", "Ch3 Linked Lists, 3-4 to 3-6", "From slide 68: the build-list program (menu, addNode, removeNode, printList), testing, append lists, array of lists, circularly, doubly and multilinked lists."),
    ("ch4", "Ch4 Stacks", "Ch4 Stacks", "Push, pop and stack top; the linked-list stack and its eight algorithms; reversing, parsing, infix to postfix, postfix evaluation, backtracking; array implementation."),
    ("ch5", "Ch5 Queues", "Ch5 Queues", "Enqueue, dequeue, queue front and rear; the linked-list queue and its eight algorithms; queuing theory; the taffy-store simulation and categorizing data."),
    ("ch7", "Ch7 Trees", "Ch7 Introduction to Trees", "Degree, root, leaf, level, height, subtree; binary trees, height formulas and balance; preorder, inorder, postorder and breadth-first; expression trees; general trees; Huffman code."),
]
IDS = [c[0] for c in CHAPTERS]
src = open(MID + "/index.html", encoding="utf-8").read()
lines = src.split("\n")

# ---------- chapter-end written block: same slots as the midterm's Ch3 block, filled by AI (assets/ezgenw.js) ----------
m = re.search(r'<div class="exam chw" data-exam="ch3w">.*?\n</div>\n(?=</section>)', src, re.S)
assert m, "ch3w block not found"
CHW = m.group(0).rstrip("\n")

# line-by-line explanations (tools/src/ds-final/explain.txt), placed right under the pseudocode they explain
def load_explain():
    import html as H
    blocks, cur = {}, None
    for line in open(os.path.join(HERE, "ds-final", "explain.txt"), encoding="utf-8").read().split("\n"):
        if line.startswith("@"):
            num, title = line[1:].split(" ", 1)
            cur = blocks[num] = {"title": title, "parts": []}
        elif cur is not None and line.strip():
            cur["parts"].append(line)
    def inl(t):
        # code chips first; bold (**…**) only outside them, so "print (**** …)" stays as written
        parts = re.split(r"(`[^`]+`)", t)
        return "".join("<code>%s</code>" % H.escape(x[1:-1], quote=False) if x.startswith("`") and x.endswith("`") and len(x) > 1
                       else re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", H.escape(x, quote=False)) for x in parts)
    out = {}
    for num, b in blocks.items():
        h, inlist = [], False
        for ln in b["parts"]:
            if ln.startswith("#"):
                if inlist: h.append("</ul>"); inlist = False
                h.append('<div class="exh">%s</div>' % H.escape(ln[1:]))
            elif ln.startswith("- "):
                if not inlist: h.append("<ul>"); inlist = True
                h.append("<li>%s</li>" % inl(ln[2:]))
            else:
                if inlist: h.append("</ul>"); inlist = False
                h.append("<p>%s</p>" % inl(ln))
        if inlist: h.append("</ul>")
        out[num] = '<details class="exp" open><summary>逐行拆解　Algorithm %s　%s</summary>%s</details>' % (num, H.escape(b["title"]), "".join(h))
    return out
EXPL = load_explain()
def add_explain(t):
    def put(m):
        cap = re.search(r"Algorithm (\d+-\d+)", m.group(0).rsplit('<span class="c">', 1)[-1])
        e = EXPL.get(cap.group(1), "") if cap else ""
        # code on the left (it stays on screen while you scroll), explanation on the right
        return '<div class="exsplit">' + m.group(0) + e + '</div>' if e else m.group(0)
    return re.sub(r"<pre>.*?</pre>", put, t, flags=re.S)

chapters = []
for c in IDS:
    t = open(os.path.join(HERE, "ds-final", c + ".html"), encoding="utf-8").read()
    t = add_explain(t)
    t = t.replace("<!--CHW%s-->" % c[2:], CHW.replace("ch3w", c + "w"))
    chapters.append(t)

# ---------- head ----------
hi = lines.index('<section role="tabpanel" class="view" id="home">')
head = "\n".join(lines[:hi])
desc = "資料與檔案結構期末考衝刺：Gilberg & Forouzan Ch3（3-4 起）、Ch4 堆疊、Ch5 佇列、Ch7 樹（Ch6 不考）講義、互動圖、選擇題與手寫題練習。"
head = head.replace("資料結構期中衝刺｜EZexams", "資料結構期末衝刺｜EZexams")
head = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*"', lambda mm: mm.group(1) + desc + '"', head)
head = head.replace("data-structures/midterm/", "data-structures/final/")

cards = "\n".join('  <div class="c"><b>%s</b>%s<br><button class="btn" data-go="%s">%s</button></div>' % (t, d, i, i.capitalize()) for i, _, t, d in CHAPTERS)
home = """<section role="tabpanel" class="view" id="home">
  <div class="vhead"><div class="pcb" data-pcb="home" role="img"></div><p class="vmeta">Final: <span data-examdate>TBA</span></p><h1>Data &amp; File Structures final prep</h1>
  <p>Gilberg &amp; Forouzan, Data Structures: A Pseudocode Approach (Prof. Su Kun-Liang's slides). The exam covers the chapters below: Ch3 from 3-4, Ch4, Ch5 and Ch7. <b>Ch6 is not on the exam.</b></p></div>
  <div class="countdown" id="countdown"></div>
  <div class="next" id="nextStep"></div>
  <h3>7-day study plan</h3>
<div class="plan" data-exam="2026-12-18">
<div class="day"><div class="d">Day</div><div class="t">Ch3 list processing, append and array of lists (Algorithms 3-11 to 3-21): read every line-by-line explanation.<br><button class="btn" data-go="ch3">Ch3</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch3 doubly, circular and multilinked lists with the interactive figures, then the Ch4 stack operations (4-1 to 4-8).<br><button class="btn" data-go="ch3">Ch3</button><button class="btn" data-go="ch4">Ch4</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch4 applications: reversing, decimal to binary, parentheses, infix to postfix, postfix evaluation, backtracking.<br><button class="btn" data-go="ch4">Ch4</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch5 queues: the eight operations, the taffy-store simulation and categorizing data.<br><button class="btn" data-go="ch5">Ch5</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch7 trees: terms, binary-tree height and balance, the four traversals. Trace each one by hand.<br><button class="btn" data-go="ch7">Ch7</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Ch7 expression trees, general trees and the Huffman code: the last new material. Build a Huffman tree by hand.<br><button class="btn" data-go="ch7">Ch7</button></div></div>
<div class="day"><div class="d">Day</div><div class="t">Review only, nothing new: Summary &amp; traps, redo the chapter exercises you got wrong, and for fill-in practice cover a pseudocode line and say it from the explanation.<br><button class="btn" data-go="traps">Summary &amp; traps</button><button class="btn" data-go="ch3">Ch3</button><button class="btn" data-go="ch4">Ch4</button><button class="btn" data-go="ch5">Ch5</button><button class="btn" data-go="ch7">Ch7</button></div></div>
</div>
<h3>Progress</h3>
  <table class="prog" id="progTable"></table>
  <p class="small">Answers and scores are saved only in this device's browser. Switching devices or clearing browsing data resets them.</p>
  <h3>How to study each chapter</h3>
  <div class="box zh"><span class="lbl">Markers</span>The notes follow the slide order. The slide number next to each heading lets you check the PDF; italic English is the slide wording. Boxes marked “Interactive” can be used hands-on. <mark>Highlighted</mark> text is wording or code to memorize first. ★★★ marks the most important sections. <b>Red boxes</b> mark common point deductions.</div>
  <div class="box tip"><span class="lbl">Answer tips</span><ul>
  <li>Multiple-choice options often change one or two words of the slide sentence (e.g., stack top <b>does not</b> delete the node); read carefully for NOT.</li>
  <li>For infix to postfix and postfix evaluation, write the stack after every token; the trace earns partial credit even if the final answer is wrong.</li>
  <li>Write pointer fill-ins with <code>-&gt;</code>, and in pushStack link the new node to the old top before moving top.</li></ul></div>
</section>
"""

traps = '<section role="tabpanel" class="view" id="traps" hidden><div class="vhead"><h1>Summary &amp; Common Traps<span class="zhn">各章總結與易錯點</span></h1><p>Every chapter\'s summary and common traps on one page, in chapter order. Read this the night before.<span class="zhn">把每一章的總結和易錯點集中在同一頁，照章節順序排列。考前一晚看這頁。</span></p></div><div id="trapsBody"></div></section>'

scope_css = """<style>
.scope{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:12px 0 20px}
.scope .c{border:1px solid var(--line);border-radius:10px;padding:12px 14px;background:var(--paper)}
.scope .c b{display:block;font-size:calc(16px*var(--ts,1));margin-bottom:4px}
</style>"""
head = head.replace("</head>", scope_css + "\n</head>", 1)
head = head.replace("</head>", '<script src="../../assets/ezexsplit.js" defer></script>\n</head>', 1)

ti = lines.index("</main>")
tail = "\n".join(lines[ti:])
tail = tail.replace('data-key="ds-midterm-v1"', 'data-key="ds-final-v1"')
tail = tail.replace("MC 40 + Fill-in Questions 20 + Quiz 40 = 100, like the exam", "MC 40 + Fill-in Questions 20 + Quiz 40 = 100, like the midterm")

page = head + "\n" + home + "\n" + "\n".join(chapters) + "\n" + traps + "\n\n" + tail
import re as _re  # answer boxes of the AI written questions (assets/ezfill.js); the mock exams are side-panel pages now
page, _n = _re.subn(r'(<script src="app\.js[^"]*"></script>)', r'<script src="../../assets/ezfill.js"></script>\n\1', page, count=1)
assert _n == 1, "app.js script tag not found"
open(OUT + "/index.html", "w", encoding="utf-8").write(page)

# ---------- quiz.js ----------
quiz = """/* data-structures final question bank (QUIZ).
   The chapter exercises are AI practice: questions are made one at a time from the chapter notes by the Worker and each answer is
   revealed only after you answer. Here each set only keeps how many slots it has (progress is saved by slot position, so these
   counts must not change). */
const EZSTUB=n=>Array.from({length:n},()=>({}));
const QUIZ = {
""" + ",\n".join(' "%s":EZSTUB(20)' % c for c in IDS) + "\n};\n"
open(OUT + "/quiz.js", "w", encoding="utf-8").write(quiz)

# ---------- app.js ----------
a = open(MID + "/app.js", encoding="utf-8").read()
def rep(old, new):
    global a
    assert old in a, old[:90]
    a = a.replace(old, new, 1)
def sub(pat, new, flags=0):
    global a
    a2 = re.sub(pat, new, a, count=1, flags=flags)
    assert a2 != a, pat[:90]
    a = a2
Q = lambda xs: ",".join('"%s"' % x for x in xs)
rep("/* data-structures midterm page logic", "/* data-structures final page logic (generated by tools/src/ds_final_build.py from the midterm's app.js)")
sub(r"const VIEWS=\[.*?\];", "const VIEWS=[" + ",".join('["%s","%s"]' % (i, l) for i, l, _, _ in [("home", "Home", 0, 0)] + CHAPTERS) + ',["traps","Summary & traps"]];')
sub(r"const EXMC=\{.*?\};", "const EXMC={};")
sub(r"const CHAPTERS=\[.*?\];", "const CHAPTERS=[" + Q(IDS) + "];")
sub(r"const EXAMS=\[.*?\];", "const EXAMS=[];")
rep("const EXAM_DAY=(window.EZDATES&&EZDATES.day())||new Date(2026,10,6);", "const EXAM_DAY=(window.EZDATES&&EZDATES.day())||null;")
rep("const EXAM_TAG='<span class=\"cdk\">EXAM '+(EXAM_DAY.getMonth()+1)+'/'+EXAM_DAY.getDate()+'</span>';",
    "const EXAM_TAG='<span class=\"cdk\">EXAM '+(EXAM_DAY?(EXAM_DAY.getMonth()+1)+'/'+EXAM_DAY.getDate():'TBA')+'</span>';")
rep('const KEY="ds-midterm-v1";', 'const KEY="ds-final-v1";')
sub(r"const PID=\{.*?\};", "const PID={home:0," + ",".join("%s:%s" % (c, c[2:]) for c in IDS) + ",traps:" + str(int(IDS[-1][2:]) + 1) + "};")
rep("return {state:\"running\",done:c,n:3};", "return {state:\"running\",done:c,n:CHAPTERS.length};")
sub(r'if\(window\.EZGEN\)EZGEN\.attach\(\{course:"Data Structures",s:"ds",ai:\[.*?\],fixed:\[.*?\],scope:\{.*?\},mock:\[.*?\],batch:\[.*?\],',
    'if(window.EZGEN)EZGEN.attach({course:"Data Structures",s:"dsf",ai:[' + Q(IDS) + '],')
rep("Data and File Structures midterm exam (Gilberg & Forouzan, Data Structures: A Pseudocode Approach; chapters: introduction/pseudocode/ADT/Big-O, searching and hashing, linked lists).",
    "Data and File Structures final exam (Gilberg & Forouzan, Data Structures: A Pseudocode Approach; chapters: linked lists (processing a list, append, array of lists, circular, doubly and multilinked lists) stacks and queues (queue algorithms, queuing theory, queue simulation, categorizing data), introduction to trees (tree terms, binary trees, traversals, expression trees, general trees, Huffman code); chapter 6 is not on the exam).")
rep("const days=Math.round((EXAM_DAY-today)/86400000);", "if(!EXAM_DAY){cd.innerHTML=EXAM_TAG+'<b>TBA</b><span>Exam date not announced yet</span>';}\n  const days=EXAM_DAY?Math.round((EXAM_DAY-today)/86400000):null;")
rep("cd.innerHTML=days>0?", "if(EXAM_DAY)cd.innerHTML=days>0?")
sub(r'\[\["ch1","Ch1 chapter exercises"\],\["ch2","Ch2 chapter exercises"\],\["ch3","Ch3 chapter exercises"\]\]',
    "[" + ",".join('["%s","%s chapter exercises"]' % (c, c.capitalize()) for c in IDS) + "]")
rep('p.textContent="All done. The day before the exam, read Review, then get some sleep.";ns.appendChild(p);const b=document.createElement("button");b.className="btn primary";b.textContent="Review";b.dataset.go="review";',
    'p.textContent="All chapters done. Read the Summary & traps tab the night before the exam.";ns.appendChild(p);const b=document.createElement("button");b.className="btn primary";b.textContent="Summary & traps";b.dataset.go="traps";')
# written blocks
sub(r'EZgenw\.attach\(\{course:"Data and File Structures",subject:"data-structures",s:"ds",(.*?)blocks:\[\n.*?\n  \]\.filter',
    lambda mm: 'EZgenw.attach({course:"Data and File Structures",subject:"data-structures",s:"dsf",' + mm.group(1) + "blocks:[\n" +
    ",\n".join("    blk(\"%sw\",\"%s\",[\"%s\"],document.querySelector('[data-exam=\"%sw\"]'),false)" % (c, c, c, c) for c in IDS) + "\n  ].filter", re.S)
rep('["ch1w","ch2w","ch3w"].forEach(key=>{', "[" + Q([c + "w" for c in IDS]) + "].forEach(key=>{")
# interactive figures
labs = open(os.path.join(HERE, "ds_labs.js"), encoding="utf-8").read()
rep("const LABS={", labs + "\nconst LABS={stackops,postfix,queueops,qsim,qcat,gtree,hcalc,travlab,exprlab,hufflab,huffslide,queens,")
open(OUT + "/app.js", "w", encoding="utf-8").write(a)
print("ok", len(page), len(a))
