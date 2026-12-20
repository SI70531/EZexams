"""Quick read mode of the operating-systems final notes (built into operating-systems/final by os_final_build.py).
Same idea as econ_final_quick.py:
QK: one to three short Chinese bullets per section, shown under the section heading in Quick read.
QX: a one-line worked example under a bullet (section, bullet index); the numbers are the notes' own examples.
In Quick read the figures, tables, worked calculations (.calc + their p.q titles) and the "Common deduction" boxes stay;
lists, plain paragraphs, the plain-words / English-answer / tip boxes, details, algorithm card menus and interactive
widgets get class "fullonly" and show only in Full notes. The chapter summary, traps and exercises are never touched."""
import re

QK = {
'6.1': ["CPU 只能直接存取 <b>registers</b> 和 <b>main memory</b>；記憶體要好幾個 cycle（stall），所以中間放 <b>cache</b>。",
        "<b>base</b> = 最小合法實體位址、<b>limit</b> = 範圍大小；user mode 每次存取都由硬體檢查 <b>base ≤ addr &lt; base + limit</b>，否則 trap 給 OS。"],
'6.2': ["位址一路變：<b>symbolic</b>（變數名）→ <b>relocatable</b>（模組開頭第 14 byte）→ <b>absolute</b>（74014）。",
        "三個綁定時機：<b>compile time</b>（位置已知 → absolute code，位置一變就重編）、<b>load time</b>（relocatable code，載入時決定）、<b>execution time</b>（執行中可搬移，要硬體 MMU）。"],
'6.3': ["<b>logical（virtual）</b> = CPU 產生的；<b>physical</b> = 記憶體單元看到的。compile / load time 綁定兩者相同，execution time 綁定才不同。",
        "<b>MMU</b> 執行時把 logical 轉成 physical；最簡單的是 <b>relocation register</b>：physical = logical + relocation。",
        "<b>dynamic loading</b>：用到才載入，不需 OS 支援；<b>dynamic linking</b>：執行時靠 <b>stub</b> 找到記憶體中的 library（shared library），需要 OS 支援。"],
'6.4': ["<b>swapping</b>：把 process 暫時移到 <b>backing store</b>、之後再搬回 → 所有 process 加起來可以超過實體記憶體。",
        "swap 時間主要是<b>傳輸時間</b>，跟換的量成正比；<b>roll out, roll in</b> = 依 priority 換出低優先權的。"],
'6.5': ["連續配置：每個 process 一段連續記憶體；空的區塊叫 <b>hole</b>，釋放時相鄰 hole 會合併。",
        "<b>first-fit</b> 第一個夠大的；<b>best-fit</b> 夠大中最小的（剩最小的 hole）；<b>worst-fit</b> 最大的（剩最大的 hole）；best、worst 要掃整個 list。",
        "速度與空間利用：<b>first-fit、best-fit 都比 worst-fit 好</b>。"],
'6.6': ["<b>external</b>：總空間夠但不連續；<b>internal</b>：配給的比要的多，浪費在 partition 內部。",
        "<b>50-percent rule</b>：first-fit 配 N 個 block 約浪費 0.5N → 1/3 用不到。",
        "解外部碎片：<b>compaction</b>（要 execution-time 動態重定位才能做），或改用不連續配置（segmentation、paging）。"],
'6.7': ["logical address = <b>&lt;s, d&gt;</b>；segment table 每列有 <b>limit、base</b>；STBR 指向表、STLR = 段數。",
        "合法要 <b>s &lt; STLR</b> 且 <b>d &lt; limit</b> → physical = base + d，否則 trap。",
        "段長不一 → 有<b>外部碎片</b>；保護和共享以 segment 為單位。"],
'6.8': ["實體切成 <b>frame</b>、邏輯切成同樣大的 <b>page</b> → 可以不連續，<b>沒有外部碎片</b>，只有最後一頁的<b>內部碎片</b>。",
        "邏輯 2<sup>m</sup>、page 2<sup>n</sup> → <b>p 佔 m − n bits、d 佔 n bits</b>；p 查 page table 得 f，<b>physical = f × page size + d</b>。",
        "內部碎片 = page size − (process 大小 mod page size)；最壞 1 frame − 1 byte，平均半個 frame。"],
'6.9': ["page table 在記憶體（<b>PTBR</b>、<b>PTLR</b>）→ 每次存取要<b>兩次</b>記憶體 → 用 <b>TLB</b>（平行搜尋的快取）。",
        "<b>EAT = α(m + ε) + (1 − α)(2m + ε)</b>；miss 是 2m + ε，不是 m + ε。",
        "<b>ASID</b> 讓 TLB 不必每次 context switch 都 flush；page table 每列 <b>valid–invalid bit</b> 做保護；唯讀（reentrant）程式碼可以<b>共享</b>。"],
'6.10': ["page table 太大：32-bit、4 KB page、每列 4 B → 2<sup>20</sup> 列、4 MB → 三種結構。",
         "<b>hierarchical</b>：把 page table 再分頁（p1 | p2 | d）；64-bit 要太多層，不適合。",
         "<b>hashed</b>：VPN 做 hash、沿鏈比對（&gt; 32-bit 常用）；<b>inverted</b>：整個系統每個 frame 一列（pid, page），省記憶體但要搜尋、難共享。"],
'7.1': ["<b>virtual memory</b>：把邏輯記憶體和實體記憶體分開，只要一部分在記憶體就能跑 → 程式可以比實體記憶體大。",
        "好處：同時跑更多程式、I/O 少、process 建立快、可共享（shared library、fork）。實作方式：<b>demand paging</b>。"],
'7.2': ["<b>demand paging</b>：頁用到才載入（<b>lazy swapper / pager</b>）。",
        "<b>valid–invalid bit</b> = i 的頁被參考 → <b>page fault</b> → trap 給 OS。",
        "處理：不合法就 abort；合法就找 free frame → 排程讀磁碟 → 表設成 v → <b>重新執行</b>那條指令。"],
'7.3': ["<b>EAT = (1 − p) × ma + p × page fault time</b>；先把 ms 換成 ns。",
        "fault 是 ms 級、記憶體是 ns 級 → p 一定要非常小。"],
'7.4': ["<b>copy-on-write</b>：fork 後 parent、child 先共享頁，有人<b>寫</b>才複製那一頁 → 建立 process 更快。",
        "新頁來自 <b>zero-fill-on-demand</b> pool；<b>vfork()</b>：child 直接用 parent 的空間，給馬上 exec() 的程式用。"],
'7.5': ["沒有 free frame → 選一個 <b>victim</b> 換出；只有被改過（<b>dirty bit</b> = 1）才要寫回磁碟。",
        "所以一次 fault 最多 2 次頁傳輸（寫出 + 讀入）。",
        "評估演算法：用 <b>reference string</b> 跑，算 page fault 次數。"],
'7.6': ["<b>FIFO</b> 換最早進來的；會有 <b>Belady's anomaly</b>（frame 變多，fault 反而變多）。",
        "<b>OPT</b> 換未來最久不用的（最少、做不到，當基準）；<b>LRU</b> 換最久沒用的（counter 或 stack 實作）；LRU、OPT 是 stack algorithm，不會有 Belady。",
        "LRU 近似：<b>second-chance（clock）</b>：ref bit 1 → 清 0 跳過、0 → 換掉；enhanced 用 (ref, modify)，(0, 0) 最先換；<b>LFU / MFU</b> 依參考次數。"],
'7.7': ["<b>equal</b> 平均分；<b>proportional</b>：<b>a<sub>i</sub> = s<sub>i</sub> ÷ S × m</b>；priority 依優先權分。",
        "<b>global</b> 可搶別人的 frame（throughput 高，較常用）；<b>local</b> 只用自己的（每個 process 效能穩定）。"],
'7.8': ["<b>thrashing</b>：frame 不夠 → 一直 fault → CPU 使用率掉 → OS 又加 process → 更糟。原因：各 locality 加起來 &gt; 記憶體。",
        "<b>working set</b> = 最近 Δ 個參考用到的頁；<b>D = Σ WSS<sub>i</sub> &gt; m</b> → thrashing → 暫停一個 process。",
        "<b>PFF</b>：fault rate 高於上界就給 frame、低於下界就收回 frame。"],
'7.9': ["kernel 記憶體從 free pool 配：大小不一，有些要<b>實體連續</b>（給 device I/O）。",
        "<b>buddy system</b>：以 2 的次方對半切，合併快但有碎片；<b>slab</b>：每種資料結構一個 cache，沒有碎片、配置快。"],
'7.10': ["<b>prepaging</b>：比較省下的 s × α 次 fault 和白載的 s × (1 − α) 頁。",
         "<b>TLB reach = TLB size × page size</b>；加大 page size 或支援多種 page size 可以提高。",
         "程式的存取順序會影響 fault 次數；做 I/O 的頁要 <b>lock</b> 在記憶體（I/O interlock）。"],
'8.1': ["<b>positioning time = seek time + rotational latency</b>；平均 latency = 轉半圈。",
        "<b>一次 I/O = seek + latency + 大小 ÷ 傳輸率 + controller overhead</b>。",
        "<b>SSD</b> 沒有 seek 和 latency，快但貴；<b>tape</b> 容量大、隨機存取很慢，用來備份。"],
'8.2': ["磁碟 = 一維的 <b>logical block</b> 陣列（最小傳輸單位）。",
        "<b>sector 0</b> = 最外圈 cylinder 第一個 track 的第一個 sector；先走完 track → 同 cylinder 其他 track → 由外往內。"],
'8.3': ["<b>host-attached</b>：經 I/O bus（SCSI、FC）；<b>NAS</b>：經網路掛遠端檔案系統（NFS、CIFS，RPC over TCP/UDP）；<b>iSCSI</b>：用 IP 網路傳 SCSI。",
        "<b>SAN</b>：多台 host、多個 storage array 都接在 FC switch 上，加減儲存很彈性。"],
'8.4': ["目標：降低 <b>seek time</b>（≈ seek distance）、提高 <b>disk bandwidth</b>。",
        "<b>FCFS</b> 照順序；<b>SSTF</b> 選最近的（可能 starvation）；<b>SCAN</b> 走到底再回頭；<b>C-SCAN</b> 走到底直接跳回開頭、回程不服務；<b>LOOK / C-LOOK</b> 只走到最後一個請求。",
        "預設選 <b>SSTF 或 LOOK</b>；磁碟負載重時用 SCAN / C-SCAN（較少 starvation）。"],
'8.5': ["<b>striping</b> 提高效能、<b>mirroring / parity</b> 提高可靠性。",
        "RAID 0 只 striping；1 鏡像；5 parity 分散在各碟；6 兩組冗餘（P + Q）；<b>1+0</b>（先鏡像再 striping）比 0+1 可靠。",
        "鏡像的 <b>MTTDL = MTTF² ÷ (2 × MTTR)</b>；hot spare 縮短 MTTR。"],
'8.6': ["<b>stable storage</b>：資料永遠不會遺失；一次寫入有 successful、partial failure、total failure 三種結果。",
        "每個 logical block 存 <b>2 份</b>：先寫第一份，成功才寫第二份，兩份都成功才算完成。"],
}

