"""Homework-sheet questions for the economics final page (teacher's 作業卷 CH12, CH22, CH28).
Question numbers and option order follow the homework sheet. Imported by econ_final_build.py."""

def Q(q, o, a, hw, ch, qz, oz, e, fig=None):
    d = {"q": q, "o": o, "a": a, "hw": hw, "ch": ch, "qz": qz, "oz": oz, "e": e}
    if fig:
        d["fig"] = fig
    return d

PHONE = ('<div class="tbl"><table><tr><th></th><th>Peak Minutes</th><th>Messaging</th><th>Data Usage</th><th>Monthly Fee</th></tr>'
         '<tr><td>Plan A</td><td>450</td><td>200</td><td>2GB/month</td><td>$69.99</td></tr>'
         '<tr><td>Plan B</td><td>900</td><td>1000</td><td>5GB/month</td><td>$119.99</td></tr>'
         '<tr><td>Plan C</td><td>Unlimited</td><td>Unlimited</td><td>Unlimited</td><td>$149.99</td></tr></table></div>')
FRANKLIN = ('<div class="tbl"><table><tr><th>Voter Type</th><th>Type A</th><th>Type B</th><th>Type C</th><th>Type D</th></tr>'
            '<tr><td>% of Electorate</td><td>14</td><td>40</td><td>28</td><td>18</td></tr>'
            '<tr><td>First choice</td><td>taxes</td><td>streetlights</td><td>arts</td><td>police</td></tr>'
            '<tr><td>Second choice</td><td>police</td><td>arts</td><td>taxes</td><td>arts</td></tr>'
            '<tr><td>Third choice</td><td>streetlights</td><td>taxes</td><td>police</td><td>streetlights</td></tr>'
            '<tr><td>Fourth choice</td><td>arts</td><td>police</td><td>streetlights</td><td>taxes</td></tr></table></div>')

