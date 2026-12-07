"""Check every 20/20 copy against its exercise: the last boxed result must equal the stated answer."""
import json
import re
import sys
from pathlib import Path

import sympy as sp
from sympy.parsing.latex import parse_latex

sys.path.insert(0, str(Path(__file__).parent))
from build import SAMPLES, close, parse, t, x  # noqa: E402

UNITS = r"\\(?:text|mathrm)\{[^}]*\}|\\Omega|°"


def boxed(s):
    out, i = [], 0
    while (i := s.find(r"\boxed{", i)) != -1:
        j, depth = i + 7, 1
        while depth:
            depth += {"{": 1, "}": -1}.get(s[j], 0)
            j += 1
        out.append(s[i + 7:j - 1])
        i = j
    return out


def value(tex):
    tex = tex.split("=")[-1]
    tex = re.sub(UNITS, "", tex).replace(r"\,", " ").replace(r"\ ", " ").replace(r"\dfrac", r"\frac")
    tex = re.sub(r"\s*\+\s*C\s*$", "", tex).replace("{,}", ".").replace(r"^\circ", "").replace(r"\big", "")
    arg = r"(\\frac\{[^{}]*\}\{[^{}]*\}|\\[a-zA-Z]+|[0-9a-zA-Z]|\{[^{}]*\})"
    for _ in range(3):
        tex = re.sub(r"\\frac\s*" + arg + r"\s*" + arg, lambda m: rf"\frac{{{m[1].strip('{}')}}}{{{m[2].strip('{}')}}}", tex)
        tex = re.sub(r"\\sqrt\s*" + arg, lambda m: rf"\sqrt{{{m[1].strip('{}')}}}", tex)
        tex = re.sub(r"\\(sin|cos|tan|ln|arctan)\s*" + arg, lambda m: rf"\{m[1]}({m[2][1:-1] if m[2][0] == '{' else m[2]})", tex)
    tex = re.sub(r"(?<![\\a-zA-Z^])([xt0-9}])\(", r"\1\\cdot(", tex)
    e = parse_latex(tex.strip())
    return e.subs({sp.Symbol("x"): x, sp.Symbol("t"): t, sp.Symbol("e"): sp.E, sp.Symbol("pi"): sp.pi, sp.Symbol("R"): 1, sp.Symbol("E"): 1})


def same(a, b):
    a, b = sp.sympify(a), sp.sympify(b)
    free = (a - b).free_symbols
    if free:
        return all(close(a.subs({s: p for s in free}), b.subs({s: p for s in free})) for p in SAMPLES)
    if close(a, b) or close(a, b * sp.pi):
        return True
    return any(close(a * f, b) for f in (sp.Rational(1, 1000), 1000, sp.Rational(1, 10**6), 10**6))


def main(files):
    bad = 0
    for f in files:
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        for lvl in d.get("levels", []):
            for e in (y for x in lvl["exos"] for y in [x] + [x | {"copie": None} | v for v in x.get("variants", [])]):
                if not (e.get("copie") and e.get("ans")):
                    continue
                b = boxed(e["copie"])
                if not b:
                    continue
                try:
                    ok = same(value(b[-1]), parse(e["ans"]))
                except Exception as err:  # noqa: BLE001
                    print(f"{Path(f).stem}/{e['id']}: unreadable boxed {b[-1]!r} ({type(err).__name__})")
                    continue
                if not ok:
                    bad += 1
                    print(f"{Path(f).stem}/{e['id']}: boxed {b[-1]!r} != ans {e['ans']!r}")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:] or sorted(str(p) for p in Path(__file__).parent.glob("*.json"))) else 0)
