import re

import sympy as sp

X, T = sp.symbols("x t")
NS = {"x": X, "t": T, "E": sp.E, "pi": sp.pi, "log": sp.log, "ln": sp.log, "R": sp.Rational}
TOKEN = re.compile(r"@\{(?:(\w+):)?([^{}]+)\}")
EXTRA = {}


def _tex(v):
    s = sp.latex(v, ln_notation=True, inv_trig_style="full")
    s = re.sub(r"\\ln\{\\left\((\d+) \\right\)\}", r"\\ln\1", s)
    s = re.sub(r"\\ln\{\\left\((.+?) \\right\)\}", r"\\ln\\left(\1\\right)", s)
    return "-" + s[2:] if s.startswith("- ") else s


def _token(mode, expr, p):
    if mode == "r":
        return str(p[expr])
    v = sp.sympify(expr, locals=NS | {k: w for k, w in p.items() if not isinstance(w, str)})
    if mode == "c":
        return {"1": "", "-1": "-"}.get(str(v), _tex(v))
    if mode in ("s", "sc"):
        if v == 0:
            return ""
        s = _tex(abs(v))
        return ("-" if v < 0 else "+") + ("" if mode == "sc" and abs(v) == 1 else s)
    if mode == "p":
        return "" if v == 1 else "^{%s}" % _tex(v)
    return _tex(v)


def _fill(text, p):
    out = TOKEN.sub(lambda m: _token(m[1], m[2], p), text)
    return re.sub(r"\\(arctan|sin|cos|tan|ln)(?=[a-z])", r"\\\1 ", out)


def _code(text, p):
    return TOKEN.sub(lambda m: str(p[m[2]]) if m[1] == "r" else
                     "(%s)" % sp.sympify(m[2], locals=NS | {k: w for k, w in p.items() if not isinstance(w, str)}), text)


def add(eid, f, ans, enonce, sol, params, a=None, b=None, var="x"):
    for p in params:
        p = {k: w if isinstance(w, str) else sp.sympify(w) for k, w in p.items()}
        value = sp.sympify(_code(ans, p), locals=NS)
        q = p | ({"val": sp.nsimplify(value) if value.is_Rational else value} if a is not None else {})
        v = {"var": var, "f": _code(f, p), "ans": str(value) if a is not None else _code(ans, p),
             "enonce": _fill(enonce, q), "sol": _fill(sol, q)}
        if a is not None:
            v |= {"a": _code(a, p), "b": _code(b, p)}
        EXTRA.setdefault(eid, []).append(v)


def P(names, *rows):
    return [dict(zip(names.split(), r)) for r in rows]


pi, E, sq, R, ln = sp.pi, sp.E, sp.sqrt, sp.Rational, sp.log
PRIM = r"Donner une primitive de $f(x)="
PLUS = r"Donner une primitive sur $\mathbb R^{+*}$ de $f(x)="
CALC = r"Calculer $I="

add("d1", "exp(@{a}*x**2+@{b})", "2*@{a}*x*exp(@{a}*x**2+@{b})", r"Dériver $f(x)=e^{@{c:a}x^2@{s:b}}$.",
    r"$u=@{c:a}x^2@{s:b}$, $u'=@{2*a}x$, $(e^u)'=u'e^u$ : $f'(x)=@{2*a}x\,e^{@{c:a}x^2@{s:b}}$.",
    P("a b", (3, -1), (5, 2), (-2, 1), (-1, 4)))
add("d2", "log(@{a}*x**2+@{b})", "2*@{a}*x/(@{a}*x**2+@{b})", r"Dériver $f(x)=\ln(@{c:a}x^2@{s:b})$.",
    r"$(\ln u)'=\frac{u'}u$ avec $u'=@{2*a}x$ : $f'(x)=\frac{@{2*a}x}{@{c:a}x^2@{s:b}}$.",
    P("a b", (3, 2), (5, 1), (2, 7), (4, 3)))
add("d3", "(@{a}*x**2+@{b})**@{n}", "2*@{a}*@{n}*x*(@{a}*x**2+@{b})**(@{n}-1)", r"Dériver $f(x)=(@{c:a}x^2@{s:b})^{@{n}}$.",
    r"$(u^{@{n}})'=@{n}u'u^{@{n-1}}$ avec $u'=@{2*a}x$ : $f'(x)=@{2*a*n}x(@{c:a}x^2@{s:b})^{@{n-1}}$.",
    P("a b n", (2, 3, 4), (5, -1, 3), (-1, 4, 6), (4, 1, 3)))
add("d4", "atan(@{a}*x)", "@{a}/(1+@{a}**2*x**2)", r"Dériver $f(x)=\arctan(@{a}x)$.",
    r"$(\arctan u)'=\frac{u'}{1+u^2}$ avec $u=@{a}x$, $u'=@{a}$ : $f'(x)=\frac{@{a}}{1+@{a**2}x^2}$.",
    P("a", (3,), (5,), (-4,), (7,)))
add("d5", "sin(exp(@{a}*x)+@{b})", "@{a}*exp(@{a}*x)*cos(exp(@{a}*x)+@{b})", r"Dériver $f(x)=\sin(e^{@{c:a}x}@{s:b})$.",
    r"$u=e^{@{c:a}x}@{s:b}$, $u'=@{c:a}e^{@{c:a}x}$, $(\sin u)'=u'\cos u$ : $f'(x)=@{c:a}e^{@{c:a}x}\cos(e^{@{c:a}x}@{s:b})$.",
    P("a b", (2, 1), (4, -3), (-1, 2), (5, 3)))
add("d6", "sqrt(x**3+@{a}*x+@{b})", "(3*x**2+@{a})/(2*sqrt(x**3+@{a}*x+@{b}))", r"Dériver $f(x)=\sqrt{x^3@{sc:a}x@{s:b}}$.",
    r"$(\sqrt u)'=\frac{u'}{2\sqrt u}$ avec $u'=3x^2@{s:a}$ : $f'(x)=\frac{3x^2@{s:a}}{2\sqrt{x^3@{sc:a}x@{s:b}}}$.",
    P("a b", (5, 2), (2, 4), (6, 1), (1, 3)))
add("d7", "sin(x**2+@{b})**@{n}", "2*@{n}*x*cos(x**2+@{b})*sin(x**2+@{b})**(@{n}-1)", r"Dériver $f(x)=\sin^{@{n}}(x^2@{s:b})$.",
    r"$f=v^{@{n}}$ avec $v=\sin(x^2@{s:b})$ et $v'=2x\cos(x^2@{s:b})$ : $f'(x)=@{2*n}x\cos(x^2@{s:b})\sin^{@{n-1}}(x^2@{s:b})$.",
    P("b n", (1, 4), (2, 5)))
add("d7", "cos(@{a}*x+@{b})**@{n}", "-@{n}*@{a}*sin(@{a}*x+@{b})*cos(@{a}*x+@{b})**(@{n}-1)", r"Dériver $f(x)=\cos^{@{n}}(@{a}x@{s:b})$.",
    r"$f=v^{@{n}}$ avec $v=\cos(@{a}x@{s:b})$ et $v'=-@{a}\sin(@{a}x@{s:b})$ : $f'(x)=-@{n*a}\sin(@{a}x@{s:b})\cos^{@{n-1}}(@{a}x@{s:b})$.",
    P("a b n", (3, -1, 3), (5, 2, 4)))