HW = {}
HW["hw12"] = [
 Q("In choosing the form of a tax, there is often a tradeoff between",
   ["allocative and productive efficiency.", "profits and revenues.", "efficiency and fairness.", "fairness and profits."], 2, "Homework CH12 #1", 12,
   "選擇課稅方式時，常常要在哪兩者之間取捨？", ["配置效率與生產效率", "利潤與收入", "效率與公平", "公平與利潤"],
   "稅制的兩大目標是效率和公平，兩者常互相衝突。"),
 Q("The resources that a taxpayer devotes to complying with the tax laws are a type of",
   ["consumption tax.", "value-added tax.", "deadweight loss.", "producer surplus."], 2, "Homework CH12 #2", 12,
   "納稅人花在遵守稅法上的資源，屬於哪一種？", ["消費稅", "加值稅", "無謂損失", "生產者剩餘"],
   "報稅花的時間和錢是行政負擔（administrative burden），講義明說它是一種無謂損失。"),
 Q("Athos, Porthos, and Aramis each like to take fencing lessons. The price of a fencing lesson is $11. Athos values a lesson at $16, Porthos at $14, and Aramis at $12. Suppose that if the government taxes fencing lessons at $2 each, the price will rise to $13. A consequence of the tax is that consumer surplus shrinks by",
   ["$4 and tax revenues increase by $6, so there is a deadweight loss of $2.", "$6 and tax revenues increase by $6, so there is no deadweight loss.", "$5 and tax revenues increase by $6, so there is no deadweight loss.", "$5 and tax revenues increase by $4, so there is a deadweight loss of $1."], 3, "Homework CH12 #3", 12,
   "Athos、Porthos、Aramis 都想上擊劍課，一堂 $11。三人對一堂課的評價分別是 $16、$14、$12。政府每堂課課稅 $2 後價格漲到 $13。課稅的結果是消費者剩餘減少",
   ["$4，稅收增加 $6，無謂損失 $2", "$6，稅收增加 $6，沒有無謂損失", "$5，稅收增加 $6，沒有無謂損失", "$5，稅收增加 $4，無謂損失 $1"],
   "課稅前剩餘 = 5 + 3 + 1 = 9。課稅後價格 13，Aramis（評價 12）不買了，剩餘 = 3 + 1 = 4，減少 5。只有 2 人買，稅收 = 2 × 2 = 4。無謂損失 = 5 − 4 = 1（就是 Aramis 原本的 $1 剩餘）。"),
 Q("Why do some policymakers support a consumption tax rather than an earnings tax?",
   ["The average tax rate would be lower under a consumption tax.", "A consumption tax would encourage people to save earned income.", "A consumption tax would raise more revenues than an income tax.", "The marginal tax rate would be higher under an earnings tax."], 1, "Homework CH12 #4", 12,
   "為什麼有些政策制定者支持消費稅，而不是所得稅？", ["消費稅的平均稅率比較低", "消費稅會鼓勵人們把賺來的錢存起來", "消費稅收到的稅比所得稅多", "所得稅的邊際稅率比較高"],
   "所得稅連利息也課，降低儲蓄誘因；消費稅只課花掉的錢，存起來的不課，所以鼓勵儲蓄。"),
 Q("Individual Retirement Accounts and 401(k) plans make the current U.S. tax system",
   ["less like European tax systems than it otherwise would be.", "more like a payroll tax than it otherwise would be.", "more like an income tax than it otherwise would be.", "more like a consumption tax than it otherwise would be."], 3, "Homework CH12 #5", 12,
   "個人退休帳戶（IRA）和 401(k) 計畫讓美國現行稅制", ["比較不像歐洲的稅制", "比較像工資稅", "比較像所得稅", "比較像消費稅"],
   "存進 IRA、401(k) 的錢退休提領前不課稅，等於儲蓄不課稅，讓稅制更像消費稅。"),
 Q("Suppose the government imposes a tax of 10 percent on the first $40,000 of income and 20 percent on all income above $40,000. What are the tax liability and the marginal tax rate for a person whose income is $50,000?",
   ["12 percent and 20 percent, respectively", "12 percent and $50,000, respectively", "$6,000 and 12 percent, respectively", "$6,000 and 20 percent, respectively"], 3, "Homework CH12 #6", 12,
   "政府對所得的前 $40,000 課 10%，超過 $40,000 的部分課 20%。所得 $50,000 的人，應繳稅額和邊際稅率是多少？",
   ["分別是 12% 和 20%", "分別是 12% 和 $50,000", "分別是 $6,000 和 12%", "分別是 $6,000 和 20%"],
   "稅額 = 40,000 × 10% + 10,000 × 20% = 4,000 + 2,000 = $6,000。邊際稅率 = 最後一塊錢的稅率 = 20%。（平均稅率才是 6,000 ÷ 50,000 = 12%，選項 c 把它當成邊際稅率是陷阱。）"),
 Q("The most efficient tax possible is a",
   ["marginal income tax.", "lump-sum tax.", "consumption tax.", "corporate profit tax."], 1, "Homework CH12 #7", 12,
   "最有效率的稅是", ["邊際所得稅", "定額稅", "消費稅", "公司利潤稅"],
   "定額稅不管你做什麼都繳一樣多，不扭曲決策、沒有無謂損失、行政負擔最小。"),
 Q("Assume a small town decides to build a park by imposing a $2,000 lump-sum tax on each household. If a household's income rises from $50,000 to $75,000, its marginal tax rate is:",
   ["0%", "2.67%", "4%", "8%"], 0, "Homework CH12 #8", 12,
   "一個小鎮為了蓋公園，對每戶課 $2,000 定額稅。如果某戶所得從 $50,000 增加到 $75,000，它的邊際稅率是",
   ["0%", "2.67%", "4%", "8%"],
   "定額稅不隨所得變，多賺的 $25,000 一毛稅都不用多繳，邊際稅率 = 0%。（平均稅率從 4% 降到 2.67%，選項 b、c 是平均稅率。）"),
 Q("The concept that people should pay taxes based on the benefits they receive from government services is called",
   ["the ability-to-pay principle.", "the benefits principle.", "horizontal equity.", "vertical equity."], 1, "Homework CH12 #9", 12,
   "「人們應該依照從政府服務得到的好處來繳稅」這個概念叫做", ["量能課稅原則", "受益原則", "水平公平", "垂直公平"],
   "依受益多寡繳稅 = 受益原則（例：汽油稅，用路越多繳越多）。"),
 Q("Vertical equity and horizontal equity are associated with",
   ["the benefits principle of taxation.", "the ability-to-pay principle of taxation.", "taxes that have no deadweight losses.", "falling marginal tax rates."], 1, "Homework CH12 #10", 12,
   "垂直公平和水平公平和什麼有關？", ["受益課稅原則", "量能課稅原則", "沒有無謂損失的稅", "遞減的邊際稅率"],
   "垂直公平（能力高的多繳）和水平公平（能力相同的繳一樣）都是量能課稅原則底下的兩個概念。"),
]
HW["hw22"] = [
 Q("Which of the following relationships involves asymmetric information?",
   ["Patients can look up information regarding certain prescription drugs giving them the same information as their doctors.",
    "Consumer Reports allows customers of DVD players to know as much about the quality of various players as the store salesperson.",
    "Car Fax allows car buyers to obtain used-vehicle histories providing them with the same information as the dealership salesperson.",
    "The batter in a baseball game must guess whether the pitcher is going to throw a fastball, curveball, or change-up."], 3, "Homework CH22 #1", 22,
   "下列哪一種關係有資訊不對稱？",
   ["病人能查處方藥資訊，和醫生知道的一樣多", "消費者報告讓 DVD 播放機的顧客和店員一樣了解品質", "Car Fax 讓買二手車的人查到車歷，和車商業務知道的一樣", "棒球打者必須猜投手要投快速球、曲球還是變速球"],
   "a、b、c 都是讓雙方資訊一樣多；只有 d 投手知道自己要投什麼、打者不知道，資訊不對稱。"),
 Q("Moral hazard occurs when",
   ["an employer closely monitors an employee.",
    "two people consider a trade with each other and one person has relevant information about some aspect of the product's quality that the other person lacks.",
    "an employee lacks an incentive to promote the best interests of the employer, and the employer cannot observe the actions of the employee.",
    "an employee closely monitors the actions of her employer."], 2, "Homework CH22 #2", 22,
   "道德風險發生在什麼時候？",
   ["雇主嚴密監督員工", "兩人考慮交易，一方掌握另一方不知道的產品品質資訊", "員工沒有誘因為雇主的最佳利益努力，而雇主又看不到員工的行為", "員工嚴密監督雇主的行為"],
   "道德風險 = 隱藏行動（hidden action）：代理人沒被好好監督就偷懶。b 是隱藏特性，屬於逆選擇。"),
 Q("In the case of a moral-hazard problem, which of the following is not a way for the principal to encourage the agent to act more responsibly? The principal could",
   ["better monitor the agent.", "pay the agent above-equilibrium wages.", "delay payment to the agent.", "stop paying bonuses."], 3, "Homework CH22 #3", 22,
   "面對道德風險，下列哪一個「不是」委託人鼓勵代理人負責任的方法？委託人可以",
   ["更好地監督代理人", "付給代理人高於均衡的工資", "延後付款給代理人", "停發獎金"],
   "三種對策：加強監督、效率工資（被抓到偷懶損失更大）、延後付款（如年終獎金）。停發獎金反而拿掉誘因。"),
 Q("A radio story reported a study on the makes and models of cars that were observed going through intersections in the Washington, D.C. area without stopping at the stop signs. According to the story, Volvos were heavily overrepresented; the fraction of cars running stop signs that were Volvos was much greater than the fraction of Volvos in the total population of cars in the D.C. area. This is initially surprising because Volvo has built a reputation as an especially safe car that appeals to sensible, safety-conscious drivers. How is this observation best explained?",
   ["Volvo drivers are not willing to take risks that they would take in another, less safe car. Driving a Volvo leads to a propensity to run stop signs.",
    "Volvo drivers are not willing to take risks that they would take in another, less safe car. Driving a Volvo reduces the propensity to run stop signs.",
    "Volvo drivers are willing to take risks that they would not take in another, less safe car. Driving a Volvo reduces the propensity to run stop signs.",
    "Volvo drivers are willing to take risks that they would not take in another, less safe car. Driving a Volvo leads to a propensity to run stop signs."], 3, "Homework CH22 #4", 22,
   "一則廣播報導華盛頓特區沒在停車標誌前停下的車款。Volvo 的比例遠高於它在全部車輛中的比例。這很意外，因為 Volvo 以特別安全、吸引謹慎駕駛聞名。最好的解釋是？",
   ["Volvo 駕駛不願冒在較不安全的車上會冒的險；開 Volvo 讓人傾向闖停車標誌", "Volvo 駕駛不願冒在較不安全的車上會冒的險；開 Volvo 讓人比較不會闖停車標誌", "Volvo 駕駛願意冒在較不安全的車上不會冒的險；開 Volvo 讓人比較不會闖停車標誌", "Volvo 駕駛願意冒在較不安全的車上不會冒的險；開 Volvo 讓人傾向闖停車標誌"],
   "車很安全 → 覺得出事也不怕 → 更敢冒險，就像有保險的人比較不小心，是道德風險。前後兩句要一致：願意冒險 → 更常闖停車標誌。"),
 Q("If the seller of a used car offers a limited warranty, the warranty is an example of a(n)",
   ["signal.", "screen.", "efficiency wage.", "agent."], 0, "Homework CH22 #5", 22,
   "二手車賣家提供有限保固，這個保固是什麼的例子？", ["訊號（signal）", "篩選（screen）", "效率工資", "代理人"],
   "有資訊的一方（賣家）主動行動來透露品質 = 訊號。篩選是沒資訊的一方（買家）採取的行動。"),
 Q("A wireless telephone service provider offers three service plans to its consumers. Refer to this Scenario. By offering consumers these choices, the wireless telephone provider is",
   ["signaling to customers that they offer great customer service.", "screening customers to reveal how much they plan to use the service.", "creating asymmetric information because only the firm knows the true cost of the service.", "engaging in a principal-agent problem"], 1, "Homework CH22 #6", 22,
   "一家電信業者提供三種方案（見表）。提供這些選擇，業者是在",
   ["向顧客發出「我們服務很好」的訊號", "篩選顧客，讓他們透露自己打算用多少", "製造資訊不對稱，因為只有業者知道真實成本", "陷入委託代理問題"],
   "業者（沒資訊的一方）不知道你會用多少，設計不同方案讓你自己選，你的選擇就透露了用量 = 篩選。", PHONE),
 Q("Under majority rule, the order in which items are voted on is",
   ["unimportant, and this is a lesson of the Condorcet paradox.", "unimportant, and this is a lesson of Arrow's impossibility theorem.", "important, and this is a lesson of the Condorcet paradox.", "important, and this is a lesson of Arrow's impossibility theorem."], 2, "Homework CH22 #7", 22,
   "在多數決下，表決項目的順序", ["不重要，這是康多塞悖論的教訓", "不重要，這是 Arrow 不可能定理的教訓", "重要，這是康多塞悖論的教訓", "重要，這是 Arrow 不可能定理的教訓"],
   "康多塞悖論：多數決不一定有遞移性，所以兩兩表決的順序會改變最後贏家。Arrow 定理講的是沒有完美的投票制度。"),
 Q("The town of Franklin is facing a severe budget shortage. The town administrator has proposed four options to balance the budget: increase property taxes (taxes), cut the school arts budget (arts), turn off half of the streetlights in the town (streetlights), reduce police patrols (police). Exactly one of the four choices will prevail, and the choice will be made by way of pairwise voting, with the majority determining the outcome on each vote. Refer to this Table. If the town administrator asks voters to choose first between reducing police patrols and increasing taxes, and then between the winner of the first vote and cutting the school arts budget, and then between the winner of the second vote and turning off half of the streetlights, which choice will win the final vote?",
   ["arts", "police", "streetlights", "taxes"], 2, "Homework CH22 #8", 22,
   "Franklin 鎮預算嚴重短缺，鎮長提出四個方案：提高財產稅（taxes）、刪學校藝術預算（arts）、關掉一半路燈（streetlights）、減少警察巡邏（police）。用兩兩多數決選出一個。先 police 對 taxes，贏家再對 arts，贏家再對 streetlights。最後誰贏？",
   ["arts", "police", "streetlights", "taxes"],
   "第 1 輪 police 對 taxes：A、B、C 都比較喜歡 taxes（14 + 40 + 28 = 82%）→ taxes 勝。第 2 輪 taxes 對 arts：只有 A 喜歡 taxes（14%），B、C、D 喜歡 arts（86%）→ arts 勝。第 3 輪 arts 對 streetlights：A、B 喜歡 streetlights（14 + 40 = 54%），C、D 喜歡 arts（46%）→ streetlights 勝。", FRANKLIN),
 Q("Assume there are nine voters in a certain small town and let x = the preferred number of dollars spent per person per month on garbage collection. For Voters 1, 2, and 3, x = $10; for Voter 4, x = $15; for Voter 5, x = $18; and for Voters 6, 7, 8 and 9, x = $20. Based on these preferences, which of these dollar amounts will win over any one of the others?",
   ["$10.", "$15.", "$18", "$20."], 2, "Homework CH22 #9", 22,
   "小鎮有 9 位選民，x = 每人每月垃圾清運的理想支出。選民 1、2、3：x = $10；選民 4：$15；選民 5：$18；選民 6–9：$20。哪個金額能在兩兩對決中贏過其他任何一個？",
   ["$10", "$15", "$18", "$20"],
   "中位選民定理：9 人排好，第 5 人是中位選民，偏好 $18。$18 對任何金額都能拿到過半（例如對 $20 有 5 票，對 $10 有 6 票）。注意 $20 雖然人最多（4 人）也贏不了。"),
 Q("According to behavioral economics, participants in a half-marathon are likely to have trained",
   ["more than they planned and run faster than they anticipated.", "more than they planned but run slower than they anticipated.", "less than they planned and run slower than they anticipated.", "less than they planned but run faster than they anticipated."], 2, "Homework CH22 #10", 22,
   "根據行為經濟學，半程馬拉松參賽者很可能", ["練得比計畫多，跑得比預期快", "練得比計畫多，但跑得比預期慢", "練得比計畫少，跑得比預期慢", "練得比計畫少，但跑得比預期快"],
   "人會過度自信（overconfident），又前後不一致、偏好眼前享樂（辛苦的事做不到計畫的量），所以練得少、跑得慢。"),
]
HW["hw28"] = [
 Q("To be counted as “employed” in the U.S. labor force statistics, a person",
   ["must be working for pay and be working full time.", "must be working for pay but does not have to be working full time.",
    "does not have to be working for pay if they are working for a family business but must be employed full time.",
    "does not have to be working for pay if they are working for a family business and does not have to be working full time"], 3, "Homework CH28 #1", 28,
   "在美國勞動力統計中，要算「就業者」，一個人", ["必須有薪水，而且是全職", "必須有薪水，但不必全職", "在家族事業工作可以沒薪水，但必須全職", "在家族事業工作可以沒薪水，也不必全職"],
   "就業者包含受薪員工、自營者、在家族事業無薪幫忙的人；兼職也算就業。"),
 Q("Maury did not work last week because fire forced an evacuation of his workplace. The Bureau of Labor Statistics counts Maury as",
   ["unemployed and in the labor force.", "unemployed and not in the labor force.", "employed and in the labor force.", "employed and not in the labor force."], 2, "Homework CH28 #2", 28,
   "Maury 上週沒上班，因為火災讓工作場所撤離。勞工統計局把 Maury 算成", ["失業，在勞動力內", "失業，不在勞動力內", "就業，在勞動力內", "就業，不在勞動力內"],
   "他還有工作，只是暫時因故沒去（像請假、天候、火災），仍算就業；就業者一定在勞動力內。"),
 Q("Matilda just graduated from college. In order to devote all her efforts to college, she didn’t hold a job. She is going to tour around the country on her motorcycle for a month before she starts looking for work. Other things the same, the unemployment rate",
   ["increases, and the labor-force participation rate decreases.", "and the labor-force participation rate both increase.", "increases, and the labor-force participation rate is unaffected.", "and the labor-force participation rate are both unaffected."], 3, "Homework CH28 #3", 28,
   "Matilda 剛大學畢業，在學時沒工作。她要先騎機車環島一個月，之後才開始找工作。其他條件不變，失業率", ["上升，勞參率下降", "和勞參率都上升", "上升，勞參率不變", "和勞參率都不變"],
   "在學時沒工作也沒找工作 = 非勞動力；畢業後去旅行、還沒開始找 = 還是非勞動力。身分沒變，兩個比率都不變。"),
 Q("Discouraged workers are included in",
   ["the number of unemployed.", "frictional unemployment.", "the labor force.", "None of the above is correct."], 3, "Homework CH28 #4", 28,
   "怯志工作者被算在", ["失業人數裡", "摩擦性失業裡", "勞動力裡", "以上皆非"],
   "怯志工作者想工作但已放棄找，屬於非勞動力，不算失業，也不在勞動力內。"),
 Q("Jenna is searching for a job that suits her tastes about where to live. Mary is looking for a job that makes best use of her skills.",
   ["Jenna and Mary are both frictionally unemployed.", "Jenna and Mary are both structurally unemployed.", "Jenna is frictionally unemployed, and Mary is structurally unemployed.", "Jenna is structurally unemployed, and Mary is frictionally unemployed."], 0, "Homework CH28 #5", 28,
   "Jenna 在找符合她居住地偏好的工作；Mary 在找最能發揮她技能的工作。", ["兩人都是摩擦性失業", "兩人都是結構性失業", "Jenna 是摩擦性，Mary 是結構性", "Jenna 是結構性，Mary 是摩擦性"],
   "摩擦性失業 = 花時間找最適合自己偏好和技能的工作，兩人都是。"),
 Q("Which of the following is not correct?",
   ["Frictional unemployment is inevitable in a dynamic economy.", "Although the unemployment created by sectoral shifts is unfortunate, in the long run such changes lead to higher productivity and higher living standards.", "The internet can help facilitate the job search and reduce frictional unemployment.", "Unemployment insurance decreases frictional unemployment."], 3, "Homework CH28 #6", 28,
   "下列哪一個「不」正確？", ["動態經濟中摩擦性失業無法避免", "部門移轉造成的失業雖然不幸，長期會帶來更高生產力和生活水準", "網路能幫助找工作、減少摩擦性失業", "失業保險會減少摩擦性失業"],
   "失業保險讓人比較不急著找或接受工作，會「增加」摩擦性失業。"),
 Q("Minimum-wage laws can keep wages",
   ["above equilibrium and cause a surplus of labor.", "above equilibrium and cause a shortage of labor.", "below equilibrium and cause a surplus of labor.", "below equilibrium and cause a shortage of labor."], 0, "Homework CH28 #7", 28,
   "最低工資法可能讓工資", ["高於均衡，造成勞動過剩", "高於均衡，造成勞動短缺", "低於均衡，造成勞動過剩", "低於均衡，造成勞動短缺"],
   "工資高於均衡 → 勞動供給量 > 需求量 → 勞動過剩 = 失業。"),
 Q("Wages in excess of their equilibrium level help explain",
   ["structural unemployment but not the natural rate of unemployment.", "the natural rate of unemployment but not structural unemployment.", "both structural unemployment and the natural rate of unemployment.", "neither structural unemployment nor the natural rate of unemployment."], 2, "Homework CH28 #8", 28,
   "工資高於均衡水準可以幫助解釋", ["結構性失業，但不能解釋自然失業率", "自然失業率，但不能解釋結構性失業", "結構性失業和自然失業率都能解釋", "兩者都不能解釋"],
   "工資高於均衡造成結構性失業，而自然失業率 = 摩擦性 + 結構性，所以兩者都能解釋。"),
 Q("Which of the following is not correct?",
   ["When a union is present in a labor market, wages may not be determined by the equilibrium of supply and demand.", "Like any cartel, a union is a group of sellers acting together in the hope of exerting their joint market power.", "When unions raise wages above equilibrium, the quantity of labor supplied decreases, and the quantity of labor demanded increases.", "Most workers in the U.S. economy are not members of a union."], 2, "Homework CH28 #9", 28,
   "下列哪一個「不」正確？", ["有工會的勞動市場，工資可能不是由供需均衡決定", "工會像卡特爾一樣，是一群賣方聯合起來發揮市場力量", "工會把工資提高到均衡之上時，勞動供給量減少、需求量增加", "美國大部分工人不是工會成員"],
   "方向說反了：工資提高 → 供給量「增加」、需求量「減少」，才會有失業。"),
 Q("Suppose that bartenders and waiters have no unions. Now suppose that bartenders form a union. What does this do the labor supply and wages of waiters?",
   ["Both labor supply and wages increase.", "Labor supply increases, and wages decrease.", "Labor supply decreases, and wages increase.", "Both labor supply and wages decrease."], 1, "Homework CH28 #10", 28,
   "酒保和服務生原本都沒工會。現在酒保組了工會，這對服務生的勞動供給和工資有什麼影響？", ["勞動供給和工資都增加", "勞動供給增加，工資下降", "勞動供給減少，工資上升", "勞動供給和工資都下降"],
   "酒保工會拉高工資 → 酒保職位變少 → 局外人跑去當服務生 → 服務生勞動供給增加、工資下降（就像講義製造業工會和服務業的例子）。"),
]

