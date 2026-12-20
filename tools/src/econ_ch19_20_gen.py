"""Writes tools/src/econ-final/ch19.html (Earnings and Discrimination) and ch20.html (Income Inequality and Poverty)
from the teacher's lecture PDFs. Run: python3 tools/src/econ_ch19_20_gen.py && python3 tools/src/econ_final_build.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))


def z(s): return '<span class="zhn">%s</span>' % s
def P(en, zh, cls=""): return '<p%s>%s%s</p>' % (' class="%s"' % cls if cls else "", en, z(zh))
def LI(en, zh): return "<li>%s%s</li>" % (en, z(zh))
def UL(*items): return "<ul>\n" + "\n".join(LI(a, b) for a, b in items) + "\n</ul>"
def H3(sec, stars, en, zh): return '\n<h3 data-sec="%s"><span class="star">%s</span> %s%s</h3>' % (sec, stars, en, z(zh))
def T(en, zh): return '<b class="en">%s</b>（%s）' % (en, zh)
def TBL(head, rows):
    h = "<tr>" + "".join("<th>%s</th>" % c for c in head) + "</tr>"
    return '<div class="tbl"><table>' + h + "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows) + "</table></div>"
def BOX(lbl, en, zh): return '<div class="box zh"><span class="lbl">%s</span>%s%s</div>' % (lbl, en, z(zh))
def EX(title, title_zh, q, q_zh, a, a_zh):
    return ('<div class="ex"><b class="t">%s</b>%s%s\n<details><summary>看解答</summary><p>%s%s</p></details></div>' %
            (title, q, z("<b>%s</b> %s" % (title_zh, q_zh)), a, z(a_zh)))
def SUM(items): return '<div class="sum"><b class="t">Chapter summary</b>' + z("<b>Summary 本章總結</b>") + UL(*items) + "</div>"
def TRAP(items): return '<div class="trap"><b class="t">Common trap</b>' + z("<b>易錯點</b>") + "\n" + UL(*items) + "</div>"
def VOCAB(terms):
    return ('<details class="vocab" open><summary>Key Terms: English terminology of this chapter (%d terms)%s</summary><div class="terms">' % (len(terms), z("Key Terms 本章英文專有名詞（%d 個）" % len(terms))) +
            "".join('<span class="term"><b>%s</b> %s</span>' % t for t in terms) + "</div></details>")


# ================= Ch19 =================
c = []
add = c.append
add('<section role="tabpanel" class="view" id="ch19" hidden><div class="vhead"><div class="pcb" data-pcb="ch19" role="img"></div><h1>CH19 Earnings and Discrimination' + z("所得與歧視") + '</h1>'
    + P("Why wages differ: compensating differentials, human capital, ability, effort and chance, the superstar phenomenon, signaling, and above-equilibrium wages (minimum wages, unions, efficiency wages); then how to measure discrimination and when the market corrects it. After reading, do the 15 multiple-choice questions.",
        "工資為什麼不同：補償性差異、人力資本、能力、努力與運氣、超級巨星現象、訊號理論，以及高於均衡的工資（最低工資、工會、效率工資）；接著是怎麼衡量歧視、市場什麼時候會修正歧視。讀完後做 15 題選擇題。") + '</div><div class="note">')
add(VOCAB([("compensating differential", "補償性差異"), ("human capital", "人力資本"), ("value of marginal product", "邊際產值"), ("superstar phenomenon", "超級巨星現象"),
           ("beauty premium", "美麗溢價"), ("skill-biased technological change", "技能偏向的技術變遷"), ("signaling theory", "訊號理論"), ("union", "工會"),
           ("efficiency wages", "效率工資"), ("turnover", "員工流失"), ("minimum-wage law", "最低工資法"), ("discrimination", "歧視"), ("profit motive", "利潤動機"),
           ("gender gap", "性別工資差距"), ("ability, effort, and chance", "能力、努力與運氣")]))
add(P("In competitive markets a worker earns the <b>value of his or her marginal product</b>. Wages differ because jobs differ (<b>compensating differentials</b>), workers differ (<b>human capital</b>, <b>ability, effort and chance</b>), some markets let the best serve everyone (<b>superstars</b>), education may be a <b>signal</b>, and some wages are held <b>above equilibrium</b>. Part of the gap may be <b>discrimination</b>: the <b>profit motive</b> fights discrimination by employers, but not by customers or governments.",
      "競爭市場中，勞工的工資等於他的<b>邊際產值</b>。工資不同，是因為工作不同（<b>補償性差異</b>）、勞工不同（<b>人力資本</b>、<b>能力、努力與運氣</b>）、有些市場讓最好的人服務所有人（<b>超級巨星</b>）、教育可能只是<b>訊號</b>，以及有些工資被維持在<b>均衡之上</b>。差距中有一部分可能是<b>歧視</b>：<b>利潤動機</b>會打擊雇主的歧視，但打擊不了顧客或政府的歧視。", "one"))

add(H3("19-1", "★★", "Wage gaps between occupations and sexes", "不同職業與性別的工資差距"))
add(P("Median weekly earnings differ a lot by occupation, and within each occupation men earn more than women (U.S., 2015; gender gap = men's ÷ women's earnings − 1):",
      "週薪中位數在不同職業差很多，而且同一職業中男性都比女性高（美國 2015 年；性別差距 = 男性 ÷ 女性 − 1）："))
add(TBL(["Occupation", "Both sexes", "Men", "Women", "Gender gap"], [
    ["Chief executives", "$2,041", "$2,251", "$1,836", "22.60%"], ["Lawyers", "1,886", "1,914", "1,717", "11.47%"], ["Physicians &amp; surgeons", "1,824", "1,915", "1,533", "24.92%"],
    ["Architects &amp; engineers", "1,424", "1,452", "1,257", "15.51%"], ["Management", "1,351", "1,486", "1,139", "30.47%"], ["Registered nurses", "1,116", "1,222", "1,089", "12.21%"],
    ["Postsecondary teachers", "1,258", "1,405", "1,144", "22.81%"], ["Counselors", "904", "908", "902", "0.67%"], ["Retail salespersons", "590", "694", "494", "40.49%"],
    ["Waiters/waitresses", "451", "501", "411", "21.90%"], ["<b>All occupations</b>", "<b>$809</b>", "<b>$895</b>", "<b>$726</b>", "<b>23.28%</b>"]]))
add(BOX("Worked example", "Gender gap for all occupations = 895 ÷ 726 − 1 = 0.2328 = <b>23.28%</b>: men's median weekly earnings are 23% higher than women's. The rest of the chapter asks how much of such a gap comes from differences in jobs and workers, and how much is discrimination.",
        "<b>算一次</b> 全部職業的性別差距 = 895 ÷ 726 − 1 = 0.2328 = 23.28%：男性週薪中位數比女性高 23%。本章接下來要問：這種差距有多少來自工作和勞工的差異，有多少是歧視。"))

add(H3("19-2", "★★★", "Compensating differentials", "補償性差異"))
add(UL(("%s: a difference in wages that arises to <b>offset the nonmonetary characteristics</b> of different jobs (unpleasantness, difficulty, safety)." % T("Compensating differential", "補償性差異"),
        "<b class=\"en\">Compensating differential</b>（補償性差異）：為了<b>抵銷工作的非金錢特性</b>（不愉快、困難、危險）而產生的工資差異。"),
       ("<b>Coal miners and fire fighters</b> are paid more than other workers with similar education, to compensate for the extra <b>risks</b>.", "<b>礦工和消防員</b>的薪水比教育程度相近的人高，用來補償額外的<b>風險</b>。"),
       ("<b>Night-shift</b> workers are paid more than day-shift workers, to compensate for the lifestyle disruption of working at night.", "<b>夜班</b>比日班薪水高，補償夜間工作對生活的干擾。"),
       ("The direction matters: a job that is <b>worse</b> in a non-money way pays <b>more</b>; a pleasant job (e.g. a park ranger) can pay less.", "方向要記：非金錢方面<b>比較差</b>的工作，薪水<b>比較高</b>；愉快的工作（例如公園巡守員）薪水可以比較低。")))

add(H3("19-3", "★★★", "Human capital and the increasing value of skills", "人力資本與技能價值上升"))
add(UL(("%s: the accumulation of investments in people, such as <b>education and on-the-job training</b>. It affects productivity, labor demand and wages." % T("Human capital", "人力資本"),
        "<b class=\"en\">Human capital</b>（人力資本）：對人的投資累積，例如<b>教育和在職訓練</b>，會影響生產力、勞動需求和工資。"),
       ("<b>Demand side</b>: firms are willing to pay more for highly educated workers, because their <b>marginal products are higher</b>.", "<b>需求面</b>：廠商願意付更多給高學歷勞工，因為他們的<b>邊際產量比較高</b>。"),
       ("<b>Supply side</b>: workers pay the cost of becoming educated only if there is a <b>reward</b> (higher wages).", "<b>供給面</b>：勞工只有在有<b>報酬</b>（比較高的工資）時，才願意付出受教育的成本。")))
add(TBL(["Educational attainment (age 25+, 2016 Q1)", "Median weekly earnings"], [["Less than high school", "$494"], ["High school diploma", "679"], ["Some college or associate degree", "782"], ["Bachelor's degree only", "1,155"], ["Advanced degree", "1,435"]]))
add(P("The earnings gap between college-educated and non-college-educated workers has <b>widened</b>: college graduates earned 42% more than high-school graduates in 1974 and 81% more in 2014 (men); 35% → 71% (women). Two explanations:",
      "大學學歷和非大學學歷的收入差距<b>擴大</b>了：男性大學畢業生比高中畢業生多賺 42%（1974）→ 81%（2014）；女性 35% → 71%。兩個解釋："))
add(UL(("<b>International trade</b>: rich countries export skill-intensive goods and import goods made with unskilled labor, so domestic demand for <b>skilled</b> labor rises and demand for <b>unskilled</b> labor falls.",
        "<b>國際貿易</b>：富國出口技術密集的產品、進口用非技術勞工做的產品，所以國內對<b>技術</b>勞工的需求上升、對<b>非技術</b>勞工的需求下降。"),
       ("%s (e.g. computers, AI): new technology <b>raises the demand for skilled workers</b> who can use the new machines and <b>reduces the demand for unskilled workers</b> whose jobs are replaced." % T("Skill-biased technological change", "技能偏向的技術變遷"),
        "<b class=\"en\">Skill-biased technological change</b>（技能偏向的技術變遷，例如電腦、AI）：新技術<b>提高</b>會用新機器的技術勞工的需求，<b>降低</b>被電腦取代的非技術勞工的需求。")))

add(H3("19-4", "★★", "Ability, effort, chance and the benefits of beauty", "能力、努力、運氣與美貌的好處"))
add(UL(("Greater <b>ability or effort</b> often commands higher pay, because these traits <b>increase marginal products</b>.", "比較高的<b>能力或努力</b>通常拿到比較高的薪水，因為它們<b>提高邊際產量</b>。"),
       ("Wages are also affected by <b>chance</b>: discoveries no one could predict make some occupations obsolete and raise demand in others.", "工資也受<b>運氣</b>影響：沒人能預料的新發現，讓某些職業被淘汰、另一些職業需求大增。"),
       ("They are hard to measure, but probably important: easily measured characteristics (education, age, etc.) explain <b>less than half</b> of the variation in wages.", "它們很難衡量，但可能很重要：容易衡量的特徵（教育、年齡等）只解釋了工資差異的<b>不到一半</b>。"),
       ("<b>Beauty</b> (Hamermesh and Biddle): people judged more attractive than average earn <b>5% more</b> than average-looking people; average-looking people earn <b>5–10% more</b> than below-average-looking people.", "<b>美貌</b>（Hamermesh 與 Biddle 的研究）：被認為比平均好看的人比長相普通的人多賺 <b>5%</b>；長相普通的人比低於平均的人多賺 <b>5–10%</b>。"),
       ("Three explanations: (1) looks are an <b>innate ability</b> that raises productivity in acting, sales or waiting tables (firms reflect <b>customers' preferences</b>); (2) reported beauty is an <b>indirect measure of other abilities</b> (dress, hairstyle and demeanor can be controlled, and may signal a person who succeeds at other tasks); (3) the <b>beauty premium</b> is a type of <b>discrimination</b>.",
        "三種解釋：(1) 外表是一種<b>天生能力</b>，在演戲、銷售、餐廳服務能提高生產力（廠商反映的是<b>顧客的偏好</b>）；(2) 被評的美貌是<b>其他能力的間接指標</b>（穿著、髮型、舉止是自己能控制的，可能代表這人做其他事也會成功）；(3) <b>美麗溢價</b>是一種<b>歧視</b>。")))

add(H3("19-5", "★★★", "The superstar phenomenon", "超級巨星現象"))
add(P("Superstars (top singers, athletes, writers) have great public appeal and astronomical incomes. Superstars arise in markets with <b>two</b> characteristics:", "超級巨星（頂尖歌手、運動員、作家）很受歡迎、收入驚人。超級巨星出現在有<b>兩個</b>特徵的市場："))
add(UL(("<b>Every customer wants the good supplied by the best producer</b>.", "<b>每個顧客都想要最好的生產者提供的商品</b>。"),
       ("The good is produced with a <b>technology</b> (TV, streaming, satellite) that lets the best producer <b>supply every customer at low cost</b>.", "這個商品的<b>技術</b>（電視、串流、衛星）讓最好的生產者能以<b>低成本服務所有顧客</b>。")))
add(P("A carpenter or a physical therapist can serve only a few customers at a time, so the best of them does not become a superstar.", "木匠或物理治療師一次只能服務少數顧客，所以最好的那位也不會變成超級巨星。"))
add(EX("Appendix Question 6 (p15): recording devices", "Appendix Question 6（p15）：錄音設備",
       "When recording devices were first invented more than 100 years ago, musicians could suddenly supply their music to large audiences at low cost. How did this affect the income of the best musicians? Of average musicians?",
       "一百多年前錄音設備剛發明時，音樂家突然可以用低成本把音樂賣給大量聽眾。這對最好的音樂家的收入有什麼影響？對普通音樂家呢？",
       "The <b>best musicians' incomes rose</b> a lot: everyone can now buy the best performer's recording at low cost (superstar phenomenon). <b>Average musicians' incomes fell</b>: listeners who used to hear them live now buy the superstars' records instead.",
       "<b>最好的音樂家收入大增</b>：現在每個人都能用低價買到最好的演出錄音（超級巨星現象）。<b>普通音樂家收入下降</b>：以前聽他們現場演出的人，現在改買超級巨星的唱片。"))

add(H3("19-6", "★★★", "The signaling theory of education", "教育的訊號理論"))
add(UL(("Firms use education level to <b>sort high-ability from low-ability workers</b>. The difficulty of earning a degree shows employers that graduates are highly capable.", "廠商用學歷<b>區分高能力和低能力的勞工</b>。拿到學位很難，這件事向雇主顯示畢業生很有能力。"),
       ("Yet in this theory <b>education itself has no impact on productivity or skills</b>.", "但在這個理論裡，<b>教育本身不會提高生產力或技能</b>。"),
       ("<b>Policy implication</b>: increasing general educational attainment would <b>not</b> raise wages (everyone's signal rises together). Under the human capital view, more education <b>would</b> raise productivity and wages.", "<b>政策含意</b>：提高整體教育程度<b>不會</b>提高工資（大家的訊號一起上升）。如果照人力資本理論，更多教育<b>會</b>提高生產力和工資。")))
add(BOX("Active Learning 1 (p20)", "A: four years at the world's best university, but you must keep it secret; B: an official degree from it without studying there. If you think B raises earnings more, you believe in <b>signaling</b>; if A, in <b>human capital</b>. In reality both matter.",
        "<b>Active Learning 1（p20）</b> A：在全世界最好的大學念四年，但要保密；B：拿到它的正式學位，但沒真的念。覺得 B 比較能提高收入，你相信的是<b>訊號理論</b>；覺得 A，就是<b>人力資本理論</b>。現實中兩者都有作用。"))

add(H3("19-7", "★★★", "Above-equilibrium wages", "高於均衡的工資"))
add(UL(("<b>1. Minimum-wage laws</b>: the minimum wage may exceed the equilibrium wage of the least-skilled and least-experienced workers.", "<b>1. 最低工資法</b>：最低工資可能高於技術和經驗最少的勞工的均衡工資。"),
       ("<b>2. Market power of labor unions</b>: a %s is a worker association that bargains with employers over wages and working conditions; most union workers earn <b>10–20%% more</b> than similar nonunion workers." % T("union", "工會"),
        "<b>2. 工會的市場力量</b>：<b class=\"en\">union</b>（工會）是和雇主談判工資、工作條件的勞工組織；大部分工會勞工比條件相近的非工會勞工多賺 <b>10–20%</b>。"),
       ("<b>3. Efficiency wages</b>: %s are above-equilibrium wages paid by firms <b>to increase worker productivity</b>: to reduce <b>turnover</b>, increase worker <b>effort</b>, or attract <b>higher-quality</b> applicants." % T("efficiency wages", "效率工資"),
        "<b>3. 效率工資</b>：<b class=\"en\">efficiency wages</b>（效率工資）是廠商<b>為了提高勞工生產力</b>而付的高於均衡工資：減少<b>員工流失</b>、提高勞工<b>努力程度</b>、吸引<b>品質較好</b>的應徵者。"),
       ("Effects of any above-equilibrium wage: the quantity of labor <b>demanded decreases</b>, the quantity <b>supplied increases</b>, so there is a <b>surplus of labor (unemployment)</b>.", "任何高於均衡的工資都會：勞動<b>需求量減少</b>、<b>供給量增加</b>，產生<b>勞動過剩（失業）</b>。")))
add("{{FIG_ABOVEW}}")
add(BOX("Active Learning 2 (p25 to 27): who earns more?", "A. World's best writer vs. best physical therapist → <b>writer</b> (superstar: one book reaches millions). B. Trucker hauling hazardous waste vs. produce → <b>hazardous waste</b> (compensating differential). C. Ivy League graduate vs. equally capable state-university graduate → <b>Ivy League</b> (signaling). D. GPA 3.7 vs. 2.4 at the same university → <b>3.7</b> (human capital: more learning, higher productivity).",
        "<b>Active Learning 2（p25–27）：誰賺比較多？</b> A. 全世界最好的作家 vs. 最好的物理治療師 → <b>作家</b>（超級巨星：一本書賣給幾百萬人）。B. 載危險廢棄物 vs. 載蔬果的卡車司機 → <b>危險廢棄物</b>（補償性差異）。C. 常春藤畢業生 vs. 同樣能幹的州立大學畢業生 → <b>常春藤</b>（訊號理論）。D. 同校 GPA 3.7 vs. 2.4 → <b>3.7</b>（人力資本：學得多、生產力高）。"))

add(H3("19-8", "★★★", "Measuring labor-market discrimination", "衡量勞動市場的歧視"))
add(UL(("%s: offering <b>different opportunities to similar individuals</b> who differ only by race, ethnic group, sex, age or other personal characteristics." % T("Discrimination", "歧視"),
        "<b class=\"en\">Discrimination</b>（歧視）：對<b>條件相似、只差在</b>種族、族群、性別、年齡或其他個人特徵的人，給不同的機會。"),
       ("Median earnings of full-time white males are <b>22% higher</b> than white females' and <b>28% higher</b> than black males'. Taken at face value, this looks like employer discrimination, but there are many other possible explanations:", "全職白人男性的收入中位數比白人女性高 <b>22%</b>、比黑人男性高 <b>28%</b>。表面上看像雇主歧視，但還有很多其他可能的解釋："),
       ("<b>Human capital</b>: in 2014, 32% of white men aged 25+ had a college degree vs. 20% of black men (women: 32% vs. 24%); public schools in predominantly black areas have historically been of lower quality. There may be discrimination in <b>access to education</b>, but it happens long before workers enter the labor force.", "<b>人力資本</b>：2014 年 25 歲以上白人男性 32% 有大學學歷，黑人男性 20%（女性 32% vs. 24%）；黑人為主地區的公立學校過去品質較差。<b>受教育的機會</b>可能有歧視，但那發生在進入勞動市場很久以前。"),
       ("<b>Job experience</b>: women are more likely to interrupt their careers to raise children; ages 25–44, 75% of women are in the labor force vs. 90% of men.", "<b>工作經驗</b>：女性比較可能為了帶小孩中斷職涯；25–44 歲女性勞動參與率 75%，男性 90%。"),
       ("<b>Compensating differentials</b>: men and women do not always choose the same work (secretaries vs. truck drivers), with different working conditions.", "<b>補償性差異</b>：男女不一定選同樣的工作（祕書 vs. 卡車司機），工作條件不同。")))
add(BOX("Is Emily more employable than Lakisha?", "Bertrand and Mullainathan answered 1,300+ help-wanted ads in Boston and Chicago with nearly 5,000 similar fake résumés: half with names common among African Americans, half with names more common among whites. Résumés with white names received about <b>50% more calls</b>, for all types of employers: “racial discrimination is still a prominent feature of the labor market”.",
        "<b>Emily 比 Lakisha 好找工作嗎？</b> Bertrand 與 Mullainathan 回應波士頓、芝加哥 1,300 多則徵才廣告，寄出近 5,000 份條件相近的假履歷：一半用非裔美國人常見的名字，一半用白人常見的名字。白人名字的履歷接到的面試電話多了約 <b>50%</b>，各種雇主都一樣：「種族歧視仍是勞動市場的顯著特徵」。"))

add(H3("19-9", "★★★", "Who discriminates: employers, customers, governments", "誰在歧視：雇主、顧客、政府"))
add(P("If one group earns less <b>even after controlling for human capital and job characteristics</b>, who is to blame? Competitive markets have a natural antidote to <b>employer</b> discrimination: the <b>profit motive</b>.",
      "如果<b>控制人力資本和工作特性後</b>某個群體還是賺得比較少，該怪誰？競爭市場對<b>雇主</b>歧視有天然的解藥：<b>利潤動機</b>。"))
add("{{FIG_DISC}}")
add(UL(("<b>By employers</b>: discriminating firms hire fewer women and more men, so a wage gap appears. Non-discriminating firms can hire women more cheaply, so they have a cost advantage and earn profits, attracting entry. Discriminating firms lose money and are driven out; demand for women rises and demand for men falls <b>until wages are equal</b>.",
        "<b>雇主歧視</b>：歧視的廠商少雇女性、多雇男性，出現工資差距。不歧視的廠商可以用較低工資雇女性，成本較低、賺到利潤，吸引更多這種廠商進入。歧視的廠商虧損、被淘汰；女性勞動需求上升、男性下降，<b>直到工資相等</b>。"),
       ("<b>By customers</b>: if customers prefer being served by one group, profit-maximizing firms have an incentive to hire that group <b>even if others would work for less</b>. The profit motive keeps this discrimination going.", "<b>顧客歧視</b>：如果顧客喜歡被某個群體服務，追求利潤的廠商就有誘因雇用那個群體，<b>即使其他人願意拿更低的工資</b>。利潤動機反而讓這種歧視持續。"),
       ("<b>By governments</b>: some policies mandate discrimination (apartheid in South Africa before 1994; early-20th-century U.S. laws requiring segregation in buses and streetcars). Such laws <b>prevent the market from correcting</b> the wage differential.", "<b>政府歧視</b>：有些政策規定要歧視（1994 年前南非的種族隔離；20 世紀初美國規定公車、電車種族隔離的法律）。這種法律<b>讓市場無法修正</b>工資差距。")))
add(EX("Appendix Question 8 (p43): Greenspan's consulting firm", "Appendix Question 8（p43）：Greenspan 的顧問公司",
       "In the 1960s Alan Greenspan's consulting firm mainly hired female economists: “because others did not [value women equally], good women economists were cheaper than men.” a. Is this profit-maximizing? b. If more employers did the same, what would happen to the wage gap? c. Why might other firms not have followed?",
       "1960 年代 Alan Greenspan 的顧問公司主要雇用女性經濟學家：「因為別人不把男女看成一樣，好的女性經濟學家比男性便宜。」a. 這樣是追求最大利潤嗎？b. 如果更多雇主這樣做，男女工資差距會怎樣？c. 為什麼其他公司當時可能沒有跟進？",
       "a. <b>Yes</b>: he gets equally productive workers at a lower wage, so his costs are lower and profits higher. b. Demand for female economists would rise (and for male economists fall), so the <b>wage gap would shrink</b> until it disappeared. c. Other firms' owners may have had a taste for discrimination they were willing to pay for, or their <b>customers</b> preferred male consultants, or they did not realize the opportunity.",
       "a. <b>是</b>：用比較低的工資請到一樣有生產力的人，成本比較低、利潤比較高。b. 女性經濟學家的需求上升（男性的下降），<b>工資差距會縮小</b>，直到消失。c. 其他公司老闆可能有願意花錢的歧視偏好，或者他們的<b>顧客</b>比較喜歡男性顧問，或是根本沒發現這個機會。"))
add(SUM([("Workers earn different wages for many reasons: compensating differentials for job attributes, and differences in human capital (education, experience).", "勞工工資不同有很多原因：補償工作特性的補償性差異，以及人力資本（教育、經驗）的差異。"),
         ("Much of the unexplained variation in earnings is attributable to natural ability, effort and chance; superstars arise where the best producer can serve everyone at low cost.", "收入中無法解釋的差異大多來自天生能力、努力和運氣；最好的生產者能低成本服務所有人時，就出現超級巨星。"),
         ("Signaling theory: more educated workers earn more because education signals high natural ability, not because it raises productivity, so raising everyone's education would not raise wages.", "訊號理論：學歷高的人賺比較多，是因為教育代表天生能力高，不是因為教育提高生產力；所以提高所有人的教育程度不會提高工資。"),
         ("Three explanations of above-equilibrium wages: minimum-wage laws, unions, efficiency wages; they cause a surplus of labor.", "高於均衡工資的三個解釋：最低工資法、工會、效率工資；它們會造成勞動過剩。"),
         ("Some differences in earnings come from discrimination. Competitive markets limit employer discrimination (non-discriminating firms are more profitable), but discrimination persists if customers pay more to discriminating firms or governments require it.", "有些收入差距來自歧視。競爭市場會限制雇主歧視（不歧視的廠商比較賺錢），但如果顧客願意多付錢給歧視的廠商，或政府規定要歧視，歧視就會持續。")]))
add(TRAP([("A <b>worse</b> job (dangerous, night shift, dirty) pays <b>more</b>: that is a compensating differential, not discrimination.", "比較<b>差</b>的工作（危險、夜班、髒）薪水比較<b>高</b>：這是補償性差異，不是歧視。"),
          ("Human capital: education <b>raises productivity</b>. Signaling: education only <b>reveals</b> ability. The policy test: “raising everyone's education raises wages” is true only under human capital.", "人力資本：教育<b>提高生產力</b>。訊號理論：教育只<b>顯示</b>能力。政策判斷：「提高所有人的教育就能提高工資」只有在人力資本理論下成立。"),
          ("Superstars need <b>both</b> conditions: everyone wants the best, <b>and</b> technology lets the best serve everyone cheaply.", "超級巨星需要<b>兩個</b>條件都成立：大家都想要最好的，<b>而且</b>技術讓最好的能低成本服務所有人。"),
          ("Efficiency wages are paid <b>voluntarily by firms</b> to raise productivity; minimum wages are set by law; union wages come from bargaining.", "效率工資是<b>廠商自願</b>付的，為了提高生產力；最低工資是法律規定的；工會工資是談判來的。"),
          ("A raw wage gap is not proof of discrimination: first control for human capital, experience and job characteristics.", "原始的工資差距不能直接證明歧視：要先控制人力資本、經驗和工作特性。"),
          ("The profit motive corrects discrimination by <b>employers</b> only; it does <b>not</b> correct discrimination by <b>customers</b> or <b>governments</b>.", "利潤動機只能修正<b>雇主</b>的歧視；<b>無法</b>修正<b>顧客</b>或<b>政府</b>的歧視。")]))
add('</div><h3>Interactive: can competition end discrimination?' + z("互動：競爭能消除歧視嗎？") + '</h3><div class="ilab" id="w-disc"><span class="lbl">Interactive · discriminating employers and the wage gap</span>')
add('<div class="lab-row"><label>Discriminating firms\' share of demand <input type="range" class="dc-s" min="0" max="90" step="10" value="70" data-suf="%"><b></b></label><label>Who discriminates <select class="dc-who"><option value="emp">Employers</option><option value="cus">Customers</option><option value="gov">Government (law)</option></select></label><button class="btn dc-time" type="button">Time passes</button></div>')
add('<div class="dc-svg"></div><div class="calc dc-out"></div></div>')
add('<h2 class="part" id="ch19-mc"><span>Part 1</span> Multiple choice (10 questions)</h2><div class="quiz" data-quiz="ch19"></div></section>')
open(os.path.join(HERE, "econ-final", "ch19.html"), "w", encoding="utf-8").write("\n".join(c) + "\n")


# ================= Ch20 =================
c = []
add = c.append
add('<section role="tabpanel" class="view" id="ch20" hidden><div class="vhead"><div class="pcb" data-pcb="ch20" role="img"></div><h1>CH20 Income Inequality and Poverty' + z("所得不均與貧窮") + '</h1>'
    + P("How unequal U.S. incomes are, how poverty is measured and why the numbers can mislead (in-kind transfers, the life cycle, transitory income, mobility), three political philosophies on redistribution (utilitarianism, liberalism, libertarianism), and the policies against poverty: minimum wages, welfare, in-kind transfers, the negative income tax and the EITC, and their effect on work incentives. After reading, do the 15 multiple-choice questions.",
        "美國所得有多不平均、貧窮怎麼衡量、為什麼數字可能誤導（實物移轉、生命週期、暫時性所得、流動性），三種關於重分配的政治哲學（功利主義、自由主義、自由意志論），以及對抗貧窮的政策：最低工資、社會福利、實物移轉、負所得稅和 EITC，以及它們對工作誘因的影響。讀完後做 15 題選擇題。") + '</div><div class="note">')
add(VOCAB([("income distribution", "所得分配"), ("quintile", "五等分位"), ("poverty rate", "貧窮率"), ("poverty line", "貧窮線"), ("in-kind transfers", "實物移轉"),
           ("life cycle", "生命週期"), ("permanent income", "恆常所得"), ("transitory income", "暫時性所得"), ("economic mobility", "經濟流動性"), ("utilitarianism", "功利主義"),
           ("utility", "效用"), ("diminishing marginal utility", "邊際效用遞減"), ("liberalism", "自由主義"), ("veil of ignorance", "無知之幕"), ("maximin criterion", "最大最小準則"),
           ("social insurance", "社會保險"), ("libertarianism", "自由意志論"), ("welfare", "社會福利"), ("negative income tax", "負所得稅"), ("Earned Income Tax Credit (EITC)", "勞動所得稅扣抵制"),
           ("effective marginal tax rate", "有效邊際稅率"), ("workfare", "工作福利制")]))
add(P("Annual-income data show large <b>inequality</b> (the top 20% earn about ten times the bottom 20%) and a <b>poverty rate</b> around 10–15%, but they overstate differences in living standards because of <b>in-kind transfers</b>, the <b>life cycle</b>, <b>transitory income</b> and <b>mobility</b>. <b>Utilitarians</b> maximize total utility, <b>liberals</b> (Rawls) maximize the well-being of the worst-off, <b>libertarians</b> (Nozick) want equal opportunity, not equal income. Anti-poverty programs help the poor but, because benefits fall as income rises, create <b>high effective marginal tax rates</b> that weaken work incentives: equity costs efficiency.",
      "年所得資料顯示很大的<b>不平均</b>（最富 20% 約是最窮 20% 的十倍）和約 10–15% 的<b>貧窮率</b>，但因為<b>實物移轉</b>、<b>生命週期</b>、<b>暫時性所得</b>和<b>流動性</b>，它高估了生活水準的差距。<b>功利主義</b>追求總效用最大，<b>自由主義</b>（Rawls）追求最差的人福利最大，<b>自由意志論</b>（Nozick）要機會平等而不是所得平等。反貧窮計畫幫助窮人，但補助隨所得增加而減少，造成很高的<b>有效邊際稅率</b>、削弱工作誘因：追求公平要付出效率的代價。", "one"))

add(H3("20-1", "★★", "The U.S. income distribution and inequality", "美國的所得分配與不均"))
add(TBL(["Group (2014)", "Annual household income"], [["Bottom quintile", "under $21,430"], ["Second quintile", "$21,430 – $41,166"], ["Middle quintile", "$41,167 – $68,199"], ["Fourth quintile", "$68,200 – $112,253"], ["Top quintile", "$112,254 and over"], ["Top 5 percent", "$206,563 and over"]]))
add(UL(("A %s is one-fifth of all households, ranked by income. A common inequality measure is the <b>income share of the top 20%% divided by the income share of the bottom 20%%</b>; in the U.S. it has risen since the 1970s, and the richest 20%% earn about <b>ten times</b> as much as the poorest 20%%." % T("quintile", "五等分位"),
        "<b class=\"en\">quintile</b>（五等分位）：依所得排序後五分之一的家戶。常用的不均指標是<b>最富 20% 的所得占比 ÷ 最窮 20% 的所得占比</b>；美國從 1970 年代以來一直上升，最富 20% 的所得約是最窮 20% 的<b>十倍</b>。"),
       ("Compared with other countries, the U.S. has more inequality than Japan or Germany but less than Brazil or South Africa (same measure, “Inequality around the world”).", "和其他國家比，美國比日本、德國不平均，但比巴西、南非平均（同一指標，「全球不均」）。")))
add(EX("Appendix Question 4 (p8): two communities", "Appendix Question 4（p8）：兩個社區",
       "In one community, ten families earn $100,000 and ten earn $20,000. In the other, ten earn $200,000 and ten earn $22,000. a. Where is income more unequal? Where is poverty likely worse? b. Which would you prefer?",
       "一個社區：十個家庭年收 $100,000，十個 $20,000。另一個：十個 $200,000，十個 $22,000。a. 哪裡比較不平均？哪裡貧窮可能比較嚴重？b. 你比較喜歡哪個？",
       "a. Ratio of rich to poor: 100,000 ÷ 20,000 = <b>5</b> vs. 200,000 ÷ 22,000 ≈ <b>9.1</b>, so the <b>second</b> community is more unequal. But the poor earn less in the <b>first</b> ($20,000 < $22,000), so poverty is worse there. b. There is no single right answer: a <b>libertarian</b> or <b>utilitarian</b> would likely prefer the second (everyone is richer, total income is higher); someone who cares about inequality itself might prefer the first; a <b>liberal</b> using the maximin criterion prefers the <b>second</b>, because its worst-off families have more ($22,000).",
       "a. 富窮比：100,000 ÷ 20,000 = 5，200,000 ÷ 22,000 ≈ 9.1，所以<b>第二個</b>比較不平均。但第一個的窮人收入比較低（$20,000 < $22,000），所以<b>第一個</b>貧窮比較嚴重。b. 沒有唯一答案：<b>自由意志論</b>或<b>功利主義</b>者可能偏好第二個（大家都比較有錢、總所得比較高）；在乎不平均本身的人可能偏好第一個；用最大最小準則的<b>自由主義</b>者偏好<b>第二個</b>，因為最窮的家庭比較多錢（$22,000）。"))

add(H3("20-2", "★★★", "Poverty", "貧窮"))
add(UL(("%s: the percentage of the population whose family income falls below an absolute level called the %s." % (T("Poverty rate", "貧窮率"), T("poverty line", "貧窮線")),
        "<b class=\"en\">Poverty rate</b>（貧窮率）：家庭所得低於一個絕對水準（<b class=\"en\">poverty line</b>，貧窮線）的人口比例。"),
       ("The poverty line is set by the federal government at roughly <b>three times the cost of an adequate diet</b>; it <b>depends on family size</b> and is <b>adjusted every year</b> for changes in the price level.", "貧窮線由聯邦政府訂，大約是<b>足夠飲食成本的三倍</b>；<b>依家庭人數不同</b>，而且<b>每年依物價調整</b>。"),
       ("In 2025: median family income $110,500; poverty line for a family of four $33,207; poverty rate <b>10.2%</b>.", "2025 年：家庭所得中位數 $110,500；四口之家貧窮線 $33,207；貧窮率 <b>10.2%</b>。"),
       ("Poverty hits some groups harder (2012): all persons 14.8%; Black 26.2%, Hispanic 23.6%, children 21.1%, <b>female household with no spouse present 33.1%</b>; married-couple families only 6.2%.", "有些群體貧窮率特別高（2012）：全體 14.8%；黑人 26.2%、西班牙裔 23.6%、兒童 21.1%、<b>無配偶的女性戶長家庭 33.1%</b>；已婚夫妻家庭只有 6.2%。")))

add(H3("20-3", "★★★", "Problems in measuring inequality", "衡量不均的問題"))
add(P("Annual household income gives an <b>incomplete picture</b> of inequality in living standards:", "家戶年所得對生活水準的不均只給出<b>不完整的圖像</b>："))
add(UL(("<b>1. In-kind transfers</b> are not counted: %s are transfers to the poor in the form of <b>goods and services rather than cash</b> (food stamps, Medicaid)." % T("in-kind transfers", "實物移轉"),
        "<b>1. 沒算到實物移轉</b>：<b class=\"en\">in-kind transfers</b>（實物移轉）是用<b>物品和服務而不是現金</b>給窮人的移轉（食物券、醫療補助）。"),
       ("<b>2. The life cycle</b>: the %s is the regular pattern of income variation over a person's life (low when young, peak in middle age, low in retirement). It creates inequality in annual income that may not mean inequality in living standards, because people can <b>borrow and save</b> to offset it (e.g. saving for retirement)." % T("life cycle", "生命週期"),
        "<b>2. 生命週期</b>：<b class=\"en\">life cycle</b>（生命週期）是一生中所得規律的變化（年輕低、中年高、退休又低）。它造成年所得不均，但不一定是生活水準不均，因為人可以<b>借錢和儲蓄</b>來抵銷（例如為退休存錢）。"),
       ("<b>3. Transitory vs. permanent income</b>: transitory changes (a bad year, a bonus) need not affect the standard of living; a family's ability to buy goods depends largely on its %s, its normal income." % T("permanent income", "恆常所得"),
        "<b>3. 暫時性所得 vs. 恆常所得</b>：暫時性的變動（某年不好、一筆獎金）不一定影響生活水準；家庭的購買力主要看它的<b class=\"en\">permanent income</b>（恆常所得），也就是正常的所得。")))
add(P("<b>Economic mobility</b> (經濟流動性): many people move among income classes, some because of transitory variation, some because of persistent changes; many of those below the poverty line are there only <b>temporarily</b>. Almost 60% of families stay in the poorest or richest quintile for a decade or longer, and about 20% move up or down by more than one quintile in a decade. Almost 45% of poverty spells last 2 to 4 months; for 15% of poor families poverty lasts more than 2 years (about 7 million families in chronic poverty). So <b>the distribution of well-being is probably less unequal than the distribution of annual income</b>.",
      "<b>經濟流動性</b>：很多人會在所得階層之間移動，有的是暫時性的變動，有的是長期的改變；很多在貧窮線以下的人只是<b>暫時</b>的。將近 60% 的家庭在最窮或最富的五分位待十年以上，約 20% 在十年內上下移動超過一個五分位。將近 45% 的貧窮只持續 2 到 4 個月；15% 的窮困家庭貧窮超過 2 年（約 700 萬個家庭長期貧窮）。所以<b>福利的分配可能比年所得的分配更平均</b>。"))

add(H3("20-4", "★★★", "Political philosophies of redistribution", "重分配的政治哲學"))
add(TBL(["Philosophy<span class=\"zhn\">哲學</span>", "Government should…<span class=\"zhn\">政府應該…</span>", "Key idea<span class=\"zhn\">核心想法</span>", "Redistribution<span class=\"zhn\">重分配</span>"], [
    ["<b>Utilitarianism</b> 功利主義<br>(Bentham, J. S. Mill)", "maximize society's <b>total utility</b>"+'<span class="zhn">使社會的總效用最大化</span>', "<b>Diminishing marginal utility</b>: $1 taken from the rich and given to the poor raises the poor's utility more than it lowers the rich's"+'<span class="zhn">邊際效用遞減：從富人拿走 $1 給窮人，窮人效用的增加大於富人效用的減少</span>', "Some, but <b>not full equalization</b>: incentive effects and efficiency losses would shrink total income"+'<span class="zhn">有一些，但不完全平均：誘因效果與效率損失會讓總所得變少</span>'],
    ["<b>Liberalism</b> 自由主義<br>(John Rawls)", "choose policies an impartial observer would call just behind a <b>veil of ignorance</b>"+'<span class="zhn">選擇公正的旁觀者在無知之幕後會認為公正的政策</span>', "<b>Maximin criterion</b>: maximize the well-being of society's <b>worst-off</b> person; redistribution is <b>social insurance</b> against bad luck"+'<span class="zhn">最大最小準則：使社會中最弱勢者的福利最大化；重分配是對抗壞運氣的社會保險</span>', "<b>More</b> than utilitarianism (still not complete equalization)"+'<span class="zhn">比功利主義多（但仍非完全平均）</span>'],
    ["<b>Libertarianism</b> 自由意志論<br>(Robert Nozick)", "punish crimes and enforce voluntary agreements, but <b>not redistribute income</b>"+'<span class="zhn">懲罰犯罪、執行自願契約，但不重分配所得</span>', "Focus on the <b>process</b>, not the outcome: enforce rights and <b>equalize opportunities</b>; a fairly achieved distribution should not be changed, even if unequal"+'<span class="zhn">重視過程而非結果：保障權利並平等化機會；公平取得的分配即使不平等也不應改變</span>', "<b>None</b>"+'<span class="zhn">沒有</span>']]))
add(UL(("%s: a measure of happiness or satisfaction." % T("Utility", "效用"), "<b class=\"en\">Utility</b>（效用）：快樂或滿足的程度。"),
       ("The %s forces people to think from an impartial perspective (you do not know whether you will be rich or poor) and encourages rules that are fair for everyone." % T("veil of ignorance", "無知之幕"), "<b class=\"en\">veil of ignorance</b>（無知之幕）：讓人從公正的角度思考（你不知道自己會是有錢人還是窮人），鼓勵對每個人都公平的規則。"),
       ("%s: a government policy aimed at protecting people against the risk of adverse events." % T("Social insurance", "社會保險"), "<b class=\"en\">Social insurance</b>（社會保險）：保護人們免於不利事件風險的政府政策。")))

add(H3("20-5", "★★★", "Policies to reduce poverty", "減少貧窮的政策"))
add(P("Poor families are more likely to experience homelessness, drug dependence, health problems, teen pregnancy, illiteracy and unemployment, so most people believe the government should provide a <b>safety net</b>.", "貧窮家庭比較容易遇到無家可歸、藥物依賴、健康問題、少女懷孕、文盲和失業，所以多數人認為政府應該提供<b>社會安全網</b>。"))
add('<h4>1. Minimum-wage laws' + z("最低工資法") + '</h4>')
add(UL(("<b>For</b>: helps the poor <b>without any cost to the government</b>; little effect on employment if demand for unskilled labor is <b>inelastic</b>.", "<b>支持</b>：幫助窮人，<b>政府不用花錢</b>；如果非技術勞動的需求<b>缺乏彈性</b>，對就業影響不大。"),
       ("<b>Against</b>: in the long run demand for unskilled labor is likely <b>elastic</b>, so the minimum wage causes substantial <b>unemployment</b> among the unskilled; those helped are more likely to be <b>teens from middle-income families</b> than low-income adult workers.", "<b>反對</b>：長期來看非技術勞動需求可能<b>有彈性</b>，所以最低工資會造成非技術勞工大量<b>失業</b>；受惠的比較可能是<b>中產家庭的青少年</b>，而不是低收入的成年勞工。"),
       ("A minimum wage above equilibrium: L₁ workers earn more, L₀ − L₁ are unemployed, total surplus falls; whether total earnings rise depends on the <b>elasticity of labor demand</b>. Studies show little effect on employment, so the surplus loss may be small.", "高於均衡的最低工資：L₁ 的勞工賺得比較多，L₀ − L₁ 失業，總剩餘下降；總收入會不會增加取決於<b>勞動需求彈性</b>。研究發現對就業影響不大，所以剩餘損失可能很小。")))
add("{{FIG_MINW}}")
add('<h4>2. Welfare' + z("社會福利") + '</h4>')
add(UL(("%s: government programs that supplement the incomes of the needy: <b>TANF</b> (Temporary Assistance for Needy Families, 貧窮家庭暫時性救助金方案) and <b>SSI</b> (Supplemental Security Income, 社會安全生活補助金)." % T("Welfare", "社會福利"),
        "<b class=\"en\">Welfare</b>（社會福利）：補貼需要者所得的政府計畫：<b>TANF</b>（貧窮家庭暫時性救助金方案）和 <b>SSI</b>（社會安全生活補助金）。"),
       ("<b>Critics</b>: such programs create incentives to <b>become or remain needy</b>, and welfare contributed to the rise of the single-parent family. <b>Proponents</b>: inflation-adjusted benefits <b>fell</b> while single-parent families increased; the size of the incentive problem is unknown.", "<b>批評者</b>：這些計畫給人<b>變窮或保持窮</b>的誘因，社會福利助長了單親家庭增加。<b>支持者</b>：單親家庭增加時，經通膨調整的補助其實是<b>下降</b>的；誘因問題有多嚴重並不清楚。")))
add('<h4>3. In-kind transfers' + z("實物移轉") + '</h4>')
add(UL(("Goods or services provided to the needy: homeless shelters, soup kitchens, <b>SNAP</b> (a plastic card to buy food at stores), <b>Medicaid</b> (government health care for the poor).", "提供給需要者的物品或服務：遊民收容所、救濟廚房、<b>SNAP</b>（可在商店買食物的卡片）、<b>Medicaid</b>（政府提供窮人的醫療）。"),
       ("The alternative is <b>cash</b>: people can buy what they most need; critics argue cash could be spent on drugs or alcohol.", "另一個選擇是<b>現金</b>：人可以買最需要的東西；批評者認為現金可能被拿去買毒品或酒。")))
add('<h4>4. Negative income tax and the EITC' + z("負所得稅與勞動所得稅扣抵") + '</h4>')
add(UL(("%s: a tax system that collects revenue from high-income households and <b>gives transfers to low-income households</b>: a family with no income receives a guaranteed amount, and the transfer shrinks as earnings rise." % T("Negative income tax", "負所得稅"),
        "<b class=\"en\">Negative income tax</b>（負所得稅）：向高所得家戶收稅、<b>給低所得家戶移轉</b>的稅制：沒有收入的家庭拿到保證金額，賺得越多補助越少。"),
       ("%s is similar: low-income <b>workers</b> receive credits on their federal taxes; its value depends on income and the number of children. It does not interfere with market incentives because it <b>affects only people who work</b>; its disadvantage: it does not help the unemployed, the sick or the disabled." % T("Earned Income Tax Credit (EITC)", "勞動所得稅扣抵制"),
        "<b class=\"en\">Earned Income Tax Credit</b>（EITC，勞動所得稅扣抵制）類似負所得稅：低所得<b>勞工</b>可以抵扣聯邦稅，金額依所得和小孩人數而定。因為<b>只影響有工作的人</b>，不干擾市場誘因；缺點是幫不到失業、生病或殘障的人。")))
add("{{FIG_NIT}}")
add(BOX("Worked example", "Guarantee $8,000, transfer reduced 40 cents per dollar earned: after-tax income = 8,000 + 0.6 × earnings. Break-even income = 8,000 ÷ 0.4 = <b>$20,000</b>. A family earning $10,000 gets 8,000 − 0.4 × 10,000 = $4,000 and ends with <b>$14,000</b>; at $30,000 it pays 0.4 × 30,000 − 8,000 = $4,000 in tax and keeps $26,000. Every extra dollar earned adds only 60 cents: a <b>40% effective marginal tax rate</b>.",
        "<b>算一次</b> 保證金額 $8,000，每多賺 1 元補助少 0.4 元：稅後所得 = 8,000 + 0.6 × 收入。損益兩平所得 = 8,000 ÷ 0.4 = $20,000。賺 $10,000 的家庭拿到 8,000 − 0.4 × 10,000 = $4,000，最後有 $14,000；賺 $30,000 要繳 0.4 × 30,000 − 8,000 = $4,000 稅，剩 $26,000。每多賺 1 元只多 0.6 元：<b>有效邊際稅率 40%</b>。"))

add(H3("20-6", "★★★", "Anti-poverty programs and work incentives", "反貧窮計畫與工作誘因"))
add(UL(("Assistance from anti-poverty programs <b>declines as income rises</b>, so poor families face high %s, exceeding <b>100%%</b> in some cases (earning $1 more loses more than $1 of benefits). Such policies discourage the poor from escaping poverty on their own." % T("effective marginal tax rates", "有效邊際稅率"),
        "反貧窮計畫的補助<b>隨所得增加而減少</b>，所以窮困家庭面對很高的<b class=\"en\">effective marginal tax rates</b>（有效邊際稅率），有時超過 <b>100%</b>（多賺 1 元卻少拿超過 1 元的補助）。這種政策讓窮人不想靠自己脫貧。"),
       ("<b>Public employment</b> for the poor overcomes shortcomings of the EITC (does not help the unemployed) and the NIT (reduces the incentive to work).", "<b>公共就業</b>可以補 EITC（幫不到失業者）和負所得稅（降低工作誘因）的缺點。"),
       ("%s: a system requiring people to <b>accept government jobs while collecting benefits</b>. Problems: if public wages equal private wages, some workers prefer government jobs; make-work programs are not productive; the government grows. Another possibility: benefits for a <b>limited period of time</b>." % T("Workfare", "工作福利制"),
        "<b class=\"en\">Workfare</b>（工作福利制）：要求領補助的人<b>接受政府工作</b>的制度。問題：公部門工資和民間一樣時，有些人寧願做公職；為了做而做的工作沒有生產力；政府規模變大。另一個做法：補助只給<b>一段有限期間</b>。"),
       ("<b>A combination of methods</b>: an NIT with payments set <b>below the poverty threshold</b>, a public-service wage <b>below the minimum wage</b>, and privatized management of the public employment program, so private work always pays more.", "<b>綜合做法</b>：負所得稅的給付訂在<b>貧窮線以下</b>、公共服務工資訂在<b>最低工資以下</b>、公共就業計畫交給民間管理，讓民間工作永遠比較划算。")))
add(BOX("Who are the rich and the poor?", "Highest incomes: college-educated Asian married couples aged 45–54 with two children in the Northeast. Lowest: a black woman over 65 living alone in the South with fewer than nine years of schooling; also young single mothers without a high-school diploma. <b>Education</b> matters most (a professional or doctorate degree earns about five times the income of a high-school dropout), then household type and size (a married couple with two children earns about three times a single female household), then race.",
        "<b>誰是有錢人、誰是窮人？</b> 所得最高：住在東北部、45–54 歲、有兩個小孩、大學學歷的亞裔已婚夫妻。最低：住在南部、獨居、受教育不到九年、65 歲以上的黑人女性；以及沒高中學歷的年輕單親媽媽。<b>教育</b>影響最大（專業或博士學位的所得約是高中沒畢業的五倍），其次是家戶型態和人數（有兩個小孩的已婚夫妻約是單親女性家庭的三倍），再來是種族。"))
add(EX("Appendix Question 8 (p47): TANF and the EITC", "Appendix Question 8（p47）：TANF 與 EITC",
       "a. When a woman with children and very low income earns an extra dollar, she receives less in TANF benefits. Effect on the labor supply of low-income women? b. The EITC gives greater benefits as low-income workers earn more (up to a point). Effect on their labor supply? c. What are the disadvantages of eliminating TANF and giving the savings to the EITC?",
       "a. 有小孩、收入很低的女性多賺 1 元，TANF 補助就變少。對低收入女性的勞動供給有什麼影響？b. EITC 在一定範圍內，低收入勞工賺越多補助越多。對他們的勞動供給有什麼影響？c. 取消 TANF、把省下的錢給 EITC 有什麼缺點？",
       "a. It <b>reduces</b> labor supply: the benefit cut acts like a high marginal tax on earnings, so working more pays little. b. It <b>increases</b> labor supply (in the phase-in range): each dollar earned brings an extra credit, so work pays more. c. People who <b>cannot work</b> (the unemployed, the sick or disabled, mothers of very young children) would lose all help, because the EITC helps only those with earnings.",
       "a. <b>降低</b>勞動供給：補助減少就像對收入課很高的邊際稅，多工作也沒多少好處。b. <b>增加</b>勞動供給（在遞增區間）：每多賺 1 元還多拿抵扣，工作更划算。c. <b>無法工作</b>的人（失業、生病或殘障、小孩很小的媽媽）會完全沒有補助，因為 EITC 只幫有收入的人。"))
add(SUM([("Income data show wide disparity: the richest 20% earn about ten times as much as the poorest 20%; the poverty rate is about 10–15% and much higher for some groups.", "所得資料顯示差距很大：最富 20% 約是最窮 20% 的十倍；貧窮率約 10–15%，某些群體高很多。"),
         ("In-kind transfers, the life cycle, transitory income and economic mobility make annual income overstate inequality in living standards.", "實物移轉、生命週期、暫時性所得和經濟流動性，讓年所得高估了生活水準的不均。"),
         ("Utilitarians maximize the sum of utility; liberals maximize the well-being of the worst-off; libertarians want equality of opportunity, not of income.", "功利主義追求效用總和最大；自由主義追求最差的人福利最大；自由意志論要的是機會平等，不是所得平等。"),
         ("Minimum wages, welfare, in-kind transfers, negative income taxes and the EITC can help the poor.", "最低工資、社會福利、實物移轉、負所得稅和 EITC 都能幫助窮人。"),
         ("Because assistance falls as income rises, the poor face high effective marginal tax rates that discourage them from escaping poverty on their own; policies for equity often sacrifice efficiency.", "因為補助隨所得增加而減少，窮人面對很高的有效邊際稅率，不想靠自己脫貧；追求公平的政策常常犧牲效率。")]))
add(TRAP([("A higher rich-to-poor <b>ratio</b> means more inequality, but not necessarily worse poverty: compare the poor's <b>absolute</b> income too (Appendix Question 4).", "富窮<b>比值</b>比較高代表比較不平均，但貧窮不一定比較嚴重：還要比窮人的<b>絕對</b>所得（Appendix Question 4）。"),
          ("The poverty line is an <b>absolute</b> level (≈ 3 × food cost, by family size, adjusted for prices), not a share of median income.", "貧窮線是<b>絕對</b>水準（約 3 倍飲食成本、依家庭人數、依物價調整），不是中位數所得的某個比例。"),
          ("In-kind transfers are <b>not</b> counted in income, so measured poverty overstates hardship.", "實物移轉<b>沒有</b>算進所得，所以測得的貧窮高估了困難程度。"),
          ("Utilitarians do <b>not</b> want full equality (incentives); liberals want <b>more</b> redistribution than utilitarians; libertarians want <b>none</b>. “Veil of ignorance” and “maximin” belong to <b>liberalism</b> (Rawls).", "功利主義<b>不</b>主張完全平均（有誘因問題）；自由主義要的重分配<b>比</b>功利主義多；自由意志論<b>不要</b>重分配。「無知之幕」和「最大最小」是<b>自由主義</b>（Rawls）的。"),
          ("The EITC helps only people <b>who work</b>; the NIT also helps people with no income but weakens work incentives.", "EITC 只幫<b>有工作</b>的人；負所得稅也幫沒收入的人，但會削弱工作誘因。"),
          ("Effective marginal tax rate = benefit lost per extra dollar earned; it can exceed 100%.", "有效邊際稅率 = 每多賺 1 元少拿的補助；可能超過 100%。")]))
add('</div><h3>Interactive: a minimum wage and total surplus' + z("互動：最低工資與總剩餘") + '</h3><div class="ilab" id="w-minw"><span class="lbl">Interactive · slide 28 market (D: W = 10 − L/1000, S: W = L/1000)</span>')
add('<div class="lab-row"><label>Minimum wage <input type="range" class="mw-w" min="4" max="9.5" step="0.5" value="7" data-pre="$"><b></b></label><button class="btn mw-ex" type="button" data-w="7">Slide: $7</button><button class="btn mw-ex" type="button" data-w="5">No minimum ($5)</button><button class="btn mw-ex" type="button" data-w="9">$9</button></div>')
add('<div class="mw-svg"></div><div class="calc mw-out"></div></div>')
add('<h3>Interactive: the negative income tax' + z("互動：負所得稅") + '</h3><div class="ilab" id="w-nit"><span class="lbl">Interactive · guarantee, phase-out rate and work incentives</span>')
add('<div class="lab-row"><label>Guarantee G ($1,000s) <input type="range" class="nt-g" min="0" max="20" step="1" value="8" data-pre="$"><b></b></label><label>Phase-out rate t <input type="range" class="nt-t" min="10" max="100" step="5" value="40" data-suf="%"><b></b></label><label>Family earnings ($1,000s) <input type="range" class="nt-i" min="0" max="60" step="1" value="10" data-pre="$"><b></b></label></div>')
add('<div class="nt-svg"></div><div class="calc nt-out"></div></div>')
add('<h2 class="part" id="ch20-mc"><span>Part 1</span> Multiple choice (10 questions)</h2><div class="quiz" data-quiz="ch20"></div></section>')
open(os.path.join(HERE, "econ-final", "ch20.html"), "w", encoding="utf-8").write("\n".join(c) + "\n")
print("ok")