add("d8", "cos(@{a}*x**@{n})", "-@{a}*@{n}*x**(@{n}-1)*sin(@{a}*x**@{n})", r"Dériver $f(x)=\cos(@{c:a}x^{@{n}})$.",
    r"$(\cos u)'=-u'\sin u$ avec $u'=@{a*n}x@{p:n-1}$ : $f'(x)=-@{a*n}x@{p:n-1}\sin(@{c:a}x^{@{n}})$.",
    P("a n", (2, 3), (3, 4), (1, 5), (7, 2)))
add("d9", "1/(@{a}*x**2+@{b})", "-2*@{a}*x/(@{a}*x**2+@{b})**2", r"Dériver $f(x)=\frac1{@{c:a}x^2@{s:b}}$.",
    r"$\left(\frac1u\right)'=-\frac{u'}{u^2}$ avec $u'=@{2*a}x$ : $f'(x)=-\frac{@{2*a}x}{(@{c:a}x^2@{s:b})^2}$.",
    P("a b", (2, 5), (1, 7), (3, 1), (4, 3)))
add("d10", "tan(@{a}*x**2)", "2*@{a}*x*(1+tan(@{a}*x**2)**2)", r"Dériver $f(x)=\tan(@{a}x^2)$.",
    r"$(\tan u)'=u'(1+\tan^2u)$ avec $u'=@{2*a}x$ : $f'(x)=@{2*a}x\big(1+\tan^2(@{a}x^2)\big)$.", P("a", (3,), (5,)))
add("d10", "tan(@{a}*x+@{b})", "@{a}*(1+tan(@{a}*x+@{b})**2)", r"Dériver $f(x)=\tan(@{a}x@{s:b})$.",
    r"$(\tan u)'=u'(1+\tan^2u)$ avec $u'=@{a}$ : $f'(x)=@{a}\big(1+\tan^2(@{a}x@{s:b})\big)$.", P("a b", (2, 3), (4, -1)))

add("p1", "x**@{m}+@{b}*x", "x**(@{m}+1)/(@{m}+1)+@{b}*x**2/2", PRIM + r"x^{@{m}}@{sc:b}x$.",
    r"Terme à terme : $x^{@{m}}\to\frac{x^{@{m+1}}}{@{m+1}}$ et $x\to\frac{x^2}2$. $F(x)=\frac{x^{@{m+1}}}{@{m+1}}@{sc:b/2}x^2$.",
    P("m b", (5, 4), (2, -3), (6, 1), (7, -2)))
add("p2", "1/x**@{m}", "-1/((@{m}-1)*x**(@{m}-1))", PLUS + r"\frac1{x^{@{m}}}$.",
    r"$\frac1{x^{@{m}}}=x^{-@{m}}\to\frac{x^{-@{m-1}}}{-@{m-1}}$ : $F(x)=-\frac1{@{m-1}x^{@{m-1}}}$.", P("m", (4,), (5,), (6,), (7,)))
add("p3", "@{a}*sqrt(x)", "2*@{a}/3*x*sqrt(x)", r"Donner une primitive sur $\mathbb R^+$ de $f(x)=@{a}\sqrt x$.",
    r"$\sqrt x=x^{1/2}\to\frac23x^{3/2}$ : $F(x)=@{2*a/3}x\sqrt x$.", P("a", (3,), (6,), (5,), (-9,)))
add("p4", "@{a}+@{a}*tan(x)**2", "@{a}*tan(x)", r"Donner une primitive sur $\left]-\frac\pi2,\frac\pi2\right[$ de $f(x)=@{a}+@{a}\tan^2(x)$.",
    r"On factorise : $f(x)=@{a}(1+\tan^2x)$ et $1+\tan^2x\to\tan x$ : $F(x)=@{a}\tan x$.", P("a", (3,), (5,), (4,), (7,)))
add("p5", "@{a}/x+@{b}*x**2+@{k}", "@{a}*log(x)+@{b}*x**3/3+@{k}*x", PLUS + r"\frac{@{a}}x@{sc:b}x^2@{s:k}$.",
    r"$\frac1x\to\ln x$, $x^2\to\frac{x^3}3$, une constante $k\to kx$ : $F(x)=@{c:a}\ln x@{sc:b/3}x^3@{sc:k}x$.",
    P("a b k", (5, 6, -1), (2, -3, 4), (1, 9, 2), (6, 3, -5)))
add("p6", "x**@{m}*sqrt(x)", "2*x**(@{m}+1)*sqrt(x)/(2*@{m}+3)", r"Donner une primitive sur $\mathbb R^+$ de $f(x)=x^{@{m}}\sqrt x$.",
    r"$f(x)=x^{@{m+R(1,2)}}$, on ajoute 1 à l'exposant et on divise : $F(x)=@{2/(2*m+3)}x^{@{m+1}}\sqrt x$.", P("m", (3,), (4,), (5,)))
add("p6", "@{a}*x*sqrt(x)", "2*@{a}/5*x**2*sqrt(x)", r"Donner une primitive sur $\mathbb R^+$ de $f(x)=@{a}x\sqrt x$.",
    r"$x\sqrt x=x^{3/2}\to\frac25x^{5/2}$ : $F(x)=@{2*a/5}x^2\sqrt x$.", P("a", (10,)))
add("p7", "@{a}*sin(x)+@{b}*exp(x)", "-@{a}*cos(x)+@{b}*exp(x)", PRIM + r"@{c:a}\sin x@{sc:b}e^x$.",
    r"$\sin x\to-\cos x$ et $e^x\to e^x$ : $F(x)=@{c:-a}\cos x@{sc:b}e^x$.", P("a b", (2, 3), (-5, 1), (1, -4), (6, 2)))
add("p8", "@{a}*cos(x)", "@{a}*sin(x)", PRIM + r"@{a}\cos x$.", r"$\cos x\to\sin x$ : $F(x)=@{a}\sin x$.", P("a", (2,), (-4,), (R(1, 2),), (7,)))
add("p9", "@{a}*sin(x)", "-@{a}*cos(x)", PRIM + r"@{c:a}\sin x$.", r"$\sin x\to-\cos x$ : $F(x)=@{c:-a}\cos x$.", P("a", (3,), (5,), (-1,), (-6,)))
add("p10", "@{a}*exp(x)", "@{a}*exp(x)", PRIM + r"@{a}e^x$.", r"$e^x\to e^x$, la constante reste : $F(x)=@{a}e^x$.", P("a", (2,), (-3,), (7,), (R(1, 3),)))
add("p11", "@{a}/x", "@{a}*log(x)", PLUS + r"\frac{@{a}}x$.", r"$\frac1x\to\ln x$ sur $\mathbb R^{+*}$ : $F(x)=@{a}\ln x$.", P("a", (3,), (5,), (8,), (11,)))
add("p12", "@{a}/sqrt(x)", "2*@{a}*sqrt(x)", PLUS + r"\frac{@{a}}{\sqrt x}$.", r"$\frac1{\sqrt x}\to2\sqrt x$ : $F(x)=@{2*a}\sqrt x$.", P("a", (2,), (5,), (7,), (4,)))
add("p13", "@{a}/(1+x**2)", "@{a}*atan(x)", PRIM + r"\frac{@{a}}{1+x^2}$.", r"$\frac1{1+x^2}\to\arctan x$ : $F(x)=@{a}\arctan x$.", P("a", (2,), (3,), (5,), (7,)))
add("p14", "@{a}/cos(x)**2", "@{a}*tan(x)", r"Donner une primitive sur $\left]-\frac\pi2,\frac\pi2\right[$ de $f(x)=\frac{@{a}}{\cos^2x}$.",
    r"$\frac1{\cos^2x}\to\tan x$ : $F(x)=@{a}\tan x$.", P("a", (4,), (6,), (7,), (9,)))