# ---------- Homework CH10 (externalities) and CH11 (public goods), answers from the teacher ----------
def _figA():
    X = lambda q: 50 + q * 1.4
    Y = lambda p: 222 - p * 7.8
    s = ['<svg viewBox="0 0 420 290" role="img">',
         '<line class="ax" x1="50" y1="222" x2="340" y2="222"/><line class="ax" x1="50" y1="222" x2="50" y2="10"/>',
         '<text class="tk" x="54" y="16">Price</text><text class="tk" x="340" y="258" text-anchor="end">Quantity</text><text class="tk" x="50" y="278">Social cost = private + external cost · Supply = private cost · Demand = private value</text>']
    for q, p in ((120, 18), (160, 16), (160, 22)):
        s.append('<line class="gl" x1="50" y1="%.1f" x2="%.1f" y2="%.1f"/><line class="gl" x1="%.1f" y1="222" x2="%.1f" y2="%.1f"/>' % (Y(p), X(q), Y(p), X(q), X(q), Y(p)))
    for p in (24, 22, 18, 16, 6):
        s.append('<text class="tk" x="45" y="%.1f" text-anchor="end">%d</text>' % (Y(p) + 4, p))
    for q in (120, 160):
        s.append('<text class="tk" x="%.1f" y="237" text-anchor="middle">%d</text>' % (X(q), q))
    s.append('<text class="tk" x="45" y="237" text-anchor="end">0</text>')
    s.append('<line class="cv" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><text class="lb" x="%.1f" y="%.1f">Demand</text>' % (X(0), Y(24), X(200), Y(14), X(200) + 4, Y(14) + 4))
    s.append('<line class="cv2" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><text class="lb" x="%.1f" y="%.1f">Supply</text>' % (X(0), Y(0), X(200), Y(20), X(200) + 4, Y(20) + 4))
    s.append('<line class="cv4" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><text class="lb" x="%.1f" y="%.1f">Social cost</text>' % (X(0), Y(6), X(190), Y(25), X(190) + 4, Y(25) + 4))
    s.append('<circle class="dot" cx="%.1f" cy="%.1f" r="3.5"/><circle class="dot" cx="%.1f" cy="%.1f" r="3.5"/><circle class="dot" cx="%.1f" cy="%.1f" r="3.5"/></svg>' % (X(120), Y(18), X(160), Y(16), X(160), Y(22)))
    return "".join(s)
FIGA = _figA()

