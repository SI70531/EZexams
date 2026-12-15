"""Helpers to turn a written mock question into a fill-in question (assets/ezfill.js): one box per answer."""


def num(l, v, tol=.0015):
    return {"l": l, "v": v, "tol": tol}


def tx(l, s, *alt):
    d = {"l": l, "s": s}
    if alt:
        d["alt"] = list(alt)
    return d


def ch(l, opts, v):
    return {"l": l, "opts": opts, "v": v}


def ex(*rub):
    return {"l": "", "rub": [list(r) for r in rub]}


def P(pts, t, *fields):
    exp = sum(r[0] for f in fields if "rub" in f for r in f["rub"])
    assert exp <= pts + 1e-9, (t, pts, exp)
    if all("rub" in f for f in fields):
        assert abs(exp - pts) < 1e-9, (t, pts, exp)
    return {"t": t, "pts": pts, "f": list(fields)}


def fill(q, *parts):
    tot = sum(p["pts"] for p in parts)
    assert abs(tot - q["pts"]) < 1e-9, (q["q"][:60], tot, q["pts"])
    return {"ch": q["ch"], "pts": q["pts"], "q": q["q"], "parts": list(parts), "ans": q["ans"]}
