"""Operating Systems final: two ready-made hard mock exams (Silberschatz 9th ed., Ch6 memory, Ch7 virtual memory, Ch8 mass storage).
Each: 7 short answers (4 pts = 28) and 8 essay questions (9 pts = 72). Total 100.
Page-fault counts and head movements were computed with a small script (FIFO / LRU / OPT, FCFS / SSTF / SCAN / LOOK / C-SCAN / C-LOOK)."""


def W(ch, pts, q, ans, rub):
    return {"ch": ch, "pts": pts, "q": q, "ans": ans, "rub": rub}


INTRO = ("Hard mock exam: 7 short-answer questions (28%) and 8 essay questions (72%) on Ch6 to Ch8. Start the 110-minute timer, "
         "write every step of each calculation (the method earns the points), then press Check on each question.")

N = r"(^|[^0-9.])%s([^0-9]|$)"  # a number on its own


def num(x):
    return N % x.replace(".", r"\.")


# ---------------------------------------------------------------- Mock A
A_SA = [
    W("Ch6", 4, "Explain internal and external fragmentation. Which one does paging suffer from, and which one does contiguous allocation with variable partitions suffer from? Name one remedy for external fragmentation and the condition it needs.",
      "• <b>Internal fragmentation</b>：配給的記憶體比要求的大，多出來的部分在分割區<b>內部</b>沒用到（例如頁的最後一頁沒填滿）。<br>• <b>External fragmentation</b>：總剩餘空間夠，但被切成很多不連續的小洞，放不下一個行程。<br>Paging 只有內部碎片（最後一頁）；可變分割的連續配置有外部碎片。<br>解法：<b>compaction</b>（把使用中的記憶體搬到一起），條件是位址綁定在<b>執行時期</b>（動態重定位）；另一個解法是讓位址空間不連續（paging、segmentation）。",
      [[1, "內部碎片定義", r"internal|內部"], [1, "外部碎片定義", r"external|外部"], [1, "paging 內部、可變分割外部", r"paging.{0,30}(internal|內部)|分頁.{0,20}內部"],
       [1, "compaction，需要執行時期重定位", r"compaction|壓縮|緊密"]]),
    W("Ch6", 4, "What is a TLB, and why do some TLBs store an address-space identifier (ASID) in each entry? What must the OS do on a context switch if the TLB has no ASIDs?",
      "TLB（translation look-aside buffer）是小而快的<b>關聯式記憶體</b>，快取最近用過的 page number → frame number，命中就不用讀記憶體裡的 page table。<br><b>ASID</b> 標示這個 entry 屬於哪個行程，讓 TLB 能同時存多個行程的轉換，並防止行程用到別人的轉換。<br>沒有 ASID：每次 context switch 都要<b>清空（flush）TLB</b>，否則新行程會用到舊行程的轉換。",
      [[1, "TLB 是快取頁轉換的快速關聯式記憶體", r"cache|快取|associative|關聯"], [2, "ASID 標示行程、同時存多個行程、保護", r"process|行程|protect|保護"],
       [1, "沒有 ASID 要 flush TLB", r"flush|清空|清除"]]),
    W("Ch7", 4, "Explain copy-on-write and why it makes <code>fork()</code> fast. What happens when the child writes to a shared page?",
      "fork() 時父子行程<b>先共用同一份頁</b>，把這些頁標成 copy-on-write，不必立刻複製整個位址空間，所以 fork 很快（特別是之後馬上 exec() 的情況）。<br>任一方<b>寫入</b>共用頁時才產生 page fault，OS 從 free-frame pool 拿一個 frame <b>複製那一頁</b>，寫入的行程改用自己的副本；沒被修改的頁繼續共用。",
      [[2, "父子先共用頁，不複製整個位址空間", r"share|共用|共享"], [2, "寫入時才複製那一頁", r"write|寫入|寫"]]),
    W("Ch7", 4, "What is Belady's anomaly? Which of FIFO, LRU and OPT can show it, and why can the others not?",
      "<b>Belady's anomaly</b>：配給的 frame 變多，page fault 數反而增加。<br><b>FIFO</b> 會發生。<b>LRU 和 OPT 不會</b>：它們是 <b>stack algorithm</b>，n 個 frame 時記憶體裡的頁集合一定是 n + 1 個 frame 時頁集合的子集，所以 frame 增加不會讓 fault 變多。",
      [[1, "frame 增加，fault 反而增加", r"increas|增加|更多"], [1, "FIFO 會發生", r"fifo"], [2, "LRU、OPT 是 stack algorithm（子集性質）", r"stack|堆疊|subset|子集"]]),
    W("Ch7", 4, "What causes thrashing, and how does the working-set model prevent it?",
      "<b>Thrashing</b>：行程分到的 frame 少於它正在使用的頁（locality 的大小），一直發生 page fault，大部分時間在換頁而不是執行。CPU 使用率下降，OS 若因此加入更多行程，會更嚴重。<br><b>Working-set model</b>：用視窗 Δ 內參考到的頁當作 working set，D = Σ WSSᵢ 為總需求。D 大於可用 frame 數 m 時，<b>暫停（swap out）某個行程</b>；有空間才加入新行程。這樣維持高多元程式程度又避免 thrashing。",
      [[2, "原因：frame 少於 locality，頻繁換頁", r"locality|frame|page fault|換頁"], [1, "working set 用視窗 Δ", r"Δ|delta|window|視窗"],
       [1, "總需求大於 frame 數就暫停行程", r"suspend|swap|暫停|換出"]]),
    W("Ch8", 4, "Why can SSTF starve requests? Why do SCAN and C-SCAN avoid it, and why does C-SCAN give a more uniform wait time than SCAN?",
      "SSTF 每次選離讀寫頭最近的要求；如果近處一直有新要求，<b>遠的要求可能永遠等不到</b>（starvation），而且 SSTF 也不是最佳解。<br>SCAN 像電梯從一端掃到另一端，每一趟一定經過所有 cylinder，不會讓要求無限等待。<br>SCAN 回頭時剛經過的那一端要求很少，<b>等最久的要求在另一端</b>；C-SCAN 到底後直接跳回開頭、回程不服務，把 cylinder 當成環，每個位置的等待時間比較平均。",
      [[1, "SSTF 遠的要求可能一直等", r"starv|飢餓|far|遠"], [1, "SCAN 每趟掃過全部", r"end|一端|sweep|掃"], [2, "C-SCAN 回程不服務、環狀、等待較平均", r"return|回程|circular|環|uniform|平均"]]),
    W("Ch8", 4, "Compare RAID 1 and RAID 5: how each provides redundancy, the usable capacity with 6 disks of 2 TB, and which handles small random writes better.",
      "• <b>RAID 1</b>：mirroring，每顆資料碟有一顆複本。6 × 2 TB → 可用 <b>6 TB</b>。寫入只要寫兩份，小量隨機寫入較好。<br>• <b>RAID 5</b>：block-interleaved <b>distributed parity</b>，parity 分散在所有碟上。可用 (6 − 1) × 2 = <b>10 TB</b>。小量寫入要讀舊資料、舊 parity 再寫兩次（read-modify-write），較慢。<br>兩者都能承受一顆碟故障。",
      [[1, "RAID 1 是鏡像", r"mirror|鏡像|複本"], [1, "RAID 5 是分散式 parity", r"parity|同位"], [1, "容量 6 TB 和 10 TB", r"10\s*tb|10tb|10"],
       [1, "RAID 1 小量寫入較好（RAID 5 要 read-modify-write）", r"write|寫"]]),
]

