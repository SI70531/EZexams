"""Writes <subject>/final/mocks.js from the ready-made mock exams in tools/src/mocks/<subject>.py.
Run: python3 tools/src/mocks/emit.py   (then python3 tools/stamp.py)

Every question is written in advance (no AI): a multiple-choice question is {q, o, a, e, ch}; a written question is
{q, pts, ch, ans, rub: [[pts, point, regex], ...]}. The rubric points of a written question add up to its pts; the regex
(JavaScript, case-insensitive) only pre-ticks a point your answer already mentions; you confirm the ticks yourself.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)

TARGETS = [("stats", "statistics/final"), ("ds", "data-structures/final"), ("econ", "economics/final"), ("opsys", "operating-systems/final")]


def check(mocks, name):
    for m in mocks:
        for p in m["parts"]:
            for i, q in enumerate(p["qs"], 1):
                tag = "%s %s %s Q%d" % (name, m["id"], p["t"], i)
                if p["t"] == "mc":
                    assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and q["e"] and q["ch"], tag
                    assert len(set(q["o"])) == 4, tag + " duplicate options"
                elif "parts" in q:
                    assert abs(sum(x["pts"] for x in q["parts"]) - q["pts"]) < 1e-9, tag
                    for x in q["parts"]:
                        assert x["f"], tag
                        for f in x["f"]:
                            if "rub" in f:
                                for r in f["rub"]:
                                    re.compile(r[2])
                else:
                    tot = sum(r[0] for r in q["rub"])
                    assert abs(tot - q["pts"]) < 1e-9, "%s rubric adds to %s, not %s" % (tag, tot, q["pts"])
                    for r in q["rub"]:
                        re.compile(r[2].replace("(?<", "(?<"))  # must at least be a valid Python regex too
                for k, v in q.items():
                    if isinstance(v, str) and re.search(r"<(?![a-z/!])", v):
                        raise SystemExit("%s: raw '<' in %s" % (tag, k))


def spread(mocks, name):
    """The questions are written with the answer wherever it came naturally (often b). Here every multiple-choice question gets its
    options re-ordered so the answers are spread evenly over a to d (fixed seed, so a rebuild gives the same order); option letters
    quoted in the explanation, like (d), are renamed to match."""
    import random
    for m in mocks:
        qs = [q for p in m["parts"] if p["t"] == "mc" for q in p["qs"]]
        rnd = random.Random(name + m["id"])
        targets = [i % 4 for i in range(len(qs))]
        rnd.shuffle(targets)
        for q, t in zip(qs, targets):
            others = [i for i in range(4) if i != q["a"]]
            rnd.shuffle(others)
            order = others[:t] + [q["a"]] + others[t:]          # order[new] = old
            newof = {old: new for new, old in enumerate(order)}
            q["o"] = [q["o"][old] for old in order]
            q["a"] = t
            q["e"] = re.sub(r"\(([a-d])\)", lambda mm: "(" + "abcd"[newof["abcd".index(mm.group(1))]] + ")", q["e"])


def main():
    for mod, out in TARGETS:
        if not os.path.exists(os.path.join(HERE, mod + ".py")):
            continue
        # the mock exams themselves live in side-panel pages now (made from these same modules); the site keeps only
        # what the user was given in class (the statistics 2025 / 2026 assignments)
        M = [m for m in __import__(mod).MOCKS if m["id"] not in ("fma", "fmb", "fm1", "fm2")]
        dst = os.path.join(ROOT, out, "mocks.js")
        if not M:
            if os.path.exists(dst):
                os.remove(dst)
            continue
        spread(M, mod)
        check(M, mod)
        js = ("/* Ready-made mock exams for this subject (built by tools/src/mocks/emit.py from tools/src/mocks/%s.py; do not edit here).\n"
              "   Shown by assets/ezmock.js. No AI: questions, answers, model answers and explanations are all written in advance. */\n"
              "window.EZMOCKS=%s;\n"
              "/* loaded before app.js: remember which tab the page was opened on (app.js falls back to Home for tabs it does not know yet) */\n"
              "(function(){try{const k=document.querySelector('script[data-key]').dataset.key;window.EZMOCK_OPEN={hash:location.hash.slice(1),last:(JSON.parse(localStorage.getItem(k)||'{}')||{}).last};}catch(e){window.EZMOCK_OPEN={hash:location.hash.slice(1)};}})();\n") % (mod, json.dumps(M, ensure_ascii=False, separators=(",", ":")))
        open(os.path.join(ROOT, out, "mocks.js"), "w", encoding="utf-8").write(js)
        n = sum(len(p["qs"]) for m in M for p in m["parts"])
        print("%-28s %d mocks, %d questions" % (out + "/mocks.js", len(M), n))


if __name__ == "__main__":
    main()