add("a1", "sin(@{a}*x)", "-cos(@{a}*x)/@{a}", PRIM + r"\sin(@{a}x)$.", r"On divise par $@{a}$ : $F(x)=-\frac1{@{a}}\cos(@{a}x)$.", P("a", (3,), (4,), (7,), (6,)))
add("a2", "cos(x/@{a})", "@{a}*sin(x/@{a})", PRIM + r"\cos\left(\frac x{@{a}}\right)$.",
    r"On divise par $\frac1{@{a}}$, donc on multiplie par $@{a}$ : $F(x)=@{a}\sin\left(\frac x{@{a}}\right)$.", P("a", (4,), (5,), (6,), (7,)))
add("a3", "exp(@{a}*x+@{b})", "exp(@{a}*x+@{b})/@{a}", PRIM + r"e^{@{a}x@{s:b}}$.", r"On divise par $@{a}$ : $F(x)=\frac1{@{a}}e^{@{a}x@{s:b}}$.",
    P("a b", (2, 3), (5, -2), (3, 4), (7, -1)))
add("a4", "exp(-@{a}*x)", "-exp(-@{a}*x)/@{a}", PRIM + r"e^{-@{a}x}$.", r"On divise par $-@{a}$ : $F(x)=-\frac1{@{a}}e^{-@{a}x}$.", P("a", (2,), (4,), (5,), (7,)))
add("a5", "(@{a}*x+@{b})**@{n}", "(@{a}*x+@{b})**(@{n}+1)/(@{a}*(@{n}+1))", PRIM + r"(@{a}x@{s:b})^{@{n}}$.",
    r"$u^{@{n}}\to\frac{u^{@{n+1}}}{@{n+1}}$, puis on divise par $@{a}$ : $F(x)=\frac{(@{a}x@{s:b})^{@{n+1}}}{@{a*(n+1)}}$.",
    P("a b n", (2, -3, 4), (5, 1, 3), (4, -1, 5), (3, 2, 6)))
add("a6", "1/cos(@{a}*x)**2", "tan(@{a}*x)/@{a}", r"Donner une primitive sur $\left]-\frac\pi{@{2*a}},\frac\pi{@{2*a}}\right[$ de $f(x)=\frac1{\cos^2(@{a}x)}$.",
    r"$\frac1{\cos^2u}\to\tan u$, puis on divise par $@{a}$ : $F(x)=\frac1{@{a}}\tan(@{a}x)$.", P("a", (2,), (4,), (5,), (6,)))
add("a7", "exp(@{a}*x)", "(exp(@{a})-1)/@{a}", r"Calculer $\int_0^1e^{@{a}x}\,dx$.",
    r"$\left[@{1/a}e^{@{a}x}\right]_0^1=@{1/a}\left(e^{@{a}}-1\right)$.", P("a", (4,), (5,), (6,), (-2,)), "0", "1")
add("a8", "1/(@{a}*x+@{b})", "log(@{a}*x+@{b})/@{a}", r"Donner une primitive sur $\left]@{-b/a},+\infty\right[$ de $f(x)=\frac1{@{a}x@{s:b}}$.",
    r"$\frac1u\to\ln|u|$, puis on divise par $@{a}$ : $F(x)=\frac1{@{a}}\ln(@{a}x@{s:b})$.", P("a b", (4, 1), (5, 2), (3, 4), (2, 7)))
add("a9", "1/sqrt(@{a}*x+@{b})", "2*sqrt(@{a}*x+@{b})/@{a}", r"Donner une primitive sur $\left]@{-b/a},+\infty\right[$ de $f(x)=\frac1{\sqrt{@{a}x@{s:b}}}$.",
    r"$\frac1{\sqrt u}\to2\sqrt u$, puis on divise par $@{a}$ : $F(x)=@{c:2/a}\sqrt{@{a}x@{s:b}}$.", P("a b", (3, 2), (5, 1), (2, 7), (6, 5)))

add("u1", "@{n}*x**(@{n}-1)*(x**@{n}+@{b})**@{m}", "(x**@{n}+@{b})**(@{m}+1)/(@{m}+1)", PRIM + r"@{n}x@{p:n-1}(x^{@{n}}@{s:b})^{@{m}}$.",
    r"$u=x^{@{n}}@{s:b}$, $u'=@{n}x@{p:n-1}$, donc $f=u'u^{@{m}}$ : $F(x)=\frac{(x^{@{n}}@{s:b})^{@{m+1}}}{@{m+1}}$.",
    P("n b m", (2, 3, 4), (2, 5, 6), (3, 1, 4), (4, 3, 2)))
add("u2", "@{k}*(2*x+@{p})*(x**2+@{p}*x+@{q})**@{m}", "@{k}*(x**2+@{p}*x+@{q})**(@{m}+1)/(@{m}+1)",
    PRIM + r"@{k}(2x@{s:p})(x^2@{sc:p}x@{s:q})^{@{m}}$.",
    r"$u=x^2@{sc:p}x@{s:q}$, $u'=2x@{s:p}$ : $F(x)=@{k}\cdot\frac{u^{@{m+1}}}{@{m+1}}=@{c:k/(m+1)}(x^2@{sc:p}x@{s:q})^{@{m+1}}$.",
    P("k p q m", (3, 3, 1, 2), (5, 1, 4, 4), (4, 5, 2, 3), (6, -1, 3, 5)))
add("u3", "2*@{a}*t*(@{a}*t**2+1)**@{m}", "((@{a}+1)**(@{m}+1)-1)/(@{m}+1)", CALC + r"\int_0^1@{2*a}t(@{c:a}t^2+1)^{@{m}}\,dt$.",
    r"$u=@{c:a}t^2+1$, $u'=@{2*a}t$ : $\left[\frac{(@{c:a}t^2+1)^{@{m+1}}}{@{m+1}}\right]_0^1=\frac{@{a+1}^{@{m+1}}-1}{@{m+1}}=@{val}$.",
    P("a m", (1, 4), (1, 5), (2, 3), (4, 2)), "0", "1", "t")
add("u4", "x*sqrt(x**2+@{k})", "((@{b}**2+@{k})**R(3,2)-@{k}**R(3,2))/3", CALC + r"\int_0^{@{b}}x\sqrt{x^2@{s:k}}\,dx$.",
    r"$x=\frac12u'$ avec $u=x^2@{s:k}$ : $\left[\frac13(x^2@{s:k})^{3/2}\right]_0^{@{b}}=@{val}$.",
    P("k b", (1, 2), (4, 1), (9, 4), (5, 2)), "0", "@{b}")
add("u5", "(x+@{k})*sqrt(x+@{k})", "2*@{h}**R(5,2)/5", r"Sans IPP ni changement de variable, calculer $I=\int_{@{-k}}^{@{h-k}}(x@{s:k})\sqrt{x@{s:k}}\,dx$.",
    r"$(x@{s:k})\sqrt{x@{s:k}}=(x@{s:k})^{3/2}$ : $\left[\frac25(x@{s:k})^{5/2}\right]_{@{-k}}^{@{h-k}}=\frac25\cdot@{h}^{5/2}=@{val}$.",
    P("k h", (-2, 1), (2, 4), (-3, 4), (-5, 9)), "-(@{k})", "@{h-k}")
add("u6", "(x**2+@{p})*sqrt(x**3+3*@{p}*x+@{q})", "2*((1+3*@{p}+@{q})**R(3,2)-@{q}**R(3,2))/9",
    r"Calculer directement $I=\int_0^1(x^2@{s:p})\sqrt{x^3@{s:3*p}x@{s:q}}\,dx$.",
    r"$u=x^3@{s:3*p}x@{s:q}$, $u'=3(x^2@{s:p})$ : $\left[\frac13\cdot\frac23u^{3/2}\right]_0^1=\frac29\left(@{1+3*p+q}^{3/2}-@{q}^{3/2}\right)=@{val}$.",
    P("p q", (1, 4), (2, 2), (1, 5), (4, 3)), "0", "1")