A_ES = [
    W("Ch6", 9, "A system has 32-bit logical addresses, 4 KB pages and 4-byte page-table entries, and 1 GB of physical memory. (a) How many entries does a single-level page table have, and how large is it? (b) How many frames are there, and how many bits are in a physical address? (c) A two-level scheme uses an outer table indexed by p1 and inner tables indexed by p2, each inner table fitting exactly in one page. Give the bit split p1 / p2 / d.",
      "(a) offset d = log₂4096 = 12 位，頁號 32 − 12 = 20 位 → <b>2²⁰ ≈ 1M 個 entry</b>；大小 2²⁰ × 4 B = <b>4 MB</b>（每個行程）。<br>(b) 1 GB / 4 KB = 2³⁰ / 2¹² = <b>2¹⁸ = 262,144 個 frame</b>；實體位址 <b>30 位</b>（18 位 frame + 12 位 offset）。<br>(c) 一頁 4 KB 放 4096 / 4 = 1024 = 2¹⁰ 個 entry，所以 p2 = 10 位，p1 = 20 − 10 = 10 位：<b>p1 10 / p2 10 / d 12</b>。",
      [[2, "2²⁰ 個 entry", r"2\^?\s*20|2²⁰|1,?048,?576|1\s*m"], [2, "4 MB", r"4\s*mb"], [2, "2¹⁸ 個 frame、實體位址 30 位", r"30\s*(bit|位)"],
       [3, "10 / 10 / 12", r"10\s*/\s*10\s*/\s*12|p1\D{0,4}10.{0,12}p2\D{0,4}10.{0,12}12"]]),
    W("Ch6", 9, "Pages are 1 KB (1,024 bytes). The page table maps page 0 → frame 5, page 1 → frame 2, page 2 → frame 7; page 3 is invalid. Translate the logical addresses 500, 1500, 2100 and 3500 to physical addresses, or explain what happens.",
      "頁號 = ⌊位址 / 1024⌋，offset = 位址 mod 1024，實體位址 = frame × 1024 + offset。<br>• 500：頁 0、offset 500 → frame 5 → 5 × 1024 + 500 = <b>5620</b><br>• 1500：頁 1、offset 476 → frame 2 → 2048 + 476 = <b>2524</b><br>• 2100：頁 2、offset 52 → frame 7 → 7168 + 52 = <b>7220</b><br>• 3500：頁 3、offset 428 → valid-invalid bit 是 invalid → <b>trap 給 OS</b>（非法存取；若是合法但不在記憶體的頁則是 page fault）。",
      [[2, "500 → 5620", num("5620")], [2, "1500 → 2524", num("2524")], [2, "2100 → 7220", num("7220")], [3, "3500 → invalid，trap", r"trap|invalid|無效|非法|fault"]]),
    W("Ch6", 9, "A segment table is: segment 0 base 219 length 600; segment 1 base 2300 length 14; segment 2 base 90 length 100; segment 3 base 1327 length 580; segment 4 base 1952 length 96. Give the physical address for (0, 430), (1, 10), (2, 500), (3, 400) and (4, 112), or explain why there is none.",
      "offset 要小於 limit（length），合法就加上 base。<br>• (0, 430)：430 &lt; 600 → 219 + 430 = <b>649</b><br>• (1, 10)：10 &lt; 14 → 2300 + 10 = <b>2310</b><br>• (2, 500)：500 ≥ 100 → <b>trap（addressing error）</b><br>• (3, 400)：400 &lt; 580 → 1327 + 400 = <b>1727</b><br>• (4, 112)：112 ≥ 96 → <b>trap</b>",
      [[2, "(0,430) → 649", num("649")], [2, "(1,10) → 2310", num("2310")], [2, "(3,400) → 1727", num("1727")], [3, "(2,500)、(4,112) 超過 limit → trap", r"trap|error|錯誤|超過|illegal|非法"]]),
    W("Ch6", 9, "A paging system has a TLB with a 20 ns lookup and memory access of 100 ns (single-level page table). (a) What is the effective access time with a hit ratio of 85%? (b) What hit ratio is needed for an effective access time of at most 125 ns? (c) What is the effective access time at 85% if the page table has two levels?",
      "(a) hit：20 + 100 = 120；miss：20 + 100（page table）+ 100（資料）= 220。EAT = 0.85 × 120 + 0.15 × 220 = 102 + 33 = <b>135 ns</b>。<br>(b) α × 120 + (1 − α) × 220 ≤ 125 → 220 − 100α ≤ 125 → <b>α ≥ 0.95</b>（95%）。<br>(c) 兩層 page table，miss 要讀兩次 page table：20 + 100 + 100 + 100 = 320。EAT = 0.85 × 120 + 0.15 × 320 = 102 + 48 = <b>150 ns</b>。",
      [[3, "(a) 135 ns", num("135")], [3, "(b) 95%", r"0?\.95|95\s*%"], [3, "(c) 150 ns", num("150")]]),
    W("Ch7", 9, "For the reference string <code>1 2 3 4 2 1 5 6 2 1 2 3 7 6 3 2 1 2 3 6</code>, count the page faults for FIFO, LRU and OPT with 3 frames and with 4 frames (all frames start empty).",
      "<table class=\"ezfull\"><tr><th></th><th>FIFO</th><th>LRU</th><th>OPT</th></tr><tr><td>3 frames</td><td><b>16</b></td><td><b>15</b></td><td><b>11</b></td></tr><tr><td>4 frames</td><td><b>14</b></td><td><b>10</b></td><td><b>8</b></td></tr></table>一開始填滿 frame 的那幾次也算 fault。OPT 換掉未來最久才用到的頁；LRU 換掉最久沒用的頁；FIFO 換掉最早進來的頁。OPT 最少，但需要知道未來，只能當比較基準。",
      [[2, "FIFO 16 / 14", r"16[\s\S]{0,40}14|14[\s\S]{0,40}16"], [2, "LRU 15 / 10", r"15[\s\S]{0,40}10|10[\s\S]{0,40}15"], [2, "OPT 11 / 8", r"11[\s\S]{0,40}8"],
       [3, "寫出逐步的 frame 內容（自己檢查）", r"$^"]]),
    W("Ch7", 9, "Memory access time is 200 ns and servicing a page fault takes 8 ms. (a) Give the effective access time as a function of the page-fault rate p. (b) What is it for p = 0.001? (c) What p keeps the slowdown under 10%?",
      "(a) EAT = (1 − p) × 200 + p × 8,000,000 = <b>200 + 7,999,800 p</b>（ns）。<br>(b) p = 0.001：200 + 7,999.8 ≈ <b>8,199.8 ns ≈ 8.2 μs</b>，慢了約 40 倍。<br>(c) 200 + 7,999,800 p &lt; 220 → p &lt; 20 / 7,999,800 ≈ <b>2.5 × 10⁻⁶</b>，大約每 400,000 次存取不到 1 次 page fault。",
      [[3, "EAT = (1 − p)200 + p·8 ms", r"1\s*[-−]\s*p|7,?999,?800|8,?000,?000"], [3, "p = 0.001 時約 8.2 μs", r"8,?19\d|8\.2"], [3, "p < 2.5 × 10⁻⁶", r"2\.5|400,?000|0\.0000025"]]),
    W("Ch8", 9, "A disk has cylinders 0 to 199. The head is at 100 and moving toward larger cylinders. The queue is <code>23, 89, 132, 42, 187, 175, 30, 160, 61</code>. Give the total head movement for FCFS, SSTF, SCAN, LOOK, C-SCAN and C-LOOK (for C-SCAN and C-LOOK give it with and without the return jump).",
      "• FCFS：100 → 23 → 89 → 132 → 42 → 187 → 175 → 30 → 160 → 61 = <b>807</b><br>• SSTF：100 → 89 → 61 → 42 → 30 → 23 → 132 → 160 → 175 → 187 = <b>241</b><br>• SCAN：100 → 199（99）→ 23（176）= <b>275</b><br>• LOOK：100 → 187（87）→ 23（164）= <b>251</b><br>• C-SCAN：100 → 199（99）→ 跳回 0（199）→ 89（89）= <b>387</b>（不算回程 188）<br>• C-LOOK：100 → 187（87）→ 跳回 23（164）→ 89（66）= <b>317</b>（不算回程 153）",
      [[1, "FCFS 807", num("807")], [2, "SSTF 241", num("241")], [1, "SCAN 275", num("275")], [1, "LOOK 251", num("251")],
       [2, "C-SCAN 387（188）", num("387") + "|" + num("188")], [2, "C-LOOK 317（153）", num("317") + "|" + num("153")]]),
    W("Ch8", 9, "A disk spins at 7,200 RPM, the average seek time is 5 ms, the transfer rate is 1 Gb/s and the controller overhead is 0.1 ms. (a) What is the average rotational latency? (b) What is the average I/O time for a 4 KB block? (c) Which part dominates, and what does that mean for disk scheduling?",
      "(a) 一圈 = 60 / 7200 s = 8.33 ms；平均旋轉延遲 = 半圈 = <b>4.17 ms</b>。<br>(b) 傳輸 = 4 KB / 1 Gb/s = 4 / 131,072 s ≈ 0.03 ms。平均 I/O = 5 + 4.17 + 0.03 + 0.1 ≈ <b>9.30 ms</b>。<br>(c) <b>seek time 和旋轉延遲</b>佔了幾乎全部，傳輸時間很小。所以磁碟排程的目標是縮短 seek distance（seek time ≈ seek distance），提高磁碟頻寬。",
      [[3, "旋轉延遲 4.17 ms", r"4\.1[67]"], [3, "平均 I/O ≈ 9.3 ms", r"9\.[23]\d?"], [3, "seek 和旋轉延遲為主，排程要減少 seek", r"seek|尋"]]),
]