HW["hw10"] = [
 Q("All remedies for externalities share the goal of",
   ["moving the allocation of resources toward the market equilibrium.", "moving the allocation of resources toward the socially optimal equilibrium.", "increasing the allocation of resources.", "decreasing the allocation of resources."], 1, "Homework CH10 #1", 10,
   "所有矯正外部性的方法，共同的目標是什麼？", ["把資源配置推向市場均衡", "把資源配置推向社會最適均衡", "增加資源配置", "減少資源配置"],
   "外部性讓市場均衡偏離社會最適，矯正的目的就是讓結果移到社會最適。負外部性要減少、正外部性要增加，所以 c、d 都不對。"),
 Q("If a market is characterized by a positive externality that is not the result of a technology spillover,",
   ["the socially optimal level of output is less than the equilibrium level of output, and the optimal price is greater than the equilibrium price.",
    "the socially optimal level of output is greater than the equilibrium level of output, and the socially optimal price is less than the equilibrium price.",
    "the socially optimal level of output is greater than the equilibrium level of output, and the socially optimal price is greater than the equilibrium price.",
    "the socially optimal level of output is less than the equilibrium level of output, and the socially optimal price is less than the equilibrium price."], 2, "Homework CH10 #2", 10,
   "如果市場有正外部性（不是技術外溢造成的），下列何者正確？", ["社會最適產量小於均衡產量，最適價格高於均衡價格", "社會最適產量大於均衡產量，最適價格低於均衡價格", "社會最適產量大於均衡產量，最適價格高於均衡價格", "社會最適產量小於均衡產量，最適價格低於均衡價格"],
   "不是技術外溢 → 是消費面的正外部性（例如教育、打疫苗）：社會價值曲線在需求曲線上方。社會價值和供給的交點，Q 比均衡大、P 也比均衡高（沿著供給往右上走）。"),
 Q("Refer to Figure A. The graph represents a market in which",
   ["there is no externality.", "there is a positive externality.", "there is a negative externality.", "The answer cannot be determined from inspection of the graph."], 2, "Homework CH10 #3", 10,
   "看 Figure A，這張圖代表的市場：", ["沒有外部性", "有正外部性", "有負外部性", "光看圖無法判斷"],
   "社會成本（私人成本＋外部成本）在供給曲線上方，代表生產造成外部成本 → 負外部性。", FIGA),
 Q("Refer to Figure A. “The social cost of the last unit produced exceeds the value to buyers of the last unit produced by $3.” This statement is correct at which quantity of output?",
   ["120 units", "140 units", "160 units", "The statement is true at all quantities of output."], 1, "Homework CH10 #4", 10,
   "看 Figure A。「最後一單位的社會成本比買方對它的評價高 $3」在哪個產量成立？", ["120 單位", "140 單位", "160 單位", "所有產量都成立"],
   "從圖讀出直線：需求 P = 24 − Q/20，社會成本 P = 6 + Q/10。兩者差 = (6 + Q/10) − (24 − Q/20) = 0.15Q − 18 = 3 → Q = 140。檢查：120 時差 0（社會最適），160 時差 22 − 16 = 6。", FIGA),
 Q("Before the flu season begins, Jeremy gets a flu shot. As a result, Jeremy and several of his friends and relatives avoid the flu for the entire flu season. It would make sense to argue that",
   ["flu shots provide a positive externality, and that flu shots should be subsidized.", "if flu shots are not subsidized, then the number of people getting flu shots will be smaller than the socially optimal number.",
    "the externality generated by flu shots is more like the externality generated by education than the externality generated by pollution.", "All of the above are correct."], 3, "Homework CH10 #5", 10,
   "流感季前 Jeremy 打了流感疫苗，結果他和幾個親友整季都沒得流感。下列哪個說法合理？", ["流感疫苗有正外部性，應該補貼", "如果不補貼，打疫苗的人數會少於社會最適", "疫苗的外部性比較像教育，而不像污染", "以上皆是"],
   "打疫苗也保護了旁人 → 正外部性（a）；市場只看私人價值，數量太少（b）；教育也是正外部性、污染是負外部性（c）。三個都對。"),
 Q("Suppose that an MBA degree creates no externality because the benefits of an MBA are internalized by the student in the form of higher wages. If there are no government subsidies for MBAs, then which of the following statements is correct?",
   ["The equilibrium quantity of MBAs will equal the socially optimal quantity of MBAs.", "The equilibrium quantity of MBAs will be greater than the socially optimal quantity of MBAs.", "The equilibrium quantity of MBAs will be less than the socially optimal quantity of MBAs.", "There is not enough information to answer the question."], 0, "Homework CH10 #6", 10,
   "假設 MBA 學位沒有外部性，因為好處都以較高工資回到學生自己身上。如果政府不補貼，下列何者正確？", ["MBA 的均衡數量等於社會最適數量", "均衡數量大於社會最適數量", "均衡數量小於社會最適數量", "資訊不足"],
   "沒有外部性 → 私人價值＝社會價值，市場均衡就是社會最適，不需要補貼。"),
 Q("If gasoline taxes were significantly increased in the United States, then",
   ["some of the government regulations that require automakers to produce more fuel-efficient cars would become unnecessary.", "other taxes, such as income taxes, could be lowered.",
    "it is likely that roads would become safer and the environment would become cleaner.", "All of the above are correct."], 3, "Homework CH10 #7", 10,
   "如果美國大幅提高汽油稅：", ["要求車廠做更省油車子的法規，有些就不需要了", "其他稅（例如所得稅）可以降低", "道路可能更安全、環境更乾淨", "以上皆是"],
   "汽油稅是矯正稅：同時處理塞車、車禍、污染三種負外部性（c）；它讓人自己選省油車，所以油耗法規可以少一些（a）；稅收可以拿來降低其他會扭曲的稅（b）。"),
 Q("Suppose that electricity producers create a negative externality equal to $6 per unit. Further suppose that the government imposes a $8 per-unit tax on the producers. What is the relationship between the after-tax equilibrium quantity and the socially optimal quantity of electricity to be produced?",
   ["They are equal.", "The after-tax equilibrium quantity is greater than the socially optimal quantity.", "The after-tax equilibrium quantity is less than the socially optimal quantity.", "There is not enough information to answer the question."], 2, "Homework CH10 #8", 10,
   "電力業者每單位造成 $6 的負外部性，政府卻課每單位 $8 的稅。課稅後的均衡數量和社會最適數量相比？", ["兩者相等", "課稅後均衡數量大於社會最適", "課稅後均衡數量小於社會最適", "資訊不足"],
   "最適的矯正稅＝外部成本 $6。課 $8 等於多課了，供給曲線上移得比社會成本曲線還高 → 產量被壓得比社會最適還少。"),
 Q("The difference between a corrective tax and a tradable pollution permit is that",
   ["a corrective tax sets the price of pollution and a permit sets the quantity of pollution.", "a corrective tax creates a more efficient outcome than a permit.", "a corrective tax sets the quantity of pollution and a permit sets the price of pollution.", "a permit creates a more efficient outcome than a corrective tax."], 0, "Homework CH10 #9", 10,
   "矯正稅和可交易污染許可的差別是：", ["矯正稅訂污染的價格，許可訂污染的數量", "矯正稅比許可更有效率", "矯正稅訂污染的數量，許可訂污染的價格", "許可比矯正稅更有效率"],
   "矯正稅＝政府定價格（污染權需求決定數量）；污染許可＝政府定數量（需求決定價格）。兩者都能達到同樣有效率的結果。"),
 Q("Two farmers, A and B, each apply 100 tons of manure on their fields. To reduce manure runoff, the government has decided to require a permit for each ton of manure applied. The government gives each farmer 50 permits. Farmer A incurs losses of $25 for each ton of manure he does not apply, and Farmer B incurs losses of $50 for each ton of manure he does not apply. What is the total cost of reducing runoff if firms are not allowed to buy and sell permits from each other? What is the total cost of reducing runoff if the firms are allowed to buy and sell permits from each other?",
   ["$3,750; $2,500", "$2,500; $3,750", "$5,000; $2,500", "$3,750; $3,750"], 0, "Homework CH10 #10", 10,
   "A、B 兩個農夫各施 100 噸肥料。政府規定每噸要一張許可，各發 50 張。A 每少施一噸損失 $25，B 損失 $50。不能交易時總成本多少？可以交易時呢？", ["$3,750；$2,500", "$2,500；$3,750", "$5,000；$2,500", "$3,750；$3,750"],
   "不能交易：各少施 50 噸 → A 50 × 25 = 1,250，B 50 × 50 = 2,500，合計 3,750。能交易：成本低的 A 全部減（100 噸 × 25 = 2,500），把 50 張許可賣給 B，B 不用減 → 總成本 2,500（買賣許可的錢只是移轉，不算社會成本）。"),
]

