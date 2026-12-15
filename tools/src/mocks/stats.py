"""Statistics final: two ready-made mock assignments (Mock 1, Mock 2) in the style and difficulty of the 2025 and 2026 final
assignments: 16 questions each, Ch5 to Ch7, every part with its worked answer.
All numbers were computed with scipy; probabilities from the z table use z rounded to two decimals, as the course does."""
import re


def dec(x):
    """a regex for a decimal answer such as .1003: accepts .1003, 0.1003, 0.10027 or 10.03%"""
    d = x.lstrip("0").lstrip(".")
    pct = d[:2].lstrip("0") + r"\." + d[2:] if len(d) > 2 else d
    return r"(^|[^0-9])0?\.%s|%s\s*%%" % (d, pct)


def numre(s):
    return r"(^|[^0-9.])%s([^0-9]|$)" % re.escape(s).replace(",", ",?")


def Q(ch, title, intro, parts, ans):
    """parts: [(pts, question text, rubric point, regex)]"""
    q = "<p><b>%s.</b> %s</p><ol>" % (title, intro) + "".join("<li>%s (%s points)</li>" % (p[1], p[0]) for p in parts) + "</ol>"
    return {"ch": ch, "pts": sum(p[0] for p in parts), "q": q, "ans": ans, "title": title, "intro": intro,
            "_parts": [{"t": p[1], "pts": p[0]} for p in parts],
            "rub": [[p[0], "%d) %s" % (i + 1, p[2]), p[3]] for i, p in enumerate(parts)]}