add("u7", "(x**2+@{p})/(x**3+3*@{p}*x+@{q})**@{m}", "(@{q}**(1-@{m})-(1+3*@{p}+@{q})**(1-@{m}))/(3*(@{m}-1))",
    r"Sans IPP ni changement de variable, calculer $I=\int_0^1\frac{x^2@{s:p}}{(x^3@{s:3*p}x@{s:q})^{@{m}}}\,dx$.",
    r"$u=x^3@{s:3*p}x@{s:q}$, $u'=3(x^2@{s:p})$, donc $f=\frac13u'u^{-@{m}}$ : $\left[-\frac1{@{3*(m-1)}u@{p:m-1}}\right]_0^1=@{val}$.",
    P("p q m", (1, 1, 3), (2, 1, 2), (1, 2, 2), (2, 1, 3)), "0", "1")
add("u8", "2*x/(x**2+@{k})**2", "1/R(@{k})-1/R(@{b}**2+@{k})", CALC + r"\int_0^{@{b}}\frac{2x}{(x^2@{s:k})^2}\,dx$.",
    r"$\frac{u'}{u^2}\to-\frac1u$ avec $u=x^2@{s:k}$ : $\left[-\frac1{x^2@{s:k}}\right]_0^{@{b}}=\frac1{@{k}}-\frac1{@{b**2+k}}=@{val}$.",
    P("k b", (2, 1), (4, 1), (1, 2), (1, 3)), "0", "@{b}")
add("u9", "@{k}*x/sqrt(x**2+@{q})", "@{k}*sqrt(x**2+@{q})", PRIM + r"\frac{@{c:k}x}{\sqrt{x^2@{s:q}}}$.",
    r"$u=x^2@{s:q}$, $u'=2x$ et $\frac{u'}{\sqrt u}\to2\sqrt u$ : $F(x)=@{c:k}\sqrt{x^2@{s:q}}$.", P("k q", (3, 1), (1, 9), (4, 2), (5, 7)))

add("l1", "@{k}*t*exp(-t**2)", "@{k}*(1-exp(-@{b}**2))/2", CALC + r"\int_0^{@{b}}@{k}te^{-t^2}\,dt$.",
    r"$u=-t^2$, $u'=-2t$ : $\left[@{c:-k/2}e^{-t^2}\right]_0^{@{b}}=@{c:k/2}\left(1-e^{-@{b**2}}\right)$.",
    P("k b", (2, 1), (4, 2), (6, 1), (5, 3)), "0", "@{b}", "t")
add("l2", "log(t)**@{m}/t", "R(@{p}**(@{m}+1),@{m}+1)", CALC + r"\int_1^{@{E**p}}\frac{\ln^{@{m}}t}t\,dt$.",
    r"$u=\ln t$, $u'=\frac1t$ : $\left[\frac{\ln^{@{m+1}}t}{@{m+1}}\right]_1^{@{E**p}}=@{val}$.",
    P("m p", (4, 1), (2, 2), (5, 1), (3, 2)), "1", "E**@{p}", "t")
add("l3", "(2*x+@{p})/(x**2+@{p}*x+@{q})", "log(R(1+@{p}+@{q},@{q}))", r"Calculer directement avec une primitive $I=\int_0^1\frac{2x@{s:p}}{x^2@{sc:p}x@{s:q}}\,dx$.",
    r"$u=x^2@{sc:p}x@{s:q}$, $u'=2x@{s:p}$ : $\left[\ln(x^2@{sc:p}x@{s:q})\right]_0^1=\ln@{1+p+q}-\ln@{q}=@{val}$.",
    P("p q", (1, 1), (5, 2), (4, 1), (2, 5)), "0", "1")
add("l4", "(x**2+@{p})/(x**3+3*@{p}*x+@{q})", "log(R(1+3*@{p}+@{q},@{q}))/3",
    r"Sans IPP ni changement de variable, calculer $I=\int_0^1\frac{x^2@{s:p}}{x^3@{s:3*p}x@{s:q}}\,dx$.",
    r"$u=x^3@{s:3*p}x@{s:q}$, $u'=3(x^2@{s:p})$ : $\left[\frac13\ln u\right]_0^1=\frac13\left(\ln@{1+3*p+q}-\ln@{q}\right)=@{val}$.",
    P("p q", (1, 1), (1, 4), (3, 2), (2, 3)), "0", "1")
add("l5", "tan(x)", "@{v}", CALC + r"\int_{@{lo}}^{@{hi}}\tan x\,dx$.",
    r"$\tan x=-\frac{(\cos x)'}{\cos x}$ : $\left[-\ln(\cos x)\right]_{@{lo}}^{@{hi}}=-\ln\left(@{cos(hi)}\right)+\ln\left(@{cos(lo)}\right)=@{v}$.",
    P("lo hi v", (0, pi / 3, ln(2)), (pi / 4, pi / 3, ln(2) / 2), (0, pi / 6, ln(R(4, 3)) / 2), (pi / 6, pi / 4, ln(R(3, 2)) / 2)), "@{lo}", "@{hi}")
add("l6", "(t**2+@{p})/(2*sqrt(t**3+3*@{p}*t+@{q}))", "(sqrt(1+3*@{p}+@{q})-sqrt(@{q}))/3",
    CALC + r"\int_0^1\frac{t^2@{s:p}}{2\sqrt{t^3@{s:3*p}t@{s:q}}}\,dt$.",
    r"$u=t^3@{s:3*p}t@{s:q}$, $u'=3(t^2@{s:p})$ et $\frac{u'}{2\sqrt u}\to\sqrt u$ : $\left[\frac13\sqrt u\right]_0^1=@{val}$.",
    P("p q", (1, 5), (2, 2), (4, 3), (1, 12)), "0", "1", "t")
add("l7", "atan(x)**@{m}/(1+x**2)", "@{th}**(@{m}+1)/(@{m}+1)", CALC + r"\int_0^{@{b}}\frac{\arctan@{p:m}x}{1+x^2}\,dx$.",
    r"$u=\arctan x$, $u'=\frac1{1+x^2}$ : $\left[\frac{\arctan^{@{m+1}}x}{@{m+1}}\right]_0^{@{b}}=@{val}$ car $\arctan@{b}=@{th}$.",
    P("m b th", (3, 1, pi / 4), (4, 1, pi / 4), (1, sq(3), pi / 3), (2, sq(3), pi / 3)), "0", "@{b}")
add("l8", "cos(x)/sqrt(@{k}+sin(x))", "2*(sqrt(@{k}+1)-sqrt(@{k}))", CALC + r"\int_0^{\pi/2}\frac{\cos x}{\sqrt{@{k}+\sin x}}\,dx$.",
    r"$u=@{k}+\sin x$, $u'=\cos x$ : $\left[2\sqrt{@{k}+\sin x}\right]_0^{\pi/2}=@{val}$.", P("k", (1,), (3,), (8,)), "0", "pi/2")
add("l8", "sin(x)/sqrt(@{k}+cos(x))", "2*(sqrt(@{k}+1)-sqrt(@{k}))", CALC + r"\int_0^{\pi/2}\frac{\sin x}{\sqrt{@{k}+\cos x}}\,dx$.",
    r"$u=@{k}+\cos x$, $u'=-\sin x$ : $\left[-2\sqrt{@{k}+\cos x}\right]_0^{\pi/2}=@{val}$.", P("k", (3,)), "0", "pi/2")