HW["hw11"] = [
 Q("The provision of public goods gives rise to",
   ["no externalities.", "positive externalities.", "negative externalities.", "rivalries in consumption."], 1, "Homework CH11 #1", 11,
   "提供公共財會產生：", ["沒有外部性", "正外部性", "負外部性", "消費的敵對性"],
   "公共財不可排他：一個人出錢提供（例如煙火、國防），其他人也一起受益 → 正外部性，所以市場會供給太少。"),
 Q("Under which of the following scenarios would a park be considered a common resource?",
   ["Visitors to the park must pay an admittance fee, but there are always plenty of empty picnic tables.", "Visitors to the park must pay an admittance fee and frequently all of the picnic tables are in use.",
    "Visitors can enter the park free of charge and there are always plenty of empty picnic tables.", "Visitors can enter the park free of charge, but frequently all of the picnic tables are in use."], 3, "Homework CH11 #2", 11,
   "哪一種情況下公園是共有資源？", ["要門票，但野餐桌總是很空", "要門票，而且野餐桌常常全滿", "免費進入，野餐桌總是很空", "免費進入，但野餐桌常常全滿"],
   "共有資源＝不可排他（免費進入）＋有敵對性（擁擠，桌子被佔走別人就不能用）。a 是俱樂部財、b 是私有財、c 是公共財。"),
 Q("A traffic light at an intersection is",
   ["rival and excludable in consumption.", "not rival but excludable in consumption.", "rival but not excludable in consumption.", "not rival and not excludable in consumption."], 3, "Homework CH11 #3", 11,
   "路口的紅綠燈是：", ["有敵對性、可排他", "無敵對性、可排他", "有敵對性、不可排他", "無敵對性、不可排他"],
   "你看紅綠燈不會讓別人看不到（無敵對性），也沒辦法不讓別人看（不可排他）→ 公共財。"),
 Q("A sidewalk runs across Jermichael’s front yard near the street. By law, anyone has the right to use the sidewalk. When Jermichael shovels the sidewalk after a heavy snowstorm,",
   ["he is providing a good that is excludable.", "he is a free rider.", "those who walk on the sidewalk are using a club good.", "he is providing a good that is not rival and not excludable."], 3, "Homework CH11 #4", 11,
   "Jermichael 家前院靠馬路有一段人行道，依法任何人都能走。大雪後他把人行道的雪鏟掉：", ["他提供的是可排他的財貨", "他是搭便車者", "走人行道的人在使用俱樂部財", "他提供的是無敵對性、不可排他的財貨"],
   "鏟好的人行道誰都能走（不可排他），一個人走不影響別人走（無敵對性）→ 他提供了公共財。搭便車的是那些走而沒出力的人。"),
 Q("The privately-owned school system in Smalltown has a virtually unlimited capacity. It accepts all applicants and operates on both tuition and private donations. Although every resident places value on having an educated community, the school's revenues have suffered lately due to a large decline in private donations from the elderly population. Since the benefit that each citizen receives from having an educated community is a public good, which of the following would not be correct?",
   ["The free-rider problem causes the private market to undersupply education to the community.", "The government can potentially help the market reach a socially optimal level of education.", "A tax increase to pay for education could potentially make the community better off.", "The private market is the best way to supply education."], 3, "Homework CH11 #5", 11,
   "Smalltown 的私立學校容量幾乎無限，收所有申請者，靠學費和捐款營運。每個居民都重視「社區有教育」，但最近老年人捐款大減，學校收入變差。既然「受過教育的社區」對每個人是公共財，下列何者「不」正確？", ["搭便車問題讓私人市場對社區的教育供給不足", "政府可能幫市場達到社會最適的教育量", "加稅來支付教育，可能讓社區變得更好", "私人市場是提供教育最好的方式"],
   "公共財有搭便車問題，私人市場會供給不足（a 對），政府課稅提供可能改善（b、c 對）。所以「私人市場最好」是錯的。"),
 Q("Suppose that a small county is considering adding a guard rail to a dangerous curve by a river. The guard rail will cost $70,000. The average damage done to vehicles that slide off the road at the curve is $10,000. It is expected that the guard rail will prevent 5 vehicles from sliding off the road during its usable life. What should the county do?",
   ["Install the guard rail because safety is priceless.", "Install the guard rail because the benefits exceed the costs.", "Do not install the guard rail because the costs exceed the benefits.", "Do not install the guard rail at any cost because drivers can purchase private insurance for their vehicles."], 2, "Homework CH11 #6", 11,
   "某郡考慮在河邊危險彎道加護欄，成本 $70,000。車子滑出彎道平均損失 $10,000，護欄在使用期間預計可以避免 5 輛車滑出。郡政府該怎麼做？", ["要裝，因為安全無價", "要裝，因為效益大於成本", "不裝，因為成本大於效益", "不管成本多少都不裝，因為駕駛可以自己買保險"],
   "成本效益分析：效益 = 5 × $10,000 = $50,000 < 成本 $70,000 → 不裝。"),
 Q("Which of the following statements is not correct?",
   ["Common resources are rival in consumption but are not excludable.", "Uncongested toll roads are examples of club goods.", "When African elephants were privatized, the survival of the species deteriorated.", "National defense is not rival in consumption, nor is it excludable."], 2, "Homework CH11 #7", 11,
   "下列何者「不」正確？", ["共有資源有敵對性但不可排他", "不擁擠的收費道路是俱樂部財", "非洲象私有化之後，物種的存續變差了", "國防無敵對性也不可排他"],
   "非洲象被私有化（允許地主擁有、管理）之後，地主有誘因保護，數量反而增加。c 說變差，所以不正確。"),
 Q("A toll on a congested road is in essence",
   ["an interstate highway tax.", "a Department of Motor Vehicles tax.", "a gasoline tax.", "a corrective tax."], 3, "Homework CH11 #8", 11,
   "擁擠道路收的過路費，本質上是：", ["州際公路稅", "監理單位的稅", "汽油稅", "矯正稅"],
   "開上擁擠道路會讓別人更塞（負外部性），收過路費讓用路人把這個成本算進去 → 矯正稅。"),
 Q("A stairwell in a certain office building is always congested at 12:00 p.m. and 1:00 p.m. The congestion is so bad that people have been complaining to the building's owner. Which of the following methods would be the most efficient way of reducing congestion?",
   ["Assign each person in the building a time when they are allowed to use the stairwell.", "Encourage people to voluntarily keep off the stairwell during peak times.",
    "Charge everyone who uses the stairwell when it is congested the same fee. People who value the use of the stairs the most will be the ones who use the stairwell at peak times.", "Hold a lottery to determine who wins the right to use the stairwell at peak times."], 2, "Homework CH11 #9", 11,
   "某辦公大樓的樓梯每天 12 點和 1 點都很擠，大家向房東抱怨。哪個方法最有效率地減少擁擠？", ["指定每個人可以用樓梯的時間", "鼓勵大家自願在尖峰時段不走樓梯", "尖峰時段走樓梯的人都收一樣的費用，最重視走樓梯的人才會在尖峰時段使用", "抽籤決定誰可以在尖峰時段使用"],
   "收費（像擁擠稅）讓評價最高的人使用，資源配置最有效率。指定時間和抽籤不看誰最需要，自願則有搭便車問題。"),
 Q("Consider the following problems: overcrowded public highways, overfishing in the ocean, polluted air, and the near-extinction of the wild rhinoceros. What do these problems have in common?",
   ["Private markets could easily solve them if governments left the markets alone.", "They would all go away if the government sponsored an intensive public-information campaign.",
    "They are all the result of a failure to establish clear property rights over something of value.", "They are all the result of a failure of corrective taxes."], 2, "Homework CH11 #10", 11,
   "公路擁擠、海洋過度捕撈、空氣污染、野生犀牛瀕臨絕種，這些問題的共通點是？", ["政府不管的話，私人市場很容易解決", "政府大力宣導就會消失", "都是因為有價值的東西沒有明確的財產權", "都是矯正稅失靈造成的"],
   "這些都是共有資源：有價值但沒有主人（財產權不明確），沒人為使用付費 → 被過度使用（共有地的悲劇）。"),
]