def table(head, rows):
    return ('<table class="ezfull"><tr>' + "".join("<th>%s</th>" % h for h in head) + "</tr>" +
            "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows) + "</table>")


INTRO = ("Written in the style and difficulty of the 2025 and 2026 final assignments: 16 questions on Ch5 to Ch7. "
         "Work on paper, then type each final answer in its box, rounded to three decimal places; use the z table (z to two decimals).")

M1 = [
    Q("Ch5", "Service calls", "A technician repairs copiers. Depending on the fault, a service call takes 1, 2, 3, 4 or 5 hours, and the five faults occur about equally often.", [
        (4, "Define the probability distribution and show that it satisfies the conditions of a discrete probability function", "f(x) = 0.2，兩個條件", r"0?\.2|1/5"),
        (2, "What is the probability that a call takes exactly 2 hours?", "0.2", r"0?\.2|1/5|20\s*%"),
        (2, "A call comes in at 1:30 p.m. and the technician's shift ends at 4:00 p.m. What is the probability of overtime?", "x > 2.5 → 0.6", r"0?\.6|60\s*%|3/5")],
      "1) x = 修理時數，f(x) = <b>0.2</b>（x = 1, 2, 3, 4, 5）。條件一：每個 f(x) = 0.2 ≥ 0；條件二：Σf(x) = 5 × 0.2 = 1。<br>2) P(x = 2) = <b>0.2</b>。<br>3) 1:30 到 4:00 只有 2.5 小時，要加班就是 x &gt; 2.5，即 x = 3, 4, 5：P = 0.2 × 3 = <b>0.6</b>。"),
    Q("Ch5", "First-year profit", "The table shows a partial probability distribution of first-year profit x (thousands of dollars) for a new store." +
      table(["x", "−100", "−50", "0", "50", "100", "150"], [["f(x)", ".10", ".15", ".20", ".25", ".20", "?"]]), [
        (2, "Find f(150)", ".10", r"0?\.10?(\D|$)"),
        (2, "What is the probability that the store is profitable?", "P(x > 0) = .55", r"0?\.55"),
        (2, "What is the expected profit?", "E(x) = 30（千元）", numre("30"))],
      "1) 機率總和為 1：f(150) = 1 − (.10 + .15 + .20 + .25 + .20) = <b>.10</b>。<br>2) 獲利是 x &gt; 0（x = 0 不算獲利）：.25 + .20 + .10 = <b>.55</b>。<br>3) E(x) = −100(.10) − 50(.15) + 0 + 50(.25) + 100(.20) + 150(.10) = −10 − 7.5 + 12.5 + 20 + 15 = <b>30</b>，也就是 $30,000。"),
    Q("Ch5", "Cars per household", "A survey of 1,000 households counted the cars each one owns. Round your answers to three decimal places." +
      table(["Cars", "0", "1", "2", "3", "4 or more"], [["Households", "120", "380", "340", "110", "50"]]) + "Let x = number of cars (x = 4 means four or more).", [
        (2, "Develop the probability distribution of x and compute E(x)", "E(x) = 1.590", r"1\.59"),
        (2, "Compute Var(x)", "Var(x) = 1.002", r"1\.00[12]|1\.0019"),
        (2, "For households that own at least one car, let y = number of cars. Compute E(y)", "E(y) = 1.807", r"1\.80[67]")],
      "1) f(x)：.12、.38、.34、.11、.05（次數 ÷ 1000）。E(x) = 0(.12) + 1(.38) + 2(.34) + 3(.11) + 4(.05) = .38 + .68 + .33 + .20 = <b>1.590</b>。<br>2) E(x²) = 1(.38) + 4(.34) + 9(.11) + 16(.05) = .38 + 1.36 + .99 + .80 = 3.53；Var = 3.53 − 1.59² = 3.53 − 2.5281 = <b>1.002</b>（或用 Σ(x − μ)²f(x)）。<br>3) 只看至少一輛的 880 戶：機率 380/880、340/880、110/880、50/880。E(y) = (380 + 680 + 330 + 200) / 880 = 1590 / 880 = <b>1.807</b>。"),
    Q("Ch5", "Degree holders", "A national report says 37% of adults aged 25 to 64 hold at least a bachelor's degree. A random sample of 80 such adults is selected. Round to three decimal places.", [
        (2, "What is the expected number with at least a bachelor's degree?", "E(x) = np = 29.6", r"29\.6"),
        (4, "What are the variance and standard deviation?", "Var = 18.648，σ = 4.318", r"18\.648|4\.318")],
      "二項分配 n = 80、p = .37。<br>1) E(x) = np = 80 × .37 = <b>29.6</b>。<br>2) Var(x) = np(1 − p) = 80 × .37 × .63 = <b>18.648</b>；σ = √18.648 = <b>4.318</b>。"),
    Q("Ch5", "Help-desk calls", "Calls reach a help desk randomly and independently at an average of 2.5 calls every 30 seconds. Round to four decimal places.", [
        (2, "What is the probability of exactly five calls in a one-minute interval?", ".1755", dec(".1755")),
        (2, "What is the probability of at least five calls in a one-minute interval?", ".5595", dec(".5595"))],
      "先把平均數換成題目問的區間：30 秒 2.5 通 → 一分鐘 <b>μ = 5</b>。<br>1) f(5) = 5⁵ e⁻⁵ / 5! = 3125 × .006738 / 120 = <b>.1755</b>。<br>2) P(x ≥ 5) = 1 − P(x ≤ 4) = 1 − (.0067 + .0337 + .0842 + .1404 + .1755) = 1 − .4405 = <b>.5595</b>。"),
    Q("Ch5", "Hearts in a poker hand", "A standard 52-card deck has 13 hearts. A five-card hand is dealt. Round to four decimal places.", [
        (2, "Exactly two hearts", ".2743", dec(".2743")), (2, "Exactly one heart", ".4114", dec(".4114")),
        (2, "No hearts", ".2215", dec(".2215")), (2, "At least one heart", ".7785", dec(".7785"))],
      "超幾何分配：N = 52、r = 13、n = 5，C(52,5) = 2,598,960。<br>1) C(13,2)C(39,3) / C(52,5) = 78 × 9139 / 2,598,960 = <b>.2743</b><br>2) C(13,1)C(39,4) / C(52,5) = 13 × 82,251 / 2,598,960 = <b>.4114</b><br>3) C(39,5) / C(52,5) = 575,757 / 2,598,960 = <b>.2215</b><br>4) 1 − .2215 = <b>.7785</b>"),
    Q("Ch6", "Ferry crossing", "A ferry's scheduled crossing time is 50 minutes. The actual time is uniformly distributed between 45 and 70 minutes.", [
        (2, "What is the probability that the crossing is within 5 minutes of the schedule?", "45 到 55 → .4", r"0?\.4(\D|$)|40\s*%|2/5"),
        (2, "What is the probability that the ferry is more than 10 minutes late?", "x > 60 → .4", r"0?\.4(\D|$)|40\s*%|2/5"),
        (2, "What is the expected crossing time?", "57.5 分鐘", r"57\.5")],
      "f(x) = 1/25（45 ≤ x ≤ 70）。<br>1) 前後 5 分鐘是 45 到 55（下限 45 以下不可能）：10/25 = <b>.4</b>。<br>2) 晚超過 10 分鐘是 x &gt; 60：(70 − 60)/25 = <b>.4</b>。<br>3) E(x) = (45 + 70)/2 = <b>57.5 分鐘</b>。"),
    Q("Ch6", "Household income", "Annual household income in a county is approximately normal with a median of $68,700 and a standard deviation of $24,500. Round to four decimal places.", [
        (2, "What is the probability that a household earns $100,000 or more?", "z = 1.28 → .1003", dec(".1003")),
        (2, "What is the probability that a household earns between $50,000 and $80,000?", "z = −0.76 到 0.46 → .4536", dec(".4536")),
        (2, "What income is the 90th percentile?", "68,700 + 1.28 × 24,500 = 100,060", numre("100,060"))],
      "常態分配的中位數 = 平均數，μ = 68,700。<br>1) z = (100,000 − 68,700)/24,500 = 1.28；P(z ≥ 1.28) = 1 − .8997 = <b>.1003</b>。<br>2) z₁ = (50,000 − 68,700)/24,500 = −0.76 → .2236；z₂ = (80,000 − 68,700)/24,500 = 0.46 → .6772；P = .6772 − .2236 = <b>.4536</b>。<br>3) 第 90 百分位 z = 1.28：x = 68,700 + 1.28 × 24,500 = <b>$100,060</b>。"),
    Q("Ch6", "Final exam grades", "A multiple-choice exam has 60 questions with four choices each. A student who studied answers each question correctly with probability .80. Use the normal approximation with a continuity correction.", [
        (2, "A score of 54 or more earns an A. What percentage of these students earn an A?", "z = 1.78 → 3.75%", dec(".0375")),
        (2, "A score from 45 to 49 earns a C. What percentage earn a C?", "z = −1.13 到 0.48 → 55.52%", dec(".5552")),
        (2, "A student who only guesses needs 36 or more to pass. What is the probability of passing?", "z = 6.11 → 約 0", r"(^|[^0-9.])0?\.0000|(^|\D)0(\D|$)|≈\s*0|約\s*0")],
      "二項 n = 60、p = .8：μ = 48，σ = √(60 × .8 × .2) = √9.6 = 3.098。<br>1) P(x ≥ 54) → P(x ≥ 53.5)：z = (53.5 − 48)/3.098 = 1.78 → 1 − .9625 = <b>.0375（3.75%）</b>。<br>2) P(45 ≤ x ≤ 49) → 44.5 到 49.5：z = −1.13（.1292）到 0.48（.6844）→ <b>.5552</b>。<br>3) 亂猜 p = .25：μ = 15，σ = √11.25 = 3.354。P(x ≥ 35.5)：z = (35.5 − 15)/3.354 = 6.11，機率<b>約為 0</b>。"),
    Q("Ch6", "Drive-through wait", "The wait at a coffee shop's drive-through is exponentially distributed with a mean of 45 seconds.", [
        (2, "Write the probability density function of the waiting time", "f(x) = (1/45)e^(−x/45)", r"1\s*/\s*45|45"),
        (2, "What is the probability of waiting between 30 and 60 seconds?", ".2498", dec(".2498") + "|" + dec(".2499") + "|\\.25(\\D|$)"),
        (2, "What is the probability of waiting more than 2 minutes?", ".0695", dec(".0695"))],
      "1) f(x) = <b>(1/45) e^(−x/45)</b>，x ≥ 0（秒）。累積 P(x ≤ x₀) = 1 − e^(−x₀/45)。<br>2) P(30 ≤ x ≤ 60) = e^(−30/45) − e^(−60/45) = .5134 − .2636 = <b>.2498</b>。<br>3) 2 分鐘 = 120 秒：P(x &gt; 120) = e^(−120/45) = <b>.0695</b>。單位要先換成秒。"),
    Q("Ch7", "Tea ratings", "Twelve tasters rated a new tea (out of 100): 78, 85, 91, 66, 88, 73, 95, 82, 70, 87, 79, 90.", [
        (2, "Give a point estimate of the population mean rating", "x̄ = 82", numre("82")),
        (2, "Give a point estimate of the population standard deviation", "s = 8.995", r"8\.99")],
      "1) x̄ = Σx / n = 984 / 12 = <b>82</b>。<br>2) Σ(x − x̄)² = 890；s = √(890 / 11) = √80.91 = <b>8.995</b>（樣本標準差用 n − 1）。"),
    Q("Ch7", "Employee ages", "To estimate the mean age of a company's 6,000 employees, a simple random sample of 60 is taken. The population standard deviation is 9.5 years.", [
        (4, "Compute the standard error with and without the finite population correction factor", "1.2204 和 1.2264", r"1\.22"),
        (4, "Should the correction factor be used? Explain", "n/N = .01 ≤ .05，不用", r"\.01|0\.05|5\s*%|不用|不需要|not"),
        (2, "What is the probability that the sample mean is within ±2 years of the population mean?", "z = 1.63 → .8968", dec(".8968") + "|" + dec(".8969"))],
      "1) 不修正：σ/√n = 9.5/√60 = <b>1.2264</b>；修正：√((6000 − 60)/(6000 − 1)) × 1.2264 = .99507 × 1.2264 = <b>1.2204</b>。<br>2) n/N = 60/6000 = .01 ≤ .05，<b>不需要</b>修正因子，兩者幾乎一樣。<br>3) z = 2 / 1.2264 = 1.63：P = .9484 − .0516 = <b>.8968</b>。"),
    Q("Ch7", "Commuters by bike", "A city reports that 20% of commuters bike to work. A sample of 400 commuters is taken.", [
        (4, "Describe the sampling distribution of p̄ (expected value and standard deviation)", "E(p̄) = .20，σ = .02，近似常態", r"0?\.02(\D|$)"),
        (2, "What is the probability that p̄ is within ±.03 of the population proportion?", "z = 1.5 → .8664", dec(".8664"))],
      "1) E(p̄) = p = <b>.20</b>；σ_p̄ = √(.2 × .8 / 400) = <b>.02</b>；np = 80、n(1 − p) = 320 都 ≥ 5，所以<b>近似常態</b>。<br>2) z = .03 / .02 = 1.50：P = .9332 − .0668 = <b>.8664</b>。"),
    Q("Ch7", "Survey response", "A firm's online surveys have a 30% response rate. What is the probability that at least 200 of 600 people in a new survey respond?", [
        (2, "P(p̄ ≥ 200/600)", "z = 1.78 → .0375", dec(".0375"))],
      "p̄ = 200/600 = .3333；σ_p̄ = √(.3 × .7 / 600) = .01871。z = (.3333 − .30)/.01871 = 1.78：P(z ≥ 1.78) = 1 − .9625 = <b>.0375</b>。"),
    Q("Ch7", "Claims", "An insurer finds that 12% of its clients filed a claim last year.", [
        (2, "Describe the sampling distribution of p̄ for a sample of 250 clients", "E = .12，σ = .0206", r"0?\.020[56]"),
        (2, "What is the probability that p̄ is within ±.03 of the population proportion?", "z = 1.46 → .8558", dec(".8558"))],
      "1) E(p̄) = <b>.12</b>；σ_p̄ = √(.12 × .88 / 250) = <b>.0206</b>；np = 30 ≥ 5、n(1 − p) = 220 ≥ 5 → 近似常態。<br>2) z = .03 / .02055 = 1.46：P = .9279 − .0721 = <b>.8558</b>。"),
    Q("Ch7", "Damaged parcels", "In 2025, 2.8% of parcels handled by a courier were damaged. A random sample of 120,000 parcels is inspected.", [
        (4, "Describe the sampling distribution of p̄ and give the reason", "E = .028，σ = .000476，常態（np、n(1 − p) ≥ 5）", r"0?\.00047|4\.76"),
        (2, "What is the probability that p̄ is within ±0.1% of the population proportion?", "z = 2.10 → .9642", dec(".9642") + "|" + dec(".9643"))],
      "1) E(p̄) = <b>.028</b>；σ_p̄ = √(.028 × .972 / 120,000) = <b>.000476</b>。np = 3,360、n(1 − p) = 116,640 都 ≥ 5，所以 p̄ <b>近似常態</b>（中央極限定理）。<br>2) 0.1% = .001：z = .001 / .000476 = 2.10：P = .9821 − .0179 = <b>.9642</b>。"),
]

M2 = [
    Q("Ch5", "Repair jobs", "A plumber's repair jobs take 2, 3, 4 or 6 hours, and the four kinds of job are about equally common.", [
        (4, "Define the probability distribution and show that it satisfies the conditions of a discrete probability function", "f(x) = .25，兩個條件", r"0?\.25|1/4"),
        (2, "What is the probability that a job takes 3 hours?", ".25", r"0?\.25|1/4|25\s*%"),
        (2, "A job starts at 12:30 p.m. and the plumber stops work at 4:00 p.m. What is the probability of overtime?", "x > 3.5 → .5", r"0?\.5(\D|$)|50\s*%|1/2")],
      "1) f(x) = <b>.25</b>（x = 2, 3, 4, 6），每個 ≥ 0，總和 4 × .25 = 1。<br>2) P(x = 3) = <b>.25</b>。<br>3) 12:30 到 4:00 有 3.5 小時，x &gt; 3.5 的是 4 和 6：<b>.5</b>。"),
    Q("Ch5", "Streaming subscriptions", "A survey asked 1,000 households how many streaming services they pay for. Round to three decimal places." +
      table(["Services", "0", "1", "2", "3", "4 or more"], [["Households", "150", "310", "280", "160", "100"]]) + "Let x = number of services (x = 4 means four or more).", [
        (2, "Compute the expected value of x", "1.750", r"1\.75"),
        (2, "Compute the variance of x", "1.408", r"1\.40[78]"),
        (2, "For households with at least one service, let y = number of services. Compute E(y)", "2.059", r"2\.05[89]")],
      "f(x)：.15、.31、.28、.16、.10。<br>1) E(x) = .31 + .56 + .48 + .40 = <b>1.750</b>。<br>2) E(x²) = .31 + 1.12 + 1.44 + 1.60 = 4.47；Var = 4.47 − 1.75² = 4.47 − 3.0625 = <b>1.408</b>（1.4075）。<br>3) 只看 850 戶：E(y) = (310 + 560 + 480 + 400) / 850 = 1750 / 850 = <b>2.059</b>。"),
    Q("Ch5", "Two funds", "x = percent return of fund 1 and y = percent return of fund 2. E(x) = 10.2%, Var(x) = 36, E(y) = 4.5%, Var(y) = 4, and the covariance σxy = −6.", [
        (2, "Using the standard deviation as the measure of risk, which fund is riskier?", "σx = 6 > σy = 2，基金 1", r"(fund|基金)\s*1|σ\s*x\s*=\s*6|(^|\D)6(\D|$)"),
        (4, "Compute the correlation coefficient and comment on the relationship", "ρ = −0.5，中度負相關", r"[-−]\s*0?\.5"),
        (2, "Half the money goes into each fund. What are the expected return and the standard deviation of the portfolio?", "7.35%，√7 = 2.646", r"7\.35|2\.64[56]")],
      "1) σx = √36 = 6，σy = √4 = 2：<b>基金 1</b> 風險較高。<br>2) ρ = σxy / (σx σy) = −6 / (6 × 2) = <b>−0.5</b>：中度<b>負相關</b>，一個報酬高時另一個傾向較低，放在一起可以分散風險。<br>3) E = .5(10.2) + .5(4.5) = <b>7.35%</b>；Var = .5²(36) + .5²(4) + 2(.5)(.5)(−6) = 9 + 1 − 3 = 7；σ = √7 = <b>2.646</b>，比兩檔各自的平均風險低很多（負相關的效果）。"),
    Q("Ch5", "Remote workers", "A report says 28% of employees work remotely at least one day a week. A random sample of 45 employees is chosen. Round to three decimal places.", [
        (2, "Expected number who work remotely", "12.6", r"12\.6"),
        (4, "Variance and standard deviation", "9.072，3.012", r"9\.072|3\.012")],
      "二項 n = 45、p = .28。<br>1) E = 45 × .28 = <b>12.6</b>。<br>2) Var = 45 × .28 × .72 = <b>9.072</b>；σ = √9.072 = <b>3.012</b>。"),
    Q("Ch5", "Bank arrivals", "Customers arrive at a bank randomly and independently at a mean rate of two per minute. Round to four decimal places.", [
        (2, "What is the probability of exactly three arrivals in a two-minute period?", ".1954", dec(".1954")),
        (2, "What is the probability of at least three arrivals in a two-minute period?", ".7619", dec(".7619"))],
      "兩分鐘 μ = 2 × 2 = <b>4</b>。<br>1) f(3) = 4³ e⁻⁴ / 3! = 64 × .018316 / 6 = <b>.1954</b>。<br>2) P(x ≥ 3) = 1 − [f(0) + f(1) + f(2)] = 1 − e⁻⁴(1 + 4 + 8) = 1 − .2381 = <b>.7619</b>。"),
    Q("Ch5", "Face cards", "A standard deck has 12 face cards (J, Q, K). A five-card hand is dealt. Round to four decimal places.", [
        (2, "Exactly two face cards", ".2509", dec(".2509")), (2, "Exactly one face card", ".4220", dec(".4220") + "|" + dec(".422")),
        (2, "No face cards", ".2532", dec(".2532")), (2, "At least one face card", ".7468", dec(".7468"))],
      "超幾何 N = 52、r = 12、n = 5。<br>1) C(12,2)C(40,3)/C(52,5) = 66 × 9880 / 2,598,960 = <b>.2509</b><br>2) 12 × C(40,4) / C(52,5) = 12 × 91,390 / 2,598,960 = <b>.4220</b><br>3) C(40,5) / C(52,5) = 658,008 / 2,598,960 = <b>.2532</b><br>4) 1 − .2532 = <b>.7468</b>"),
    Q("Ch6", "Flight time", "An airline quotes 1 hour 40 minutes for a flight. Actual flight times are uniformly distributed between 1 hour 30 minutes and 2 hours.", [
        (2, "What is the probability that the flight is no more than 5 minutes late?", "≤ 1:45 → .5", r"0?\.5(\D|$)|50\s*%|1/2"),
        (2, "What is the probability that the flight is more than 10 minutes late?", "> 1:50 → .3333", r"0?\.333|1/3|33\.3"),
        (2, "What is the expected flight time?", "1 小時 45 分", r"1\s*(h|小時|hour)\D{0,6}45|105")],
      "以分鐘計，x 在 90 到 120 之間均勻，f(x) = 1/30。<br>1) 不晚超過 5 分鐘：x ≤ 105（包含提早到）：(105 − 90)/30 = <b>.5</b>。<br>2) 晚超過 10 分鐘：x &gt; 110：10/30 = <b>.3333</b>。<br>3) E(x) = (90 + 120)/2 = 105 分鐘 = <b>1 小時 45 分</b>。"),
    Q("Ch6", "Household income", "Household income in a state is approximately normal with a median of $82,300 and a standard deviation of $36,400. Round to four decimal places.", [
        (2, "What is the probability of an income of $120,000 or more?", "z = 1.04 → .1492", dec(".1492")),
        (2, "What is the probability of an income between $60,000 and $90,000?", "z = −0.61 到 0.21 → .3123", dec(".3123")),
        (2, "What income is the 85th percentile?", "82,300 + 1.04 × 36,400 = 120,156", numre("120,156"))],
      "μ = 中位數 = 82,300。<br>1) z = (120,000 − 82,300)/36,400 = 1.04：1 − .8508 = <b>.1492</b>。<br>2) z₁ = (60,000 − 82,300)/36,400 = −0.61 → .2709；z₂ = (90,000 − 82,300)/36,400 = 0.21 → .5832；P = <b>.3123</b>。<br>3) 第 85 百分位 z = 1.04：x = 82,300 + 1.04 × 36,400 = <b>$120,156</b>。"),
    Q("Ch6", "Exam scores", "On a 60-question exam, scores of students who did the homework are normally distributed with a mean of 42 and a standard deviation of 3.6.", [
        (2, "A score of 48 or higher earns an A. What percentage earn an A?", "z = 1.67 → 4.75%", dec(".0475")),
        (2, "A score between 38 and 43 earns a C. What percentage earn a C?", "z = −1.11 到 0.28 → 47.68%", dec(".4768")),
        (2, "Students who skipped class score normally with mean 15 and standard deviation 3.6. What is the probability that such a student scores 36 or higher?", "z = 5.83 → 約 0", r"(^|[^0-9.])0?\.0000|(^|\D)0(\D|$)|≈\s*0|約\s*0")],
      "這題已經是常態分配，不用連續修正。<br>1) z = (48 − 42)/3.6 = 1.67：1 − .9525 = <b>.0475</b>。<br>2) z₁ = (38 − 42)/3.6 = −1.11 → .1335；z₂ = (43 − 42)/3.6 = 0.28 → .6103；<b>.4768</b>。<br>3) z = (36 − 15)/3.6 = 5.83，機率<b>約為 0</b>。"),
    Q("Ch6", "Help-line wait", "The time a caller waits for an agent is exponentially distributed with a mean of 40 seconds.", [
        (2, "Write the probability density function", "f(x) = (1/40)e^(−x/40)", r"1\s*/\s*40|40"),
        (2, "What is the probability of waiting between 20 and 60 seconds?", ".3834", dec(".3834")),
        (2, "What is the probability of waiting more than 2 minutes?", ".0498", dec(".0498"))],
      "1) f(x) = <b>(1/40) e^(−x/40)</b>，x ≥ 0（秒）。<br>2) e^(−20/40) − e^(−60/40) = .6065 − .2231 = <b>.3834</b>。<br>3) 120 秒：e^(−120/40) = e⁻³ = <b>.0498</b>。"),
    Q("Ch7", "Hotel ratings", "Guests rated a new hotel (out of 100): 74, 88, 81, 93, 69, 85, 77, 90, 62, 84, 79, 86.", [
        (2, "Point estimate of the population mean", "80.667", r"80\.6[67]"),
        (2, "Point estimate of the population standard deviation", "9.029", r"9\.02[89]|9\.03")],
      "1) x̄ = 968 / 12 = <b>80.667</b>。<br>2) Σ(x − x̄)² = 896.67；s = √(896.67 / 11) = √81.52 = <b>9.029</b>。"),
    Q("Ch7", "Small company", "A company has 1,200 employees. A simple random sample of 90 is taken to estimate their mean commute; the population standard deviation is 6.4 minutes.", [
        (4, "Compute the standard error with and without the finite population correction factor", "0.6491 和 0.6746", r"0?\.649|0?\.674|0?\.675"),
        (4, "Should the correction factor be used? Explain", "n/N = .075 > .05，要用", r"\.075|7\.5|要用|should|需要"),
        (2, "Using the correct standard error, what is the probability that the sample mean is within ±1 minute of the population mean?", "z = 1.54 → .8764", dec(".8764"))],
      "1) 不修正：6.4/√90 = <b>.6746</b>；修正：√((1200 − 90)/(1200 − 1)) = √(1110/1199) = .9622 → .6746 × .9622 = <b>.6491</b>。<br>2) n/N = 90/1200 = .075 &gt; .05，<b>要用</b>修正因子。<br>3) z = 1 / .6491 = 1.54：P = .9382 − .0618 = <b>.8764</b>（不修正會得到 z = 1.48、.8612，是錯的）。"),
    Q("Ch7", "Commuters by train", "22% of a city's commuters take the train. A sample of 350 commuters is taken.", [
        (4, "Describe the sampling distribution of p̄", "E = .22，σ = .0221，近似常態", r"0?\.022[14]?"),
        (2, "What is the probability that p̄ is within ±.04 of the population proportion?", "z = 1.81 → .9298", dec(".9298") + "|" + dec(".9297"))],
      "1) E(p̄) = <b>.22</b>；σ_p̄ = √(.22 × .78 / 350) = <b>.0221</b>；np = 77、n(1 − p) = 273 ≥ 5 → <b>近似常態</b>。<br>2) z = .04 / .02214 = 1.81：P = .9649 − .0351 = <b>.9298</b>。"),
    Q("Ch7", "Mail survey", "Mail surveys have a 25% historical response rate. What is the probability that at least 220 of 800 people respond?", [
        (2, "P(p̄ ≥ 220/800)", "z = 1.63 → .0516", dec(".0516"))],
      "p̄ = 220/800 = .275；σ_p̄ = √(.25 × .75 / 800) = .01531；z = (.275 − .25)/.01531 = 1.63：1 − .9484 = <b>.0516</b>。"),
    Q("Ch7", "Late payments", "9% of a bank's credit-card customers paid late last month.", [
        (2, "Describe the sampling distribution of p̄ for a sample of 300 customers", "E = .09，σ = .0165", r"0?\.016[45]"),
        (2, "What is the probability that p̄ is within ±.02 of the population proportion?", "z = 1.21 → .7738", dec(".7738"))],
      "1) E(p̄) = <b>.09</b>；σ_p̄ = √(.09 × .91 / 300) = <b>.0165</b>；np = 27 ≥ 5、n(1 − p) = 273 ≥ 5 → 近似常態。<br>2) z = .02 / .01652 = 1.21：P = .8869 − .1131 = <b>.7738</b>。"),
    Q("Ch7", "Returned orders", "5.2% of an online shop's orders are returned. A random sample of 80,000 orders is studied.", [
        (4, "Describe the sampling distribution of p̄ and give the reason", "E = .052，σ = .000785，常態", r"0?\.00078|7\.85"),
        (2, "What is the probability that p̄ is within ±0.1% of the population proportion?", "z = 1.27 → .7960", dec(".7960") + "|" + dec(".796"))],
      "1) E(p̄) = <b>.052</b>；σ_p̄ = √(.052 × .948 / 80,000) = <b>.000785</b>。np = 4,160、n(1 − p) = 75,840 都 ≥ 5 → <b>近似常態</b>。<br>2) z = .001 / .000785 = 1.27：P = .8980 − .1020 = <b>.7960</b>。"),
]

# ---- one box per answer (fill-in), every answer to three decimal places
def N(l, v, tol=.0015):
    return {"l": l, "v": v, "tol": tol}


def C(l, opts, v):
    return {"l": l, "opts": opts, "v": v}


F1 = [
    [[N("f(x) for each x", .2), N("Σ f(x)", 1)], [N("P", .2)], [N("P", .6)]],
    [[N("f(150)", .10)], [N("P", .55)], [N("E(x) (thousand $)", 30, .01)]],
    [[N("E(x)", 1.590)], [N("Var(x)", 1.002)], [N("E(y)", 1.807)]],
    [[N("E(x)", 29.6, .01)], [N("Var", 18.648), N("σ", 4.318)]],
    [[N("P", .1755)], [N("P", .5595)]],
    [[N("P", .2743)], [N("P", .4114)], [N("P", .2215)], [N("P", .7785)]],
    [[N("P", .4)], [N("P", .4)], [N("E(x) (min)", 57.5, .01)]],
    [[N("P", .1003)], [N("P", .4536)], [N("income ($)", 100060, 1)]],
    [[N("P", .0375)], [N("P", .5552)], [N("P", 0)]],
    [[N("μ in f(x) = (1/μ)e^(−x/μ)", 45, .01)], [N("P", .2498)], [N("P", .0695)]],
    [[N("x̄", 82, .01)], [N("s", 8.995, .01)]],
    [[N("with FPC", 1.2204), N("without FPC", 1.2264)], [C("Use the FPC?", ["Yes, n/N > .05", "No, n/N ≤ .05"], 1)], [N("P", .8968)]],
    [[N("E(p̄)", .20), N("σ(p̄)", .02)], [N("P", .8664)]],
    [[N("P", .0375)]],
    [[N("E(p̄)", .12), N("σ(p̄)", .0206)], [N("P", .8558)]],
    [[N("E(p̄)", .028, .0001), N("σ(p̄)", .000476, .000002)], [N("P", .9642)]],
]
F2 = [
    [[N("f(x) for each x", .25), N("Σ f(x)", 1)], [N("P", .25)], [N("P", .5)]],
    [[N("E(x)", 1.750)], [N("Var(x)", 1.4075)], [N("E(y)", 2.059)]],
    [[C("Riskier fund", ["Fund 1", "Fund 2"], 0)], [N("ρ", -.5)], [N("E (%)", 7.35, .01), N("σ", 2.646)]],
    [[N("E(x)", 12.6, .01)], [N("Var", 9.072), N("σ", 3.012)]],
    [[N("P", .1954)], [N("P", .7619)]],
    [[N("P", .2509)], [N("P", .4220)], [N("P", .2532)], [N("P", .7468)]],
    [[N("P", .5)], [N("P", .3333)], [N("E(x) (min)", 105, .01)]],
    [[N("P", .1492)], [N("P", .3123)], [N("income ($)", 120156, 1)]],
    [[N("P", .0475)], [N("P", .4768)], [N("P", 0)]],
    [[N("μ in f(x) = (1/μ)e^(−x/μ)", 40, .01)], [N("P", .3834)], [N("P", .0498)]],
    [[N("x̄", 80.667, .01)], [N("s", 9.029, .01)]],
    [[N("with FPC", .6491), N("without FPC", .6746)], [C("Use the FPC?", ["Yes, n/N > .05", "No, n/N ≤ .05"], 0)], [N("P", .8764)]],
    [[N("E(p̄)", .22), N("σ(p̄)", .0221)], [N("P", .9298)]],
    [[N("P", .0516)]],
    [[N("E(p̄)", .09), N("σ(p̄)", .0165)], [N("P", .7738)]],
    [[N("E(p̄)", .052, .0001), N("σ(p̄)", .000785, .000002)], [N("P", .7960)]],
]


def r3(v):
    return v if 0 < abs(v) < .001 else round(v, 3)


def bold3(m):
    x = m.group(2)
    v = float(x)
    if len(x.split(".")[1]) <= 3 or 0 < abs(v) < .001:
        return m.group(0)
    return m.group(1) + (("%.3f" % v).lstrip("0") if abs(v) < 1 else "%.3f" % v) + m.group(3)


def fill(qs, F):
    assert len(qs) == len(F)
    out = []
    for q, fs in zip(qs, F):
        assert len(fs) == len(q["_parts"]), q["title"]
        parts = []
        for p, f in zip(q["_parts"], fs):
            for x in f:
                if "v" in x and "opts" not in x and not 0 < abs(x["v"]) < .001:
                    x["v"] = r3(x["v"])
            parts.append({"t": p["t"], "pts": p["pts"], "f": f})
        intro = re.sub(r"\s*Round (your answers |probabilities )?to (three|four) decimal places\.", "", q["intro"]) + " Round your answers to three decimal places."
        out.append({"ch": q["ch"], "pts": q["pts"], "title": q["title"], "intro": intro, "parts": parts,
                    "ans": re.sub(r"(<b>\$?)(\d*\.\d+)(</b>)", bold3, q["ans"])})
    return out


M1, M2 = fill(M1, F1), fill(M2, F2)

MOCKS = [
    {"id": "fm1", "title": "Mock 1", "tab": "Mock 1", "kind": "Mock final assignment", "mins": 120, "intro": INTRO,
     "parts": [{"t": "w", "title": "Problems", "qs": M1}]},
    {"id": "fm2", "title": "Mock 2", "tab": "Mock 2", "kind": "Mock final assignment", "mins": 120, "intro": INTRO,
     "parts": [{"t": "w", "title": "Problems", "qs": M2}]},
]
assert len(M1) == 16 and len(M2) == 16
from stats_hw import HWMOCKS
MOCKS = HWMOCKS + MOCKS