# ---------------------------------------------------------------- Mock B
B_SA = [
    W("Ch6", 4, "Memory has free partitions of 100, 500, 200, 300 and 600 KB (in order). Processes of 212, 417, 112 and 426 KB arrive in that order. Where does each go with best fit? With first fit, which process has to wait?",
      "<b>Best fit</b>（放進夠大的最小洞）：212 → 300（剩 88）；417 → 500（剩 83）；112 → 200（剩 88）；426 → 600。四個都放得下。<br><b>First fit</b>（第一個夠大的洞）：212 → 500（剩 288）；417 → 600（剩 183）；112 → 288（500 剩下的那塊）；426 找不到 ≥ 426 的洞，<b>426 要等</b>。",
      [[2, "best fit：212→300、417→500、112→200、426→600", r"426\D{0,10}600|600\D{0,10}426"], [2, "first fit 時 426 要等", r"426"]]),
    W("Ch6", 4, "What does an inverted page table store, what is its main advantage, and what is its main cost? How is the cost reduced?",
      "每個<b>實體 frame 一個 entry</b>，存 &lt;process-id, page-number&gt;；全系統只有一張表。<br>優點：page table 的記憶體大幅減少（和實體記憶體大小成正比，不是每個行程一張大表）。<br>缺點：轉換時要<b>搜尋整張表</b>，查詢很慢；也不容易做共享記憶體。<br>用 <b>hash table</b> 縮小搜尋範圍，再加上 TLB。",
      [[1, "每個 frame 一個 entry（pid, page）", r"frame|pid|process"], [1, "優點：省記憶體", r"memory|記憶體|space|空間"], [1, "缺點：要搜尋，慢", r"search|搜尋|slow|慢"], [1, "hash table", r"hash|雜湊"]]),
    W("Ch7", 4, "The reference string is <code>1 2 3 2 1 4 4 3 5 4</code> and the working-set window Δ = 5. Give the working set after the 5th reference and after the 10th reference. What does the working-set size tell the OS?",
      "• 第 5 次後：視窗是 1 2 3 2 1 → WS = <b>{1, 2, 3}</b>，大小 3。<br>• 第 10 次後：視窗是 4 4 3 5 4 → WS = <b>{3, 4, 5}</b>，大小 3。<br>WSS 近似行程目前的 locality，OS 給它至少 WSS 個 frame；總需求 D = Σ WSS 超過可用 frame 數就暫停一個行程，避免 thrashing。",
      [[1, "第 5 次 {1,2,3}", r"\{?\s*1\s*,\s*2\s*,\s*3\s*\}?"], [2, "第 10 次 {3,4,5}", r"\{?\s*3\s*,\s*4\s*,\s*5\s*\}?"], [1, "WSS 代表 locality / 需要的 frame 數", r"locality|frame|需要|需求"]]),
    W("Ch7", 4, "List the steps the OS takes to handle a page fault, from the trap to restarting the instruction.",
      "1. 存取的頁 valid-invalid bit 是 i → <b>trap</b> 給 OS。<br>2. 檢查內部表：非法參考就終止行程；合法但不在記憶體才繼續。<br>3. 找一個<b>空的 frame</b>（沒有就用置換演算法選 victim，dirty 的要寫回）。<br>4. 排程磁碟把那一頁<b>讀進</b> frame。<br>5. 讀完後<b>更新 page table</b>（frame 號、valid bit = v）。<br>6. <b>重新執行</b>造成 fault 的指令。",
      [[1, "trap 並檢查是否合法", r"trap|valid|合法|invalid"], [1, "找空的 frame（必要時置換）", r"free frame|frame|置換|victim"], [1, "從磁碟讀入、更新 page table", r"disk|磁碟|page table|頁表"],
       [1, "重新執行指令", r"restart|重新|再執行"]]),
    W("Ch7", 4, "A system has 62 free frames and two processes of 10 and 127 pages. How many frames does each get with equal allocation and with proportional allocation? What is the difference between global and local replacement?",
      "• 平均分配：各 <b>31</b> 個。<br>• 比例分配：10 / 137 × 62 ≈ <b>4</b>；127 / 137 × 62 ≈ <b>57</b>。<br>• <b>Global replacement</b>：可以從所有 frame（包括別的行程的）選 victim，throughput 較高，但行程的 fault 率受別人影響。<br>• <b>Local replacement</b>：只從自己的 frame 中選，表現較穩定，但可能有閒置的 frame 沒被利用。",
      [[1, "平均各 31", num("31")], [1, "比例 4 和 57", num("57")], [2, "global vs local 的差別", r"global|全域|local|區域"]]),
    W("Ch8", 4, "Compare NAS and SAN: what each one shares, over which network, and with which protocols.",
      "• <b>NAS</b>（network-attached storage）：透過一般的<b>LAN</b>（TCP/IP）分享<b>檔案</b>，用 NFS、CIFS 等協定，透過 RPC 存取。方便，但佔用網路頻寬、延遲較高。<br>• <b>SAN</b>（storage-area network）：在<b>獨立的儲存網路</b>（Fibre Channel switch）上分享<b>區塊</b>，多個主機接多個儲存陣列，有彈性、效能高，不佔一般網路。",
      [[1, "NAS 分享檔案", r"file|檔案"], [1, "NAS 走一般 LAN（NFS / CIFS）", r"lan|nfs|cifs|tcp"], [1, "SAN 分享區塊", r"block|區塊"], [1, "SAN 用獨立網路 / Fibre Channel", r"fibre|fiber|光纖|獨立|private|separate"]]),
    W("Ch8", 4, "What is stable storage? Describe how it is implemented with two physical copies and how recovery works after a failure.",
      "<b>Stable storage</b>：資料<b>永不遺失</b>的儲存。實作：每個邏輯區塊存在<b>兩個獨立故障的實體區塊</b>。<br>寫入：先寫第一份，成功後再寫第二份，兩份都成功才宣告完成。<br>復原：比對兩份。一份偵測到錯誤 → 用另一份覆蓋；兩份都沒錯但內容不同 → 用<b>第二份的內容覆蓋第一份</b>（或依規定順序以一份為準），讓兩份一致。",
      [[1, "資料不會遺失", r"never|不會|永不|lost"], [1, "兩個實體區塊", r"two|兩"], [1, "依序寫，第一份完成才寫第二份", r"first|第一|second|第二|順序"], [1, "復原時比對、修正", r"compare|比對|recover|復原|覆蓋"]]),
]