# ---------- CH21 homework (answers worked out from the sheet: a a c b d b c a c b) ----------
def _plot(xmax, ymax, xl, yl, title, items, ticks):
    """a small x–y plot: items are ('line', x1, y1, x2, y2, cls) / ('fn', f, x0, x1, label) / ('pt', x, y, label)"""
    L, B, R, T = 46, 230, 380, 18
    X = lambda x: L + (R - L) * x / xmax
    Y = lambda y: B - (B - T) * y / ymax
    s = ['<svg viewBox="0 0 420 280" role="img">',
         '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/><line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (L, B, R, B, L, B, L, T),
         '<text class="tk" x="%d" y="%d" text-anchor="end">%s</text><text class="tk" x="%d" y="%d">%s</text>' % (R, B + 34, xl, L + 4, T - 4, yl),
         '<text class="tk" x="%d" y="%d" text-anchor="end">%s</text>' % (R, T + 10, title)]
    for v in ticks[0]:
        s.append('<text class="tk" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (X(v), B + 15, v))
    for v in ticks[1]:
        s.append('<text class="tk" x="%d" y="%.1f" text-anchor="end">%s</text>' % (L - 5, Y(v) + 4, v))
    for it in items:
        if it[0] == "line":
            s.append('<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (it[5], X(it[1]), Y(it[2]), X(it[3]), Y(it[4])))
        elif it[0] == "fn":
            f, x0, x1, lab = it[1], it[2], it[3], it[4]
            pts = [(x0 + (x1 - x0) * i / 60) for i in range(61)]
            pts = [(x, f(x)) for x in pts if 0 <= f(x) <= ymax]
            s.append('<polyline class="cv2" fill="none" points="%s"/>' % " ".join("%.1f,%.1f" % (X(x), Y(y)) for x, y in pts))
            s.append('<text class="lb" x="%.1f" y="%.1f">%s</text>' % (X(pts[-1][0]) + 4, Y(pts[-1][1]) + 4, lab))
        elif it[0] == "pt":
            s.append('<circle class="dot" cx="%.1f" cy="%.1f" r="3.5"/><text class="lb" x="%.1f" y="%.1f">%s</text>' % (X(it[1]), Y(it[2]), X(it[1]) + 6, Y(it[2]) - 6, it[3]))
    return "".join(s) + "</svg>"

FIGA21 = _plot(8, 8, "X", "Y", "Figure A", [
    ("line", 0, 8, 2, 0, "cv"), ("line", 0, 4, 4, 0, "cv"), ("line", 0, 2, 8, 0, "cv"), ("line", 0, 2, 2, 0, "cv"),
    ("line", 0, 4, 4, 4, "gl"), ("line", 4, 0, 4, 4, "gl"), ("line", 1, 0, 1, 4, "gl"), ("line", 0, 1, 4, 1, "gl"), ("line", 0, 2, 2, 2, "gl"), ("line", 2, 0, 2, 2, "gl"),
    ("fn", lambda x: 4 / x, 0.5, 7, "IC"), ("pt", 1, 4, "A"), ("pt", 2, 2, "B"), ("pt", 4, 1, "C"), ("pt", 1, 1, "D"), ("pt", 4, 4, "E")],
    ([1, 2, 3, 4, 5, 6, 7, 8], [1, 2, 3, 4, 5, 6, 7, 8]))
FIGB21 = _plot(20, 20, "Quantity of chocolate chips", "Quantity of marshmallows", "Figure B", [
    ("line", 0, 10, 10, 0, "cv"), ("line", 0, 20, 10, 0, "cv"), ("line", 0, 20, 20, 0, "cv"),
    ("fn", lambda x: 25 / x, 1.6, 14, "I₀"), ("fn", lambda x: 50 / x, 2.6, 14, "I₁"), ("fn", lambda x: 100 / x, 5.2, 16, "I₂"),
    ("pt", 5, 5, "A"), ("pt", 5, 10, "B"), ("pt", 10, 10, "C"), ("pt", 8.8, 25 / 8.8, "D")],
    ([2, 4, 6, 8, 10, 12, 14, 16, 18, 20], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]))

SCEN_A = "Scenario A: the price of hot wings is $10, the price of beer is $1, and the consumer's income is $50; the budget constraint has hot wings on the horizontal axis and beer on the vertical axis. "
HW["hw21"] = [
 Q(SCEN_A + "Refer to Scenario A. If the price of beer doubles to $2, then the",
   ["budget constraint intersects the vertical axis at 25 beers.", "slope of the budget constraint rises to -2.", "slope of the budget constraint falls to -4.", "budget constraint shifts inward in a parallel fashion."], 0, "Homework CH21 #1", 21,
   "情境 A：雞翅 $10、啤酒 $1、所得 $50，雞翅在橫軸、啤酒在縱軸。啤酒價格漲一倍到 $2 時：", ["預算線和縱軸交在 25 杯啤酒", "預算線斜率升到 −2", "預算線斜率降到 −4", "預算線平行內移"],
   "縱軸截距 = 所得 ÷ 啤酒價格 = 50 ÷ 2 = 25 杯（原本 50）。斜率 = −P雞翅 ÷ P啤酒 = −10 ÷ 2 = −5（原本 −10），不是 −2 或 −4。只有一個價格變，預算線是以橫軸截距（5 份雞翅）為軸心旋轉，不是平行移動。"),
 Q(SCEN_A + "Refer to Scenario A. If the consumer's income rises to $60, then the budget line for hot wings and beer would",
   ["now intersect the horizontal axis at 6 orders of hot wings and the vertical axis at 60 beers.", "not change.", "now intersect the horizontal axis at 4 orders of hot wings and the vertical axis at 16 beers.", "rotate outward along the beer axis."], 0, "Homework CH21 #2", 21,
   "情境 A。如果所得增加到 $60，雞翅和啤酒的預算線會：", ["和橫軸交在 6 份雞翅、縱軸交在 60 杯啤酒", "不變", "和橫軸交在 4 份雞翅、縱軸交在 16 杯啤酒", "沿著啤酒軸向外旋轉"],
   "所得變、價格不變 → 預算線平行外移。新截距：60 ÷ 10 = 6 份雞翅，60 ÷ 1 = 60 杯啤酒。斜率仍是 −10。"),
 Q("A budget constraint illustrates the",
   ["prices that a consumer chooses to pay for products he consumes.", "purchases made by consumers.", "consumption bundles that a consumer can afford.", "consumption bundles that give a consumer equal satisfaction."], 2, "Homework CH21 #3", 21,
   "預算限制表示的是：", ["消費者選擇為商品支付的價格", "消費者實際買的東西", "消費者買得起的消費組合", "帶給消費者相同滿足的消費組合"],
   "預算線上和線內的點都是買得起的組合。d 是無異曲線的定義；價格是市場給的，不是消費者選的。"),
 Q("Suppose a consumer spends her income on two goods: music CDs and DVDs. The price of a CD is $8, and the price of a DVD is $20. If we graph the budget constraint by measuring the quantity of CDs purchased on the vertical axis and the quantity of DVDs on the horizontal axis, what is the slope of the budget constraint?",
   ["-5.0", "-2.5", "-0.4", "The slope of the budget constraint cannot be determined without knowing the income the consumer has available to spend on the two goods."], 1, "Homework CH21 #4", 21,
   "消費者把所得花在 CD 和 DVD 上。CD 一片 $8、DVD 一片 $20。CD 在縱軸、DVD 在橫軸時，預算線斜率是多少？", ["−5.0", "−2.5", "−0.4", "不知道所得就無法決定斜率"],
   "斜率 = −（橫軸商品價格 ÷ 縱軸商品價格）= −20 ÷ 8 = −2.5：多買 1 片 DVD 要少買 2.5 片 CD。斜率只看相對價格，不需要所得（所得只決定截距）。−0.4 是把兩個價格放反了。"),
 Q("Suppose Raul has budgeted $100 of his monthly income towards two goods: t-shirts and jeans. If the price of a pair of jeans is $20 and last month he spent his $100 on a bundle containing 2 pairs of jeans and 12 t-shirts, which of the following is another point on Raul's budget line?",
   ["3 pairs of jeans and 16 t-shirts", "1 pair of jeans and 15 t-shirts", "3 pairs of jeans and 6 t-shirts", "0 pairs of jeans and 20 t-shirts"], 3, "Homework CH21 #5", 21,
   "Raul 每月預算 $100 買 T 恤和牛仔褲。牛仔褲一件 $20；上個月他用 $100 買了 2 件牛仔褲和 12 件 T 恤。下列哪個也在他的預算線上？", ["3 件牛仔褲、16 件 T 恤", "1 件牛仔褲、15 件 T 恤", "3 件牛仔褲、6 件 T 恤", "0 件牛仔褲、20 件 T 恤"],
   "先求 T 恤價格：100 = 2 × 20 + 12 × P → P = 60 ÷ 12 = $5。逐一檢查剛好花 $100 的：a 60 + 80 = 140；b 20 + 75 = 95；c 60 + 30 = 90；d 0 + 100 = 100 ✓。"),
 Q("Which of the following is not correct?",
   ["Indifference curves are downward sloping.", "Indifference curves that are closer to the origin are preferred to indifference curves that are further from the origin.", "Indifference curves are bowed in toward the origin.", "Indifference curves do not cross."], 1, "Homework CH21 #6", 21,
   "下列何者不正確？", ["無異曲線負斜率", "離原點越近的無異曲線越被偏好", "無異曲線凸向原點", "無異曲線不相交"],
   "無異曲線的四個性質：負斜率、不相交、凸向原點、離原點<b>越遠</b>越好（東西越多越好）。b 把方向說反了。"),
 Q("When Ryan has an income of $2,000, he consumes 30 units of good A and 50 units of good B. After Ryan's income decreases to $1,500, he consumes 23 units of good A and 55 units of good B. Which of the following statements is correct?",
   ["Both goods A and B are normal goods.", "Both goods A and B are inferior goods.", "Good A is a normal good, and good B is an inferior good.", "Good A is an inferior good, and good B is a normal good."], 2, "Homework CH21 #7", 21,
   "Ryan 所得 $2,000 時消費 30 單位 A、50 單位 B。所得降到 $1,500 後消費 23 單位 A、55 單位 B。何者正確？", ["A、B 都是正常財", "A、B 都是劣等財", "A 是正常財，B 是劣等財", "A 是劣等財，B 是正常財"],
   "所得下降：A 從 30 減到 23（和所得同方向）→ 正常財；B 從 50 增到 55（和所得反方向）→ 劣等財。"),
 Q("Refer to Figure A. The price of X is $20, the price of Y is $5, and the consumer's income is $40. Which point represents the consumer's optimal choice?",
   ["A", "B", "C", "D"], 0, "Homework CH21 #8", 21,
   "看 Figure A。X 價格 $20、Y 價格 $5、所得 $40。哪一點是消費者的最適選擇？", ["A", "B", "C", "D"],
   "預算線截距：X 軸 40 ÷ 20 = 2，Y 軸 40 ÷ 5 = 8，就是從 (0, 8) 到 (2, 0) 的線，斜率 −4。這條線和 IC 相切在 A (1, 4)：20 × 1 + 5 × 4 = 40 剛好花完。B、C 在別條預算線上；D 在線內（沒花完）；E 買不起。", FIGA21),
 Q("Refer to Figure B. Assume that the consumer has an income of $40, the price of a bag of marshmallows is $2, and the price of a bag of chocolate chips is $2. The optimizing consumer will choose to purchase which bundle of marshmallows and chocolate chips?",
   ["A", "B", "C", "D"], 2, "Homework CH21 #9", 21,
   "看 Figure B。所得 $40，棉花糖一包 $2、巧克力豆一包 $2。追求最適的消費者會買哪個組合？", ["A", "B", "C", "D"],
   "截距：40 ÷ 2 = 20 包棉花糖，40 ÷ 2 = 20 包巧克力豆，是從 (0, 20) 到 (20, 0) 那條線，和 I₂ 相切在 C (10, 10)。", FIGB21),
 Q("Refer to Figure B. Assume that the consumer has an income of $100 and currently optimizes at bundle A. When the price of marshmallows decreases to $5, which bundle will the optimizing consumer choose?",
   ["A", "B", "C", "D"], 1, "Homework CH21 #10", 21,
   "看 Figure B。所得 $100，目前最適點在 A。棉花糖價格降到 $5 時，消費者會選哪個組合？", ["A", "B", "C", "D"],
   "A 在 (0, 10)–(10, 0) 那條線上：$100 只能買 10 包，表示兩種都是 $10。棉花糖降到 $5 → 棉花糖截距變 100 ÷ 5 = 20，巧克力豆截距還是 10：新預算線 (0, 20)–(10, 0)，和 I₁ 相切在 B。", FIGB21),
]

# ---------- CH13 practice sheet (CH13練習題, 18 numbered questions; 6, 9 and 11 have parts) ----------
def _fn(f, x0, x1, lab, xmax, ymax):
    return ("fn", f, x0, x1, lab)
FIGA13 = _plot(18, 100, "Quantity", "Cost", "Figure A", [("fn", lambda q: 10 + q * q, 0, 9.45, "")],
               ([2, 4, 6, 8, 10, 12, 14, 16], [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]))
FIGC13 = _plot(12, 12, "Quantity", "Costs", "Figure C", [
    ("fn", lambda x: 4.2 / (x - 0.2) ** 0.9 + 0.3, 0.95, 10, "A"),
    ("fn", lambda x: 1 + (x - 1) * 8.2 / 9, 1, 10, "B"),
    ("fn", lambda x: 4.5 + 0.1 * (x - 2.8) ** 2 + 0.08 * (x - 2.8) + (0.9 * (2.8 - x) ** 2 if x < 2.8 else 0), 0.95, 10, "C"),
    ("fn", lambda x: 2 + 2.4 * (x - 1.7), 1.7, 5.5, "D")],
    ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]))
TBLB13 = ('<div class="tbl"><table><tr><th colspan="4">Table B · Measures of Cost for Very Brady Poster Factory</th></tr>'
          '<tr><th>Quantity of Posters</th><th>Variable Costs</th><th>Total Costs</th><th>Fixed Costs</th></tr>'
          '<tr><td>0</td><td></td><td></td><td>$10</td></tr><tr><td>1</td><td>$1</td><td></td><td></td></tr>'
          '<tr><td>2</td><td>$3</td><td>$13</td><td></td></tr><tr><td>3</td><td>$6</td><td>$16</td><td></td></tr>'
          '<tr><td>4</td><td>$10</td><td></td><td></td></tr><tr><td>5</td><td></td><td>$25</td><td></td></tr>'
          '<tr><td>6</td><td>$21</td><td></td><td>$10</td></tr></table></div>')
