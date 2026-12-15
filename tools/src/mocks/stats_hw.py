"""The statistics 2025 and 2026 final assignments as fill-in questions: one box per final answer (three decimal places),
checked on the spot. The questions and worked answers are read from tools/src/stats_final_build.py (HW and HW26); the boxes
and their answers are below. Shown by assets/ezmock.js in the existing "2026 assignment" / "2025 assignment" tabs, with
their own saved state (hwf / hw26f), so the old written answers stay in the page state untouched."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
L = open(os.path.join(HERE, "..", "stats_final_build.py"), encoding="utf-8").read().split("\n")
i0 = next(i for i, l in enumerate(L) if l.startswith("HW_PTS = "))
i1 = next(i for i, l in enumerate(L) if l.startswith("def hw_view("))
ns = {}
exec("import re, html\nN = r'(?<![\\d.])'\n" + "\n".join(L[i0:i1]), ns)


def N(l, v, tol=.0015):
    return {"l": l, "v": v if 0 < abs(v) < .001 else round(v, 3), "tol": tol}


def C(l, opts, v):
    return {"l": l, "opts": opts, "v": v}


FPC = ["Yes, n/N > .05", "No, n/N ≤ .05"]
F25 = [
    [[N("f(x) for each x", .25), N("Σ f(x)", 1)], [N("P", .25)], [N("P", .25)]],
    [[N("f(120)", .10)], [N("P", .60)]],
    [[N("f(0)", .230), N("f(1)", .475), N("f(2)", .155), N("f(3)", .070), N("f(4)", .070)], [N("E(x)", 1.275)], [N("Var(x)", 1.219)]],
    [[N("E(x)", 25.2, .01)], [N("Var", 14.616), N("σ", 3.823)]],
    [[N("P", .1954)], [N("P", .5665)]],
    [[N("P", .0399)], [N("P", .2995)], [N("P", .6588)], [N("P", .3412)]],
    [[N("P", .50)], [N("P", .25)], [N("E(x) (min)", 95, .01)]],
    [[N("P", .2296)], [N("P", .3228)], [N("income ($)", 115876, 1)]],
    [[N("P (with continuity correction)", .0516)], [N("P", .5787)], [N("P", 0)]],
    [[N("μ in f(x) = (1/μ)e^(−x/μ)", 26, .01)], [N("P", .2462)], [N("P", .0099)]],
    [[N("x̄", 83.25, .01)], [N("s", 8.137, .01)]],
    [[N("with FPC", 1.0695), N("without FPC", 1.0748)], [C("Use the FPC?", FPC, 1)], [N("P", .8384)]],
    [[N("E(p̂)", .13), N("σ(p̂)", .0194)], [N("P", .8788)]],
    [[N("P", .3192)]],
    [[N("E(p̂)", .18), N("σ(p̂)", .0272)], [N("P", .6424)]],
    [[N("E(p̂)", .035, .0001), N("σ(p̂)", .000613, .000002)], [N("P", .8968)]],
]
F26 = [
    [[N("f(x) for each x", .25), N("Σ f(x)", 1)], [N("P", .25)], [N("P", .50)]],
    [[N("E(x)", 1.3087)], [N("Var(x)", 1.7104)], [N("E(y)", 2.0447)]],
    [[C("Riskier stock", ["Stock 1", "Stock 2"], 0)], [N("ρ", -.6)]],
    [[N("E(x)", 19.7, .01)], [N("Var", 11.9382), N("σ", 3.4552)]],
    [[N("P", .2240)], [N("P", .5768)]],
    [[N("P", .0399)], [N("P", .2995)], [N("P", .6588)], [N("P", .3412)]],
    [[N("P", .50)], [N("P", .25)], [N("E(x) (min)", 130, .01)]],
    [[N("P", .2389)], [N("P", .2089)], [N("income ($)", 119111, 1)]],
    [[N("P", .0359)], [N("P", .4818)], [N("P", 0)]],
    [[N("μ in f(x) = (1/μ)e^(−x/μ)", 26, .01)], [N("P", .2462)], [N("P", .0099)]],
    [[N("x̄", 82, .01)], [N("s", 9.639, .01)]],
    [[N("with FPC", 1.2902), N("without FPC", 1.2965)], [C("Use the FPC?", FPC, 1)], [N("P", .8764)]],
    [[N("E(p̄)", .15), N("σ(p̄)", .0230)], [N("P", .9182)]],
    [[N("P", .8461)]],
    [[N("E(p̄)", .15), N("σ(p̄)", .0292)], [N("P", .6970)]],
    [[N("E(p̄)", .043, .0001), N("σ(p̄)", .000600, .000002)], [N("P", .9050)]],
]


def convert(sets, F):
    assert len(sets) == len(F)
    out = []
    for (title, ch, data, qs), fs in zip(sets, F):
        assert len(qs) == len(fs), title
        parts, ans = [], []
        for j, (q, f) in enumerate(zip(qs, fs), 1):
            pts, qt, en, zh, keys = q if len(q) == 5 else (ns["HW_PTS"],) + tuple(q)
            parts.append({"t": qt if "decimal places" in qt else qt + " Round to three decimal places.", "pts": pts, "f": f})
            ans.append("%d) %s" % (j, zh))
        chn = re.sub(r"[–-].*", "", ch)
        out.append({"ch": chn, "pts": sum(p["pts"] for p in parts), "title": title, "intro": re.sub(r"</?p>", " ", data).strip(),
                    "parts": parts, "ans": "<br>".join(ans)})
    return out


INTRO = ("The final assignment as fill-in questions: work on paper, then type each final answer in its box, rounded to three "
         "decimal places, and press Check. Your earlier written answers to this assignment are kept, but this tab now uses the boxes.")
HWMOCKS = [
    {"id": "hw26", "sk": "hw26f", "title": "2026 Final Assignment", "kind": "Final assignment", "mins": 120, "intro": INTRO, "keep": 1,
     "parts": [{"t": "w", "title": "Problems", "qs": convert(ns["HW26"], F26)}]},
    {"id": "hw", "sk": "hwf", "title": "2025 Final Assignment", "kind": "Final assignment", "mins": 120, "intro": INTRO, "keep": 1,
     "parts": [{"t": "w", "title": "Problems", "qs": convert(ns["HW"], F25)}]},
]