B_ES = [
    W("Ch6", 9, "A logical address space has 64 pages of 2,048 bytes each, mapped onto 128 frames. (a) How many bits are in a logical address and in a physical address? (b) A process is 72,766 bytes. How many pages does it need and how much internal fragmentation is there? (c) Why are page sizes powers of 2?",
      "(a) 64 = 2⁶ 頁 → 6 位頁號；2048 = 2¹¹ → 11 位 offset；邏輯位址 <b>17 位</b>。128 = 2⁷ 個 frame → 7 + 11 = <b>18 位</b>。<br>(b) 72,766 / 2,048 = 35 頁餘 1,086 bytes → 需要 <b>36 頁</b>；最後一頁空 2,048 − 1,086 = <b>962 bytes</b>（內部碎片）。<br>(c) 2 的次方讓位址可以直接<b>切成高位的頁號和低位的 offset</b>，不用做除法。",
      [[3, "17 位和 18 位", r"17[\s\S]{0,40}18"], [2, "36 頁", num("36")], [2, "內部碎片 962 bytes", num("962")], [2, "2 的次方：直接切位元", r"bit|位|split|切|除"]]),
    W("Ch6", 9, "A system has a TLB lookup of 20 ns, memory access of 100 ns and a two-level page table. (a) What is the effective access time at a 98% hit ratio? (b) What would it be without any TLB? (c) Why does a 64-bit address space usually use hashed or inverted page tables instead of more levels?",
      "(a) hit：20 + 100 = 120；miss：20 + 100 + 100 + 100 = 320。EAT = 0.98 × 120 + 0.02 × 320 = 117.6 + 6.4 = <b>124 ns</b>。<br>(b) 沒有 TLB：每次都要讀兩層 page table 再讀資料 = <b>300 ns</b>（TLB 讓它接近 1.24 倍記憶體時間）。<br>(c) 64 位元位址空間太大，多層 page table 需要<b>太多層</b>（例如七層），miss 時要讀很多次記憶體；外層表也太大。用 hashed page table（以頁號雜湊、串列解決碰撞）或 inverted page table（每個 frame 一個 entry）比較省。",
      [[3, "(a) 124 ns", num("124")], [3, "(b) 300 ns", num("300")], [3, "(c) 層數太多、存取太多次", r"level|層|hash|雜湊|invert|反轉"]]),
    W("Ch6", 9, "Pages are 4 KB. The page table maps page 0 → frame 3, page 1 → frame 7, page 2 → frame 1, page 5 → frame 2; other pages are invalid. Translate the hexadecimal logical addresses <code>0x1A2C</code>, <code>0x2010</code>, <code>0x5FFF</code> and <code>0x3004</code>.",
      "4 KB = 2¹² → 低 12 位（3 個 hex 位數）是 offset，其餘是頁號。<br>• 0x1A2C：頁 1、offset 0xA2C → frame 7 → <b>0x7A2C</b><br>• 0x2010：頁 2、offset 0x010 → frame 1 → <b>0x1010</b><br>• 0x5FFF：頁 5、offset 0xFFF → frame 2 → <b>0x2FFF</b><br>• 0x3004：頁 3 → invalid → <b>trap</b>",
      [[2, "0x7A2C", r"7a2c"], [2, "0x1010", r"(0x)?1010"], [2, "0x2FFF", r"2fff"], [3, "0x3004 invalid → trap", r"trap|invalid|無效|非法|fault"]]),
    W("Ch7", 9, "For the reference string <code>1 2 3 4 1 2 5 1 2 3 4 5</code>, count the page faults for FIFO, LRU and OPT with 3 and with 4 frames. Which result shows Belady's anomaly?",
      "<table class=\"ezfull\"><tr><th></th><th>FIFO</th><th>LRU</th><th>OPT</th></tr><tr><td>3 frames</td><td><b>9</b></td><td><b>10</b></td><td><b>7</b></td></tr><tr><td>4 frames</td><td><b>10</b></td><td><b>8</b></td><td><b>6</b></td></tr></table><b>FIFO</b> 從 3 個 frame 的 9 次增加到 4 個 frame 的 10 次：frame 變多 fault 反而變多，這就是 <b>Belady's anomaly</b>。LRU 和 OPT 是 stack algorithm，不會發生。",
      [[2, "FIFO 9 / 10", r"9[\s\S]{0,30}10"], [2, "LRU 10 / 8", r"10[\s\S]{0,30}8"], [2, "OPT 7 / 6", r"7[\s\S]{0,30}6"], [3, "FIFO 9 → 10 是 Belady's anomaly", r"belady"]]),
    W("Ch7", 9, "Memory access takes 100 ns. A page fault takes 8 ms if the replaced page is clean and 20 ms if it is dirty; the replaced page is dirty 70% of the time. What is the largest page-fault rate p that keeps the effective access time at or below 200 ns? Show the steps.",
      "平均 page-fault 服務時間 = 0.3 × 8 + 0.7 × 20 = 2.4 + 14 = <b>16.4 ms = 16,400,000 ns</b>。<br>EAT = (1 − p) × 100 + p × 16,400,000 ≤ 200<br>→ 100 + 16,399,900 p ≤ 200 → p ≤ 100 / 16,399,900 ≈ <b>6.1 × 10⁻⁶</b>（大約每 164,000 次存取最多 1 次 fault）。",
      [[3, "平均服務時間 16.4 ms", r"16\.4|16,?400,?000"], [3, "列出 EAT 不等式", r"1\s*[-−]\s*p|≤\s*200|<=\s*200"], [3, "p ≈ 6.1 × 10⁻⁶", r"6\.1|6\.09"]]),
    W("Ch7", 9, "Explain the page-fault-frequency (PFF) strategy for controlling thrashing, and compare it with the working-set model. Why does the CPU-utilization rule \"add a process when utilization is low\" make thrashing worse?",
      "<b>PFF</b>：直接量每個行程的 page-fault 率，設上限和下限。<b>高於上限</b>：給它更多 frame；<b>低於下限</b>：拿走一些 frame。沒有空 frame 可給時就暫停（swap out）某個行程。<br>和 working set 比：working set 要追蹤視窗 Δ 內的參考，估計需要的 frame；PFF 直接控制結果（fault 率），比較簡單直接。<br>thrashing 時 CPU 使用率低是因為大家都在等換頁；若 OS 因此加入新行程，新行程又搶走 frame，fault 更多，使用率更低，惡性循環。",
      [[3, "PFF 上限給 frame、下限拿走", r"upper|lower|上限|下限"], [3, "和 working set 比較", r"working|工作集"], [3, "加入行程會讓 fault 更多、惡性循環", r"more process|新行程|加入|惡性|worse|更多"]]),
    W("Ch8", 9, "A disk has cylinders 0 to 4999. The head is at 143 and the previous request was at 125 (so it is moving toward larger cylinders). The queue is <code>86, 1470, 913, 1774, 948, 1509, 1022, 1750, 130</code>. Give the total head movement for FCFS, SSTF, SCAN, LOOK, C-SCAN and C-LOOK (C-SCAN and C-LOOK with and without the return jump).",
      "• FCFS：143 → 86 → 1470 → 913 → 1774 → 948 → 1509 → 1022 → 1750 → 130 = <b>7081</b><br>• SSTF：143 → 130 → 86 → 913 → 948 → 1022 → 1470 → 1509 → 1750 → 1774 = <b>1745</b><br>• SCAN：143 → 4999（4856）→ 86（4913）= <b>9769</b><br>• LOOK：143 → 1774（1631）→ 86（1688）= <b>3319</b><br>• C-SCAN：143 → 4999（4856）→ 0（4999）→ 130（130）= <b>9985</b>（不算回程 4986）<br>• C-LOOK：143 → 1774（1631）→ 86（1688）→ 130（44）= <b>3363</b>（不算回程 1675）",
      [[1, "FCFS 7081", num("7,?081")], [2, "SSTF 1745", num("1,?745")], [1, "SCAN 9769", num("9,?769")], [1, "LOOK 3319", num("3,?319")],
       [2, "C-SCAN 9985（4986）", num("9,?985") + "|" + num("4,?986")], [2, "C-LOOK 3363（1675）", num("3,?363") + "|" + num("1,?675")]]),
    W("Ch8", 9, "Six 2 TB disks are combined. For RAID 0, RAID 1 (mirrored pairs), RAID 1+0, RAID 5 and RAID 6, give the usable capacity and how many disk failures are always tolerated. Explain the difference between RAID 0+1 and RAID 1+0.",
      "<table class=\"ezfull\"><tr><th>Level</th><th>Usable</th><th>Failures always survived</th></tr><tr><td>RAID 0</td><td>12 TB</td><td>0</td></tr><tr><td>RAID 1</td><td>6 TB</td><td>1</td></tr><tr><td>RAID 1+0</td><td>6 TB</td><td>1</td></tr><tr><td>RAID 5</td><td>10 TB</td><td>1</td></tr><tr><td>RAID 6</td><td>8 TB</td><td>2</td></tr></table>RAID 0+1：<b>先 stripe 再整組 mirror</b>，一顆壞了整個 stripe 組就失效。RAID 1+0：<b>先兩兩 mirror 再 stripe</b>，一顆壞了只影響那一對，其他仍完整，可靠度和重建都比較好。（RAID 1 和 1+0 如果壞的碟分在不同對上，可以撐過更多顆，但保證的只有 1 顆。）",
      [[2, "RAID 0：12 TB、0 顆", r"12"], [2, "RAID 5：10 TB、1 顆", r"10"], [2, "RAID 6：8 TB、2 顆", r"8\s*tb"], [3, "0+1 先 stripe 再 mirror；1+0 先 mirror 再 stripe", r"stripe|條帶|mirror|鏡像"]]),
]