H13 = "Homework CH13 #"
HW["hw13"] = [
 Q("When a firm is making a profit-maximizing production decision, which of the following principles of economics is likely to be most important to the firm's decision?",
   ["The cost of something is what you give up to get it.", "A country's standard of living depends on its ability to produce goods and services.", "Prices rise when the government prints too much money.", "Governments can sometimes improve market outcomes."], 0, H13 + "1", 13,
   "廠商做利潤最大化的生產決策時，哪一個經濟學原理最重要？", ["某樣東西的成本，就是你為了得到它所放棄的", "一國的生活水準取決於它生產商品與服務的能力", "政府印太多鈔票時物價會上漲", "政府有時能改善市場結果"],
   "廠商的成本要把機會成本算進去：顯性成本（真的付出去的錢）加上隱性成本（老闆的時間、自有資金的利息）。這正是「成本就是你為它放棄的東西」。其他三個是總體經濟或政府角色的原理，跟廠商的生產決策無關。"),
 Q("Billy's Bean Bag Emporium produced 300 bean bag chairs but sold only 275 of the units it produced. The average cost of production for each unit of output produced was $100. The price for each of the 275 units sold was $95. Total profit for Billy's Bean Bag Emporium would be",
   ["-$3,875.", "$26,125.", "$28,500.", "$30,000."], 0, H13 + "2", 13,
   "Billy 做了 300 張懶骨頭椅，只賣出 275 張。每張平均成本 $100，賣出的每張 $95。總利潤是多少？", ["−$3,875", "$26,125", "$28,500", "$30,000"],
   "總收益 TR = 275 × 95 = 26,125（只有賣出去的有收入）。總成本 TC = 300 × 100 = 30,000（沒賣掉的 25 張也花了成本）。利潤 = 26,125 − 30,000 = −3,875。$26,125 只是收入，不是利潤。"),
 Q("Walter used to work as a high school teacher for $40,000 per year but quit in order to start his own painting business. To invest in his painting business, he withdrew $20,000 from his savings, which paid 3 percent interest, and borrowed $30,000 from his uncle, whom he pays 3 percent interest per year. Last year Walter paid $25,000 for supplies and had revenue of $60,000. Walter asked Tyler the accountant and Greg the economist to calculate his painting business's profit.",
   ["Tyler says his profit is $25,900, and Greg says his profit is $66,500.", "Tyler says his profit is $35,000, and Greg says he lost $5,900.", "Tyler says his profit is $34,100, and Greg says he lost $6,500.", "Tyler says his profit is $34,100, and Greg says his profit is $34,100."], 2, H13 + "3", 13,
   "Walter 辭掉年薪 $40,000 的教職開油漆公司：從存款（利率 3%）領出 $20,000，向叔叔借 $30,000（每年付 3% 利息）。去年材料花 $25,000，收入 $60,000。會計師 Tyler 與經濟學家 Greg 算出的利潤？", ["Tyler 說利潤 $25,900，Greg 說利潤 $66,500", "Tyler 說利潤 $35,000，Greg 說虧損 $5,900", "Tyler 說利潤 $34,100，Greg 說虧損 $6,500", "兩人都說利潤 $34,100"],
   "會計師只算顯性成本：材料 25,000 + 付給叔叔的利息 30,000 × 3% = 900，共 25,900 → 會計利潤 = 60,000 − 25,900 = 34,100。經濟學家再扣隱性成本：放棄的教職薪水 40,000，加上自己那 20,000 本來在銀行能賺的利息 20,000 × 3% = 600 → 經濟利潤 = 34,100 − 40,600 = −6,500（虧損）。"),
 Q("Riva crafts and sells hard cider as a part-time job. She can bottle and sell four cases in a week. She is considering hiring her friend Atul to help her. Together, Riva and Atul can bottle and sell seven cases per week. What is Atul's marginal product?",
   ["2 cases", "3 cases", "5 cases", "7 cases"], 1, H13 + "4", 13,
   "Riva 一個人每週能裝瓶賣出 4 箱蘋果酒，加上朋友 Atul 兩人每週 7 箱。Atul 的邊際產量是？", ["2 箱", "3 箱", "5 箱", "7 箱"],
   "邊際產量 = 多加一個人之後產量增加多少 = 7 − 4 = 3 箱。7 箱是兩人的總產量，不是 Atul 一個人的貢獻。"),
 Q("On a 100-acre farm, a farmer is able to produce 3,000 bushels of wheat when he hires 2 workers. He is able to produce 4,400 bushels of wheat when he hires 3 workers. Which of the following possibilities is consistent with the property of diminishing marginal product?",
   ["The farmer is able to produce 5,600 bushels of wheat when he hires 4 workers.", "The farmer is able to produce 5,800 bushels of wheat when he hires 4 workers.", "The farmer is able to produce 6,000 bushels of wheat when he hires 4 workers.", "Any of the above could be correct."], 0, H13 + "5", 13,
   "100 英畝的農場，雇 2 人產 3,000 蒲式耳小麥、3 人產 4,400。哪一個符合邊際產量遞減？", ["雇 4 人產 5,600", "雇 4 人產 5,800", "雇 4 人產 6,000", "以上都可能"],
   "第 3 個工人的邊際產量 = 4,400 − 3,000 = 1,400。遞減代表第 4 個工人的邊際產量要小於 1,400：5,600 − 4,400 = 1,200 < 1,400，符合。5,800 是 1,400（沒有遞減），6,000 是 1,600（反而遞增）。"),
 Q("Refer to Figure A. The graph illustrates a typical",
   ["total-cost curve.", "production function.", "production possibilities frontier.", "fixed-cost curve."], 0, H13 + "6-1", 13,
   "看 Figure A，這張圖是典型的：", ["總成本曲線", "生產函數", "生產可能線", "固定成本曲線"],
   "縱軸是成本、橫軸是產量，曲線從 10（產量 0 時的成本 = 固定成本）開始而且越來越陡 → 總成本曲線。生產函數的縱軸是產量、而且越來越平；固定成本曲線是一條水平線。", FIGA13),
 Q("Refer to Figure A. Which of the following is true of the production function (not pictured) that underlies this total cost function? (i) Total output increases as the quantity of inputs increases but at a decreasing rate. (ii) Marginal product is diminishing for all levels of input usage. (iii) The slope of the production function decreases as the quantity of inputs increases.",
   ["(i) only", "(ii) and (iii) only", "(i) and (iii) only", "(i), (ii), and (iii)"], 3, H13 + "6-2", 13,
   "看 Figure A。這條總成本曲線背後的生產函數（圖上沒畫），哪些敘述正確？(i) 投入越多總產量越多，但增加的速度越來越慢；(ii) 不論投入多少，邊際產量都在遞減；(iii) 投入越多，生產函數的斜率越小。", ["只有 (i)", "只有 (ii) 和 (iii)", "只有 (i) 和 (iii)", "(i)、(ii)、(iii) 都對"],
   "總成本曲線從頭到尾越來越陡，代表每多生產一單位要花的錢越來越多，也就是邊際產量從頭到尾都在遞減。邊際產量遞減 = 產量增加得越來越慢 = 生產函數的斜率越來越小。三句話說的是同一件事，所以都對。"),
 Q("Suppose that for a particular firm the only variable input into the production process is labor and that output equals zero when no workers are hired. In addition, suppose that when the firm hires 2 workers, the total cost of production is $100. When the firm hires 3 workers, the total cost of production is $120. In addition, assume that the variable cost per unit of labor is the same regardless of the number of units of labor that are hired. What is the firm's fixed cost?",
   ["$40", "$60", "$80", "$100"], 1, H13 + "7", 13,
   "某廠商唯一的變動投入是勞動，沒雇人時產量為 0。雇 2 人時總成本 $100、3 人時 $120，每個工人的成本都一樣。固定成本是多少？", ["$40", "$60", "$80", "$100"],
   "多雇 1 人總成本多 120 − 100 = 20，所以每個工人 $20。雇 2 人時的變動成本 = 2 × 20 = 40，固定成本 = 100 − 40 = 60。"),
 Q("Which of the following expressions is correct?",
   ["marginal cost = (change in quantity of output)/(change in total cost)", "average total cost = (total cost)/(quantity of output)", "total cost = variable cost + marginal cost", "average variable cost = (quantity of output)/(total variable cost)"], 1, H13 + "8", 13,
   "哪一個式子正確？", ["邊際成本 = 產量變動 ÷ 總成本變動", "平均總成本 = 總成本 ÷ 產量", "總成本 = 變動成本 + 邊際成本", "平均變動成本 = 產量 ÷ 總變動成本"],
   "ATC = TC ÷ Q，正確。(a) 分子分母倒過來了，應該是 MC = ΔTC ÷ ΔQ；(c) 應該是 TC = FC + VC；(d) 也倒過來，應該是 AVC = VC ÷ Q。"),
 Q("Refer to Table B. The average fixed cost of producing 5 posters is",
   ["$1.", "$2.", "$3.", "$5."], 1, H13 + "9-1", 13,
   "看 Table B。生產 5 張海報的平均固定成本是？", ["$1", "$2", "$3", "$5"],
   "固定成本不隨產量變，Q = 0 時就是 $10。AFC = FC ÷ Q = 10 ÷ 5 = 2。", TBLB13),
 Q("Refer to Table B. The marginal cost of producing the 6th poster is",
   ["$1.00.", "$3.50.", "$5.00.", "$6.00."], 3, H13 + "9-2", 13,
   "看 Table B。第 6 張海報的邊際成本是？", ["$1.00", "$3.50", "$5.00", "$6.00"],
   "先補出 Q = 5 的變動成本：VC = TC − FC = 25 − 10 = 15。Q = 6 的 VC 是 21。第 6 張的 MC = 21 − 15 = 6（用 VC 或 TC 算都一樣，FC 會相減掉）。"),
 Q("Refer to Table B. What is the variable cost of producing 0 posters?",
   ["$0", "$1", "$10", "$100"], 0, H13 + "9-3", 13,
   "看 Table B。生產 0 張海報的變動成本是？", ["$0", "$1", "$10", "$100"],
   "沒有生產就不用付原料、工資這些變動成本，所以 VC = 0。這時的總成本只有固定成本 $10。"),
 Q("Refer to Table B. What is the marginal cost of producing the 1st poster?",
   ["$1", "$10", "$11", "It can't be determined from the information given."], 0, H13 + "9-4", 13,
   "看 Table B。第 1 張海報的邊際成本是？", ["$1", "$10", "$11", "資料不足，無法判斷"],
   "VC 從 Q = 0 的 0 增加到 Q = 1 的 1，所以 MC = 1 − 0 = 1。表上 Q = 1 的 TC 雖然空著，但用 VC 就能算（TC = 10 + 1 = 11，MC = 11 − 10 也是 1）。"),
 Q("Refer to Table B. What is the variable cost of producing 5 posters?",
   ["$13", "$14", "$15", "It can't be determined from the information given."], 2, H13 + "9-5", 13,
   "看 Table B。生產 5 張海報的變動成本是？", ["$13", "$14", "$15", "資料不足，無法判斷"],
   "VC = TC − FC = 25 − 10 = 15。"),
 Q("Randy is a minor-league baseball player. His current cumulative batting average is 0.270. Randy believes that if he can raise his cumulative batting average to 0.300, he will have a chance to play in the major leagues. Which of the following statements is correct?",
   ["If Randy gets between 27 and 30 hits out of his next 100 at bats, he will be able to raise his cumulative batting average to 0.300.", "If Randy gets 30 hits out of his next 100 at bats, he will be able to raise his cumulative batting average to 0.300.", "Randy must get more than 30 hits out of his next 100 at bats in order to raise his cumulative batting average to 0.300.", "Either b or c could be correct."], 2, H13 + "10", 13,
   "Randy 目前累計打擊率 0.270，想提高到 0.300 才有機會上大聯盟。哪一句正確？", ["接下來 100 個打數打出 27～30 支安打，就能把累計打擊率拉到 0.300", "接下來 100 個打數打出 30 支，就能拉到 0.300", "接下來 100 個打數必須打出超過 30 支，才能拉到 0.300", "(b) 或 (c) 都可能對"],
   "這和邊際成本拉動平均成本是同一個道理：新加入的（邊際）比平均高，平均才會上升，而且只會往邊際的值靠近、不會超過它。接下來打 0.300（30 支）只能讓累計打擊率往 0.300 靠近，因為之前的 0.270 還在裡面，永遠到不了 0.300。所以要超過 30 支。"),
 Q("Refer to Figure C. Curve A represents which type of cost curve?",
   ["marginal cost", "average total cost", "average variable cost", "average fixed cost"], 3, H13 + "11-1", 13,
   "看 Figure C。曲線 A 是哪一種成本曲線？", ["邊際成本", "平均總成本", "平均變動成本", "平均固定成本"],
   "曲線 A 一路往下、越來越平，貼近橫軸但不會碰到 → 平均固定成本 AFC = FC ÷ Q：固定成本被越來越多的產量分攤。", FIGC13),
 Q("Refer to Figure C. Which curve is most likely to represent marginal cost?",
   ["A", "B", "C", "D"], 3, H13 + "11-2", 13,
   "看 Figure C。哪一條最可能是邊際成本？", ["A", "B", "C", "D"],
   "D 上升得最快，而且穿過 U 形曲線 C 的最低點。邊際成本一定穿過平均總成本的最低點，所以 D 是 MC、C 是 ATC。"),
 Q("Refer to Figure C. Curve D is increasing because",
   ["of diminishing marginal product.", "of increasing marginal product.", "marginal product first increases, then decreases.", "marginal product first decreases, then increases."], 0, H13 + "11-3", 13,
   "看 Figure C。曲線 D 上升的原因是？", ["邊際產量遞減", "邊際產量遞增", "邊際產量先增後減", "邊際產量先減後增"],
   "D 是 MC。邊際產量遞減 → 每多生產一單位需要更多的投入 → 每單位多花的錢越來越多 → MC 上升。"),
 Q("Refer to Figure C. Curve A is always declining because",
   ["of diminishing marginal product.", "we are dividing fixed costs by higher and higher levels of output.", "marginal product first increases, then decreases.", "marginal product first decreases, then increases."], 1, H13 + "11-4", 13,
   "看 Figure C。曲線 A 一直下降的原因是？", ["邊際產量遞減", "把固定成本除以越來越大的產量", "邊際產量先增後減", "邊際產量先減後增"],
   "A 是 AFC = FC ÷ Q。分子固定不變、分母越來越大，所以一直下降，和邊際產量無關。"),
 Q("Refer to Figure C. Curve D intersects curve C",
   ["where the firm maximizes profit.", "at the minimum of average fixed cost.", "at the efficient scale.", "where fixed costs equal variable costs."], 2, H13 + "11-5", 13,
   "看 Figure C。曲線 D 與曲線 C 相交在：", ["廠商利潤最大的地方", "平均固定成本的最低點", "有效規模", "固定成本等於變動成本的地方"],
   "C 是 ATC、D 是 MC。MC 穿過 ATC 的最低點，使 ATC 最低的產量就叫做有效規模（efficient scale）。利潤最大要看價格，題目沒有價格；AFC 沒有最低點。"),
 Q("Which of the following statements is correct?",
   ["If marginal cost is rising, then average total cost is rising.", "If marginal cost is rising, then average variable cost is rising.", "If average variable cost is rising, then marginal cost is minimized.", "If average total cost is rising, then marginal cost is greater than average total cost."], 3, H13 + "12", 13,
   "哪一句正確？", ["邊際成本上升時，平均總成本一定上升", "邊際成本上升時，平均變動成本一定上升", "平均變動成本上升時，邊際成本在最低點", "平均總成本上升時，邊際成本一定大於平均總成本"],
   "平均上升的唯一原因是新加入的那一單位（邊際）比平均高，所以 ATC 上升 ⇔ MC > ATC，(d) 正確。(a)(b) 錯：MC 上升時只要還比平均低，平均照樣下降（MC 從最低點往上爬、還沒穿過 ATC 的那一段）。"),
 Q("Which of the following is not a property of a firm's cost curves?",
   ["Marginal cost must eventually rise as a result of diminishing marginal product.", "Average total cost is U-shaped.", "Economies of scale will exist when average total cost falls as output rises.", "Average total cost will cross marginal cost at the minimum of marginal cost."], 3, H13 + "13", 13,
   "哪一個「不是」廠商成本曲線的性質？", ["因為邊際產量遞減，邊際成本最後一定會上升", "平均總成本呈 U 形", "產量增加、平均總成本下降時，就有規模經濟", "平均總成本在邊際成本的最低點和它相交"],
   "交點是在 ATC 的最低點，不是 MC 的最低點。MC 的最低點出現得比較早，那時 MC 還在 ATC 下面。其他三個都是成本曲線的性質。"),
 Q("One assumption that distinguishes short-run cost analysis from long-run cost analysis for a profit-maximizing firm is that in the short run,",
   ["output is not variable.", "the number of workers used to produce the firm's product is fixed.", "the size of the factory is fixed.", "there are no fixed costs."], 2, H13 + "14", 13,
   "區分短期與長期成本分析的一個假設是：在短期中，", ["產量不能變", "工人數固定", "工廠大小固定", "沒有固定成本"],
   "短期有些投入來不及調整，典型的就是廠房大小，所以有固定成本；長期所有投入都可以調整（可以蓋新廠、賣掉舊廠）。短期工人數可以增減，(b) 錯；短期才有固定成本，(d) 剛好相反。"),
 Q("Since the 1980s, Wal-Mart stores have appeared in almost every community in America. Wal-Mart buys its goods in large quantities and, therefore, at cheaper prices. Wal-Mart also locates its stores where land prices are low, usually outside of the community business district. Many customers shop at Wal-Mart because of low prices. Local retailers, like the neighborhood drug store, often go out of business because they lose customers. This story demonstrates that",
   ["consumers do not react to changing prices.", "there are diseconomies of scale in retail sales.", "there are economies of scale in retail sales.", "there are diminishing returns to producing and selling retail goods."], 2, H13 + "15", 13,
   "Wal-Mart 大量採購所以進貨便宜，又開在地價低的地方，價格低吸引顧客，社區小藥局常因此倒閉。這個故事說明：", ["消費者不會對價格變動做出反應", "零售業有規模不經濟", "零售業有規模經濟", "零售商品的生產與銷售有報酬遞減"],
   "規模越大、平均成本越低（大量採購買得便宜）→ 規模經濟。消費者因為價格低轉去 Wal-Mart，正好說明他們會對價格做出反應，所以 (a) 錯。"),
 Q("In the long run a company that produces and sells kayaks incurs total costs of $15,000 when output is 30 kayaks and $20,000 when output is 40 kayaks. The kayak company exhibits",
   ["diseconomies of scale because total cost is rising as output rises.", "constant returns to scale because average total cost is constant as output rises.", "diseconomies of scale because average total cost is rising as output rises.", "economies of scale because average total cost is falling as output rises."], 1, H13 + "16", 13,
   "長期中，獨木舟公司生產 30 艘總成本 $15,000、40 艘 $20,000。這家公司呈現：", ["規模不經濟，因為產量增加時總成本上升", "固定規模報酬，因為產量增加時平均總成本不變", "規模不經濟，因為平均總成本上升", "規模經濟，因為平均總成本下降"],
   "判斷要看平均總成本，不是總成本（產量越多總成本本來就越高）。ATC = 15,000 ÷ 30 = 500；20,000 ÷ 40 = 500。ATC 不變 → 固定規模報酬。"),
 Q("Chloe's Café sells gourmet cinnamon rolls. In the long run, the café incurs a total cost of $500 to produce 1,000 cinnamon rolls. If Chloe's Café exhibits constant returns to scale between 1,000 and 1,500 cinnamon rolls, the long-run average total cost for 1,250 cinnamon rolls is",
   ["higher than $0.50.", "lower than $0.50.", "equal to $0.50.", "equal to $500."], 2, H13 + "17", 13,
   "Chloe's Café 長期生產 1,000 個肉桂捲總成本 $500，在 1,000～1,500 個之間是固定規模報酬。生產 1,250 個的長期平均總成本是？", ["高於 $0.50", "低於 $0.50", "等於 $0.50", "等於 $500"],
   "1,000 個時 ATC = 500 ÷ 1,000 = 0.50。固定規模報酬代表 ATC 在這個範圍內不變，所以 1,250 個時還是 0.50。$500 是總成本，不是平均成本。"),
 Q("In his book, An Inquiry into the Nature and Causes of the Wealth of Nations, Adam Smith credits economies of scale to",
   ["competition.", "opportunity costs.", "specialization.", "incentives."], 2, H13 + "18", 13,
   "亞當斯密在《國富論》中認為規模經濟來自：", ["競爭", "機會成本", "專業分工", "誘因"],
   "亞當斯密用別針工廠說明：一個人從頭做到尾一天做不了幾支，分工後每人只做一個步驟、越做越熟練，產量大增。規模大才能分工，所以規模經濟來自專業分工。"),
]