add("l9", "tan(x)**@{m}*(1+tan(x)**2)", "@{T}**(@{m}+1)/(@{m}+1)", CALC + r"\int_0^{@{b}}\tan@{p:m}x\,(1+\tan^2x)\,dx$.",
    r"$u=\tan x$, $u'=1+\tan^2x$ : $\left[\frac{\tan^{@{m+1}}x}{@{m+1}}\right]_0^{@{b}}=@{val}$ car $\tan@{b}=@{T}$.",
    P("m b T", (3, pi / 4, 1), (4, pi / 4, 1), (1, pi / 3, sq(3)), (3, pi / 3, sq(3))), "0", "@{b}")
add("l10", "@{k}*x/(1+x**4)", "@{k}*pi/8", CALC + r"\int_0^1\frac{@{k}x}{1+x^4}\,dx$.",
    r"$u=x^2$, $u'=2x$, $\frac{u'}{1+u^2}\to\arctan u$ : $\left[@{c:k/2}\arctan(x^2)\right]_0^1=@{val}$.", P("k", (3,), (5,), (6,)), "0", "1")
add("l10", "3*x**2/(1+x**6)", "pi/4", CALC + r"\int_0^1\frac{3x^2}{1+x^6}\,dx$.",
    r"$u=x^3$, $u'=3x^2$, $\frac{u'}{1+u^2}\to\arctan u$ : $\left[\arctan(x^3)\right]_0^1=\frac\pi4$.", [{}], "0", "1")
add("l11", "@{k}*x*cos(x**2)", "@{k}*sin(pi/@{n})/2", CALC + r"\int_0^{\sqrt{\pi/@{n}}}@{c:k}x\cos(x^2)\,dx$.",
    r"$u=x^2$, $u'=2x$ : $\left[@{c:k/2}\sin(x^2)\right]_0^{\sqrt{\pi/@{n}}}=@{c:k/2}\sin\frac\pi{@{n}}=@{val}$.",
    P("k n", (4, 2), (6, 6), (2, 3), (1, 4)), "0", "sqrt(pi/@{n})")
add("l12", "@{k}*x*sin(x**2)", "@{k}*(1-cos(pi/@{n}))/2", CALC + r"\int_0^{\sqrt{\pi/@{n}}}@{c:k}x\sin(x^2)\,dx$.",
    r"$u=x^2$, $u'=2x$ : $\left[@{c:-k/2}\cos(x^2)\right]_0^{\sqrt{\pi/@{n}}}=@{c:k/2}\left(1-\cos\frac\pi{@{n}}\right)=@{val}$.",
    P("k n", (4, 3), (2, 3), (1, 2), (6, 2)), "0", "sqrt(pi/@{n})")


def poly(a, b, v="x"):
    return _fill(r"(@{c:a}%s@{s:b})" % v if b else r"@{c:a}%s" % v, {"a": sp.Integer(a), "b": sp.Integer(b)})


def ipp_exp(eid, intro, *rows):
    add(eid, "(@{a}*x+@{b})*exp(@{k}*x)", "(@{a}+@{b})*exp(@{k})/@{k}-R(@{b})/@{k}-R(@{a})*(exp(@{k})-1)/@{k}**2",
        intro + r"$I=\int_0^1@{r:q}e^{@{c:k}x}\,dx$.",
        r"$u=@{r:u}$, $u'=@{a}$, $v'=e^{@{c:k}x}$, $v=@{c:1/k}e^{@{c:k}x}$. "
        r"$I=\left[@{c:1/k}@{r:q}e^{@{c:k}x}\right]_0^1@{sc:-a/k}\int_0^1e^{@{c:k}x}\,dx=@{val}$.",
        [{"a": a, "b": b, "k": k, "q": poly(a, b), "u": poly(a, b).strip("()")} for a, b, k in rows], "0", "1")


ipp_exp("ie1", "Par IPP, calculer ", (1, 0, 3), (1, 0, 4), (1, 0, 5), (1, 0, 6))
ipp_exp("ie2", "Par IPP, calculer ", (1, 0, -3), (1, 0, -4), (1, 0, -5), (1, 0, -6))
ipp_exp("ie3", "En intégrant par parties, calculer ", (4, 1, 2), (2, 3, 1), (6, -1, 3), (2, 1, -1))
ipp_exp("ie4", "Via une IPP dont vous énoncerez la formule générale, calculer ", (5, 2, 1), (3, -1, 3), (4, 3, 2), (1, 4, 2))
ipp_exp("ie5", "Par IPP, calculer ", (3, 2, 3), (1, -1, 3), (4, 1, -2), (5, 2, 2))


def ipp_trig(eid, intro, *rows):
    for a, b, d, num, hi, fn in rows:
        k = R(num, d)
        arg = {True: "x", False: r"(%sx)" % num}[num == 1] if d == 1 else r"\frac x{%d}" % d
        s = fn == "sin"
        add(eid, f"(@{{a}}*x+@{{b}})*{fn}(@{{k}}*x)",
            "-(@{a}*@{hi}+@{b})*cos(@{k}*@{hi})/@{k}+R(@{b})/@{k}+@{a}*sin(@{k}*@{hi})/@{k}**2" if s else
            "(@{a}*@{hi}+@{b})*sin(@{k}*@{hi})/@{k}+@{a}*(cos(@{k}*@{hi})-1)/@{k}**2",
            intro + r"$I=\int_0^{@{hi}}@{r:q}\%s@{r:arg}\,dx$." % fn,
            r"$u=@{r:u}$, $u'=@{a}$, $v'=\%s@{r:arg}$, $v=@{c:%s/k}\%s@{r:arg}$. " % (fn, "-1" if s else "1", "cos" if s else "sin")
            + r"$I=\left[@{c:%s/k}@{r:q}\%s@{r:arg}\right]_0^{@{hi}}@{sc:%s/k}\int_0^{@{hi}}\%s@{r:arg}\,dx=@{val}$." % (
                ("-1", "cos", "a", "cos") if s else ("1", "sin", "-a", "sin")),
            [{"a": a, "b": b, "k": k, "hi": hi, "q": poly(a, b), "u": poly(a, b).strip("()"), "arg": arg}], "0", "@{hi}")


ipp_trig("it1", "Par IPP, calculer ", (1, 0, 1, 1, pi / 2, "sin"), (1, 0, 1, 1, pi, "cos"), (1, 0, 1, 2, pi / 2, "sin"), (1, 0, 1, 3, pi / 3, "cos"))
ipp_trig("it2", "Par IPP, calculer ", (1, 0, 3, 1, pi, "sin"), (1, 0, 2, 1, pi, "cos"), (1, 0, 3, 1, pi / 2, "cos"), (1, 0, 4, 1, pi, "sin"))
ipp_trig("it3", "En intégrant par parties, calculer ", (3, 1, 1, 2, pi / 4, "sin"), (2, -1, 1, 2, pi / 2, "cos"),
         (1, 2, 1, 3, pi / 6, "cos"), (4, 1, 1, 2, pi / 4, "cos"))
ipp_trig("it4", "Via une IPP (posez $u$, $u'$, $v$, $v'$ et la formule), calculer ", (1, 2, 2, 1, pi, "cos"), (2, 1, 3, 1, pi, "sin"),
         (3, -1, 2, 1, pi, "sin"), (1, 3, 3, 1, pi, "sin"))