QX = {
('6.1', 1): "CPU 送出的位址要先 ≥ base、再 &lt; base + limit，兩關都過才送到記憶體。",
('6.3', 1): "relocation = 14000、logical 346 → physical 14346。",
('6.4', 1): "100 MB、傳輸率 50 MB/s → 換出 2 s + 換入 2 s = 4 s。",
('6.5', 1): "holes 100K, 500K, 200K, 300K, 600K，依序要 212K, 417K, 112K, 426K：只有 best-fit 四個都放得下。",
('6.7', 1): "&lt;2, 53&gt;：53 &lt; 400 → 4300 + 53 = 4353；&lt;0, 1222&gt;：1222 ≥ 1000 → trap。",
('6.8', 1): "page 4 B，page 0 → 5、1 → 6、2 → 1、3 → 2：logical 13 = page 3、offset 1 → 2 × 4 + 1 = 9。",
('6.8', 2): "page 2,048 B、process 72,766 B = 35 頁 + 1,086 B → 36 個 frame，內部碎片 2,048 − 1,086 = 962 B。",
('6.9', 1): "α = 80%、ε = 20 ns、m = 100 ns → 0.8 × 120 + 0.2 × 220 = 140 ns；α = 99% → 121 ns。",
('6.10', 1): "32-bit、page 1 KB → | p1 12 | p2 10 | d 10 |。",
('7.3', 0): "ma 200 ns、fault 8 ms = 8,000,000 ns、p = 1/1000 → EAT = 200 + 7,999.8 = 8,199.8 ns，慢約 40 倍。",
('7.3', 1): "要變慢 &lt; 10%：220 &gt; 200 + 7,999,800 p → p &lt; 0.0000025（每 400,000 次存取不到一次 fault）。",
('7.6', 0): "1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5：3 frames 9 次 fault、4 frames 10 次。",
('7.6', 1): "7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1、3 frames：FIFO 15、OPT 9、LRU 12。",
('7.7', 0): "64 frames、s<sub>1</sub> = 10、s<sub>2</sub> = 127：10 ÷ 137 = 0.073 → × 64 = 4.672 → 約 5；127 ÷ 137 = 0.927 → × 64 = 59.328 → 約 59。",
('7.9', 1): "256 KB 的區塊要 21 KB → 256 → 128 → 64 → 32，給 32 KB（浪費 11 KB）。",
('7.10', 1): "64 個 entry × 4 KB = 256 KB。",
('7.10', 2): "int data[128][128]、一列一頁：逐欄跑 16,384 次 fault，逐列跑 128 次。",
('8.1', 1): "seek 5 ms + latency 4.17 ms + 4 KB ÷ 1 Gb/s ≈ 0.03 ms + 0.1 ms ≈ 9.30 ms（投影片寫 9.39 ms）。",
('8.4', 1): "head 53、queue 98, 183, 37, 122, 14, 124, 65, 67：FCFS 640、SSTF 236、SCAN（往 0）236、LOOK 208、C-SCAN（往 199）382（不算回程 183）、C-LOOK 322（不算回程 153）。",
('8.5', 2): "MTTF 100,000 h、MTTR 10 h → 100,000² ÷ 20 = 5 × 10⁸ h ≈ 57,000 年。",
}