# ---------------------------------------------------------------- one box per answer
from fillkit import num, tx, ch, ex, P, fill

TRAP = ("trap", "invalid", "page fault", "fault", "trap to os", "addressing error", "error")
A_SA = [
    fill(A_SA[0], P(1, "Define internal and external fragmentation.", ex([1, "內部 / 外部碎片定義", r"internal|內部|external|外部"])),
                  P(1, "Which does each suffer from?", ch("paging", ["internal fragmentation", "external fragmentation"], 0), ch("variable partitions", ["internal fragmentation", "external fragmentation"], 1)),
                  P(2, "A remedy for external fragmentation and its condition.", tx("remedy", "compaction"), ch("address binding needed", ["compile time", "load time", "execution time"], 2))),
    fill(A_SA[1], P(1, "The TLB is a small, fast ___ memory.", tx("kind", "associative")),
                  P(2, "Why store an ASID in each entry?", ex([2, "ASID 標示行程、同時存多個行程、保護", r"process|行程|protect|保護"])),
                  P(1, "Without ASIDs, on a context switch the OS must ___ the TLB.", tx("action", "flush", "flush the tlb", "clear", "清空"))),
    fill(A_SA[2], P(2, "With copy-on-write, a shared page is copied", ch("", ["at fork()", "when either process writes to it", "when either process reads it"], 1)),
                  P(2, "Explain why this makes fork() fast and what happens on the write.", ex([2, "父子先共用頁，不複製整個位址空間；寫入時才複製那一頁", r"share|共用|共享|write|寫"]))),
    fill(A_SA[3], P(1, "What is Belady's anomaly?", ex([1, "frame 增加，fault 反而增加", r"increas|增加|更多"])),
                  P(1, "Which algorithm can show it?", ch("", ["FIFO", "LRU", "OPT"], 0)),
                  P(2, "Why can the other two not?", ex([2, "LRU、OPT 是 stack algorithm（子集性質）", r"stack|堆疊|subset|子集"]))),
    fill(A_SA[4], P(4, "Explain.", ex(*A_SA[4]["rub"]))),
    fill(A_SA[5], P(4, "Explain.", ex(*A_SA[5]["rub"]))),
    fill(A_SA[6], P(2, "Usable capacity with six 2 TB disks.", num("RAID 1 (TB)", 6, 0), num("RAID 5 (TB)", 10, 0)),
                  P(1, "Better for small random writes.", ch("", ["RAID 1", "RAID 5"], 0)),
                  P(1, "How does each provide redundancy?", ex([1, "RAID 1 鏡像；RAID 5 分散式 parity", r"mirror|鏡像|parity|同位"]))),
]
A_ES = [
    fill(A_ES[0], P(4, "(a) Entries and size of the page table.", num("entries", 1048576, 0), num("size (MB)", 4, 0)),
                  P(2, "(b) Frames and physical-address bits.", num("frames", 262144, 0), num("bits", 30, 0)),
                  P(3, "(c) Bit split.", num("p1", 10, 0), num("p2", 10, 0), num("d", 12, 0))),
    fill(A_ES[1], P(9, "Physical address, or type trap.", num("500", 5620, 0), num("1500", 2524, 0), num("2100", 7220, 0), tx("3500", *TRAP))),
    fill(A_ES[2], P(9, "Physical address, or type trap.", num("(0, 430)", 649, 0), num("(1, 10)", 2310, 0), tx("(2, 500)", *TRAP),
                    num("(3, 400)", 1727, 0), tx("(4, 112)", *TRAP))),
    fill(A_ES[3], P(3, "(a) EAT at 85% (ns).", num("EAT", 135, .05)), P(3, "(b) Hit ratio needed.", num("α", .95)), P(3, "(c) Two-level EAT (ns).", num("EAT", 150, .05))),
    fill(A_ES[4], P(9, "Page faults.", num("FIFO, 3 frames", 16, 0), num("LRU, 3 frames", 15, 0), num("OPT, 3 frames", 11, 0),
                    num("FIFO, 4 frames", 14, 0), num("LRU, 4 frames", 10, 0), num("OPT, 4 frames", 8, 0))),
    fill(A_ES[5], P(3, "(a) EAT = 200 + k·p (ns): k =", num("k", 7999800, 1)), P(3, "(b) EAT for p = 0.001 (ns).", num("EAT", 8199.8, 1)),
                  P(3, "(c) Largest p for a slowdown under 10%.", num("p", .0000025, .0000002))),
    fill(A_ES[6], P(9, "Total head movement (C-SCAN and C-LOOK including the return jump).", num("FCFS", 807, 0), num("SSTF", 241, 0), num("SCAN", 275, 0),
                    num("LOOK", 251, 0), num("C-SCAN", 387, 0), num("C-LOOK", 317, 0))),
    fill(A_ES[7], P(3, "(a) Average rotational latency (ms).", num("ms", 4.17, .01)), P(3, "(b) Average I/O time (ms).", num("ms", 9.30, .03)),
                  P(3, "(c) Which part dominates, and what it means for scheduling.", ex([3, "seek 和旋轉延遲為主，排程要減少 seek", r"seek|尋"]))),
]
B_SA = [
    fill(B_SA[0], P(2, "Best fit: the partition (KB) each process goes into.", num("212", 300, 0), num("417", 500, 0), num("112", 200, 0), num("426", 600, 0)),
                  P(2, "First fit: which process has to wait?", num("process (KB)", 426, 0))),
    fill(B_SA[1], P(1, "An inverted page table has one entry per", ch("", ["page of each process", "physical frame", "process"], 1)),
                  P(2, "Its main advantage and cost.", ex([1, "優點：省記憶體", r"memory|記憶體|space|空間"], [1, "缺點：要搜尋，慢", r"search|搜尋|slow|慢"])),
                  P(1, "The search is made shorter with a", tx("structure", "hash table", "hash", "hashed page table", "雜湊表"))),
    fill(B_SA[2], P(1, "Working set after the 5th reference.", tx("WS", "1 2 3")), P(2, "Working set after the 10th reference.", tx("WS", "3 4 5")),
                  P(1, "What the working-set size tells the OS.", ex([1, "WSS 代表 locality / 需要的 frame 數", r"locality|frame|需要|需求"]))),
    fill(B_SA[3], P(4, "List the steps.", ex(*B_SA[3]["rub"]))),
    fill(B_SA[4], P(2, "Frames for each process.", num("equal, each", 31, 0), num("proportional, 10 pages", 4, 0), num("proportional, 127 pages", 57, 0)),
                  P(2, "Global vs local replacement.", ex([2, "global vs local 的差別", r"global|全域|local|區域"]))),
    fill(B_SA[5], P(4, "Choose for each.", ch("NAS shares", ["files", "blocks"], 0), ch("NAS runs over", ["the ordinary LAN (TCP/IP)", "a separate storage network"], 0),
                    ch("SAN shares", ["files", "blocks"], 1), ch("SAN runs over", ["the ordinary LAN (TCP/IP)", "a separate storage network"], 1))),
    fill(B_SA[6], P(4, "Explain.", ex(*B_SA[6]["rub"]))),
]
B_ES = [
    fill(B_ES[0], P(3, "(a) Address bits.", num("logical", 17, 0), num("physical", 18, 0)), P(4, "(b) Pages and internal fragmentation.", num("pages", 36, 0), num("bytes wasted", 962, 0)),
                  P(2, "(c) Why powers of 2?", ex([2, "2 的次方：直接切位元", r"bit|位|split|切|除"]))),
    fill(B_ES[1], P(3, "(a) EAT at 98% (ns).", num("EAT", 124, .05)), P(3, "(b) Without a TLB (ns).", num("EAT", 300, .05)),
                  P(3, "(c) Why hashed or inverted tables for 64 bits?", ex([3, "層數太多、存取太多次", r"level|層|hash|雜湊|invert|反轉"]))),
    fill(B_ES[2], P(9, "Physical address in hex, or type trap.", tx("0x1A2C", "0x7A2C", "7A2C"), tx("0x2010", "0x1010", "1010"), tx("0x5FFF", "0x2FFF", "2FFF"), tx("0x3004", *TRAP))),
    fill(B_ES[3], P(6, "Page faults.", num("FIFO, 3 frames", 9, 0), num("LRU, 3 frames", 10, 0), num("OPT, 3 frames", 7, 0),
                    num("FIFO, 4 frames", 10, 0), num("LRU, 4 frames", 8, 0), num("OPT, 4 frames", 6, 0)),
                  P(3, "Which algorithm shows Belady's anomaly here?", ch("", ["FIFO", "LRU", "OPT"], 0))),
    fill(B_ES[4], P(3, "Average page-fault service time (ms).", num("ms", 16.4, .01)), P(6, "Largest p.", num("p", .0000061, .0000002))),
    fill(B_ES[5], P(9, "Explain.", ex(*B_ES[5]["rub"]))),
    fill(B_ES[6], P(9, "Total head movement (C-SCAN and C-LOOK including the return jump).", num("FCFS", 7081, 0), num("SSTF", 1745, 0), num("SCAN", 9769, 0),
                    num("LOOK", 3319, 0), num("C-SCAN", 9985, 0), num("C-LOOK", 3363, 0))),
    fill(B_ES[7], P(6, "Usable capacity (TB).", num("RAID 0", 12, 0), num("RAID 1", 6, 0), num("RAID 1+0", 6, 0), num("RAID 5", 10, 0), num("RAID 6", 8, 0), num("failures RAID 6 always survives", 2, 0)),
                  P(3, "RAID 0+1 vs RAID 1+0.", ex([3, "0+1 先 stripe 再 mirror；1+0 先 mirror 再 stripe", r"stripe|條帶|mirror|鏡像"]))),
]


def mock(mid, title, sa, es):
    return {"id": mid, "title": title, "tab": title.replace("Mock exam", "Mock"), "kind": "Hard mock exam", "mins": 110, "intro": INTRO,
            "parts": [{"t": "w", "title": "Part I. Short Answer", "qs": sa}, {"t": "w", "title": "Part II. Essay Questions", "qs": es}]}


MOCKS = [mock("fma", "Mock exam A", A_SA, A_ES), mock("fmb", "Mock exam B", B_SA, B_ES)]
assert all(len(x) == 7 for x in (A_SA, B_SA)) and all(len(x) == 8 for x in (A_ES, B_ES))