def ipp_ln(eid, *rows):
    for r, shown, v, w, B in rows:
        add(eid, "x**(@{r})*log(x)", "@{B}**(@{r}+1)*log(@{B})/(@{r}+1)-(@{B}**(@{r}+1)-1)/(@{r}+1)**2",
            r"Par IPP, calculer $I=\int_1^{@{B}}@{r:shown}\,dx$.",
            r"$u=\ln x$, $u'=\frac1x$, $v=@{r:v}$. $I=\left[@{r:v}\ln x\right]_1^{@{B}}-\int_1^{@{B}}u'v\,dx"
            r"=\left[@{r:v}\ln x-@{r:w}\right]_1^{@{B}}=@{val}$.",
            [{"r": r, "shown": shown, "v": v, "w": w, "B": B}], "1", "@{B}")


LN, XLN = (0, r"\ln x", "x", "x"), (1, r"x\ln x", r"\frac{x^2}2", r"\frac{x^2}4")
ipp_ln("il1", (*LN, 2), (*LN, 3), (*LN, E**3), (*LN, 4))
ipp_ln("il2", (3, r"x^3\ln x", r"\frac{x^4}4", r"\frac{x^4}{16}", E), (4, r"x^4\ln x", r"\frac{x^5}5", r"\frac{x^5}{25}", E), (*XLN, 2), (*XLN, E**2))
RAC = (R(-1, 2), r"\frac{\ln x}{\sqrt x}", r"2\sqrt x", r"4\sqrt x")
ipp_ln("il3", (*RAC, 4), (*RAC, E**2), (R(1, 2), r"\sqrt x\ln x", r"\frac23x\sqrt x", r"\frac49x\sqrt x", 4),
       (R(3, 2), r"x\sqrt x\ln x", r"\frac25x^2\sqrt x", r"\frac4{25}x^2\sqrt x", E))
CAR = (-2, r"\frac{\ln x}{x^2}", r"-\frac1x", r"\frac1x")
ipp_ln("il4", (*CAR, 2), (*CAR, E**2), (-4, r"\frac{\ln x}{x^4}", r"-\frac1{3x^3}", r"\frac1{9x^3}", E),
       (-3, r"\frac{\ln x}{x^3}", r"-\frac1{2x^2}", r"\frac1{4x^2}", 2))

add("dd1", "x**2*exp(@{k}*x)", "exp(@{k})*(R(1)/@{k}-R(2)/@{k}**2+R(2)/@{k}**3)-R(2)/@{k}**3", r"Par deux IPP, calculer $I=\int_0^1x^2e^{@{k}x}\,dx$.",
    r"1re IPP ($u=x^2$, $v=@{1/k}e^{@{k}x}$), 2e IPP ($u=x$). Primitive : $\left(@{c:1/k}x^2@{sc:-2/k**2}x@{s:2/k**3}\right)e^{@{k}x}$. "
    r"$I=@{val}$.", P("k", (2,), (3,), (-2,), (-3,)), "0", "1")
add("dd2", "x**2*sin(@{k}*x)", "-@{hi}**2*cos(@{k}*@{hi})/@{k}+2*@{hi}*sin(@{k}*@{hi})/@{k}**2+2*(cos(@{k}*@{hi})-1)/@{k}**3",
    r"Par deux IPP, calculer $I=\int_0^{@{hi}}x^2\sin(@{c:k}x)\,dx$.",
    r"On dérive $x^2$, puis $x$. Primitive : $@{c:-1/k}x^2\cos(@{c:k}x)@{sc:2/k**2}x\sin(@{c:k}x)@{sc:2/k**3}\cos(@{c:k}x)$. $I=@{val}$.",
    P("k hi", (1, pi / 2), (2, pi / 2)), "0", "@{hi}")
add("dd2", "x**2*cos(@{k}*x)", "@{hi}**2*sin(@{k}*@{hi})/@{k}+2*@{hi}*cos(@{k}*@{hi})/@{k}**2-2*sin(@{k}*@{hi})/@{k}**3",
    r"Par deux IPP, calculer $I=\int_0^{@{hi}}x^2\cos(@{c:k}x)\,dx$.",
    r"On dérive $x^2$, puis $x$. Primitive : $@{c:1/k}x^2\sin(@{c:k}x)@{sc:2/k**2}x\cos(@{c:k}x)@{sc:-2/k**3}\sin(@{c:k}x)$. $I=@{val}$.",
    P("k hi", (1, pi), (2, pi / 4)), "0", "@{hi}")


def exp_trig(eid, *rows):
    for k, fn, hi in rows:
        s = fn == "sin"
        prim = r"@{c:k}\sin x-\cos x" if s else r"@{c:k}\cos x+\sin x"
        add(eid, f"exp(@{{k}}*x)*{fn}(x)",
            "(exp(@{k}*@{hi})*(@{k}*sin(@{hi})-cos(@{hi}))+1)/(@{k}**2+1)" if s else
            "(exp(@{k}*@{hi})*(@{k}*cos(@{hi})+sin(@{hi}))-@{k})/(@{k}**2+1)",
            r"Calculer $I=\int_0^{@{hi}}e^{@{c:k}x}\%s x\,dx$." % fn,
            r"Deux IPP en intégrant à chaque fois $e^{@{c:k}x}$ font réapparaître $I$. On regroupe : $@{k**2+1}I=\left[e^{@{c:k}x}\left("
            + prim + r"\right)\right]_0^{@{hi}}$, donc $I=@{val}$.", [{"k": k, "hi": hi}], "0", "@{hi}")


exp_trig("dd3", (1, "sin", pi / 2), (1, "cos", pi), (-1, "sin", pi), (-1, "cos", pi / 2))
add("dd4", "(@{a}*x+@{b})/cos(x)**2", "(@{a}*@{hi}+@{b})*tan(@{hi})+@{a}*log(cos(@{hi}))", r"Par IPP, calculer $I=\int_0^{@{hi}}\frac{@{r:u}}{\cos^2x}\,dx$.",
    r"$u=@{r:u}$, $u'=@{a}$, $v=\tan x$ : $I=\left[@{r:q}\tan x\right]_0^{@{hi}}-@{c:a}\int_0^{@{hi}}\tan x\,dx$ et $\tan x\to-\ln(\cos x)$. $I=@{val}$.",
    [{"a": a, "b": b, "hi": hi, "q": poly(a, b), "u": poly(a, b).strip("()")} for a, b, hi in
     ((1, 0, pi / 3), (1, 0, pi / 6), (1, 1, pi / 4), (3, 0, pi / 4))], "0", "@{hi}")

add("ca1", "x*sqrt(x+@{k})", "2*((@{b}+@{k})**R(5,2)-@{k}**R(5,2))/5-2*@{k}*((@{b}+@{k})**R(3,2)-@{k}**R(3,2))/3",
    r"Calculer $I=\int_0^{@{b}}x\sqrt{x+@{k}}\,dx$ en posant $t=x+@{k}$.",
    r"$x=t-@{k}$, $dx=dt$, bornes $@{k}$ et $@{b+k}$ : $I=\int_{@{k}}^{@{b+k}}(t-@{k})\sqrt t\,dt=\left[\frac25t^{5/2}-@{2*k/3}t^{3/2}\right]_{@{k}}^{@{b+k}}=@{val}$.",
    P("k b", (4, 5), (2, 2), (1, 8), (3, 1)), "0", "@{b}")