_TAG = re.compile(r'<(/?)([a-zA-Z0-9]+)([^>]*?)(/?)>')
_VOID = {'br', 'img', 'hr', 'input', 'meta', 'link', 'circle', 'line', 'path', 'rect', 'polyline', 'polygon',
         'ellipse', 'stop', 'use', 'col', 'source', 'wbr'}


def children(s, start):
    """Top-level children of the <section> that opens at index start: list of (start, end, tag, opening tag)."""
    pos = s.index('>', start) + 1
    depth = 0
    out = []
    cur = None
    while True:
        m = _TAG.search(s, pos)
        if not m:
            raise Exception('unclosed section')
        close, tag, attrs, selfc = m.groups()
        tag = tag.lower()
        if depth == 0 and close and tag == 'section':
            return out
        if not close and not selfc and tag not in _VOID:
            if depth == 0:
                cur = [m.start(), tag, m.group(0)]
            depth += 1
        elif close:
            depth -= 1
            if depth == 0 and cur:
                out.append((cur[0], m.end(), cur[1], cur[2]))
                cur = None
        pos = m.end()


def _classes(op):
    m = re.search(r'class="([^"]*)"', op)
    return m.group(1).split() if m else []


def _hidden(tag, op):
    c = _classes(op)
    if tag in ('ul', 'ol', 'details'):
        return True
    if tag == 'p':
        return 'q' not in c
    if tag == 'div':
        if 'box' in c:
            return 'warn' not in c
        return bool({'widget', 'algmenu', 'algp'} & set(c))
    return False