add("ca2", "1/((x-@{k})**2+@{a}**2)", "@{th}/@{a}",
    r"À l'aide du changement de variable $x=@{a}t@{s:k}$, calculer $I=\int_{@{k}}^{@{k+a*T}}\frac{dx}{(x@{s:-k})^2+@{a**2}}$.",
    r"$dx=@{a}\,dt$, $(x@{s:-k})^2+@{a**2}=@{a**2}(t^2+1)$, bornes $0$ et $@{T}$ : $I=\frac1{@{a}}\int_0^{@{T}}\frac{dt}{1+t^2}=\frac1{@{a}}\arctan@{T}=@{val}$.",
    P("k a T th", (2, 3, 1, pi / 4), (3, 5, 1, pi / 4), (-2, 4, sq(3), pi / 3), (4, 2, 1, pi / 4)), "@{k}", "@{k+a*T}")
add("ca3", "x**2/(x+@{k})**2", "@{b}+@{k}-R(@{k}**2,@{b}+@{k})-2*@{k}*log(R(@{b}+@{k},@{k}))",
    r"Calculer $I=\int_0^{@{b}}\frac{x^2}{(x+@{k})^2}\,dx$ en posant $t=x+@{k}$.",
    r"$x=t-@{k}$ : $\frac{(t-@{k})^2}{t^2}=1-\frac{@{2*k}}t+\frac{@{k**2}}{t^2}$. $I=\left[t-@{2*k}\ln t-\frac{@{k**2}}t\right]_{@{k}}^{@{b+k}}=@{val}$.",
    P("k b", (2, 1), (1, 2), (3, 3), (2, 2)), "0", "@{b}")

add("cr1", "1/(x**2+@{a}**2)", "pi/(4*@{a})", r"Calculer $I=\int_0^{@{a}}\frac{dx}{x^2+@{a**2}}$ en posant $t=\frac x{@{a}}$.",
    r"$dx=@{a}\,dt$, $x^2+@{a**2}=@{a**2}(t^2+1)$, bornes $0$ et $1$ : $I=\frac1{@{a}}\arctan1=@{val}$.", P("a", (4,), (5,), (6,), (7,)), "0", "@{a}")
add("cr2", "1/(x**2+@{n})", "@{th}/sqrt(@{n})", r"Calculer $I=\int_0^{@{b}}\frac{dx}{x^2+@{n}}$ en posant $t=\frac x{\sqrt{@{n}}}$.",
    r"$dx=\sqrt{@{n}}\,dt$, $x^2+@{n}=@{n}(t^2+1)$, borne haute $t=@{b/sqrt(n)}$ : $I=\frac1{\sqrt{@{n}}}\arctan@{b/sqrt(n)}=@{val}$.",
    P("n b th", (5, sq(5), pi / 4), (6, sq(6), pi / 4), (3, 3, pi / 3), (7, sq(7), pi / 4)), "0", "@{b}")
add("cr3", "1/(@{a}**2+x**2)", "@{th}/@{a}", r"Calculer $I=\int_0^{@{b}}\frac{dx}{@{a**2}+x^2}$ en posant $t=\frac x{@{a}}$.",
    r"$dx=@{a}\,dt$, $@{a**2}+x^2=@{a**2}(1+t^2)$, borne haute $t=@{b/a}$ : $I=\frac1{@{a}}\arctan@{b/a}=@{val}$.",
    P("a b th", (3, 3 * sq(3), pi / 3), (5, 5 * sq(3), pi / 3), (3, sq(3), pi / 6), (6, 2 * sq(3), pi / 6)), "0", "@{b}")
add("cr4", "@{k}/(exp(-t)+exp(t))", "@{v}", r"Calculer $I=\int_{@{r:lo}}^{@{r:hi}}\frac{@{r:num}}{e^{-t}+e^t}$ en posant $x=e^t$.",
    r"$dt=\frac{dx}x$ et $\frac1{e^{-t}+e^t}=\frac x{1+x^2}$, donc $I=@{c:k}\left[\arctan x\right]_{@{l}}^{@{h}}=@{v}$.",
    P("k lo hi num l h v A B", (1, r"-\ln\sqrt3", "0", "dt", 1 / sq(3), 1, pi / 12, -ln(3) / 2, 0), (3, "0", r"\ln\sqrt3", r"3\,dt", 1, sq(3), pi / 4, 0, ln(3) / 2),
      (6, r"-\ln\sqrt3", r"\ln\sqrt3", r"6\,dt", 1 / sq(3), sq(3), pi, -ln(3) / 2, ln(3) / 2), (2, r"-\ln\sqrt3", "0", r"2\,dt", 1 / sq(3), 1, pi / 6, -ln(3) / 2, 0)),
    "@{A}", "@{B}", "t")

add("cs1", "exp(sqrt(x))", "2*((@{h}-1)*exp(@{h})-(@{l}-1)*exp(@{l}))", r"Calculer $I=\int_{@{l**2}}^{@{h**2}}e^{\sqrt x}\,dx$ en posant $t=\sqrt x$.",
    r"$x=t^2$, $dx=2t\,dt$ : $I=\int_{@{l}}^{@{h}}2te^t\,dt$, puis IPP : $\left[2(t-1)e^t\right]_{@{l}}^{@{h}}=@{val}$.",
    P("l h", (0, 3), (0, 4), (1, 2), (1, 3)), "@{l**2}", "@{h**2}")
add("cs2", "log(x)/sqrt(x)", "(2*@{p}-4)*exp(R(@{p},2))+4", r"Calculer $I=\int_1^{@{E**p}}\frac{\ln x}{\sqrt x}\,dx$ en posant $t=\ln x$.",
    r"$x=e^t$, $dx=e^t\,dt$ : $I=\int_0^{@{p}}te^{t/2}\,dt$, puis IPP : $\left[(2t-4)e^{t/2}\right]_0^{@{p}}=@{val}$.", P("p", (3,), (4,)), "1", "E**@{p}")
add("cs2", "log(x)/x**2", "1-(@{p}+1)*exp(-@{p})", r"Calculer $I=\int_1^{@{E**p}}\frac{\ln x}{x^2}\,dx$ en posant $t=\ln x$.",
    r"$x=e^t$, $dx=e^t\,dt$ : $I=\int_0^{@{p}}te^{-t}\,dt$, puis IPP : $\left[-(t+1)e^{-t}\right]_0^{@{p}}=@{val}$.", P("p", (1,), (2,)), "1", "E**@{p}")
add("cs3", "1/((x+@{k}+@{a}**2)*sqrt(x+@{k}))", "2*(@{H}-@{L})/@{a}", r"Calculer $I=\int_{@{(a*l)**2-k}}^{@{(a*h)**2-k}}\frac{dx}{@{r:d}\sqrt{@{r:u}}}$ en posant $t=\sqrt{@{r:u}}$.",
    r"$x=t^2@{s:-k}$, $dx=2t\,dt$, bornes $@{a*l}$ et $@{a*h}$ : $I=\int_{@{a*l}}^{@{a*h}}\frac{2\,dt}{t^2+@{a**2}}=@{c:2/a}\left[\arctan@{r:q}\right]_{@{a*l}}^{@{a*h}}=@{val}$.",
    P("k a l h L H d u q", (1, 1, 1 / sq(3), sq(3), pi / 6, pi / 3, "(x+2)", "x+1", " t"), (0, 2, 1, sq(3), pi / 4, pi / 3, "(x+4)", "x", r"\frac t2"),
      (2, 3, 1 / sq(3), sq(3), pi / 6, pi / 3, "(x+11)", "x+2", r"\frac t3"), (-1, 1, 1 / sq(3), 1, pi / 6, pi / 4, "x", "x-1", " t")),
    "@{(a*l)**2-k}", "@{(a*h)**2-k}")