CSS = """<style>/* Quick read (default) vs. full notes, operating-systems final */
.view .qk{margin:.4em 0 1em}
.view:not(.quick) .qk{display:none}
.view .qk .qx{display:block;margin:.15em 0 .35em;color:var(--muted);font-size:.92em}
.view.quick .fullonly{display:none!important}
.qkbar{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 0}
.qkbar .btn[aria-pressed="true"]{outline:2px solid currentColor}
</style>"""


def apply(s, chapters=('ch6', 'ch7', 'ch8')):
    for (sec, i) in QX:
        assert sec in QK and i < len(QK[sec]), (sec, i)
    seen = set()
    for c in chapters:
        a = s.index('<section role="tabpanel" class="view" id="%s"' % c)
        kids = children(s, a)
        edits = []
        sec = None
        block = []          # elements of the current section after its h3: (start, opening, hide?)
        def flush():
            # an h4 stays only if something after it (until the next h4 / h3) stays
            for k, (st, op, tag, hide) in enumerate(block):
                if tag == 'h4':
                    rest = []
                    for st2, op2, tag2, h2 in block[k + 1:]:
                        if tag2 == 'h4':
                            break
                        rest.append(h2)
                    hide = all(rest)
                if hide:
                    new = op.replace('class="', 'class="fullonly ', 1) if 'class="' in op else op[:-1] + ' class="fullonly">'
                    edits.append((st, st + len(op), new))
        for (st, en, tag, op) in kids:
            if tag == 'h3' and 'data-sec="' in op:
                flush()
                block = []
                sec = re.search(r'data-sec="([^"]+)"', op).group(1)
                assert sec in QK, sec
                seen.add(sec)
                ul = '<ul class="qk">' + ''.join(
                    '<li>%s%s</li>' % (x, ('<span class="qx">例：%s</span>' % QX[(sec, i)]) if (sec, i) in QX else '')
                    for i, x in enumerate(QK[sec])) + '</ul>'
                edits.append((en, en, ul))
                continue
            if sec is None:
                continue
            c2 = _classes(op)
            if tag == 'div' and {'sum', 'trap', 'quiz'} & set(c2):
                flush()
                block = []
                sec = None      # chapter summary, traps and exercises: never hidden
                continue
            block.append((st, op, tag, _hidden(tag, op)))
        flush()
        for st, en, rep in sorted(edits, key=lambda x: x[0], reverse=True):
            s = s[:st] + rep + s[en:]
    assert seen == set(QK), set(QK) - seen
    assert s.count('</head>') == 1
    return s.replace('</head>', CSS + '\n</head>', 1)