add("cs4", "@{k}/(sin(t)*cos(t))", "@{k}*log(@{h}/@{l})", r"Calculer $I=\int_{@{A}}^{@{B}}\frac{@{r:num}}{\sin t\cos t}$ en posant $x=\tan t$.",
    r"$dx=(1+\tan^2t)\,dt$ et $\frac1{\sin t\cos t}=\frac{1+\tan^2t}{\tan t}$ : $I=@{c:k}\left[\ln x\right]_{@{l}}^{@{h}}=@{v}$.",
    P("k num A B l h v", (1, "dt", pi / 6, pi / 4, 1 / sq(3), 1, ln(3) / 2), (2, r"2\,dt", pi / 6, pi / 4, 1 / sq(3), 1, ln(3)),
      (3, r"3\,dt", pi / 6, pi / 3, 1 / sq(3), sq(3), 3 * ln(3)), (4, r"4\,dt", pi / 4, pi / 3, 1, sq(3), 2 * ln(3))), "@{A}", "@{B}", "t")

add("h1", "atan(@{k}*x)", "@{b}*@{th}-log(1+(@{k}*@{b})**2)/(2*@{k})", r"Calculer $I=\int_0^{@{b}}\arctan(@{c:k}x)\,dx$.",
    r"IPP avec $u=\arctan(@{c:k}x)$, $v'=1$ : $I=\left[x\arctan(@{c:k}x)\right]_0^{@{b}}-\int_0^{@{b}}\frac{@{c:k}x}{1+@{c:k**2}x^2}\,dx"
    r"=\left[x\arctan(@{c:k}x)-@{1/(2*k)}\ln(1+@{c:k**2}x^2)\right]_0^{@{b}}=@{val}$.",
    P("k b th", (1, sq(3), pi / 3), (2, R(1, 2), pi / 4), (1, 1 / sq(3), pi / 6), (3, R(1, 3), pi / 4)), "0", "@{b}")
add("h2", "log(x)**2", "@{b}*(log(@{b})**2-2*log(@{b})+2)-2", r"Calculer $I=\int_1^{@{b}}(\ln x)^2\,dx$.",
    r"Deux IPP avec $v'=1$ : $I=\left[x\left(\ln^2x-2\ln x+2\right)\right]_1^{@{b}}=@{val}$.", P("b", (2,), (3,), (E**3,)), "1", "@{b}")
add("h2", "x*log(x)**2", "(E**2-1)/4", r"Calculer $I=\int_1^ex(\ln x)^2\,dx$.",
    r"IPP : $I=\left[\frac{x^2}2\ln^2x\right]_1^e-\int_1^ex\ln x\,dx=\frac{e^2}2-\frac{e^2+1}4=\frac{e^2-1}4$.", [{}], "1", "E")
add("h3", "1/(x**2+2*@{k}*x+@{k}**2+@{a}**2)", "@{th}/@{a}",
    r"Calculer $I=\int_{@{-k}}^{@{a*T-k}}\frac{dx}{x^2@{s:2*k}x@{s:k**2+a**2}}$ (aucun changement de variable n'est donné).",
    r"Forme canonique : $(x@{s:k})^2+@{a**2}$. On pose $x=@{c:a}t@{s:-k}$, bornes $0$ et $@{T}$ : $I=@{c:1/a}\arctan@{T}=@{val}$.",
    P("k a T th", (3, 1, 1, pi / 4), (1, 2, 1, pi / 4), (2, 3, 1, pi / 4), (-1, 2, sq(3), pi / 3)), "-(@{k})", "@{a*T-k}")
exp_trig("h4", (3, "cos", pi / 2), (2, "sin", pi / 2), (3, "sin", pi), (-2, "cos", pi / 2))
add("h5", "x/sqrt(x+@{k})", "2*(sqrt(@{b}+@{k})**3-sqrt(@{k})**3)/3-2*@{k}*(sqrt(@{b}+@{k})-sqrt(@{k}))",
    r"Calculer $I=\int_0^{@{b}}\frac x{\sqrt{x+@{k}}}\,dx$ en posant $t=\sqrt{x+@{k}}$.",
    r"$x=t^2-@{k}$, $dx=2t\,dt$ : $I=2\int_{@{sqrt(k)}}^{@{sqrt(b+k)}}(t^2-@{k})\,dt=2\left[\frac{t^3}3-@{c:k}t\right]_{@{sqrt(k)}}^{@{sqrt(b+k)}}=@{val}$.",
    P("k b", (9, 7), (1, 8), (4, 12), (9, 16)), "0", "@{b}")
add("h6", "sqrt(exp(x)-1)", "2*(@{h}-@{l})-2*(@{H}-@{L})", r"Calculer $I=\int_{@{log(1+l**2)}}^{@{log(1+h**2)}}\sqrt{e^x-1}\,dx$ (changement de variable à trouver).",
    r"$t=\sqrt{e^x-1}$, $dx=\frac{2t}{1+t^2}\,dt$ : $I=\int_{@{l}}^{@{h}}\frac{2t^2}{1+t^2}\,dt=2\left[t-\arctan t\right]_{@{l}}^{@{h}}=@{val}$.",
    P("l h L H", (1, sq(3), pi / 4, pi / 3), (0, 1 / sq(3), 0, pi / 6), (1 / sq(3), 1, pi / 6, pi / 4), (1 / sq(3), sq(3), pi / 6, pi / 3)),
    "log(1+@{l}**2)", "log(1+@{h}**2)")

add("x5a", "@{a}*exp(sqrt(x))/sqrt(x)", "2*@{a}*exp(sqrt(x))", PLUS + r"\frac{@{a}e^{\sqrt x}}{\sqrt x}$.", r"$u=\sqrt x$, $u'=\frac1{2\sqrt x}$ : $F=@{2*a}e^{\sqrt x}$.",
    P("a", (3,), (2,), (5,), (4,)))
add("x5b", "x**(@{n}-1)/(x**@{n}+@{b})", "log(x**@{n}+@{b})/@{n}", PRIM + r"\frac{x^{@{n-1}}}{x^{@{n}}+@{b}}$.",
    r"$\frac1{@{n}}\cdot\frac{u'}u$ : $F=\frac1{@{n}}\ln(x^{@{n}}+@{b})$.", P("n b", (4, 1), (4, 3), (8, 1), (6, 5)))
add("x5c", "log(@{a})", "x*log(@{a})", PRIM + r"\ln@{a}$.", r"C'est une constante : $F=x\ln@{a}$.", P("a", (3,), (5,), (7,), (6,)))


def multi(exo):
    labels = exo.get("labels") or [f"{i}." for i in range(1, len(exo["parts"]) + 1)]
    out = []
    for i in range(4):
        parts = [EXTRA[p][i] for p in exo["parts"]]
        if exo["id"] == "x5":
            first = [re.search(r"f\(x\)=(.+?)\$\.$", v["enonce"])[1] for v in parts[:-2]]
            lines = ["Donner une primitive de : " + ", ".join(f"${f}$" for f in first) + "."] + [v["enonce"] for v in parts[-2:]]
        else:
            lines = [v["enonce"] for v in parts]
        lines = [s.replace("$I=", "$%s=" % "IJK"[j]) for j, s in enumerate(lines)]
        sols = [v["sol"] if re.match(r"1\.\w", lab) else re.sub(r"(?<![A-Za-z\\])I(?![A-Za-z])", "IJK"[min(j, 2)] if len(parts) <= 3 else "J" if j == len(parts) - 2 else "K" if j == len(parts) - 1 else "I", v["sol"])
                for j, (lab, v) in enumerate(zip(labels, parts))]
        out.append({"enonce": "\n".join(f"{j}. {s}" for j, s in enumerate(lines, 1)),
                    "sol": "\n\n".join(f"**{lab}** {s}" for lab, s in zip(labels, sols))})
    return out
