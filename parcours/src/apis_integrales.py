"""Level path: S1 maths, ECUE APIS, primitives / integrals / IPP / change of variable.

Source of truth for the content. `build.py` verifies every answer with sympy and
writes `parcours/apis_integrales.json`, which the web app reads.

Calibration: the top levels are the real exam exercises (Epidocs Past-Exams,
S1 B1/B2 2020-2024) and the last level is ~20 % above them.
Strings are Markdown with KaTeX ($...$ inline, $$...$$ display).
"""

SUBJECT = {
    "id": "maths-s1-apis-integrales",
    "ordre": 130,
    "matiere": "maths",
    "semestre": "S1",
    "ecue": "APIS",
    "titre": "Primitives et intégrales",
    "chapitres_moodle": [
        "12_Cours 3 - Primitives et intégrales - ECUE APIS",
        "13_Primitive et intégrale d'une fonction - révisions",
        "14_Intégration par parties et changement de variable",
    ],
    "td": "S12026_TD3_Primitives_Intégrales",
    "examens": ["Test à distance 16 nov. 2026", "Test à distance 7 déc. 2026", "Examen B2 S1"],
}

# Notion cards: readable in 10 seconds. `formule` is the card, `cours` the long version.
NOTIONS = [
    {"id": "derivee-composee", "titre": "Dérivée d'une composée",
     "formule": r"$(f\circ u)' = u'\times f'(u)$ · $(e^u)'=u'e^u$ · $(\ln u)'=\frac{u'}u$ · $(u^n)'=nu'u^{n-1}$ · $(\sqrt u)'=\frac{u'}{2\sqrt u}$ · $(\sin u)'=u'\cos u$ · $(\cos u)'=-u'\sin u$ · $(\arctan u)'=\frac{u'}{1+u^2}$",
     "exemple": r"$\big(\sin(e^{3x})\big)' = 3e^{3x}\cos(e^{3x})$",
     "cours": r"On dérive la fonction extérieure, évaluée en $u(x)$, puis on multiplie par $u'(x)$. Cas fréquents : $(e^u)'=u'e^u$, $(\ln u)'=\frac{u'}{u}$, $(\sqrt u)'=\frac{u'}{2\sqrt u}$, $(u^n)'=nu'u^{n-1}$, $(\arctan u)'=\frac{u'}{1+u^2}$. Pour intégrer, il faut savoir dériver : une primitive se vérifie toujours en la dérivant."},
    {"id": "prim-usuelles", "titre": "Primitives usuelles",
     "formule": r"$x^n \to \frac{x^{n+1}}{n+1}$ ($n\ne-1$) · $\frac1x \to \ln|x|$ · $\frac1{x^2}\to-\frac1x$ · $\frac1{\sqrt x}\to2\sqrt x$ · $e^x \to e^x$ · $\cos \to \sin$ · $\sin \to -\cos$",
     "exemple": r"$\frac1{x^2}=x^{-2} \to -\frac1x$ ; $\sqrt x = x^{1/2} \to \frac23 x^{3/2}$",
     "cours": r"Tableau à connaître par cœur : $a \to ax$ ; $x^\alpha \to \frac{x^{\alpha+1}}{\alpha+1}$ ($\alpha\ne-1$) ; $\frac1{\sqrt x}\to 2\sqrt x$ ; $\frac1{x^2}\to-\frac1x$ ; $\frac1x\to\ln|x|$ ; $e^x\to e^x$ ; $\cos x\to\sin x$ ; $\sin x\to-\cos x$ ; $1+\tan^2x=\frac1{\cos^2x}\to\tan x$ ; $\frac1{1+x^2}\to\arctan x$. Réécrire racines et inverses en puissances avant d'intégrer."},
    {"id": "prim-trigo-arctan", "titre": "Tangente et arctangente",
     "formule": r"$\frac1{\cos^2 x}=1+\tan^2 x \to \tan x$ · $\frac1{1+x^2}\to\arctan x$",
     "exemple": r"$\int_0^1\frac{dx}{1+x^2}=\arctan 1=\frac\pi4$",
     "cours": r"Valeurs à connaître : $\arctan 0=0$, $\arctan\frac1{\sqrt3}=\frac\pi6$, $\arctan 1=\frac\pi4$, $\arctan\sqrt3=\frac\pi3$. Et $\tan x=\frac{\sin x}{\cos x}=-\frac{(\cos x)'}{\cos x}$ donc une primitive de $\tan$ est $-\ln|\cos x|$."},
    {"id": "prim-affine", "titre": "Primitive de f(ax+b)",
     "formule": r"$f(ax+b) \to \frac1a F(ax+b)$ ($a\ne0$) · $e^{ax}\to\frac1ae^{ax}$ · $\cos(ax)\to\frac1a\sin(ax)$ · $\sin(ax)\to-\frac1a\cos(ax)$ · $\frac1{ax+b}\to\frac1a\ln|ax+b|$",
     "exemple": r"$e^{6x-7}\to\frac16e^{6x-7}$ ; $\cos\frac x2 \to 2\sin\frac x2$",
     "cours": r"Si $F$ est une primitive de $f$, alors $\frac1aF(ax+b)$ est une primitive de $f(ax+b)$ ($a\ne0$). On divise par le coefficient de $x$, on ne multiplie pas. Vérification : dériver $\frac1aF(ax+b)$ redonne $a\cdot\frac1a f(ax+b)$."},
    {"id": "prim-u-puissance", "titre": "Forme u' × uⁿ",
     "formule": r"$u'u^\alpha \to \frac{u^{\alpha+1}}{\alpha+1}$ ($\alpha\ne-1$) · $\frac{u'}{\sqrt u}\to 2\sqrt u$ · $\frac{u'}{u^2}\to-\frac1u$",
     "exemple": r"$4t(2t^2+1)^4 \to \frac{(2t^2+1)^5}5$",
     "cours": r"Repérer $u$ (le bloc élevé à une puissance ou sous la racine), calculer $u'$, puis ajuster la constante : si on a $(x^2+1)$ devant et $u'=3x^2+3$, on écrit $(x^2+1)=\frac13u'$. Une racine est une puissance $\frac12$, un inverse une puissance $-1$."},
    {"id": "prim-u-ln-exp", "titre": "Formes u'/u, u'eᵘ, u'/(1+u²)",
     "formule": r"$\frac{u'}u\to\ln|u|$ · $u'e^u\to e^u$ · $\frac{u'}{1+u^2}\to\arctan u$ · $u'\cos u\to\sin u$ · $u'\sin u\to-\cos u$ · $\frac{u'}{\cos^2u}\to\tan u$",
     "exemple": r"$\frac{2x+2}{2x^2+4x+1}=\frac12\cdot\frac{u'}{u} \to \frac12\ln|2x^2+4x+1|$",
     "cours": r"Une fraction dont le numérateur ressemble à la dérivée du dénominateur donne un $\ln$. Une exponentielle multipliée par la dérivée de ce qui est en exposant donne l'exponentielle. Même idée en trigonométrie : $u'\cos u\to\sin u$ et $u'\sin u\to-\cos u$. Toujours ajuster la constante multiplicative."},
    {"id": "integrale-bornes", "titre": "Calcul d'une intégrale",
     "formule": r"$\int_a^b f(x)\,dx = \big[F(x)\big]_a^b = F(b)-F(a)$",
     "exemple": r"$\int_0^1 2x\,dx=[x^2]_0^1=1$",
     "cours": r"On trouve une primitive $F$, on l'évalue en $b$ puis en $a$, on soustrait. Écrire le crochet avant de remplacer : cela évite les erreurs de signe. Valeurs utiles : $\ln 1=0$, $\ln e=1$, $e^0=1$, $\cos\frac\pi4=\sin\frac\pi4=\frac{\sqrt2}2$, $\cos\frac\pi3=\frac12$, $\sin\frac\pi3=\frac{\sqrt3}2$."},
    {"id": "ipp", "titre": "Intégration par parties",
     "formule": r"$\int_a^b u\,v' = \big[uv\big]_a^b - \int_a^b u'\,v$",
     "exemple": r"$\int_0^1 xe^x\,dx=[xe^x]_0^1-\int_0^1e^x\,dx=e-(e-1)=1$",
     "cours": r"Hypothèse : $u$ et $v$ de classe $C^1$ sur $[a,b]$. À l'examen, on pose clairement $u$, $u'$, $v'$, $v$ et on écrit la formule. On dérive le facteur qui se simplifie (polynôme, $\ln$) et on intègre l'autre ($e^{kx}$, $\sin$, $\cos$, $x^n$)."},
    {"id": "ipp-choix", "titre": "IPP : qui dériver ?",
     "formule": r"Dériver : $\ln$, puis polynôme. Intégrer : $e^{kx}$, $\sin$, $\cos$.",
     "exemple": r"$\int\ln x\,dx$ : $u=\ln x$, $v'=1$, donc $v=x$",
     "cours": r"Règle pratique : on dérive ce qui devient plus simple. Le $\ln$ se dérive toujours (sa primitive n'est pas usuelle) ; s'il est seul, on pose $v'=1$. Un polynôme de degré 2 demande deux IPP. Pour $e^x\sin x$, deux IPP font réapparaître l'intégrale de départ : on résout une équation."},
    {"id": "cv", "titre": "Changement de variable",
     "formule": r"$x=\varphi(t)$ : $dx=\varphi'(t)\,dt$ et on change les bornes · $\int_{\varphi(a)}^{\varphi(b)}f(x)\,dx=\int_a^bf(\varphi(t))\,\varphi'(t)\,dt$",
     "exemple": r"$x=2t+1$ : $dx=2\,dt$ ; $x=1\Rightarrow t=0$",
     "cours": r"Trois choses à remplacer : la fonction (écrite en $t$), $dx$ (par $\varphi'(t)\,dt$), les bornes (on résout $\varphi(t)=a$ et $\varphi(t)=b$). Si on pose $t=\psi(x)$, on exprime $x$ en fonction de $t$ ou on calcule $dt=\psi'(x)\,dx$. On ne revient jamais à $x$ quand les bornes ont été changées."},
    {"id": "cv-arctan", "titre": "1/(x²+a²) et arctan",
     "formule": r"$\int\frac{dx}{x^2+a^2}=\frac1a\arctan\frac xa$",
     "exemple": r"$\int_0^{\sqrt3}\frac{dx}{3+x^2}=\frac1{\sqrt3}\arctan 1=\frac{\pi}{4\sqrt3}$",
     "cours": r"On pose $t=\frac xa$ : $x^2+a^2=a^2(1+t^2)$ et $dx=a\,dt$, d'où $\frac1a\int\frac{dt}{1+t^2}$. Pour $(x-c)^2+a^2$, on pose $x=at+c$. Pour $x^2+2x+2$, on met d'abord sous forme canonique : $(x+1)^2+1$."},
]

# kind: derivative (ans = f'), primitive (ans = F, checked by F' == f),
#       integral (ans = value), multi (parts, each one of the kinds above).
# var defaults to x. a/b are bounds for integrals.
LEVELS = [
    {"n": 1, "titre": "Dériver une composée", "notions": ["derivee-composee"], "exos": [
        {"id": "d1", "kind": "derivative", "f": "exp(x**2+1)", "ans": "2*x*exp(x**2+1)",
         "enonce": r"Dériver $f(x)=e^{x^2+1}$.",
         "sol": r"$u=x^2+1$, $u'=2x$, $(e^u)'=u'e^u$ donc $f'(x)=2x\,e^{x^2+1}$."},
        {"id": "d2", "kind": "derivative", "f": "log(x**2+1)", "ans": "2*x/(x**2+1)",
         "enonce": r"Dériver $f(x)=\ln(x^2+1)$.",
         "sol": r"$(\ln u)'=\frac{u'}u$ donc $f'(x)=\frac{2x}{x^2+1}$."},
        {"id": "d3", "kind": "derivative", "f": "(3*x**2+1)**5", "ans": "30*x*(3*x**2+1)**4",
         "enonce": r"Dériver $f(x)=(3x^2+1)^5$.",
         "sol": r"$(u^5)'=5u'u^4$ avec $u'=6x$ : $f'(x)=30x(3x^2+1)^4$."},
        {"id": "d4", "kind": "derivative", "f": "atan(2*x)", "ans": "2/(1+4*x**2)",
         "enonce": r"Dériver $f(x)=\arctan(2x)$.",
         "sol": r"$(\arctan u)'=\frac{u'}{1+u^2}$ : $f'(x)=\frac{2}{1+4x^2}$."},
        {"id": "d5", "kind": "derivative", "f": "sin(exp(3*x)+2)", "ans": "3*exp(3*x)*cos(exp(3*x)+2)",
         "src": "Contrôle 1 S1, nov. 2020, ex. 3.1",
         "enonce": r"Sans vous préoccuper du domaine, dériver $f(x)=\sin(e^{3x}+2)$.",
         "sol": r"$u=e^{3x}+2$, $u'=3e^{3x}$ : $f'(x)=3e^{3x}\cos(e^{3x}+2)$."},
        {"id": "d6", "kind": "derivative", "f": "sqrt(x**3+3*x+1)", "ans": "(3*x**2+3)/(2*sqrt(x**3+3*x+1))",
         "enonce": r"Dériver $f(x)=\sqrt{x^3+3x+1}$.",
         "sol": r"$(\sqrt u)'=\frac{u'}{2\sqrt u}$ : $f'(x)=\frac{3x^2+3}{2\sqrt{x^3+3x+1}}$."},
        {"id": "d7", "kind": "derivative", "f": "sin(x**2+3)**3", "ans": "6*x*sin(x**2+3)**2*cos(x**2+3)",
         "src": "TD3 ex. 1.1 a",
         "enonce": r"Dériver $f(x)=\sin^3(x^2+3)$.",
         "sol": r"Trois étages : $(u^3)'=3u'u^2$ avec $u=\sin(x^2+3)$, $u'=2x\cos(x^2+3)$. Donc $f'(x)=6x\sin^2(x^2+3)\cos(x^2+3)$."},
        {"id": "d8", "kind": "derivative", "f": "cos(x**3)", "ans": "-3*x**2*sin(x**3)",
         "enonce": r"Dériver $f(x)=\cos(x^3)$.",
         "sol": r"$(\cos u)'=-u'\sin u$ avec $u'=3x^2$ : $f'(x)=-3x^2\sin(x^3)$."},
        {"id": "d9", "kind": "derivative", "f": "1/(x**2+3)", "ans": "-2*x/(x**2+3)**2",
         "enonce": r"Dériver $f(x)=\frac1{x^2+3}$.",
         "sol": r"$\left(\frac1u\right)'=-\frac{u'}{u^2}$ : $f'(x)=-\frac{2x}{(x^2+3)^2}$."},
        {"id": "d10", "kind": "derivative", "f": "tan(x**2)", "ans": "2*x*(1+tan(x**2)**2)",
         "enonce": r"Dériver $f(x)=\tan(x^2)$.",
         "sol": r"$(\tan u)'=u'(1+\tan^2u)=\frac{u'}{\cos^2u}$ : $f'(x)=2x\big(1+\tan^2(x^2)\big)$."},
    ]},
    {"n": 2, "titre": "Primitives usuelles", "notions": ["prim-usuelles", "prim-trigo-arctan"], "exos": [
        {"id": "p1", "kind": "primitive", "f": "x**4+2*x", "ans": "x**5/5+x**2",
         "src": "Examen B2-ASI janv. 2024, ex. 1.1",
         "enonce": r"Donner une primitive de $f(x)=x^4+2x$.",
         "sol": r"$F(x)=\frac{x^5}5+x^2$."},
        {"id": "p2", "kind": "primitive", "f": "1/x**2", "ans": "-1/x",
         "src": "Examen B2-ASI janv. 2024, ex. 1.1",
         "enonce": r"Donner une primitive de $f(x)=\frac1{x^2}$.",
         "sol": r"$x^{-2}\to\frac{x^{-1}}{-1}$ : $F(x)=-\frac1x$."},
        {"id": "p3", "kind": "primitive", "f": "sqrt(x)", "ans": "2*x**(Rational(3,2))/3",
         "src": "Examen B2-ASI janv. 2024, ex. 1.1",
         "enonce": r"Donner une primitive de $f(x)=\sqrt x$.",
         "sol": r"$x^{1/2}\to\frac{x^{3/2}}{3/2}$ : $F(x)=\frac23x\sqrt x$."},
        {"id": "p4", "kind": "primitive", "f": "1+tan(x)**2", "ans": "tan(x)",
         "src": "Examen B2-ASI janv. 2024, ex. 1.1",
         "enonce": r"Donner une primitive de $f(x)=1+\tan^2(x)$.",
         "sol": r"$1+\tan^2=\tan'$ : $F(x)=\tan x$."},
        {"id": "p5", "kind": "primitive", "f": "3/x-5*x+6*x**4", "ans": "3*log(x)-5*x**2/2+6*x**5/5",
         "src": "TD3 ex. 1.2 application",
         "enonce": r"Donner une primitive sur $\mathbb R^{+*}$ de $g(x)=\frac3x-5x+6x^4$.",
         "sol": r"$G(x)=3\ln x-\frac52x^2+\frac65x^5$."},
        {"id": "p6", "kind": "primitive", "f": "x*sqrt(x)", "ans": "2*x**Rational(5,2)/5",
         "src": "TD3 ex. 1.2 application",
         "enonce": r"Donner une primitive sur $\mathbb R^+$ de $f(x)=x\sqrt x$.",
         "sol": r"$x\sqrt x=x^{3/2}\to\frac{x^{5/2}}{5/2}$ : $F(x)=\frac25x^2\sqrt x$."},
        {"id": "p7", "kind": "primitive", "f": "-3*sin(x)+2*exp(x)", "ans": "3*cos(x)+2*exp(x)",
         "src": "TD3 ex. 1.2 application",
         "enonce": r"Donner une primitive de $h(x)=-3\sin x+2e^x$.",
         "sol": r"$\sin\to-\cos$ : $H(x)=3\cos x+2e^x$."},
        {"id": "p8", "kind": "primitive", "f": "cos(x)", "ans": "sin(x)",
         "enonce": r"Donner une primitive de $f(x)=\cos x$.",
         "sol": r"$\sin'=\cos$ : $F(x)=\sin x$."},
        {"id": "p9", "kind": "primitive", "f": "sin(x)", "ans": "-cos(x)",
         "enonce": r"Donner une primitive de $f(x)=\sin x$.",
         "sol": r"$(-\cos)'=\sin$ : $F(x)=-\cos x$. Le signe moins va sur la primitive du sinus."},
        {"id": "p10", "kind": "primitive", "f": "5*exp(x)", "ans": "5*exp(x)",
         "enonce": r"Donner une primitive de $f(x)=5e^x$.",
         "sol": r"$e^x\to e^x$ : $F(x)=5e^x$."},
        {"id": "p11", "kind": "primitive", "f": "2/x", "ans": "2*log(x)",
         "enonce": r"Donner une primitive sur $\mathbb R^{+*}$ de $f(x)=\frac2x$.",
         "sol": r"$\frac1x\to\ln|x|$ : $F(x)=2\ln x$."},
        {"id": "p12", "kind": "primitive", "f": "1/sqrt(x)", "ans": "2*sqrt(x)",
         "enonce": r"Donner une primitive sur $\mathbb R^{+*}$ de $f(x)=\frac1{\sqrt x}$.",
         "sol": r"$x^{-1/2}\to\frac{x^{1/2}}{1/2}$ : $F(x)=2\sqrt x$."},
        {"id": "p13", "kind": "primitive", "f": "1/(1+x**2)", "ans": "atan(x)",
         "enonce": r"Donner une primitive de $f(x)=\frac1{1+x^2}$.",
         "sol": r"$\arctan'=\frac1{1+x^2}$ : $F(x)=\arctan x$."},
        {"id": "p14", "kind": "primitive", "f": "3/cos(x)**2", "ans": "3*tan(x)",
         "enonce": r"Donner une primitive sur $\left]-\frac\pi2,\frac\pi2\right[$ de $f(x)=\frac3{\cos^2x}$.",
         "sol": r"$\frac1{\cos^2}=\tan'$ : $F(x)=3\tan x$."},
    ]},
    {"n": 3, "titre": "Primitive de f(ax+b)", "notions": ["prim-affine"], "exos": [
        {"id": "a1", "kind": "primitive", "f": "sin(2*x)", "ans": "-cos(2*x)/2", "src": "TD3 ex. 1.2.3 a",
         "enonce": r"Donner une primitive de $f(x)=\sin(2x)$.",
         "sol": r"$F(x)=-\frac12\cos(2x)$."},
        {"id": "a2", "kind": "primitive", "f": "cos(x/2)", "ans": "2*sin(x/2)", "src": "TD3 ex. 1.2.3 a",
         "enonce": r"Donner une primitive de $g(x)=\cos\left(\frac x2\right)$.",
         "sol": r"$a=\frac12$, on divise par $a$ : $G(x)=2\sin\frac x2$."},
        {"id": "a3", "kind": "primitive", "f": "exp(6*x-7)", "ans": "exp(6*x-7)/6", "src": "TD3 ex. 1.2.3 a",
         "enonce": r"Donner une primitive de $h(x)=e^{6x-7}$.",
         "sol": r"$H(x)=\frac16e^{6x-7}$."},
        {"id": "a4", "kind": "primitive", "f": "exp(-3*x)", "ans": "-exp(-3*x)/3",
         "enonce": r"Donner une primitive de $f(x)=e^{-3x}$.",
         "sol": r"$F(x)=-\frac13e^{-3x}$."},
        {"id": "a5", "kind": "primitive", "f": "(3*x-1)**4", "ans": "(3*x-1)**5/15",
         "enonce": r"Donner une primitive de $f(x)=(3x-1)^4$.",
         "sol": r"$\frac13\cdot\frac{(3x-1)^5}5$ : $F(x)=\frac{(3x-1)^5}{15}$."},
        {"id": "a6", "kind": "primitive", "f": "1/cos(3*x)**2", "ans": "tan(3*x)/3",
         "enonce": r"Donner une primitive de $f(x)=\frac1{\cos^2(3x)}$.",
         "sol": r"$F(x)=\frac13\tan(3x)$."},
        {"id": "a7", "kind": "integral", "f": "exp(2*x)", "a": "0", "b": "1", "ans": "(exp(2)-1)/2",
         "enonce": r"Calculer $\int_0^1 e^{2x}\,dx$.",
         "sol": r"$\left[\frac12e^{2x}\right]_0^1=\frac{e^2-1}2$."},
        {"id": "a8", "kind": "primitive", "f": "1/(2*x+1)", "ans": "log(2*x+1)/2",
         "enonce": r"Donner une primitive sur $\left]-\frac12,+\infty\right[$ de $f(x)=\frac1{2x+1}$.",
         "sol": r"$\frac1x\to\ln|x|$, on divise par $a=2$ : $F(x)=\frac12\ln(2x+1)$."},
        {"id": "a9", "kind": "primitive", "f": "1/sqrt(4*x+1)", "ans": "sqrt(4*x+1)/2",
         "enonce": r"Donner une primitive sur $\left]-\frac14,+\infty\right[$ de $f(x)=\frac1{\sqrt{4x+1}}$.",
         "sol": r"$\frac1{\sqrt x}\to2\sqrt x$, on divise par $a=4$ : $F(x)=\frac12\sqrt{4x+1}$."},
    ]},
    {"n": 4, "titre": "Forme u' × uⁿ", "notions": ["prim-u-puissance", "integrale-bornes"], "exos": [
        {"id": "u1", "kind": "primitive", "f": "2*x*(x**2+1)**3", "ans": "(x**2+1)**4/4",
         "enonce": r"Donner une primitive de $f(x)=2x(x^2+1)^3$.",
         "sol": r"$u=x^2+1$, $u'=2x$ : $F(x)=\frac{(x^2+1)^4}4$."},
        {"id": "u2", "kind": "primitive", "f": "4*(9*x**2+3)*(x**3+x+1)**2", "ans": "4*(x**3+x+1)**3",
         "src": "TD3 ex. 1.2.3 c",
         "enonce": r"Donner une primitive de $f_2(x)=4(9x^2+3)(x^3+x+1)^2$.",
         "sol": r"$u=x^3+x+1$, $u'=3x^2+1$, donc $9x^2+3=3u'$ et $f_2=12u'u^2$ : $F(x)=4(x^3+x+1)^3$."},
        {"id": "u3", "kind": "integral", "var": "t", "f": "4*t*(2*t**2+1)**4", "a": "0", "b": "1", "ans": "Rational(242,5)",
         "src": "TD3 ex. 3.11.2",
         "enonce": r"Calculer $I_2=\int_0^1 4t(2t^2+1)^4\,dt$.",
         "sol": r"$u=2t^2+1$, $u'=4t$ : $\left[\frac{(2t^2+1)^5}5\right]_0^1=\frac{3^5-1}5=\frac{242}5$."},
        {"id": "u4", "kind": "integral", "f": "x*sqrt(x**2+1)", "a": "0", "b": "1", "ans": "(2*sqrt(2)-1)/3",
         "src": "TD3 ex. 3.11.9",
         "enonce": r"Calculer $I_9=\int_0^1 x\sqrt{x^2+1}\,dx$.",
         "sol": r"$x=\frac12u'$ avec $u=x^2+1$ : $\left[\frac13(x^2+1)^{3/2}\right]_0^1=\frac{2\sqrt2-1}3$."},
        {"id": "u5", "kind": "integral", "f": "(x-1)*sqrt(x-1)", "a": "1", "b": "2", "ans": "Rational(2,5)",
         "src": "Partiel S1 janv. 2023, ex. 1.1",
         "enonce": r"Sans IPP ni changement de variable, calculer $I=\int_1^2(x-1)\sqrt{x-1}\,dx$.",
         "sol": r"$(x-1)\sqrt{x-1}=(x-1)^{3/2}$ : $\left[\frac25(x-1)^{5/2}\right]_1^2=\frac25$."},
        {"id": "u6", "kind": "integral", "f": "(x**2+1)*sqrt(x**3+3*x+1)", "a": "0", "b": "1", "ans": "2*(5*sqrt(5)-1)/9",
         "src": "Contrôle S1 nov. 2021, ex. 3.1",
         "enonce": r"Calculer directement $I=\int_0^1(x^2+1)\sqrt{x^3+3x+1}\,dx$.",
         "sol": r"$u=x^3+3x+1$, $u'=3(x^2+1)$ : $I=\frac13\left[\frac23u^{3/2}\right]_0^1=\frac29(5\sqrt5-1)$."},
        {"id": "u7", "kind": "integral", "f": "(2*x**3+1)/(x**4+2*x+1)**3", "a": "0", "b": "1", "ans": "Rational(15,64)",
         "src": "Contrôle S1 nov. 2022, ex. 1.1",
         "enonce": r"Sans IPP ni changement de variable, calculer $I=\int_0^1\frac{2x^3+1}{(x^4+2x+1)^3}\,dx$.",
         "sol": r"$u=x^4+2x+1$, $u'=2(2x^3+1)$ : $I=\frac12\left[-\frac1{2u^2}\right]_0^1=-\frac1{64}+\frac14=\frac{15}{64}$."},
        {"id": "u8", "kind": "integral", "f": "2*x/(x**2+1)**2", "a": "0", "b": "1", "ans": "Rational(1,2)",
         "enonce": r"Calculer $I=\int_0^1\frac{2x}{(x^2+1)^2}\,dx$.",
         "sol": r"$u=x^2+1$, $\frac{u'}{u^2}\to-\frac1u$ : $\left[-\frac1{x^2+1}\right]_0^1=-\frac12+1=\frac12$."},
        {"id": "u9", "kind": "primitive", "f": "x/sqrt(x**2+4)", "ans": "sqrt(x**2+4)",
         "enonce": r"Donner une primitive de $f(x)=\frac{x}{\sqrt{x^2+4}}$.",
         "sol": r"$u=x^2+4$, $u'=2x$, $f=\frac12\cdot\frac{u'}{\sqrt u}$ et $\frac{u'}{\sqrt u}\to2\sqrt u$ : $F(x)=\sqrt{x^2+4}$."},
    ]},
    {"n": 5, "titre": "Formes u'/u, u'eᵘ, u'/√u, arctan", "notions": ["prim-u-ln-exp", "prim-trigo-arctan"], "exos": [
        {"id": "l1", "kind": "integral", "var": "t", "f": "3*t*exp(-t**2)", "a": "0", "b": "2", "ans": "Rational(3,2)*(1-exp(-4))",
         "src": "TD3 ex. 3.11.1",
         "enonce": r"Calculer $I_1=\int_0^2 3te^{-t^2}\,dt$.",
         "sol": r"$u=-t^2$, $u'=-2t$ : $\left[-\frac32e^{-t^2}\right]_0^2=\frac32(1-e^{-4})$."},
        {"id": "l2", "kind": "integral", "var": "t", "f": "log(t)**2/t", "a": "1", "b": "E", "ans": "Rational(1,3)",
         "src": "TD3 ex. 3.11.3",
         "enonce": r"Calculer $I_3=\int_1^e\frac{(\ln t)^2}t\,dt$.",
         "sol": r"$u=\ln t$, $u'=\frac1t$ : $\left[\frac{(\ln t)^3}3\right]_1^e=\frac13$."},
        {"id": "l3", "kind": "integral", "f": "(2*x+2)/(2*x**2+4*x+1)", "a": "0", "b": "1", "ans": "log(7)/2",
         "src": "Examen B1-OBM oct. 2024, ex. 5.1",
         "enonce": r"Calculer directement avec une primitive $I=\int_0^1\frac{2x+2}{2x^2+4x+1}\,dx$.",
         "sol": r"$u=2x^2+4x+1$, $u'=2(2x+2)$ : $\frac12\big[\ln|u|\big]_0^1=\frac{\ln7}2$."},
        {"id": "l4", "kind": "integral", "f": "(x**2+2)/(x**3+6*x+1)", "a": "0", "b": "1", "ans": "log(2)",
         "src": "Partiel S1 janv. 2023, ex. 1.2",
         "enonce": r"Sans IPP ni changement de variable, calculer $J=\int_0^1\frac{x^2+2}{x^3+6x+1}\,dx$.",
         "sol": r"$u'=3(x^2+2)$ : $\frac13\big[\ln|u|\big]_0^1=\frac{\ln 8}3=\ln2$."},
        {"id": "l5", "kind": "integral", "f": "tan(x)", "a": "pi/6", "b": "pi/3", "ans": "log(3)/2",
         "src": "TD3 ex. 3.11.4",
         "enonce": r"Calculer $I_4=\int_{\pi/6}^{\pi/3}\tan x\,dx$.",
         "sol": r"$\tan=-\frac{(\cos)'}{\cos}$ : $\big[-\ln\cos x\big]_{\pi/6}^{\pi/3}=-\ln\frac12+\ln\frac{\sqrt3}2=\ln\sqrt3=\frac{\ln3}2$."},
        {"id": "l6", "kind": "integral", "var": "t", "f": "(t**2+1)/(2*sqrt(t**3+3*t))", "a": "0", "b": "1", "ans": "Rational(2,3)",
         "src": "TD3 ex. 3.11.5",
         "enonce": r"Calculer $I_5=\int_0^1\frac{t^2+1}{2\sqrt{t^3+3t}}\,dt$.",
         "sol": r"$u=t^3+3t$, $u'=3(t^2+1)$, $\frac{u'}{2\sqrt u}\to\sqrt u$ : $\frac13\big[\sqrt u\big]_0^1=\frac23$."},
        {"id": "l7", "kind": "integral", "f": "atan(x)/(1+x**2)", "a": "0", "b": "1", "ans": "pi**2/32",
         "src": "TD3 ex. 3.11.8",
         "enonce": r"Calculer $I_8=\int_0^1\frac{\arctan x}{1+x^2}\,dx$.",
         "sol": r"$u=\arctan x$, $u'u\to\frac{u^2}2$ : $\frac12\left(\frac\pi4\right)^2=\frac{\pi^2}{32}$."},
        {"id": "l8", "kind": "integral", "f": "sin(x)/sqrt(cos(x))", "a": "0", "b": "pi/4", "ans": "2-2**Rational(3,4)",
         "src": "TD3 ex. 3.11.6",
         "enonce": r"Calculer $I_6=\int_0^{\pi/4}\frac{\sin x}{\sqrt{\cos x}}\,dx$.",
         "sol": r"$u=\cos x$, $-\frac{u'}{\sqrt u}\to-2\sqrt u$ : $\big[-2\sqrt{\cos x}\big]_0^{\pi/4}=2-2^{3/4}$."},
        {"id": "l9", "kind": "integral", "f": "tan(x)*(1+tan(x)**2)", "a": "-pi/4", "b": "pi/4", "ans": "0",
         "src": "TD3 ex. 3.11.7",
         "enonce": r"Calculer $I_7=\int_{-\pi/4}^{\pi/4}\tan x\,(1+\tan^2x)\,dx$.",
         "sol": r"$u=\tan x$, $u'u\to\frac{\tan^2x}2$ : $\frac12-\frac12=0$."},
        {"id": "l10", "kind": "integral", "f": "2*x/(1+x**4)", "a": "0", "b": "1", "ans": "pi/4",
         "enonce": r"Calculer $I=\int_0^1\frac{2x}{1+x^4}\,dx$.",
         "sol": r"$u=x^2$, $u'=2x$, $\frac{u'}{1+u^2}\to\arctan u$ : $\big[\arctan(x^2)\big]_0^1=\frac\pi4$."},
        {"id": "l11", "kind": "integral", "f": "2*x*cos(x**2)", "a": "0", "b": "sqrt(pi/2)", "ans": "1",
         "enonce": r"Calculer $I=\int_0^{\sqrt{\pi/2}}2x\cos(x^2)\,dx$.",
         "sol": r"$u=x^2$, $u'\cos u\to\sin u$ : $\big[\sin(x^2)\big]_0^{\sqrt{\pi/2}}=\sin\frac\pi2=1$."},
        {"id": "l12", "kind": "integral", "f": "x*sin(x**2)", "a": "0", "b": "sqrt(pi)", "ans": "1",
         "enonce": r"Calculer $I=\int_0^{\sqrt\pi}x\sin(x^2)\,dx$.",
         "sol": r"$u=x^2$, $x=\frac12u'$, $u'\sin u\to-\cos u$ : $\left[-\frac12\cos(x^2)\right]_0^{\sqrt\pi}=\frac12+\frac12=1$."},
    ]},
    {"n": 6, "titre": "IPP : polynôme × exponentielle", "notions": ["ipp", "ipp-choix"], "exos": [
        {"id": "ie1", "kind": "integral", "f": "x*exp(x)", "a": "0", "b": "1", "ans": "1",
         "enonce": r"Par IPP, calculer $\int_0^1 xe^x\,dx$.",
         "sol": r"$u=x$, $v'=e^x$ ; $u'=1$, $v=e^x$. $[xe^x]_0^1-\int_0^1e^x\,dx=e-(e-1)=1$."},
        {"id": "ie2", "kind": "integral", "f": "x*exp(-x)", "a": "0", "b": "1", "ans": "1-2*exp(-1)",
         "enonce": r"Par IPP, calculer $\int_0^1 xe^{-x}\,dx$.",
         "sol": r"$u=x$, $v=-e^{-x}$ : $[-xe^{-x}]_0^1+\int_0^1e^{-x}\,dx=-e^{-1}+1-e^{-1}=1-\frac2e$."},
        {"id": "ie3", "kind": "integral", "f": "(2*x+1)*exp(2*x)", "a": "0", "b": "1", "ans": "exp(2)",
         "src": "Contrôle S1 nov. 2021, ex. 3.2",
         "enonce": r"En intégrant par parties, calculer $J=\int_0^1(2x+1)e^{2x}\,dx$.",
         "sol": r"$u=2x+1$, $v=\frac12e^{2x}$ : $\left[\frac{(2x+1)e^{2x}}2\right]_0^1-\int_0^1e^{2x}\,dx=\frac{3e^2-1}2-\frac{e^2-1}2=e^2$."},
        {"id": "ie4", "kind": "integral", "f": "(3*x+1)*exp(2*x)", "a": "0", "b": "1", "ans": "(5*exp(2)+1)/4",
         "src": "Examen B2-ASI janv. 2024, ex. 1.2",
         "enonce": r"Via une IPP dont vous énoncerez la formule générale, calculer $J=\int_0^1(3x+1)e^{2x}\,dx$.",
         "sol": r"$u=3x+1$, $v=\frac12e^{2x}$ : $\frac{4e^2-1}2-\frac32\cdot\frac{e^2-1}2=\frac{5e^2+1}4$."},
        {"id": "ie5", "kind": "integral", "f": "(2*x+3)*exp(3*x)", "a": "0", "b": "1", "ans": "(13*exp(3)-7)/9",
         "src": "TD3 ex. 3.12.1",
         "enonce": r"Par IPP, calculer $I=\int_0^1(2x+3)e^{3x}\,dx$.",
         "sol": r"$u=2x+3$, $v=\frac13e^{3x}$ : $\frac{5e^3-3}3-\frac23\cdot\frac{e^3-1}3=\frac{13e^3-7}9$."},
    ]},
    {"n": 7, "titre": "IPP : polynôme × sin/cos", "notions": ["ipp", "prim-affine"], "exos": [
        {"id": "it1", "kind": "integral", "f": "x*sin(x)", "a": "0", "b": "pi", "ans": "pi",
         "enonce": r"Par IPP, calculer $\int_0^\pi x\sin x\,dx$.",
         "sol": r"$u=x$, $v=-\cos x$ : $[-x\cos x]_0^\pi+\int_0^\pi\cos x\,dx=\pi+0=\pi$."},
        {"id": "it2", "kind": "integral", "f": "x*cos(x/2)", "a": "0", "b": "pi/2", "ans": "pi*sqrt(2)/2-4+2*sqrt(2)",
         "src": "TD3 ex. 3.12.2",
         "enonce": r"Par IPP, calculer $J=\int_0^{\pi/2}x\cos\frac x2\,dx$.",
         "sol": r"$u=x$, $v=2\sin\frac x2$ : $\left[2x\sin\frac x2\right]_0^{\pi/2}-\int_0^{\pi/2}2\sin\frac x2\,dx=\frac{\pi\sqrt2}2-(4-2\sqrt2)$."},
        {"id": "it3", "kind": "integral", "f": "(2*x+1)*sin(2*x)", "a": "0", "b": "pi/4", "ans": "1",
         "src": "Contrôle S1 nov. 2022, ex. 1.2",
         "enonce": r"En intégrant par parties, calculer $J=\int_0^{\pi/4}(2x+1)\sin(2x)\,dx$.",
         "sol": r"$u=2x+1$, $v=-\frac12\cos 2x$ : $\left[-\frac{(2x+1)\cos2x}2\right]_0^{\pi/4}+\int_0^{\pi/4}\cos2x\,dx=\frac12+\frac12=1$."},
        {"id": "it4", "kind": "integral", "f": "(x+1)*cos(x/3)", "a": "0", "b": "pi", "ans": "3*sqrt(3)*(pi+1)/2-Rational(9,2)",
         "src": "Examen B1-OBM oct. 2024, ex. 5.2",
         "enonce": r"Via une IPP (posez $u$, $u'$, $v$, $v'$ et la formule), calculer $J=\int_0^\pi(x+1)\cos\frac x3\,dx$.",
         "sol": r"$u=x+1$, $v=3\sin\frac x3$ : $\left[3(x+1)\sin\frac x3\right]_0^\pi-3\int_0^\pi\sin\frac x3\,dx=\frac{3\sqrt3}2(\pi+1)-3\left[-3\cos\frac x3\right]_0^\pi=\frac{3\sqrt3}2(\pi+1)-\frac92$."},
    ]},
    {"n": 8, "titre": "IPP avec ln", "notions": ["ipp-choix"], "exos": [
        {"id": "il1", "kind": "integral", "f": "log(x)", "a": "1", "b": "E", "ans": "1",
         "src": "TD3 ex. 3.12.3",
         "enonce": r"Par IPP, calculer $K=\int_1^e\ln x\,dx$.",
         "sol": r"$u=\ln x$, $v'=1$, $v=x$ : $[x\ln x]_1^e-\int_1^e1\,dx=e-(e-1)=1$."},
        {"id": "il2", "kind": "integral", "f": "x*log(x)", "a": "1", "b": "E", "ans": "(exp(2)+1)/4",
         "enonce": r"Par IPP, calculer $\int_1^e x\ln x\,dx$.",
         "sol": r"$u=\ln x$, $v=\frac{x^2}2$ : $\frac{e^2}2-\int_1^e\frac x2\,dx=\frac{e^2}2-\frac{e^2-1}4=\frac{e^2+1}4$."},
        {"id": "il3", "kind": "integral", "f": "log(x)/sqrt(x)", "a": "1", "b": "E", "ans": "4-2*sqrt(E)",
         "src": "Contrôle 1 S1 nov. 2020, ex. 3.3",
         "enonce": r"À l'aide d'une IPP, calculer $K=\int_1^e\frac{\ln x}{\sqrt x}\,dx$.",
         "sol": r"$u=\ln x$, $v=2\sqrt x$ : $[2\sqrt x\ln x]_1^e-\int_1^e\frac2{\sqrt x}\,dx=2\sqrt e-(4\sqrt e-4)=4-2\sqrt e$."},
        {"id": "il4", "kind": "integral", "f": "log(x)/x**2", "a": "1", "b": "E", "ans": "1-2*exp(-1)",
         "src": "TD3 ex. 3.12.6 ★",
         "enonce": r"Par IPP, calculer $N=\int_1^e\frac{\ln x}{x^2}\,dx$.",
         "sol": r"$u=\ln x$, $v=-\frac1x$ : $\left[-\frac{\ln x}x\right]_1^e+\int_1^e\frac{dx}{x^2}=-\frac1e+1-\frac1e=1-\frac2e$."},
    ]},
    {"n": 9, "titre": "Double IPP et astuces", "notions": ["ipp-choix"], "exos": [
        {"id": "dd1", "kind": "integral", "f": "x**2*exp(x)", "a": "0", "b": "1", "ans": "E-2",
         "enonce": r"Par deux IPP, calculer $\int_0^1x^2e^x\,dx$.",
         "sol": r"$[x^2e^x]_0^1-2\int_0^1xe^x\,dx=e-2\cdot1=e-2$."},
        {"id": "dd2", "kind": "integral", "f": "x**2*sin(x)", "a": "0", "b": "pi", "ans": "pi**2-4",
         "src": "TD3 ex. 3.12.4",
         "enonce": r"Par deux IPP, calculer $L=\int_0^\pi x^2\sin x\,dx$.",
         "sol": r"$[-x^2\cos x]_0^\pi+2\int_0^\pi x\cos x\,dx=\pi^2+2\big([x\sin x]_0^\pi-\int_0^\pi\sin x\,dx\big)=\pi^2-4$."},
        {"id": "dd3", "kind": "integral", "f": "exp(x)*sin(x)", "a": "0", "b": "pi", "ans": "(exp(pi)+1)/2",
         "src": "TD3 ex. 3.12.5",
         "enonce": r"Calculer $M=\int_0^\pi e^x\sin x\,dx$.",
         "sol": r"Deux IPP ($u=\sin$ puis $u=\cos$, $v=e^x$) donnent $M=e^\pi+1-M$, donc $M=\frac{e^\pi+1}2$."},
        {"id": "dd4", "kind": "integral", "f": "x/cos(x)**2", "a": "0", "b": "pi/4", "ans": "pi/4-log(2)/2",
         "src": "TD3 ex. 3.12.7 ★",
         "enonce": r"Par IPP, calculer $O=\int_0^{\pi/4}\frac x{\cos^2x}\,dx$.",
         "sol": r"$u=x$, $v=\tan x$ : $[x\tan x]_0^{\pi/4}-\int_0^{\pi/4}\tan x\,dx=\frac\pi4+\big[\ln\cos x\big]_0^{\pi/4}=\frac\pi4-\frac{\ln2}2$."},
    ]},
    {"n": 10, "titre": "Changement de variable affine", "notions": ["cv"], "exos": [
        {"id": "ca1", "kind": "integral", "f": "x*sqrt(1-x)", "a": "0", "b": "1", "ans": "Rational(4,15)",
         "enonce": r"Calculer $\int_0^1x\sqrt{1-x}\,dx$ en posant $t=1-x$.",
         "sol": r"$x=1-t$, $dx=-dt$, bornes $1\to0$ : $\int_0^1(1-t)\sqrt t\,dt=\frac23-\frac25=\frac4{15}$."},
        {"id": "ca2", "kind": "integral", "f": "1/((x-1)**2+4)", "a": "1", "b": "2*sqrt(3)+1", "ans": "pi/6",
         "src": "Contrôle S1 nov. 2021, ex. 3.3",
         "enonce": r"À l'aide du changement de variable $x=2t+1$, calculer $K=\int_1^{2\sqrt3+1}\frac{dx}{(x-1)^2+4}$.",
         "sol": r"$dx=2\,dt$, $(x-1)^2+4=4(t^2+1)$, bornes $0\to\sqrt3$ : $\frac12\int_0^{\sqrt3}\frac{dt}{1+t^2}=\frac12\cdot\frac\pi3=\frac\pi6$."},
        {"id": "ca3", "kind": "integral", "f": "4*x**2/(2*x+1)**2", "a": "0", "b": "Rational(1,2)", "ans": "Rational(3,4)-log(2)",
         "src": "TD3 ex. 3.13.1",
         "enonce": r"Calculer $I=\int_0^{1/2}\frac{4x^2}{(2x+1)^2}\,dx$ en posant $t=2x+1$.",
         "sol": r"$4x^2=(t-1)^2$, $dx=\frac{dt}2$, bornes $1\to2$ : $\frac12\int_1^2\left(1-\frac2t+\frac1{t^2}\right)dt=\frac12\left(\frac32-2\ln2\right)=\frac34-\ln2$."},
    ]},
    {"n": 11, "titre": "Changement de variable vers arctan", "notions": ["cv", "cv-arctan"], "exos": [
        {"id": "cr1", "kind": "integral", "f": "1/(x**2+4)", "a": "0", "b": "2", "ans": "pi/8",
         "enonce": r"Calculer $\int_0^2\frac{dx}{x^2+4}$ en posant $t=\frac x2$.",
         "sol": r"$x^2+4=4(t^2+1)$, $dx=2\,dt$ : $\frac12\int_0^1\frac{dt}{1+t^2}=\frac\pi8$."},
        {"id": "cr2", "kind": "integral", "f": "1/(x**2+3)", "a": "0", "b": "1", "ans": "pi*sqrt(3)/18",
         "src": "Contrôle 1 S1 nov. 2020, ex. 3.2",
         "enonce": r"Calculer $J=\int_0^1\frac{dx}{x^2+3}$ en posant $t=\frac x{\sqrt3}$.",
         "sol": r"$x^2+3=3(t^2+1)$, $dx=\sqrt3\,dt$, bornes $0\to\frac1{\sqrt3}$ : $\frac1{\sqrt3}\arctan\frac1{\sqrt3}=\frac{\pi}{6\sqrt3}=\frac{\pi\sqrt3}{18}$."},
        {"id": "cr3", "kind": "integral", "f": "1/(3+x**2)", "a": "0", "b": "sqrt(3)", "ans": "pi*sqrt(3)/12",
         "src": "Examen B1-OBM oct. 2024, ex. 5.3",
         "enonce": r"Calculer $K=\int_0^{\sqrt3}\frac{dx}{3+x^2}$ en posant $t=\frac x{\sqrt3}$.",
         "sol": r"Bornes $0\to1$ : $\frac1{\sqrt3}\arctan1=\frac{\pi}{4\sqrt3}=\frac{\pi\sqrt3}{12}$."},
        {"id": "cr4", "kind": "integral", "var": "t", "f": "1/(exp(-t)+exp(t))", "a": "0", "b": "log(sqrt(3))", "ans": "pi/12",
         "src": "Examen B2-ASI janv. 2024, ex. 1.3 ; TD3 ex. 3.13.2",
         "enonce": r"Calculer $K=\int_0^{\ln\sqrt3}\frac{dt}{e^{-t}+e^t}$ en posant $x=e^t$.",
         "sol": r"$dt=\frac{dx}x$, $\frac1{\frac1x+x}=\frac x{1+x^2}$, bornes $1\to\sqrt3$ : $\int_1^{\sqrt3}\frac{dx}{1+x^2}=\frac\pi3-\frac\pi4=\frac\pi{12}$."},
    ]},
    {"n": 12, "titre": "Changement de variable racine, ln, tan", "notions": ["cv"], "exos": [
        {"id": "cs1", "kind": "integral", "f": "exp(sqrt(x))", "a": "0", "b": "4", "ans": "2*exp(2)+2",
         "src": "TD3 ex. 3.13.5",
         "enonce": r"Calculer $M=\int_0^4e^{\sqrt x}\,dx$ en posant $t=\sqrt x$.",
         "sol": r"$x=t^2$, $dx=2t\,dt$, bornes $0\to2$ : $\int_0^22te^t\,dt=2\big[(t-1)e^t\big]_0^2=2e^2+2$ (IPP)."},
        {"id": "cs2", "kind": "integral", "f": "log(x)/sqrt(x)", "a": "1", "b": "E", "ans": "4-2*sqrt(E)",
         "src": "TD3 ex. 3.13.3",
         "enonce": r"Calculer $K=\int_1^e\frac{\ln x}{\sqrt x}\,dx$ en posant $t=\ln x$.",
         "sol": r"$x=e^t$, $dx=e^t\,dt$ : $\int_0^1te^{t/2}\,dt=\big[2te^{t/2}\big]_0^1-2\int_0^1e^{t/2}\,dt=2\sqrt e-4(\sqrt e-1)=4-2\sqrt e$."},
        {"id": "cs3", "kind": "integral", "f": "1/((x+3)*sqrt(x+2))", "a": "-1", "b": "1", "ans": "pi/6",
         "src": "Contrôle S1 nov. 2022, ex. 1.3 ; TD3 ex. 3.13.4",
         "enonce": r"Calculer $K=\int_{-1}^1\frac{dx}{(x+3)\sqrt{x+2}}$ en posant $t=\sqrt{x+2}$.",
         "sol": r"$x=t^2-2$, $dx=2t\,dt$, $x+3=t^2+1$, bornes $1\to\sqrt3$ : $\int_1^{\sqrt3}\frac{2\,dt}{1+t^2}=2\left(\frac\pi3-\frac\pi4\right)=\frac\pi6$."},
        {"id": "cs4", "kind": "integral", "var": "t", "f": "1/(sin(t)*cos(t))", "a": "pi/6", "b": "pi/3", "ans": "log(3)",
         "src": "TD3 ex. 3.13.6 ★",
         "enonce": r"Calculer $N=\int_{\pi/6}^{\pi/3}\frac{dt}{\sin t\cos t}$ en posant $x=\tan t$.",
         "sol": r"$dx=\frac{dt}{\cos^2t}$ et $\frac1{\sin t\cos t}=\frac1{\tan t\cos^2t}$ : $\int_{1/\sqrt3}^{\sqrt3}\frac{dx}x=\ln\sqrt3-\ln\frac1{\sqrt3}=\ln3$."},
    ]},
    {"n": 13, "titre": "Niveau examen : annales complètes", "notions": ["ipp", "cv", "prim-u-ln-exp"], "examen": True, "exos": [
        {"id": "x1", "kind": "multi", "src": "Contrôle S1 nov. 2021, ex. 3 (4,5 points)",
         "enonce": r"1. Calculer directement $I=\int_0^1(x^2+1)\sqrt{x^3+3x+1}\,dx$." "\n"
                   r"2. Calculer, en intégrant par parties, $J=\int_0^1(2x+1)e^{2x}\,dx$." "\n"
                   r"3. À l'aide du changement de variable $x=2t+1$, calculer $K=\int_1^{2\sqrt3+1}\frac{dx}{(x-1)^2+4}$.",
         "parts": ["u6", "ie3", "ca2"]},
        {"id": "x2", "kind": "multi", "src": "Contrôle S1 nov. 2022, ex. 1 (5 points)",
         "enonce": r"1. Sans IPP ni changement de variable, calculer $I=\int_0^1\frac{2x^3+1}{(x^4+2x+1)^3}\,dx$." "\n"
                   r"2. En intégrant par parties, calculer $J=\int_0^{\pi/4}(2x+1)\sin(2x)\,dx$." "\n"
                   r"3. Calculer $K=\int_{-1}^1\frac{dx}{(x+3)\sqrt{x+2}}$ en posant $t=\sqrt{x+2}$.",
         "parts": ["u7", "it3", "cs3"]},
        {"id": "x3", "kind": "multi", "src": "Examen B1-OBM oct. 2024, ex. 5 (6 points)",
         "enonce": r"1. Calculer directement avec une primitive $I=\int_0^1\frac{2x+2}{2x^2+4x+1}\,dx$." "\n"
                   r"2. Via une IPP (posez $u$, $u'$, $v$, $v'$ et la formule), calculer $J=\int_0^\pi(x+1)\cos\frac x3\,dx$." "\n"
                   r"3. Calculer $K=\int_0^{\sqrt3}\frac{dx}{3+x^2}$ en posant $t=\frac x{\sqrt3}$.",
         "parts": ["l3", "it4", "cr3"]},
        {"id": "x4", "kind": "multi", "src": "Contrôle 1 S1 nov. 2020, ex. 3 (5 points)",
         "enonce": r"1. Dériver $f(x)=\sin(e^{3x}+2)$." "\n"
                   r"2. Calculer $J=\int_0^1\frac{dx}{x^2+3}$ en posant $t=\frac x{\sqrt3}$." "\n"
                   r"3. À l'aide d'une IPP, calculer $K=\int_1^e\frac{\ln x}{\sqrt x}\,dx$.",
         "parts": ["d5", "cr2", "il3"]},
        {"id": "x5", "kind": "multi", "src": "Examen B2-ASI janv. 2024, ex. 1 (10 points)",
         "enonce": r"1. Donner une primitive de : $\ln 2$, $x^4+2x$, $\frac{e^{\sqrt x}}{\sqrt x}$, $\sin x$, $1+\tan^2x$, $\frac1{x^2}$, $\sqrt x$, $\frac{x^5}{x^6+1}$." "\n"
                   r"2. Via une IPP dont vous énoncerez la formule générale, calculer $J=\int_0^1(3x+1)e^{2x}\,dx$." "\n"
                   r"3. Calculer $K=\int_0^{\ln\sqrt3}\frac{dt}{e^{-t}+e^t}$ en posant $x=e^t$.",
         "parts": ["x5c", "p1", "x5a", "p9", "p4", "p2", "p3", "x5b", "ie4", "cr4"]},
        {"id": "x6", "kind": "multi", "src": "Partiel S1 janv. 2023, ex. 1 (3 points)",
         "enonce": r"1. Sans IPP ni changement de variable, calculer $I=\int_1^2(x-1)\sqrt{x-1}\,dx$." "\n"
                   r"2. Sans IPP ni changement de variable, calculer $J=\int_0^1\frac{x^2+2}{x^3+6x+1}\,dx$.",
         "parts": ["u5", "l4"]},
    ]},
    {"n": 14, "titre": "Examen + 20 %", "notions": ["ipp-choix", "cv-arctan"], "examen": True, "exos": [
        {"id": "h1", "kind": "integral", "f": "atan(x)", "a": "0", "b": "1", "ans": "pi/4-log(2)/2",
         "enonce": r"Calculer $\int_0^1\arctan x\,dx$.",
         "sol": r"IPP $u=\arctan x$, $v=x$ : $\frac\pi4-\int_0^1\frac{x}{1+x^2}\,dx=\frac\pi4-\frac12\ln2$."},
        {"id": "h2", "kind": "integral", "f": "log(x)**2", "a": "1", "b": "E", "ans": "E-2",
         "enonce": r"Calculer $\int_1^e(\ln x)^2\,dx$.",
         "sol": r"IPP $u=(\ln x)^2$, $v=x$ : $e-2\int_1^e\ln x\,dx=e-2$."},
        {"id": "h3", "kind": "integral", "f": "1/(x**2+2*x+2)", "a": "0", "b": "1", "ans": "atan(2)-pi/4",
         "enonce": r"Calculer $\int_0^1\frac{dx}{x^2+2x+2}$ (aucun changement de variable n'est donné).",
         "sol": r"Forme canonique $(x+1)^2+1$, on pose $t=x+1$ : $\big[\arctan t\big]_1^2=\arctan2-\frac\pi4$."},
        {"id": "h4", "kind": "integral", "f": "exp(2*x)*cos(x)", "a": "0", "b": "pi/2", "ans": "(exp(pi)-2)/5",
         "enonce": r"Calculer $\int_0^{\pi/2}e^{2x}\cos x\,dx$.",
         "sol": r"Deux IPP ($v'=e^{2x}$) : $I=\big[\tfrac12e^{2x}\cos x\big]+\tfrac12\int e^{2x}\sin x=\dots$ ; on obtient $\frac54I=\frac{e^\pi}4-\frac12$, donc $I=\frac{e^\pi-2}5$."},
        {"id": "h5", "kind": "integral", "f": "x/sqrt(x+1)", "a": "0", "b": "3", "ans": "Rational(8,3)",
         "enonce": r"Calculer $\int_0^3\frac{x}{\sqrt{x+1}}\,dx$ en posant $t=\sqrt{x+1}$.",
         "sol": r"$x=t^2-1$, $dx=2t\,dt$, bornes $1\to2$ : $2\int_1^2(t^2-1)\,dt=2\left[\frac{t^3}3-t\right]_1^2=\frac83$."},
        {"id": "h6", "kind": "integral", "f": "sqrt(exp(x)-1)", "a": "0", "b": "log(2)", "ans": "2-pi/2",
         "enonce": r"Calculer $\int_0^{\ln2}\sqrt{e^x-1}\,dx$ (changement de variable à trouver).",
         "sol": r"$t=\sqrt{e^x-1}$ : $e^x=t^2+1$, $dx=\frac{2t\,dt}{t^2+1}$, bornes $0\to1$ : $\int_0^1\frac{2t^2}{1+t^2}\,dt=2-2\cdot\frac\pi4=2-\frac\pi2$."},
    ]},
]


# Variants (same formula, other numbers): a failed exercise comes back with the next one.
# Each entry overrides f / ans / a / b / enonce / sol; build.py checks every variant with sympy.
def _p(f, ans, enonce, sol):
    return {"f": f, "ans": ans, "enonce": enonce, "sol": sol}


VARIANTS = {
    "d1": [_p("exp(x**3-2)", "3*x**2*exp(x**3-2)", r"Dériver $f(x)=e^{x^3-2}$.", r"$u'=3x^2$ : $f'(x)=3x^2e^{x^3-2}$.")],
    "d2": [_p("log(x**4+3)", "4*x**3/(x**4+3)", r"Dériver $f(x)=\ln(x^4+3)$.", r"$\frac{u'}u$ : $f'(x)=\frac{4x^3}{x^4+3}$.")],
    "d3": [_p("(2*x**3-1)**4", "24*x**2*(2*x**3-1)**3", r"Dériver $f(x)=(2x^3-1)^4$.", r"$4u'u^3$ avec $u'=6x^2$ : $f'(x)=24x^2(2x^3-1)^3$.")],
    "d4": [_p("atan(x**2)", "2*x/(1+x**4)", r"Dériver $f(x)=\arctan(x^2)$.", r"$\frac{u'}{1+u^2}$ : $f'(x)=\frac{2x}{1+x^4}$.")],
    "d5": [_p("sin(exp(-2*x)+1)", "-2*exp(-2*x)*cos(exp(-2*x)+1)", r"Dériver $f(x)=\sin(e^{-2x}+1)$.",
              r"$u'=-2e^{-2x}$ : $f'(x)=-2e^{-2x}\cos(e^{-2x}+1)$.")],
    "d6": [_p("sqrt(x**2+5*x)", "(2*x+5)/(2*sqrt(x**2+5*x))", r"Dériver $f(x)=\sqrt{x^2+5x}$.", r"$\frac{u'}{2\sqrt u}$ : $f'(x)=\frac{2x+5}{2\sqrt{x^2+5x}}$.")],
    "d7": [_p("cos(2*x+1)**4", "-8*sin(2*x+1)*cos(2*x+1)**3", r"Dériver $f(x)=\cos^4(2x+1)$.",
              r"$(u^4)'=4u'u^3$ avec $u=\cos(2x+1)$, $u'=-2\sin(2x+1)$ : $f'(x)=-8\sin(2x+1)\cos^3(2x+1)$.")],
    "d8": [_p("cos(5*x**2)", "-10*x*sin(5*x**2)", r"Dériver $f(x)=\cos(5x^2)$.", r"$-u'\sin u$ : $f'(x)=-10x\sin(5x^2)$.")],
    "d9": [_p("1/(x**3+1)", "-3*x**2/(x**3+1)**2", r"Dériver $f(x)=\frac1{x^3+1}$.", r"$-\frac{u'}{u^2}$ : $f'(x)=-\frac{3x^2}{(x^3+1)^2}$.")],
    "d10": [_p("tan(3*x+1)", "3*(1+tan(3*x+1)**2)", r"Dériver $f(x)=\tan(3x+1)$.", r"$u'(1+\tan^2u)$ : $f'(x)=3\big(1+\tan^2(3x+1)\big)$.")],
    "p1": [_p("x**3+5*x", "x**4/4+5*x**2/2", r"Donner une primitive de $f(x)=x^3+5x$.", r"$F(x)=\frac{x^4}4+\frac52x^2$.")],
    "p2": [_p("1/x**3", "-1/(2*x**2)", r"Donner une primitive de $f(x)=\frac1{x^3}$.", r"$x^{-3}\to\frac{x^{-2}}{-2}$ : $F(x)=-\frac1{2x^2}$.")],
    "p3": [_p("x**Rational(1,3)", "3*x**Rational(4,3)/4", r"Donner une primitive sur $\mathbb R^+$ de $f(x)=\sqrt[3]x$.",
              r"$x^{1/3}\to\frac{x^{4/3}}{4/3}$ : $F(x)=\frac34x^{4/3}$.")],
    "p4": [_p("2+2*tan(x)**2", "2*tan(x)", r"Donner une primitive de $f(x)=2+2\tan^2(x)$.", r"$2(1+\tan^2)$ : $F(x)=2\tan x$.")],
    "p5": [_p("4/x+3*x**2-2", "4*log(x)+x**3-2*x", r"Donner une primitive sur $\mathbb R^{+*}$ de $g(x)=\frac4x+3x^2-2$.", r"$G(x)=4\ln x+x^3-2x$.")],
    "p6": [_p("x**2*sqrt(x)", "2*x**Rational(7,2)/7", r"Donner une primitive sur $\mathbb R^+$ de $f(x)=x^2\sqrt x$.",
              r"$x^{5/2}\to\frac{x^{7/2}}{7/2}$ : $F(x)=\frac27x^3\sqrt x$.")],
    "p7": [_p("4*sin(x)-exp(x)", "-4*cos(x)-exp(x)", r"Donner une primitive de $h(x)=4\sin x-e^x$.", r"$H(x)=-4\cos x-e^x$.")],
    "p8": [_p("3*cos(x)", "3*sin(x)", r"Donner une primitive de $f(x)=3\cos x$.", r"$F(x)=3\sin x$.")],
    "p9": [_p("-2*sin(x)", "2*cos(x)", r"Donner une primitive de $f(x)=-2\sin x$.", r"$\sin\to-\cos$ : $F(x)=2\cos x$.")],
    "p10": [_p("-exp(x)/2", "-exp(x)/2", r"Donner une primitive de $f(x)=-\frac{e^x}2$.", r"$F(x)=-\frac{e^x}2$.")],
    "p11": [_p("7/x", "7*log(x)", r"Donner une primitive sur $\mathbb R^{+*}$ de $f(x)=\frac7x$.", r"$F(x)=7\ln x$.")],
    "p12": [_p("3/sqrt(x)", "6*sqrt(x)", r"Donner une primitive sur $\mathbb R^{+*}$ de $f(x)=\frac3{\sqrt x}$.", r"$F(x)=6\sqrt x$.")],
    "p13": [_p("4/(1+x**2)", "4*atan(x)", r"Donner une primitive de $f(x)=\frac4{1+x^2}$.", r"$F(x)=4\arctan x$.")],
    "p14": [_p("5/cos(x)**2", "5*tan(x)", r"Donner une primitive sur $\left]-\frac\pi2,\frac\pi2\right[$ de $f(x)=\frac5{\cos^2x}$.", r"$F(x)=5\tan x$.")],
    "a1": [_p("sin(5*x)", "-cos(5*x)/5", r"Donner une primitive de $f(x)=\sin(5x)$.", r"$F(x)=-\frac15\cos(5x)$.")],
    "a2": [_p("cos(x/3)", "3*sin(x/3)", r"Donner une primitive de $g(x)=\cos\left(\frac x3\right)$.", r"$a=\frac13$ : $G(x)=3\sin\frac x3$.")],
    "a3": [_p("exp(4*x+1)", "exp(4*x+1)/4", r"Donner une primitive de $h(x)=e^{4x+1}$.", r"$H(x)=\frac14e^{4x+1}$.")],
    "a4": [_p("exp(-x/2)", "-2*exp(-x/2)", r"Donner une primitive de $f(x)=e^{-x/2}$.", r"$a=-\frac12$ : $F(x)=-2e^{-x/2}$.")],
    "a5": [_p("(2*x+5)**3", "(2*x+5)**4/8", r"Donner une primitive de $f(x)=(2x+5)^3$.", r"$\frac12\cdot\frac{(2x+5)^4}4$ : $F(x)=\frac{(2x+5)^4}8$.")],
    "a6": [_p("1/cos(x/2)**2", "2*tan(x/2)", r"Donner une primitive sur $]-\pi,\pi[$ de $f(x)=\frac1{\cos^2(x/2)}$.", r"$F(x)=2\tan\frac x2$.")],
    "a7": [_p("exp(3*x)", "(exp(3)-1)/3", r"Calculer $\int_0^1 e^{3x}\,dx$.", r"$\left[\frac13e^{3x}\right]_0^1=\frac{e^3-1}3$.")],
    "a8": [_p("1/(3*x+2)", "log(3*x+2)/3", r"Donner une primitive sur $\left]-\frac23,+\infty\right[$ de $f(x)=\frac1{3x+2}$.", r"$F(x)=\frac13\ln(3x+2)$.")],
    "a9": [_p("1/sqrt(2*x+3)", "sqrt(2*x+3)", r"Donner une primitive sur $\left]-\frac32,+\infty\right[$ de $f(x)=\frac1{\sqrt{2x+3}}$.",
              r"$\frac12\cdot2\sqrt{2x+3}$ : $F(x)=\sqrt{2x+3}$.")],
}

def _i(f, a, b, ans, enonce, sol):
    return {"f": f, "a": a, "b": b, "ans": ans, "enonce": enonce, "sol": sol}


VARIANTS |= {
    "u1": [_p("3*x**2*(x**3+2)**2", "(x**3+2)**3/3", r"Donner une primitive de $f(x)=3x^2(x^3+2)^2$.",
              r"$u=x^3+2$, $u'=3x^2$ : $F(x)=\frac{(x^3+2)^3}3$.")],
    "u2": [_p("2*(2*x+1)*(x**2+x+3)**3", "(x**2+x+3)**4/2", r"Donner une primitive de $f(x)=2(2x+1)(x^2+x+3)^3$.",
              r"$u=x^2+x+3$, $u'=2x+1$ : $F(x)=2\cdot\frac{u^4}4=\frac{(x^2+x+3)^4}2$.")],
    "u3": [_i("6*t*(3*t**2+1)**3", "0", "1", "Rational(255,4)", r"Calculer $I=\int_0^1 6t(3t^2+1)^3\,dt$.",
              r"$u=3t^2+1$, $u'=6t$ : $\left[\frac{(3t^2+1)^4}4\right]_0^1=\frac{4^4-1}4=\frac{255}4$.")],
    "u4": [_i("x*sqrt(x**2+3)", "0", "1", "(8-3*sqrt(3))/3", r"Calculer $I=\int_0^1 x\sqrt{x^2+3}\,dx$.",
              r"$x=\frac12u'$ avec $u=x^2+3$ : $\left[\frac13(x^2+3)^{3/2}\right]_0^1=\frac{8-3\sqrt3}3$.")],
    "u5": [_i("(x+1)*sqrt(x+1)", "0", "3", "Rational(62,5)", r"Sans IPP ni changement de variable, calculer $I=\int_0^3(x+1)\sqrt{x+1}\,dx$.",
              r"$(x+1)^{3/2}$ : $\left[\frac25(x+1)^{5/2}\right]_0^3=\frac25(32-1)=\frac{62}5$.")],
    "u6": [_i("x**2*sqrt(x**3+1)", "0", "2", "Rational(52,9)", r"Calculer $I=\int_0^2 x^2\sqrt{x^3+1}\,dx$.",
              r"$u=x^3+1$, $u'=3x^2$ : $I=\frac13\left[\frac23u^{3/2}\right]_0^2=\frac29(27-1)=\frac{52}9$.")],
    "u7": [_i("x/(x**2+1)**3", "0", "1", "Rational(3,16)", r"Sans IPP ni changement de variable, calculer $I=\int_0^1\frac{x}{(x^2+1)^3}\,dx$.",
              r"$u=x^2+1$, $u'=2x$ : $I=\frac12\left[-\frac1{2u^2}\right]_0^1=\frac12\left(-\frac18+\frac12\right)=\frac3{16}$.")],
    "u8": [_i("2*x/(x**2+3)**2", "0", "1", "Rational(1,12)", r"Calculer $I=\int_0^1\frac{2x}{(x^2+3)^2}\,dx$.",
              r"$\frac{u'}{u^2}\to-\frac1u$ : $\left[-\frac1{x^2+3}\right]_0^1=-\frac14+\frac13=\frac1{12}$.")],
    "u9": [_p("x**2/sqrt(x**3+1)", "2*sqrt(x**3+1)/3", r"Donner une primitive sur $]-1,+\infty[$ de $f(x)=\frac{x^2}{\sqrt{x^3+1}}$.",
              r"$f=\frac13\cdot\frac{u'}{\sqrt u}$ avec $u=x^3+1$ : $F(x)=\frac23\sqrt{x^3+1}$.")],
    "l1": [_i("2*t*exp(t**2)", "0", "1", "E-1", r"Calculer $I=\int_0^1 2te^{t^2}\,dt$.", r"$u'e^u$ : $\left[e^{t^2}\right]_0^1=e-1$.")],
    "l2": [_i("log(t)**3/t", "1", "E", "Rational(1,4)", r"Calculer $I=\int_1^e\frac{\ln^3t}t\,dt$.",
              r"$u=\ln t$, $u'u^3$ : $\left[\frac{\ln^4t}4\right]_1^e=\frac14$.")],
    "l3": [_i("(2*x+3)/(x**2+3*x+1)", "0", "1", "log(5)", r"Calculer $I=\int_0^1\frac{2x+3}{x^2+3x+1}\,dx$.",
              r"$\frac{u'}u$ : $\left[\ln(x^2+3x+1)\right]_0^1=\ln5$.")],
    "l4": [_i("(x+1)/(x**2+2*x+3)", "0", "1", "log(2)/2", r"Calculer $I=\int_0^1\frac{x+1}{x^2+2x+3}\,dx$.",
              r"$x+1=\frac12u'$ : $\frac12\left[\ln(x^2+2x+3)\right]_0^1=\frac12\ln\frac63=\frac{\ln2}2$.")],
    "l5": [_i("tan(x)", "0", "pi/4", "log(2)/2", r"Calculer $I=\int_0^{\pi/4}\tan x\,dx$.",
              r"$\tan=-\frac{(\cos)'}{\cos}$ : $\left[-\ln\cos x\right]_0^{\pi/4}=-\ln\frac{\sqrt2}2=\frac{\ln2}2$.")],
    "l6": [_i("(2*t+1)/(2*sqrt(t**2+t+1))", "0", "1", "sqrt(3)-1", r"Calculer $I=\int_0^1\frac{2t+1}{2\sqrt{t^2+t+1}}\,dt$.",
              r"$\frac{u'}{2\sqrt u}$ : $\left[\sqrt{t^2+t+1}\right]_0^1=\sqrt3-1$.")],
    "l7": [_i("atan(x)**2/(1+x**2)", "0", "1", "pi**3/192", r"Calculer $I=\int_0^1\frac{\arctan^2x}{1+x^2}\,dx$.",
              r"$u=\arctan x$, $u'u^2$ : $\left[\frac{\arctan^3x}3\right]_0^1=\frac13\left(\frac\pi4\right)^3=\frac{\pi^3}{192}$.")],
    "l8": [_i("cos(x)/sqrt(sin(x))", "pi/6", "pi/2", "2-sqrt(2)", r"Calculer $I=\int_{\pi/6}^{\pi/2}\frac{\cos x}{\sqrt{\sin x}}\,dx$.",
              r"$\frac{u'}{\sqrt u}\to2\sqrt u$ : $\left[2\sqrt{\sin x}\right]_{\pi/6}^{\pi/2}=2-\frac2{\sqrt2}=2-\sqrt2$.")],
    "l9": [_i("tan(x)**2*(1+tan(x)**2)", "0", "pi/4", "Rational(1,3)", r"Calculer $I=\int_0^{\pi/4}\tan^2x\,(1+\tan^2x)\,dx$.",
              r"$u=\tan x$, $u'u^2$ : $\left[\frac{\tan^3x}3\right]_0^{\pi/4}=\frac13$.")],
    "l10": [_i("x/(1+x**4)", "0", "1", "pi/8", r"Calculer $I=\int_0^1\frac{x}{1+x^4}\,dx$.",
               r"$u=x^2$, $x=\frac12u'$ : $\frac12\left[\arctan(x^2)\right]_0^1=\frac\pi8$.")],
    "l11": [_i("x*cos(x**2)", "0", "sqrt(pi/6)", "Rational(1,4)", r"Calculer $I=\int_0^{\sqrt{\pi/6}}x\cos(x^2)\,dx$.",
               r"$x=\frac12u'$ avec $u=x^2$ : $\frac12\left[\sin(x^2)\right]_0^{\sqrt{\pi/6}}=\frac12\sin\frac\pi6=\frac14$.")],
    "l12": [_i("2*x*sin(x**2)", "0", "sqrt(pi/2)", "1", r"Calculer $I=\int_0^{\sqrt{\pi/2}}2x\sin(x^2)\,dx$.",
               r"$u'\sin u\to-\cos u$ : $\left[-\cos(x^2)\right]_0^{\sqrt{\pi/2}}=0+1=1$.")],
    "ie1": [_i("x*exp(2*x)", "0", "1", "(exp(2)+1)/4", r"Calculer $I=\int_0^1 xe^{2x}\,dx$.",
               r"$u=x$, $v'=e^{2x}$ : $\left[\frac x2e^{2x}\right]_0^1-\frac12\int_0^1e^{2x}=\frac{e^2}2-\frac{e^2-1}4=\frac{e^2+1}4$.")],
    "ie2": [_i("x*exp(-2*x)", "0", "1", "Rational(1,4)-3*exp(-2)/4", r"Calculer $I=\int_0^1 xe^{-2x}\,dx$.",
               r"$\left[-\frac x2e^{-2x}\right]_0^1+\frac12\int_0^1e^{-2x}=-\frac{e^{-2}}2+\frac{1-e^{-2}}4=\frac14-\frac34e^{-2}$.")],
    "ie3": [_i("(x+1)*exp(x)", "0", "1", "E", r"Calculer $I=\int_0^1(x+1)e^x\,dx$.",
               r"$\left[(x+1)e^x\right]_0^1-\int_0^1e^x=2e-1-(e-1)=e$.")],
    "ie4": [_i("(2*x-1)*exp(x)", "0", "1", "3-E", r"Calculer $I=\int_0^1(2x-1)e^x\,dx$.",
               r"$\left[(2x-1)e^x\right]_0^1-2\int_0^1e^x=e+1-2(e-1)=3-e$.")],
    "ie5": [_i("(x+2)*exp(2*x)", "0", "1", "(5*exp(2)-3)/4", r"Calculer $I=\int_0^1(x+2)e^{2x}\,dx$.",
               r"$\left[\frac{x+2}2e^{2x}\right]_0^1-\frac12\int_0^1e^{2x}=\frac32e^2-1-\frac{e^2-1}4=\frac{5e^2-3}4$.")],
    "it1": [_i("x*cos(x)", "0", "pi/2", "pi/2-1", r"Calculer $I=\int_0^{\pi/2}x\cos x\,dx$.",
               r"$\left[x\sin x\right]_0^{\pi/2}-\int_0^{\pi/2}\sin x=\frac\pi2-1$.")],
    "it2": [_i("x*sin(x/2)", "0", "pi", "4", r"Calculer $I=\int_0^{\pi}x\sin\frac x2\,dx$.",
               r"$v=-2\cos\frac x2$ : $\left[-2x\cos\frac x2\right]_0^\pi+2\int_0^\pi\cos\frac x2=0+4\left[\sin\frac x2\right]_0^\pi=4$.")],
    "it3": [_i("(x+1)*cos(2*x)", "0", "pi/4", "pi/8+Rational(1,4)", r"Calculer $I=\int_0^{\pi/4}(x+1)\cos(2x)\,dx$.",
               r"$\left[\frac{x+1}2\sin2x\right]_0^{\pi/4}-\frac12\int_0^{\pi/4}\sin2x=\frac\pi8+\frac12-\frac14=\frac\pi8+\frac14$.")],
    "it4": [_i("(2*x+1)*sin(x)", "0", "pi/2", "3", r"Calculer $I=\int_0^{\pi/2}(2x+1)\sin x\,dx$.",
               r"$\left[-(2x+1)\cos x\right]_0^{\pi/2}+2\int_0^{\pi/2}\cos x=1+2=3$.")],
    "il1": [_i("log(x)", "1", "exp(2)", "exp(2)+1", r"Calculer $I=\int_1^{e^2}\ln x\,dx$.",
               r"$u=\ln x$, $v'=1$ : $\left[x\ln x-x\right]_1^{e^2}=2e^2-e^2+1=e^2+1$.")],
    "il2": [_i("x**2*log(x)", "1", "E", "(2*exp(3)+1)/9", r"Calculer $I=\int_1^e x^2\ln x\,dx$.",
               r"$\left[\frac{x^3}3\ln x\right]_1^e-\int_1^e\frac{x^2}3=\frac{e^3}3-\frac{e^3-1}9=\frac{2e^3+1}9$.")],
    "il3": [_i("sqrt(x)*log(x)", "1", "E", "(2*exp(Rational(3,2))+4)/9", r"Calculer $I=\int_1^e\sqrt x\ln x\,dx$.",
               r"$\left[\frac23x^{3/2}\ln x\right]_1^e-\frac23\int_1^e\sqrt x=\frac23e^{3/2}-\frac49(e^{3/2}-1)=\frac{2e^{3/2}+4}9$.")],
    "il4": [_i("log(x)/x**3", "1", "E", "Rational(1,4)-3*exp(-2)/4", r"Calculer $I=\int_1^e\frac{\ln x}{x^3}\,dx$.",
               r"$v=-\frac1{2x^2}$ : $\left[-\frac{\ln x}{2x^2}\right]_1^e+\int_1^e\frac1{2x^3}=-\frac1{2e^2}+\frac14-\frac1{4e^2}=\frac14-\frac3{4e^2}$.")],
    "dd1": [_i("x**2*exp(-x)", "0", "1", "2-5*exp(-1)", r"Calculer $I=\int_0^1x^2e^{-x}\,dx$.",
               r"Deux IPP : primitive $-(x^2+2x+2)e^{-x}$, donc $I=-5e^{-1}+2$.")],
    "dd2": [_i("x**2*cos(x)", "0", "pi/2", "pi**2/4-2", r"Calculer $I=\int_0^{\pi/2}x^2\cos x\,dx$.",
               r"Deux IPP : primitive $x^2\sin x+2x\cos x-2\sin x$, donc $I=\frac{\pi^2}4-2$.")],
    "dd3": [_i("exp(x)*cos(x)", "0", "pi/2", "(exp(pi/2)-1)/2", r"Calculer $I=\int_0^{\pi/2}e^x\cos x\,dx$.",
               r"Deux IPP font revenir $I$ : $2I=\left[e^x(\sin x+\cos x)\right]_0^{\pi/2}=e^{\pi/2}-1$.")],
    "dd4": [_i("x/sin(x)**2", "pi/4", "pi/2", "pi/4+log(2)/2", r"Calculer $I=\int_{\pi/4}^{\pi/2}\frac{x}{\sin^2x}\,dx$.",
               r"$v=-\cot x$ : $\left[-x\cot x\right]_{\pi/4}^{\pi/2}+\int\cot x=\frac\pi4+\left[\ln\sin x\right]_{\pi/4}^{\pi/2}=\frac\pi4+\frac{\ln2}2$.")],
    "ca1": [_i("x*sqrt(x+1)", "0", "3", "Rational(116,15)", r"Calculer $I=\int_0^3x\sqrt{x+1}\,dx$ avec $t=x+1$.",
               r"$\int_1^4(t-1)\sqrt t\,dt=\left[\frac25t^{5/2}-\frac23t^{3/2}\right]_1^4=\frac{62}5-\frac{14}3=\frac{116}{15}$.")],
    "ca2": [_i("1/((x+1)**2+9)", "-1", "2", "pi/12", r"Calculer $I=\int_{-1}^2\frac{dx}{(x+1)^2+9}$.",
               r"$t=x+1$ : $\left[\frac13\arctan\frac t3\right]_0^3=\frac13\cdot\frac\pi4=\frac\pi{12}$.")],
    "ca3": [_i("x**2/(x+1)**2", "0", "1", "Rational(3,2)-2*log(2)", r"Calculer $I=\int_0^1\frac{x^2}{(x+1)^2}\,dx$ avec $t=x+1$.",
               r"$\int_1^2\frac{(t-1)^2}{t^2}dt=\int_1^2\left(1-\frac2t+\frac1{t^2}\right)dt=1-2\ln2+\frac12$.")],
    "cr1": [_i("1/(x**2+9)", "0", "3", "pi/12", r"Calculer $I=\int_0^3\frac{dx}{x^2+9}$.",
               r"$x=3u$ : $\left[\frac13\arctan\frac x3\right]_0^3=\frac\pi{12}$.")],
    "cr2": [_i("1/(x**2+2)", "0", "sqrt(2)", "pi*sqrt(2)/8", r"Calculer $I=\int_0^{\sqrt2}\frac{dx}{x^2+2}$.",
               r"$\left[\frac1{\sqrt2}\arctan\frac x{\sqrt2}\right]_0^{\sqrt2}=\frac1{\sqrt2}\cdot\frac\pi4=\frac{\pi\sqrt2}8$.")],
    "cr3": [_i("1/(4+x**2)", "0", "2*sqrt(3)", "pi/6", r"Calculer $I=\int_0^{2\sqrt3}\frac{dx}{4+x^2}$.",
               r"$\left[\frac12\arctan\frac x2\right]_0^{2\sqrt3}=\frac12\cdot\frac\pi3=\frac\pi6$.")],
    "cr4": [_i("1/(exp(-t)+exp(t))", "-log(3)/2", "log(3)/2", "pi/6", r"Calculer $I=\int_{-\ln\sqrt3}^{\ln\sqrt3}\frac{dt}{e^{-t}+e^t}$.",
               r"$u=e^t$ : $\int_{1/\sqrt3}^{\sqrt3}\frac{du}{1+u^2}=\frac\pi3-\frac\pi6=\frac\pi6$.")],
    "cs1": [_i("exp(sqrt(x))", "0", "1", "2", r"Calculer $I=\int_0^1e^{\sqrt x}\,dx$ avec $t=\sqrt x$.",
               r"$dx=2t\,dt$ : $\int_0^12te^t\,dt=2\left[(t-1)e^t\right]_0^1=2$.")],
    "cs2": [_i("log(x)/sqrt(x)", "1", "exp(2)", "4", r"Calculer $I=\int_1^{e^2}\frac{\ln x}{\sqrt x}\,dx$.",
               r"$\left[2\sqrt x\ln x-4\sqrt x\right]_1^{e^2}=(4e-4e)-(0-4)=4$.")],
    "cs3": [_i("1/((x+2)*sqrt(x+1))", "-1", "0", "pi/2", r"Calculer $I=\int_{-1}^0\frac{dx}{(x+2)\sqrt{x+1}}$ avec $t=\sqrt{x+1}$.",
               r"$dx=2t\,dt$ : $\int_0^1\frac{2\,dt}{t^2+1}=2\cdot\frac\pi4=\frac\pi2$.")],
    "cs4": [_i("1/(sin(t)*cos(t))", "pi/4", "pi/3", "log(3)/2", r"Calculer $I=\int_{\pi/4}^{\pi/3}\frac{dt}{\sin t\cos t}$.",
               r"$\frac1{\sin t\cos t}=\frac{1+\tan^2t}{\tan t}$, donc $\left[\ln\tan t\right]_{\pi/4}^{\pi/3}=\ln\sqrt3=\frac{\ln3}2$.")],
    "h1": [_i("x*atan(x)", "0", "1", "pi/4-Rational(1,2)", r"Calculer $I=\int_0^1x\arctan x\,dx$.",
              r"$\left[\frac{x^2}2\arctan x\right]_0^1-\frac12\int_0^1\frac{x^2}{1+x^2}=\frac\pi8-\frac12\left(1-\frac\pi4\right)=\frac\pi4-\frac12$.")],
    "h2": [_i("log(x)**2", "1", "exp(2)", "2*exp(2)-2", r"Calculer $I=\int_1^{e^2}\ln^2x\,dx$.",
              r"Deux IPP : primitive $x(\ln^2x-2\ln x+2)$, donc $I=2e^2-2$.")],
    "h3": [_i("1/(x**2+4*x+5)", "-2", "-1", "pi/4", r"Calculer $I=\int_{-2}^{-1}\frac{dx}{x^2+4x+5}$.",
              r"$x^2+4x+5=(x+2)^2+1$ : $\left[\arctan(x+2)\right]_{-2}^{-1}=\frac\pi4$.")],
    "h4": [_i("exp(x)*sin(2*x)", "0", "pi/2", "2*(exp(pi/2)+1)/5", r"Calculer $I=\int_0^{\pi/2}e^x\sin(2x)\,dx$.",
              r"Deux IPP font revenir $I$ : $5I=\left[e^x(\sin2x-2\cos2x)\right]_0^{\pi/2}=2e^{\pi/2}+2$.")],
    "h5": [_i("x/sqrt(x+4)", "0", "5", "Rational(14,3)", r"Calculer $I=\int_0^5\frac{x}{\sqrt{x+4}}\,dx$.",
              r"$t=\sqrt{x+4}$ : $\int_2^3(t^2-4)\cdot2\,dt=2\left[\frac{t^3}3-4t\right]_2^3=\frac{14}3$.")],
    "h6": [_i("sqrt(exp(x)-1)", "0", "log(4)", "2*sqrt(3)-2*pi/3", r"Calculer $I=\int_0^{\ln4}\sqrt{e^x-1}\,dx$.",
              r"$t=\sqrt{e^x-1}$, $dx=\frac{2t}{1+t^2}dt$ : $\int_0^{\sqrt3}\frac{2t^2}{1+t^2}dt=2\left[t-\arctan t\right]_0^{\sqrt3}=2\sqrt3-\frac{2\pi}3$.")],
}
for _lvl in LEVELS:
    for _e in _lvl["exos"]:
        if _e["id"] in VARIANTS:
            _e["variants"] = VARIANTS[_e["id"]]

# Parts used only inside multi-part exam exercises (not shown as standalone levels).
EXTRA_PARTS = [
    {"id": "x5a", "kind": "primitive", "f": "exp(sqrt(x))/sqrt(x)", "ans": "2*exp(sqrt(x))",
     "enonce": r"Primitive de $\frac{e^{\sqrt x}}{\sqrt x}$.", "sol": r"$u=\sqrt x$, $u'=\frac1{2\sqrt x}$ : $F=2e^{\sqrt x}$."},
    {"id": "x5b", "kind": "primitive", "f": "x**5/(x**6+1)", "ans": "log(x**6+1)/6",
     "enonce": r"Primitive de $\frac{x^5}{x^6+1}$.", "sol": r"$\frac16\cdot\frac{u'}u$ : $F=\frac16\ln(x^6+1)$."},
    {"id": "x5c", "kind": "primitive", "f": "log(2)", "ans": "x*log(2)",
     "enonce": r"Primitive de $\ln 2$ (constante).", "sol": r"$F=x\ln2$."},
]

# Scroll cards: QCM / vrai-faux per notion (knowledge only, never moves the exercise level).
QUIZ = [
    {"notion": "derivee-composee", "type": "qcm", "q": r"Dérivée de $e^{x^2}$ ?",
     "choix": [r"$2xe^{x^2}$", r"$e^{x^2}$", r"$x^2e^{x^2-1}$", r"$2e^{x^2}$"], "bonne": 0},
    {"notion": "derivee-composee", "type": "vf", "q": r"$(\ln(\cos x))'=-\tan x$", "bonne": True},
    {"notion": "prim-usuelles", "type": "qcm", "q": r"Primitive de $\frac1{x^2}$ ?",
     "choix": [r"$-\frac1x$", r"$\ln(x^2)$", r"$\frac1x$", r"$-\frac2{x^3}$"], "bonne": 0},
    {"notion": "prim-usuelles", "type": "qcm", "q": r"Primitive de $\sqrt x$ ?",
     "choix": [r"$\frac23x^{3/2}$", r"$\frac1{2\sqrt x}$", r"$\frac32x^{3/2}$", r"$2\sqrt x$"], "bonne": 0},
    {"notion": "prim-usuelles", "type": "vf", "q": r"Une primitive de $\sin x$ est $\cos x$.", "bonne": False},
    {"notion": "prim-trigo-arctan", "type": "qcm", "q": r"$\arctan\sqrt3=$ ?",
     "choix": [r"$\frac\pi3$", r"$\frac\pi6$", r"$\frac\pi4$", r"$\sqrt3$"], "bonne": 0},
    {"notion": "prim-trigo-arctan", "type": "vf", "q": r"Une primitive de $\tan x$ est $-\ln|\cos x|$.", "bonne": True},
    {"notion": "prim-affine", "type": "qcm", "q": r"Primitive de $e^{3x}$ ?",
     "choix": [r"$\frac13e^{3x}$", r"$3e^{3x}$", r"$e^{3x}$", r"$\frac{e^{3x+1}}{3x+1}$"], "bonne": 0},
    {"notion": "prim-affine", "type": "vf", "q": r"Une primitive de $\cos(2x)$ est $2\sin(2x)$.", "bonne": False},
    {"notion": "prim-u-puissance", "type": "qcm", "q": r"Primitive de $2x(x^2+1)^3$ ?",
     "choix": [r"$\frac{(x^2+1)^4}4$", r"$\frac{(x^2+1)^4}2$", r"$x^2(x^2+1)^3$", r"$6x(x^2+1)^2$"], "bonne": 0},
    {"notion": "prim-u-puissance", "type": "vf", "q": r"Une primitive de $\frac{u'}{\sqrt u}$ est $2\sqrt u$.", "bonne": True},
    {"notion": "prim-u-ln-exp", "type": "qcm", "q": r"Primitive de $\frac{2x}{x^2+1}$ ?",
     "choix": [r"$\ln(x^2+1)$", r"$\arctan x$", r"$\frac{x^2}{x^2+1}$", r"$2\ln(x^2+1)$"], "bonne": 0},
    {"notion": "prim-u-ln-exp", "type": "vf", "q": r"Une primitive de $\frac{2x}{1+x^4}$ est $\arctan(x^2)$.", "bonne": True},
    {"notion": "integrale-bornes", "type": "qcm", "q": r"$\int_1^e\frac{dx}x=$ ?",
     "choix": [r"$1$", r"$e-1$", r"$0$", r"$\frac1e$"], "bonne": 0},
    {"notion": "integrale-bornes", "type": "vf", "q": r"$\int_a^b f=F(a)-F(b)$", "bonne": False},
    {"notion": "ipp", "type": "qcm", "q": r"Formule de l'IPP : $\int_a^b uv'=$ ?",
     "choix": [r"$[uv]_a^b-\int_a^bu'v$", r"$[uv]_a^b+\int_a^bu'v$", r"$u'v-\int uv'$", r"$\int u\int v'$"], "bonne": 0},
    {"notion": "ipp", "type": "vf", "q": r"L'IPP exige que $u$ et $v$ soient de classe $C^1$ sur $[a,b]$.", "bonne": True},
    {"notion": "ipp-choix", "type": "qcm", "q": r"Pour $\int x e^{2x}\,dx$, on pose :",
     "choix": [r"$u=x$, $v'=e^{2x}$", r"$u=e^{2x}$, $v'=x$", r"$u=xe^{2x}$, $v'=1$", r"pas d'IPP possible"], "bonne": 0},
    {"notion": "ipp-choix", "type": "qcm", "q": r"Pour $\int\ln x\,dx$, on pose :",
     "choix": [r"$u=\ln x$, $v'=1$", r"$u=1$, $v'=\ln x$", r"$u=x$, $v'=\ln x$", r"$t=\ln x$ obligatoire"], "bonne": 0},
    {"notion": "cv", "type": "qcm", "q": r"Avec $x=2t+1$, $dx=$ ?",
     "choix": [r"$2\,dt$", r"$\frac12dt$", r"$(2t+1)\,dt$", r"$dt$"], "bonne": 0},
    {"notion": "cv", "type": "vf", "q": r"Après un changement de variable, on garde les mêmes bornes.", "bonne": False},
    {"notion": "cv-arctan", "type": "qcm", "q": r"$\int\frac{dx}{x^2+9}=$ ?",
     "choix": [r"$\frac13\arctan\frac x3$", r"$\arctan\frac x3$", r"$3\arctan(3x)$", r"$\ln(x^2+9)$"], "bonne": 0},
    {"notion": "cv-arctan", "type": "vf", "q": r"$x^2+2x+2=(x+1)^2+1$", "bonne": True},
]

# Formulas used in each solution (help « Formules de la solution »); multi exercises get those of their parts.
_B = r"$\int_a^b f(x)\,dx=\big[F(x)\big]_a^b=F(b)-F(a)$"
_XN = r"$x^n\to\frac{x^{n+1}}{n+1}$ ($n\ne-1$)"
_UA = r"$u'u^\alpha\to\frac{u^{\alpha+1}}{\alpha+1}$ ($\alpha\ne-1$)"
_ULN = r"$\frac{u'}u\to\ln|u|$"
_IPP = r"$\int_a^b u\,v'=\big[uv\big]_a^b-\int_a^b u'\,v$"
_POLY = _IPP + r" · dériver le polynôme, intégrer l'exponentielle ou le sinus/cosinus"
_LN = _IPP + r" · dériver $\ln$ : $u=\ln x$, $u'=\frac1x$"
_CV = r"$x=\varphi(t)$ : $dx=\varphi'(t)\,dt$ et on change les bornes"
_ATAN = r"$\frac1{1+t^2}\to\arctan t$"
_EA = r"$e^{ax}\to\frac1ae^{ax}$"
FORMULES = {
    "d1": r"$(e^u)'=u'e^u$",
    "d2": r"$(\ln u)'=\frac{u'}u$",
    "d3": r"$(u^n)'=nu'u^{n-1}$",
    "d4": r"$(\arctan u)'=\frac{u'}{1+u^2}$",
    "d5": r"$(\sin u)'=u'\cos u$ · $(e^{ax})'=ae^{ax}$",
    "d6": r"$(\sqrt u)'=\frac{u'}{2\sqrt u}$",
    "d7": r"$(u^n)'=nu'u^{n-1}$ · $(\sin u)'=u'\cos u$",
    "d8": r"$(\cos u)'=-u'\sin u$",
    "d9": r"$\left(\frac1u\right)'=-\frac{u'}{u^2}$",
    "d10": r"$(\tan u)'=u'(1+\tan^2u)=\frac{u'}{\cos^2u}$",
    "p1": _XN,
    "p2": _XN + r" avec $n=-2$ : $\frac1{x^2}\to-\frac1x$",
    "p3": _XN + r" avec $n=\frac12$",
    "p4": r"$1+\tan^2x=\frac1{\cos^2x}\to\tan x$",
    "p5": r"$\frac1x\to\ln|x|$ · " + _XN,
    "p6": _XN + r" avec $n=\frac32$",
    "p7": r"$\sin\to-\cos$ · $e^x\to e^x$",
    "p8": r"$\cos\to\sin$",
    "p9": r"$\sin\to-\cos$",
    "p10": r"$e^x\to e^x$",
    "p11": r"$\frac1x\to\ln|x|$",
    "p12": r"$\frac1{\sqrt x}\to2\sqrt x$",
    "p13": r"$\frac1{1+x^2}\to\arctan x$",
    "p14": r"$\frac1{\cos^2x}\to\tan x$",
    "a1": r"$\sin(ax)\to-\frac1a\cos(ax)$",
    "a2": r"$\cos(ax)\to\frac1a\sin(ax)$",
    "a3": r"$f(ax+b)\to\frac1aF(ax+b)$ · $e^x\to e^x$",
    "a4": _EA,
    "a5": r"$f(ax+b)\to\frac1aF(ax+b)$ · " + _XN,
    "a6": r"$f(ax+b)\to\frac1aF(ax+b)$ · $\frac1{\cos^2x}\to\tan x$",
    "a7": _EA + " · " + _B,
    "a8": r"$\frac1{ax+b}\to\frac1a\ln|ax+b|$",
    "a9": r"$f(ax+b)\to\frac1aF(ax+b)$ · $\frac1{\sqrt x}\to2\sqrt x$",
    "u1": _UA, "u2": _UA, "u3": _UA + " · " + _B, "u4": _UA + r" avec $\alpha=\frac12$ · " + _B,
    "u5": _UA + r" avec $\alpha=\frac32$ · " + _B, "u6": _UA + r" avec $\alpha=\frac12$ · " + _B,
    "u7": _UA + r" avec $\alpha=-3$ · " + _B,
    "u8": r"$\frac{u'}{u^2}\to-\frac1u$ · " + _B,
    "u9": r"$\frac{u'}{\sqrt u}\to2\sqrt u$",
    "l1": r"$u'e^u\to e^u$ · " + _B,
    "l2": _UA + r" avec $u=\ln t$ · " + _B,
    "l3": _ULN + " · " + _B, "l4": _ULN + " · " + _B,
    "l5": r"$\tan x=\frac{\sin x}{\cos x}=-\frac{u'}u$ avec $u=\cos x$ · " + _ULN + " · " + _B,
    "l6": r"$\frac{u'}{2\sqrt u}\to\sqrt u$ · " + _B,
    "l7": r"$u'u\to\frac{u^2}2$ avec $u=\arctan x$, $u'=\frac1{1+x^2}$ · " + _B,
    "l8": r"$\frac{u'}{\sqrt u}\to2\sqrt u$ avec $u=\cos x$ · " + _B,
    "l9": r"$u'u\to\frac{u^2}2$ avec $u=\tan x$, $u'=1+\tan^2x$ · " + _B,
    "l10": r"$\frac{u'}{1+u^2}\to\arctan u$ · " + _B,
    "l11": r"$u'\cos u\to\sin u$ · " + _B,
    "l12": r"$u'\sin u\to-\cos u$ · " + _B,
    "ie1": _POLY, "ie2": _POLY + " · " + _EA, "ie3": _POLY + " · " + _EA, "ie4": _POLY + " · " + _EA,
    "ie5": _POLY + " · " + _EA,
    "it1": _POLY,
    "it2": _POLY + r" · $\cos(ax)\to\frac1a\sin(ax)$ · $\sin(ax)\to-\frac1a\cos(ax)$",
    "it3": _POLY + r" · $\sin(ax)\to-\frac1a\cos(ax)$ · $\cos(ax)\to\frac1a\sin(ax)$",
    "it4": _POLY + r" · $\cos(ax)\to\frac1a\sin(ax)$ · $\sin(ax)\to-\frac1a\cos(ax)$",
    "il1": _LN + r", $v'=1$", "il2": _LN, "il3": _LN + r" · $\frac1{\sqrt x}\to2\sqrt x$",
    "il4": _LN + r" · $\frac1{x^2}\to-\frac1x$",
    "dd1": _IPP + r" deux fois : chaque IPP baisse le degré du polynôme",
    "dd2": _IPP + r" deux fois : chaque IPP baisse le degré du polynôme",
    "dd3": _IPP + r" deux fois : l'intégrale de départ réapparaît, on résout l'équation en $M$",
    "dd4": _IPP + r" · $\frac1{\cos^2x}\to\tan x$ · $\int\tan x\,dx=-\ln|\cos x|$",
    "ca1": _CV + " · " + _XN,
    "ca2": _CV + " · " + _ATAN,
    "ca3": _CV + r" · $\frac1t\to\ln|t|$ · $\frac1{t^2}\to-\frac1t$",
    "cr1": _CV + " · " + _ATAN, "cr2": _CV + " · " + _ATAN, "cr3": _CV + " · " + _ATAN,
    "cr4": _CV + r" · $x=e^t$ : $dt=\frac{dx}x$ · " + _ATAN,
    "cs1": _CV + r" · $t=\sqrt x$ : $x=t^2$, $dx=2t\,dt$ · " + _IPP,
    "cs2": _CV + r" · $t=\ln x$ : $x=e^t$, $dx=e^t\,dt$ · " + _IPP,
    "cs3": _CV + r" · $t=\sqrt{x+2}$ : $x=t^2-2$, $dx=2t\,dt$ · " + _ATAN,
    "cs4": _CV + r" · $x=\tan t$ : $dx=\frac{dt}{\cos^2t}$ · $\frac1x\to\ln|x|$",
    "x5a": r"$u'e^u\to e^u$ avec $u=\sqrt x$",
    "x5b": _ULN,
    "x5c": r"constante $c\to cx$",
    "h1": _IPP + r" avec $u=\arctan x$, $v'=1$ · " + _ULN,
    "h2": _IPP + r" avec $u=(\ln x)^2$, $v'=1$ · $\int_1^e\ln x\,dx=1$",
    "h3": r"forme canonique : $x^2+2x+2=(x+1)^2+1$ · " + _CV + " · " + _ATAN,
    "h4": _IPP + r" deux fois : l'intégrale de départ réapparaît, on résout l'équation en $I$",
    "h5": _CV + r" · $t=\sqrt{x+1}$ : $x=t^2-1$, $dx=2t\,dt$",
    "h6": _CV + r" · $t=\sqrt{e^x-1}$ : $dx=\frac{2t\,dt}{t^2+1}$ · $\frac{t^2}{1+t^2}=1-\frac1{1+t^2}$ · " + _ATAN,
}

# Copie 20/20, one per exercise (same rules as apis_suites.COPIES): one step per line, form or theorem named before
# use, u, u', v, v' written, bounds changed, brackets evaluated, result boxed, primitives checked by derivation.
# Order = the skeletons `derivee`, `primitive`, `ipp`, `changement_variable` of squelettes.py, taken from the
# official corrections (B1 FCT oct. 2023, B2 janv. 2024, TD1 2021, B4 juin 2024). Always `a < b` with spaces.
COPIES = {
    # level 1: derivatives of composites
    "d1": r"""$f=e^u$ avec $u(x)=x^2+1$, $u'(x)=2x$.
Formule : $(e^u)'=u'e^u$.
$f'(x)=\boxed{2x\,e^{x^2+1}}$.""",
    "d2": r"""$f=\ln u$ avec $u(x)=x^2+1 > 0$ sur $\mathbb R$, $u'(x)=2x$.
Formule : $(\ln u)'=\dfrac{u'}{u}$.
$f'(x)=\boxed{\dfrac{2x}{x^2+1}}$.""",
    "d3": r"""$f=u^5$ avec $u(x)=3x^2+1$, $u'(x)=6x$.
Formule : $(u^n)'=n\,u'u^{n-1}$.
$f'(x)=5\times6x\,(3x^2+1)^4=\boxed{30x(3x^2+1)^4}$.""",
    "d4": r"""$f=\arctan u$ avec $u(x)=2x$, $u'(x)=2$.
Formule : $(\arctan u)'=\dfrac{u'}{1+u^2}$.
$f'(x)=\dfrac{2}{1+(2x)^2}=\boxed{\dfrac{2}{1+4x^2}}$.""",
    "d5": r"""$f=\sin u$ avec $u(x)=e^{3x}+2$, $u'(x)=3e^{3x}$.
Formule : $(\sin u)'=u'\cos u$.
$f'(x)=\boxed{3e^{3x}\cos(e^{3x}+2)}$.""",
    "d6": r"""$f=\sqrt u$ avec $u(x)=x^3+3x+1$, $u'(x)=3x^2+3$.
Formule : $(\sqrt u)'=\dfrac{u'}{2\sqrt u}$ (là où $u > 0$).
$f'(x)=\boxed{\dfrac{3x^2+3}{2\sqrt{x^3+3x+1}}}$.""",
    "d7": r"""$f=u^3$ avec $u(x)=\sin(x^2+3)$.
$u=\sin w$ avec $w(x)=x^2+3$, $w'(x)=2x$, donc $u'(x)=w'\cos w=2x\cos(x^2+3)$.
Formule : $(u^3)'=3u'u^2$.
$f'(x)=3\times2x\cos(x^2+3)\sin^2(x^2+3)=\boxed{6x\sin^2(x^2+3)\cos(x^2+3)}$.""",
    "d8": r"""$f=\cos u$ avec $u(x)=x^3$, $u'(x)=3x^2$.
Formule : $(\cos u)'=-u'\sin u$.
$f'(x)=\boxed{-3x^2\sin(x^3)}$.""",
    "d9": r"""$f=\dfrac1u$ avec $u(x)=x^2+3 > 0$, $u'(x)=2x$.
Formule : $\left(\dfrac1u\right)'=-\dfrac{u'}{u^2}$.
$f'(x)=\boxed{-\dfrac{2x}{(x^2+3)^2}}$.""",
    "d10": r"""$f=\tan u$ avec $u(x)=x^2$, $u'(x)=2x$.
Formule : $(\tan u)'=u'(1+\tan^2u)$.
$f'(x)=\boxed{2x\big(1+\tan^2(x^2)\big)}$.""",
    # level 2: usual primitives
    "p1": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $x^n\to\dfrac{x^{n+1}}{n+1}$ ($n\neq-1$), terme à terme.
$F(x)=\dfrac{x^5}5+2\times\dfrac{x^2}2=\boxed{\dfrac{x^5}5+x^2}$ (à une constante près).
Vérification : $F'(x)=x^4+2x=f(x)$.""",
    "p2": r"""Sur $]0,+\infty[$ (ou $]-\infty,0[$), $f$ est continue, donc elle admet des primitives.
Forme reconnue : $f(x)=x^{-2}$ et $x^n\to\dfrac{x^{n+1}}{n+1}$ avec $n=-2\neq-1$.
$F(x)=\dfrac{x^{-1}}{-1}=\boxed{-\dfrac1x}$.
Vérification : $F'(x)=\dfrac1{x^2}=f(x)$.""",
    "p3": r"""Sur $[0,+\infty[$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $f(x)=x^{1/2}$ et $x^n\to\dfrac{x^{n+1}}{n+1}$.
$F(x)=\dfrac{x^{3/2}}{3/2}=\boxed{\dfrac23x\sqrt x}$.
Vérification : $F'(x)=\dfrac23\times\dfrac32x^{1/2}=\sqrt x=f(x)$.""",
    "p4": r"""Sur $\left]-\frac\pi2,\frac\pi2\right[$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $\tan'=1+\tan^2$.
$F(x)=\boxed{\tan x}$.
Vérification : $F'(x)=1+\tan^2x=f(x)$.""",
    "p5": r"""Sur $]0,+\infty[$, $g$ est continue, donc elle admet des primitives.
Formes reconnues : $\dfrac1x\to\ln|x|=\ln x$ car $x > 0$ ; $x^n\to\dfrac{x^{n+1}}{n+1}$.
$G(x)=\boxed{3\ln x-\dfrac52x^2+\dfrac65x^5}$.
Vérification : $G'(x)=\dfrac3x-5x+6x^4=g(x)$.""",
    "p6": r"""Sur $[0,+\infty[$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $x\sqrt x=x^{3/2}$ et $x^n\to\dfrac{x^{n+1}}{n+1}$.
$F(x)=\dfrac{x^{5/2}}{5/2}=\boxed{\dfrac25x^2\sqrt x}$.
Vérification : $F'(x)=\dfrac25\times\dfrac52x^{3/2}=x\sqrt x=f(x)$.""",
    "p7": r"""Sur $\mathbb R$, $h$ est continue, donc elle admet des primitives.
Formes reconnues : $\sin\to-\cos$ ; $e^x\to e^x$.
$H(x)=-3\times(-\cos x)+2e^x=\boxed{3\cos x+2e^x}$.
Vérification : $H'(x)=-3\sin x+2e^x=h(x)$.""",
    "p8": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $\sin'=\cos$.
$F(x)=\boxed{\sin x}$.
Vérification : $F'(x)=\cos x=f(x)$.""",
    "p9": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $(-\cos)'=\sin$.
$F(x)=\boxed{-\cos x}$.
Vérification : $F'(x)=-(-\sin x)=\sin x=f(x)$.""",
    "p10": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $e^x\to e^x$, la constante $5$ reste en facteur.
$F(x)=\boxed{5e^x}$.
Vérification : $F'(x)=5e^x=f(x)$.""",
    "p11": r"""Sur $]0,+\infty[$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $\dfrac1x\to\ln|x|=\ln x$ car $x > 0$.
$F(x)=\boxed{2\ln x}$.
Vérification : $F'(x)=\dfrac2x=f(x)$.""",
    "p12": r"""Sur $]0,+\infty[$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $f(x)=x^{-1/2}$ et $x^n\to\dfrac{x^{n+1}}{n+1}$.
$F(x)=\dfrac{x^{1/2}}{1/2}=\boxed{2\sqrt x}$.
Vérification : $F'(x)=2\times\dfrac1{2\sqrt x}=f(x)$.""",
    "p13": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $\arctan'(x)=\dfrac1{1+x^2}$.
$F(x)=\boxed{\arctan x}$.
Vérification : $F'(x)=\dfrac1{1+x^2}=f(x)$.""",
    "p14": r"""Sur $\left]-\frac\pi2,\frac\pi2\right[$, $\cos x\neq0$ et $f$ est continue, donc elle admet des primitives.
Forme reconnue : $\tan'=\dfrac1{\cos^2}$.
$F(x)=\boxed{3\tan x}$.
Vérification : $F'(x)=\dfrac3{\cos^2x}=f(x)$.""",
    # level 3: primitive of f(ax+b) = (1/a) F(ax+b)
    "a1": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $g(ax+b)\to\dfrac1aG(ax+b)$ avec $a=2$, et $\sin\to-\cos$.
$F(x)=\boxed{-\dfrac12\cos(2x)}$.
Vérification : $F'(x)=-\dfrac12\times(-2\sin(2x))=\sin(2x)=f(x)$.""",
    "a2": r"""Sur $\mathbb R$, $g$ est continue, donc elle admet des primitives.
Forme reconnue : $h(ax+b)\to\dfrac1aH(ax+b)$ avec $a=\dfrac12$, et $\cos\to\sin$.
$G(x)=\dfrac1{1/2}\sin\dfrac x2=\boxed{2\sin\dfrac x2}$.
Vérification : $G'(x)=2\times\dfrac12\cos\dfrac x2=g(x)$.""",
    "a3": r"""Sur $\mathbb R$, $h$ est continue, donc elle admet des primitives.
Forme reconnue : $g(ax+b)\to\dfrac1aG(ax+b)$ avec $a=6$, et $e^x\to e^x$.
$H(x)=\boxed{\dfrac16e^{6x-7}}$.
Vérification : $H'(x)=\dfrac16\times6e^{6x-7}=h(x)$.""",
    "a4": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $g(ax+b)\to\dfrac1aG(ax+b)$ avec $a=-3$, et $e^x\to e^x$.
$F(x)=\boxed{-\dfrac13e^{-3x}}$.
Vérification : $F'(x)=-\dfrac13\times(-3)e^{-3x}=f(x)$.""",
    "a5": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $u'u^4$ avec $u(x)=3x-1$, $u'(x)=3$, donc $f=\dfrac13u'u^4$ et $u'u^n\to\dfrac{u^{n+1}}{n+1}$.
$F(x)=\dfrac13\times\dfrac{(3x-1)^5}5=\boxed{\dfrac{(3x-1)^5}{15}}$.
Vérification : $F'(x)=\dfrac{5\times3(3x-1)^4}{15}=f(x)$.""",
    "a6": r"""Sur $\left]-\frac\pi6,\frac\pi6\right[$, $\cos(3x)\neq0$ et $f$ est continue, donc elle admet des primitives.
Forme reconnue : $g(ax+b)\to\dfrac1aG(ax+b)$ avec $a=3$, et $\dfrac1{\cos^2}\to\tan$.
$F(x)=\boxed{\dfrac13\tan(3x)}$.
Vérification : $F'(x)=\dfrac13\times\dfrac3{\cos^2(3x)}=f(x)$.""",
    "a7": r"""$x\mapsto e^{2x}$ est continue sur $[0,1]$.
Forme reconnue : $e^{ax}\to\dfrac1ae^{ax}$ avec $a=2$ (dérivée de $\frac12e^{2x}$ : $e^{2x}$).
$\displaystyle\int_0^1e^{2x}\,dx=\left[\frac12e^{2x}\right]_0^1=\frac12e^2-\frac12=\boxed{\frac{e^2-1}2}$.""",
    "a8": r"""Sur $\left]-\frac12,+\infty\right[$, $2x+1 > 0$ et $f$ est continue, donc elle admet des primitives.
Forme reconnue : $\dfrac{u'}u$ avec $u(x)=2x+1$, $u'(x)=2$, donc $f=\dfrac12\cdot\dfrac{u'}u$ et $\dfrac{u'}u\to\ln|u|$.
$F(x)=\dfrac12\ln|2x+1|=\boxed{\dfrac12\ln(2x+1)}$ car $2x+1 > 0$.
Vérification : $F'(x)=\dfrac12\times\dfrac2{2x+1}=f(x)$.""",
    "a9": r"""Sur $\left]-\frac14,+\infty\right[$, $4x+1 > 0$ et $f$ est continue, donc elle admet des primitives.
Forme reconnue : $\dfrac{u'}{\sqrt u}$ avec $u(x)=4x+1$, $u'(x)=4$, donc $f=\dfrac14\cdot\dfrac{u'}{\sqrt u}$ et $\dfrac{u'}{\sqrt u}\to2\sqrt u$.
$F(x)=\dfrac14\times2\sqrt{4x+1}=\boxed{\dfrac12\sqrt{4x+1}}$.
Vérification : $F'(x)=\dfrac12\times\dfrac4{2\sqrt{4x+1}}=f(x)$.""",
    # level 4: u' u^n
    "u1": r"""Sur $\mathbb R$, $f$ est continue, donc elle admet des primitives.
Forme reconnue : $u'u^3$ avec $u(x)=x^2+1$, $u'(x)=2x$, et $u'u^n\to\dfrac{u^{n+1}}{n+1}$.
$F(x)=\boxed{\dfrac{(x^2+1)^4}4}$.
Vérification : $F'(x)=\dfrac{4\times2x(x^2+1)^3}4=f(x)$.""",
    "u2": r"""Sur $\mathbb R$, $f_2$ est continue, donc elle admet des primitives.
Forme reconnue : $u(x)=x^3+x+1$, $u'(x)=3x^2+1$, donc $9x^2+3=3u'$ et $f_2=12u'u^2$.
$u'u^2\to\dfrac{u^3}3$, donc $F(x)=12\times\dfrac{(x^3+x+1)^3}3=\boxed{4(x^3+x+1)^3}$.
Vérification : $F'(x)=12(3x^2+1)(x^3+x+1)^2=4(9x^2+3)(x^3+x+1)^2=f_2(x)$.""",
    "u3": r"""$t\mapsto4t(2t^2+1)^4$ est continue sur $[0,1]$.
Forme reconnue : $u'u^4$ avec $u(t)=2t^2+1$, $u'(t)=4t$, et $u'u^n\to\dfrac{u^{n+1}}{n+1}$.
$I_2=\left[\dfrac{(2t^2+1)^5}5\right]_0^1=\dfrac{3^5}5-\dfrac15=\boxed{\dfrac{242}5}$.
Vérification : $\left(\dfrac{u^5}5\right)'=u'u^4=4t(2t^2+1)^4$.""",
    "u4": r"""$x\mapsto x\sqrt{x^2+1}$ est continue sur $[0,1]$.
Forme reconnue : $u(x)=x^2+1 > 0$, $u'(x)=2x$, donc $x\sqrt{x^2+1}=\dfrac12u'u^{1/2}$ et $u'u^{1/2}\to\dfrac23u^{3/2}$.
$I_9=\left[\dfrac13(x^2+1)^{3/2}\right]_0^1=\dfrac{2^{3/2}-1}3=\boxed{\dfrac{2\sqrt2-1}3}$.
Vérification : $\left(\dfrac13u^{3/2}\right)'=\dfrac12u'u^{1/2}=x\sqrt{x^2+1}$.""",
    "u5": r"""Sur $[1,2]$, $x-1\geqslant0$, donc $(x-1)\sqrt{x-1}=(x-1)^{3/2}$, continue.
Forme reconnue : $u'u^{3/2}$ avec $u(x)=x-1$, $u'(x)=1$, et $u'u^n\to\dfrac{u^{n+1}}{n+1}$.
$I=\left[\dfrac25(x-1)^{5/2}\right]_1^2=\dfrac25\times1-0=\boxed{\dfrac25}$.
Vérification : $\left(\dfrac25u^{5/2}\right)'=u'u^{3/2}=(x-1)\sqrt{x-1}$.""",
    "u6": r"""Sur $[0,1]$, $u(x)=x^3+3x+1\geqslant1 > 0$, donc l'intégrande est continue.
Forme reconnue : $u'(x)=3(x^2+1)$, donc $(x^2+1)\sqrt{u}=\dfrac13u'u^{1/2}$ et $u'u^{1/2}\to\dfrac23u^{3/2}$.
$I=\dfrac13\left[\dfrac23(x^3+3x+1)^{3/2}\right]_0^1=\dfrac29\left(5^{3/2}-1\right)=\boxed{\dfrac29(5\sqrt5-1)}$.
Vérification : $\left(\dfrac29u^{3/2}\right)'=\dfrac13u'u^{1/2}=(x^2+1)\sqrt{x^3+3x+1}$.""",
    "u7": r"""Sur $[0,1]$, $u(x)=x^4+2x+1\geqslant1 > 0$, donc l'intégrande est continue.
Forme reconnue : $u'(x)=4x^3+2=2(2x^3+1)$, donc l'intégrande vaut $\dfrac12u'u^{-3}$ et $u'u^{-3}\to-\dfrac1{2u^2}$.
$I=\dfrac12\left[-\dfrac1{2(x^4+2x+1)^2}\right]_0^1=\dfrac12\left(-\dfrac1{32}+\dfrac12\right)=-\dfrac1{64}+\dfrac14=\boxed{\dfrac{15}{64}}$.
Vérification : $\left(-\dfrac1{4u^2}\right)'=\dfrac{u'}{2u^3}=\dfrac{2x^3+1}{(x^4+2x+1)^3}$.""",
    "u8": r"""Sur $[0,1]$, $u(x)=x^2+1 > 0$, donc l'intégrande est continue.
Forme reconnue : $\dfrac{u'}{u^2}$ avec $u'(x)=2x$, et $\dfrac{u'}{u^2}\to-\dfrac1u$.
$I=\left[-\dfrac1{x^2+1}\right]_0^1=-\dfrac12+1=\boxed{\dfrac12}$.
Vérification : $\left(-\dfrac1u\right)'=\dfrac{u'}{u^2}=\dfrac{2x}{(x^2+1)^2}$.""",
    "u9": r"""Sur $\mathbb R$, $x^2+4 > 0$ et $f$ est continue, donc elle admet des primitives.
Forme reconnue : $u(x)=x^2+4$, $u'(x)=2x$, $f=\dfrac12\cdot\dfrac{u'}{\sqrt u}$ et $\dfrac{u'}{\sqrt u}\to2\sqrt u$.
$F(x)=\dfrac12\times2\sqrt{x^2+4}=\boxed{\sqrt{x^2+4}}$.
Vérification : $F'(x)=\dfrac{2x}{2\sqrt{x^2+4}}=f(x)$.""",
    # level 5: u'/u, u'e^u, u'/sqrt(u), arctan
    "l1": r"""$t\mapsto3te^{-t^2}$ est continue sur $[0,2]$.
Forme reconnue : $u'e^u$ avec $u(t)=-t^2$, $u'(t)=-2t$, donc $3te^{-t^2}=-\dfrac32u'e^u$ et $u'e^u\to e^u$.
$I_1=\left[-\dfrac32e^{-t^2}\right]_0^2=-\dfrac32e^{-4}+\dfrac32=\boxed{\dfrac32(1-e^{-4})}$.
Vérification : $\left(-\dfrac32e^{-t^2}\right)'=-\dfrac32\times(-2t)e^{-t^2}=3te^{-t^2}$.""",
    "l2": r"""$t\mapsto\dfrac{(\ln t)^2}t$ est continue sur $[1,e]$.
Forme reconnue : $u'u^2$ avec $u(t)=\ln t$, $u'(t)=\dfrac1t$, et $u'u^2\to\dfrac{u^3}3$.
$I_3=\left[\dfrac{(\ln t)^3}3\right]_1^e=\dfrac13-0=\boxed{\dfrac13}$.
Vérification : $\left(\dfrac{u^3}3\right)'=u'u^2=\dfrac{(\ln t)^2}t$.""",
    "l3": r"""Sur $[0,1]$, $u(x)=2x^2+4x+1\geqslant1 > 0$, donc l'intégrande est continue.
Forme reconnue : $u'(x)=4x+4=2(2x+2)$, donc l'intégrande vaut $\dfrac12\cdot\dfrac{u'}u$ et $\dfrac{u'}u\to\ln|u|$.
$I=\dfrac12\big[\ln(2x^2+4x+1)\big]_0^1=\dfrac12(\ln7-\ln1)=\boxed{\dfrac{\ln7}2}$.
Vérification : $\left(\dfrac12\ln u\right)'=\dfrac{u'}{2u}=\dfrac{2x+2}{2x^2+4x+1}$.""",
    "l4": r"""Sur $[0,1]$, $u(x)=x^3+6x+1\geqslant1 > 0$, donc l'intégrande est continue.
Forme reconnue : $u'(x)=3x^2+6=3(x^2+2)$, donc l'intégrande vaut $\dfrac13\cdot\dfrac{u'}u$ et $\dfrac{u'}u\to\ln|u|$.
$J=\dfrac13\big[\ln(x^3+6x+1)\big]_0^1=\dfrac13(\ln8-\ln1)=\dfrac{3\ln2}3=\boxed{\ln2}$.
Vérification : $\left(\dfrac13\ln u\right)'=\dfrac{u'}{3u}=\dfrac{x^2+2}{x^3+6x+1}$.""",
    "l5": r"""Sur $\left[\frac\pi6,\frac\pi3\right]$, $\cos x > 0$, donc $\tan$ est continue.
Forme reconnue : $\tan x=\dfrac{\sin x}{\cos x}=-\dfrac{u'}u$ avec $u(x)=\cos x$, et $\dfrac{u'}u\to\ln|u|$.
$I_4=\big[-\ln(\cos x)\big]_{\pi/6}^{\pi/3}=-\ln\dfrac12+\ln\dfrac{\sqrt3}2=\ln\sqrt3=\boxed{\dfrac{\ln3}2}$.
Vérification : $(-\ln\cos x)'=\dfrac{\sin x}{\cos x}=\tan x$.""",
    "l6": r"""Sur $]0,1]$, $u(t)=t^3+3t > 0$.
Forme reconnue : $u'(t)=3t^2+3=3(t^2+1)$, donc l'intégrande vaut $\dfrac13\cdot\dfrac{u'}{2\sqrt u}$ et $\dfrac{u'}{2\sqrt u}\to\sqrt u$.
$I_5=\dfrac13\big[\sqrt{t^3+3t}\big]_0^1=\dfrac13(2-0)=\boxed{\dfrac23}$.
Vérification : $\left(\dfrac13\sqrt u\right)'=\dfrac{u'}{6\sqrt u}=\dfrac{t^2+1}{2\sqrt{t^3+3t}}$.""",
    "l7": r"""$x\mapsto\dfrac{\arctan x}{1+x^2}$ est continue sur $[0,1]$.
Forme reconnue : $u'u$ avec $u(x)=\arctan x$, $u'(x)=\dfrac1{1+x^2}$, et $u'u\to\dfrac{u^2}2$.
$I_8=\left[\dfrac{\arctan^2x}2\right]_0^1=\dfrac12\left(\dfrac\pi4\right)^2=\boxed{\dfrac{\pi^2}{32}}$.
Vérification : $\left(\dfrac{u^2}2\right)'=u'u=\dfrac{\arctan x}{1+x^2}$.""",
    "l8": r"""Sur $\left[0,\frac\pi4\right]$, $u(x)=\cos x > 0$, donc l'intégrande est continue.
Forme reconnue : $u'(x)=-\sin x$, donc $\dfrac{\sin x}{\sqrt{\cos x}}=-2\cdot\dfrac{u'}{2\sqrt u}$ et $\dfrac{u'}{2\sqrt u}\to\sqrt u$.
$I_6=\big[-2\sqrt{\cos x}\big]_0^{\pi/4}=-2\sqrt{\dfrac{\sqrt2}2}+2=-2\times2^{-1/4}+2=\boxed{2-2^{3/4}}$.
Vérification : $\left(-2\sqrt{\cos x}\right)'=-2\times\dfrac{-\sin x}{2\sqrt{\cos x}}=\dfrac{\sin x}{\sqrt{\cos x}}$.""",
    "l9": r"""Sur $\left[-\frac\pi4,\frac\pi4\right]$, $\cos x\neq0$, donc l'intégrande est continue.
Forme reconnue : $u'u$ avec $u(x)=\tan x$, $u'(x)=1+\tan^2x$, et $u'u\to\dfrac{u^2}2$.
$I_7=\left[\dfrac{\tan^2x}2\right]_{-\pi/4}^{\pi/4}=\dfrac12-\dfrac12=\boxed{0}$.
Vérification : $\left(\dfrac{\tan^2x}2\right)'=\tan x\,(1+\tan^2x)$.""",
    "l10": r"""$x\mapsto\dfrac{2x}{1+x^4}$ est continue sur $[0,1]$.
Forme reconnue : $\dfrac{u'}{1+u^2}$ avec $u(x)=x^2$, $u'(x)=2x$, et $\dfrac{u'}{1+u^2}\to\arctan u$.
$I=\big[\arctan(x^2)\big]_0^1=\arctan1-\arctan0=\boxed{\dfrac\pi4}$.
Vérification : $\big(\arctan(x^2)\big)'=\dfrac{2x}{1+x^4}$.""",
    "l11": r"""$x\mapsto2x\cos(x^2)$ est continue sur $\left[0,\sqrt{\pi/2}\right]$.
Forme reconnue : $u'\cos u$ avec $u(x)=x^2$, $u'(x)=2x$, et $u'\cos u\to\sin u$.
$I=\big[\sin(x^2)\big]_0^{\sqrt{\pi/2}}=\sin\dfrac\pi2-\sin0=\boxed{1}$.
Vérification : $\big(\sin(x^2)\big)'=2x\cos(x^2)$.""",
    "l12": r"""$x\mapsto x\sin(x^2)$ est continue sur $[0,\sqrt\pi]$.
Forme reconnue : $u(x)=x^2$, $u'(x)=2x$, donc $x\sin(x^2)=\dfrac12u'\sin u$ et $u'\sin u\to-\cos u$.
$I=\left[-\dfrac12\cos(x^2)\right]_0^{\sqrt\pi}=-\dfrac12\cos\pi+\dfrac12\cos0=\dfrac12+\dfrac12=\boxed{1}$.
Vérification : $\left(-\dfrac12\cos(x^2)\right)'=\dfrac12\times2x\sin(x^2)=x\sin(x^2)$.""",
    # level 6: IPP polynomial x exponential
    "ie1": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le polynôme : $u(x)=x$, $u'(x)=1$, $v'(x)=e^x$, $v(x)=e^x$.
$I=\big[xe^x\big]_0^1-\displaystyle\int_0^1e^x\,dx$.
Crochet : $e-0=e$ ; intégrale restante : $[e^x]_0^1=e-1$.
$I=e-(e-1)=\boxed{1}$.""",
    "ie2": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le polynôme : $u(x)=x$, $u'(x)=1$, $v'(x)=e^{-x}$, $v(x)=-e^{-x}$.
$I=\big[-xe^{-x}\big]_0^1+\displaystyle\int_0^1e^{-x}\,dx$.
Crochet : $-e^{-1}$ ; intégrale restante : $\big[-e^{-x}\big]_0^1=1-e^{-1}$.
$I=-e^{-1}+1-e^{-1}=\boxed{1-\dfrac2e}$.""",
    "ie3": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le polynôme : $u(x)=2x+1$, $u'(x)=2$, $v'(x)=e^{2x}$, $v(x)=\dfrac12e^{2x}$.
$J=\left[\dfrac{(2x+1)e^{2x}}2\right]_0^1-\displaystyle\int_0^1e^{2x}\,dx$.
Crochet : $\dfrac{3e^2-1}2$ ; intégrale restante : $\left[\dfrac12e^{2x}\right]_0^1=\dfrac{e^2-1}2$.
$J=\dfrac{3e^2-1}2-\dfrac{e^2-1}2=\boxed{e^2}$.""",
    "ie4": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu(x)v'(x)\,dx=[u(x)v(x)]_a^b-\int_a^bu'(x)v(x)\,dx$.
On dérive le polynôme : $u(x)=3x+1$, $u'(x)=3$, $v'(x)=e^{2x}$, $v(x)=\dfrac12e^{2x}$.
$J=\left[\dfrac{(3x+1)e^{2x}}2\right]_0^1-\dfrac32\displaystyle\int_0^1e^{2x}\,dx$.
Crochet : $\dfrac{4e^2-1}2$ ; intégrale restante : $\left[\dfrac12e^{2x}\right]_0^1=\dfrac{e^2-1}2$.
$J=\dfrac{4e^2-1}2-\dfrac32\times\dfrac{e^2-1}2=\dfrac{8e^2-2-3e^2+3}4=\boxed{\dfrac{5e^2+1}4}$.""",
    "ie5": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le polynôme : $u(x)=2x+3$, $u'(x)=2$, $v'(x)=e^{3x}$, $v(x)=\dfrac13e^{3x}$.
$I=\left[\dfrac{(2x+3)e^{3x}}3\right]_0^1-\dfrac23\displaystyle\int_0^1e^{3x}\,dx$.
Crochet : $\dfrac{5e^3-3}3$ ; intégrale restante : $\left[\dfrac13e^{3x}\right]_0^1=\dfrac{e^3-1}3$.
$I=\dfrac{5e^3-3}3-\dfrac23\times\dfrac{e^3-1}3=\dfrac{15e^3-9-2e^3+2}9=\boxed{\dfrac{13e^3-7}9}$.""",
    # level 7: IPP polynomial x sin/cos
    "it1": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le polynôme : $u(x)=x$, $u'(x)=1$, $v'(x)=\sin x$, $v(x)=-\cos x$.
$I=\big[-x\cos x\big]_0^\pi+\displaystyle\int_0^\pi\cos x\,dx$.
Crochet : $-\pi\cos\pi-0=\pi$ ; intégrale restante : $[\sin x]_0^\pi=0$.
$I=\pi+0=\boxed{\pi}$.""",
    "it2": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le polynôme : $u(x)=x$, $u'(x)=1$, $v'(x)=\cos\dfrac x2$, $v(x)=2\sin\dfrac x2$.
$J=\left[2x\sin\dfrac x2\right]_0^{\pi/2}-\displaystyle\int_0^{\pi/2}2\sin\frac x2\,dx$.
Crochet : $\pi\sin\dfrac\pi4=\dfrac{\pi\sqrt2}2$ ; intégrale restante : $\left[-4\cos\dfrac x2\right]_0^{\pi/2}=-2\sqrt2+4$.
$J=\dfrac{\pi\sqrt2}2-(4-2\sqrt2)=\boxed{\dfrac{\pi\sqrt2}2+2\sqrt2-4}$.""",
    "it3": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le polynôme : $u(x)=2x+1$, $u'(x)=2$, $v'(x)=\sin(2x)$, $v(x)=-\dfrac12\cos(2x)$.
$J=\left[-\dfrac{(2x+1)\cos(2x)}2\right]_0^{\pi/4}+\displaystyle\int_0^{\pi/4}\cos(2x)\,dx$.
Crochet : $0-\left(-\dfrac12\right)=\dfrac12$ ; intégrale restante : $\left[\dfrac12\sin(2x)\right]_0^{\pi/4}=\dfrac12$.
$J=\dfrac12+\dfrac12=\boxed{1}$.""",
    "it4": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu(x)v'(x)\,dx=[u(x)v(x)]_a^b-\int_a^bu'(x)v(x)\,dx$.
On dérive le polynôme : $u(x)=x+1$, $u'(x)=1$, $v'(x)=\cos\dfrac x3$, $v(x)=3\sin\dfrac x3$.
$J=\left[3(x+1)\sin\dfrac x3\right]_0^\pi-3\displaystyle\int_0^\pi\sin\frac x3\,dx$.
Crochet : $3(\pi+1)\sin\dfrac\pi3=\dfrac{3\sqrt3}2(\pi+1)$ ; intégrale restante : $\left[-3\cos\dfrac x3\right]_0^\pi=-\dfrac32+3=\dfrac32$.
$J=\boxed{\dfrac{3\sqrt3}2(\pi+1)-\dfrac92}$.""",
    # level 8: IPP with ln
    "il1": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
$\ln$ n'a pas de primitive usuelle, on le dérive : $u(x)=\ln x$, $u'(x)=\dfrac1x$, $v'(x)=1$, $v(x)=x$.
$K=\big[x\ln x\big]_1^e-\displaystyle\int_1^e1\,dx$.
Crochet : $e\ln e-1\ln1=e$ ; intégrale restante : $e-1$.
$K=e-(e-1)=\boxed{1}$.""",
    "il2": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le $\ln$ : $u(x)=\ln x$, $u'(x)=\dfrac1x$, $v'(x)=x$, $v(x)=\dfrac{x^2}2$.
$I=\left[\dfrac{x^2\ln x}2\right]_1^e-\displaystyle\int_1^e\frac x2\,dx$.
Crochet : $\dfrac{e^2}2$ ; intégrale restante : $\left[\dfrac{x^2}4\right]_1^e=\dfrac{e^2-1}4$.
$I=\dfrac{e^2}2-\dfrac{e^2-1}4=\boxed{\dfrac{e^2+1}4}$.""",
    "il3": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le $\ln$ : $u(x)=\ln x$, $u'(x)=\dfrac1x$, $v'(x)=\dfrac1{\sqrt x}$, $v(x)=2\sqrt x$.
$K=\big[2\sqrt x\ln x\big]_1^e-\displaystyle\int_1^e\frac2{\sqrt x}\,dx$.
Crochet : $2\sqrt e$ ; intégrale restante : $\big[4\sqrt x\big]_1^e=4\sqrt e-4$.
$K=2\sqrt e-(4\sqrt e-4)=\boxed{4-2\sqrt e}$.""",
    "il4": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le $\ln$ : $u(x)=\ln x$, $u'(x)=\dfrac1x$, $v'(x)=\dfrac1{x^2}$, $v(x)=-\dfrac1x$.
$N=\left[-\dfrac{\ln x}x\right]_1^e+\displaystyle\int_1^e\frac{dx}{x^2}$.
Crochet : $-\dfrac1e$ ; intégrale restante : $\left[-\dfrac1x\right]_1^e=1-\dfrac1e$.
$N=-\dfrac1e+1-\dfrac1e=\boxed{1-\dfrac2e}$.""",
    # level 9: double IPP
    "dd1": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
1re IPP, on dérive le polynôme : $u(x)=x^2$, $u'(x)=2x$, $v'(x)=e^x$, $v(x)=e^x$.
$I=\big[x^2e^x\big]_0^1-2\displaystyle\int_0^1xe^x\,dx=e-2\int_0^1xe^x\,dx$.
2e IPP : $u(x)=x$, $u'(x)=1$, $v'(x)=e^x$, $v(x)=e^x$ : $\displaystyle\int_0^1xe^x\,dx=[xe^x]_0^1-\int_0^1e^x\,dx=e-(e-1)=1$.
$I=e-2\times1=\boxed{e-2}$.""",
    "dd2": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
1re IPP, on dérive le polynôme : $u(x)=x^2$, $u'(x)=2x$, $v'(x)=\sin x$, $v(x)=-\cos x$.
$L=\big[-x^2\cos x\big]_0^\pi+2\displaystyle\int_0^\pi x\cos x\,dx=\pi^2+2\int_0^\pi x\cos x\,dx$.
2e IPP : $u(x)=x$, $u'(x)=1$, $v'(x)=\cos x$, $v(x)=\sin x$ : $\displaystyle\int_0^\pi x\cos x\,dx=[x\sin x]_0^\pi-\int_0^\pi\sin x\,dx=0-2=-2$.
$L=\pi^2+2\times(-2)=\boxed{\pi^2-4}$.""",
    "dd3": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
1re IPP : $u(x)=\sin x$, $u'(x)=\cos x$, $v'(x)=e^x$, $v(x)=e^x$.
$M=\big[e^x\sin x\big]_0^\pi-\displaystyle\int_0^\pi e^x\cos x\,dx=0-\int_0^\pi e^x\cos x\,dx$.
2e IPP : $u(x)=\cos x$, $u'(x)=-\sin x$, $v'(x)=e^x$, $v(x)=e^x$ : $\displaystyle\int_0^\pi e^x\cos x\,dx=\big[e^x\cos x\big]_0^\pi+M=-e^\pi-1+M$.
Donc $M=e^\pi+1-M$, soit $2M=e^\pi+1$.
$M=\boxed{\dfrac{e^\pi+1}2}$.""",
    "dd4": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le polynôme : $u(x)=x$, $u'(x)=1$, $v'(x)=\dfrac1{\cos^2x}$, $v(x)=\tan x$.
$O=\big[x\tan x\big]_0^{\pi/4}-\displaystyle\int_0^{\pi/4}\tan x\,dx$.
Crochet : $\dfrac\pi4$ ; intégrale restante ($\cos x > 0$) : $\big[-\ln(\cos x)\big]_0^{\pi/4}=-\ln\dfrac{\sqrt2}2=\dfrac{\ln2}2$.
$O=\boxed{\dfrac\pi4-\dfrac{\ln2}2}$.""",
    # level 10: affine change of variable
    "ca1": r"""Changement de variable ($C^1$) : $t=1-x\iff x=1-t$, $dx=-dt$.
Bornes : $x=0\to t=1$ ; $x=1\to t=0$.
$\displaystyle\int_0^1x\sqrt{1-x}\,dx=\int_1^0(1-t)\sqrt t\,(-dt)=\int_0^1\left(t^{1/2}-t^{3/2}\right)dt$.
$=\left[\dfrac23t^{3/2}-\dfrac25t^{5/2}\right]_0^1=\dfrac23-\dfrac25=\boxed{\dfrac4{15}}$.""",
    "ca2": r"""Changement de variable ($C^1$) : $x=2t+1\iff t=\dfrac{x-1}2$, $dx=2\,dt$.
Bornes : $x=1\to t=0$ ; $x=2\sqrt3+1\to t=\sqrt3$.
$(x-1)^2+4=4t^2+4=4(t^2+1)$, donc $K=\displaystyle\int_0^{\sqrt3}\frac{2\,dt}{4(t^2+1)}=\frac12\int_0^{\sqrt3}\frac{dt}{1+t^2}$.
$K=\dfrac12\big[\arctan t\big]_0^{\sqrt3}=\dfrac12\times\dfrac\pi3=\boxed{\dfrac\pi6}$.""",
    "ca3": r"""Changement de variable ($C^1$) : $t=2x+1\iff x=\dfrac{t-1}2$, $dx=\dfrac{dt}2$.
Bornes : $x=0\to t=1$ ; $x=\dfrac12\to t=2$.
$4x^2=(t-1)^2$, donc $I=\displaystyle\int_1^2\frac{(t-1)^2}{t^2}\cdot\frac{dt}2=\frac12\int_1^2\left(1-\frac2t+\frac1{t^2}\right)dt$.
$I=\dfrac12\left[t-2\ln t-\dfrac1t\right]_1^2=\dfrac12\left(\dfrac32-2\ln2\right)=\boxed{\dfrac34-\ln2}$.""",
    # level 11: change of variable towards arctan
    "cr1": r"""Changement de variable ($C^1$) : $t=\dfrac x2\iff x=2t$, $dx=2\,dt$.
Bornes : $x=0\to t=0$ ; $x=2\to t=1$.
$x^2+4=4(t^2+1)$, donc $\displaystyle\int_0^2\frac{dx}{x^2+4}=\int_0^1\frac{2\,dt}{4(t^2+1)}=\frac12\int_0^1\frac{dt}{1+t^2}$.
$=\dfrac12\big[\arctan t\big]_0^1=\dfrac12\times\dfrac\pi4=\boxed{\dfrac\pi8}$.""",
    "cr2": r"""Changement de variable ($C^1$) : $t=\dfrac x{\sqrt3}\iff x=\sqrt3\,t$, $dx=\sqrt3\,dt$.
Bornes : $x=0\to t=0$ ; $x=1\to t=\dfrac1{\sqrt3}$.
$x^2+3=3(t^2+1)$, donc $J=\displaystyle\int_0^{1/\sqrt3}\frac{\sqrt3\,dt}{3(t^2+1)}=\frac1{\sqrt3}\int_0^{1/\sqrt3}\frac{dt}{1+t^2}$.
$J=\dfrac1{\sqrt3}\arctan\dfrac1{\sqrt3}=\dfrac1{\sqrt3}\times\dfrac\pi6=\boxed{\dfrac{\pi\sqrt3}{18}}$.""",
    "cr3": r"""Changement de variable ($C^1$) : $t=\dfrac x{\sqrt3}\iff x=\sqrt3\,t$, $dx=\sqrt3\,dt$.
Bornes : $x=0\to t=0$ ; $x=\sqrt3\to t=1$.
$3+x^2=3(1+t^2)$, donc $K=\displaystyle\int_0^1\frac{\sqrt3\,dt}{3(1+t^2)}=\frac1{\sqrt3}\int_0^1\frac{dt}{1+t^2}$.
$K=\dfrac1{\sqrt3}\arctan1=\dfrac{\pi}{4\sqrt3}=\boxed{\dfrac{\pi\sqrt3}{12}}$.""",
    "cr4": r"""Changement de variable ($C^1$) : $x=e^t\iff t=\ln x$, $dt=\dfrac{dx}x$.
Bornes : $t=0\to x=1$ ; $t=\ln\sqrt3\to x=\sqrt3$.
$\dfrac1{e^{-t}+e^t}=\dfrac1{\frac1x+x}=\dfrac x{1+x^2}$, donc $K=\displaystyle\int_1^{\sqrt3}\frac x{1+x^2}\cdot\frac{dx}x=\int_1^{\sqrt3}\frac{dx}{1+x^2}$.
$K=\arctan\sqrt3-\arctan1=\dfrac\pi3-\dfrac\pi4=\boxed{\dfrac\pi{12}}$.""",
    # level 12: change of variable with a root, ln, tan
    "cs1": r"""Changement de variable ($C^1$) : $t=\sqrt x\iff x=t^2$ ($t\geqslant0$), $dx=2t\,dt$.
Bornes : $x=0\to t=0$ ; $x=4\to t=2$.
$M=\displaystyle\int_0^22t\,e^t\,dt$.
IPP : $u(t)=t$, $u'(t)=1$, $v'(t)=e^t$, $v(t)=e^t$ : $\displaystyle\int_0^2te^t\,dt=[te^t]_0^2-\int_0^2e^t\,dt=2e^2-(e^2-1)=e^2+1$.
$M=2(e^2+1)=\boxed{2e^2+2}$.""",
    "cs2": r"""Changement de variable ($C^1$) : $t=\ln x\iff x=e^t$, $dx=e^t\,dt$.
Bornes : $x=1\to t=0$ ; $x=e\to t=1$.
$\dfrac{\ln x}{\sqrt x}=te^{-t/2}$, donc $K=\displaystyle\int_0^1te^{-t/2}e^t\,dt=\int_0^1te^{t/2}\,dt$.
IPP : $u(t)=t$, $u'(t)=1$, $v'(t)=e^{t/2}$, $v(t)=2e^{t/2}$ : $K=\big[2te^{t/2}\big]_0^1-2\displaystyle\int_0^1e^{t/2}\,dt=2\sqrt e-4(\sqrt e-1)$.
$K=\boxed{4-2\sqrt e}$.""",
    "cs3": r"""Changement de variable ($C^1$) : $t=\sqrt{x+2}\iff x=t^2-2$ ($t\geqslant0$), $dx=2t\,dt$.
Bornes : $x=-1\to t=1$ ; $x=1\to t=\sqrt3$.
$x+3=t^2+1$ et $\sqrt{x+2}=t$, donc $K=\displaystyle\int_1^{\sqrt3}\frac{2t\,dt}{(t^2+1)t}=2\int_1^{\sqrt3}\frac{dt}{1+t^2}$.
$K=2\big[\arctan t\big]_1^{\sqrt3}=2\left(\dfrac\pi3-\dfrac\pi4\right)=\boxed{\dfrac\pi6}$.""",
    "cs4": r"""Changement de variable ($C^1$) : $x=\tan t$, $dx=\dfrac{dt}{\cos^2t}$.
Bornes : $t=\dfrac\pi6\to x=\dfrac1{\sqrt3}$ ; $t=\dfrac\pi3\to x=\sqrt3$.
$\dfrac1{\sin t\cos t}=\dfrac1{\tan t\cos^2t}$, donc $\dfrac{dt}{\sin t\cos t}=\dfrac{dx}x$ et $N=\displaystyle\int_{1/\sqrt3}^{\sqrt3}\frac{dx}x$.
$N=\big[\ln x\big]_{1/\sqrt3}^{\sqrt3}=\ln\sqrt3-\ln\dfrac1{\sqrt3}=\boxed{\ln3}$ ($x > 0$).""",
    # level 14: exam + 20 %
    "h1": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
$\arctan$ se dérive en fraction rationnelle, on le dérive : $u(x)=\arctan x$, $u'(x)=\dfrac1{1+x^2}$, $v'(x)=1$, $v(x)=x$.
$I=\big[x\arctan x\big]_0^1-\displaystyle\int_0^1\frac x{1+x^2}\,dx$.
Crochet : $\dfrac\pi4$ ; intégrale restante ($\frac12\cdot\frac{u'}u$, $u=1+x^2 > 0$) : $\left[\dfrac12\ln(1+x^2)\right]_0^1=\dfrac{\ln2}2$.
$I=\boxed{\dfrac\pi4-\dfrac{\ln2}2}$.""",
    "h2": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
On dérive le $\ln$ : $u(x)=(\ln x)^2$, $u'(x)=\dfrac{2\ln x}x$, $v'(x)=1$, $v(x)=x$.
$I=\big[x(\ln x)^2\big]_1^e-2\displaystyle\int_1^e\ln x\,dx=e-2\int_1^e\ln x\,dx$.
2e IPP : $u(x)=\ln x$, $v'(x)=1$, $v(x)=x$ : $\displaystyle\int_1^e\ln x\,dx=[x\ln x]_1^e-\int_1^e1\,dx=e-(e-1)=1$.
$I=e-2\times1=\boxed{e-2}$.""",
    "h3": r"""Forme canonique : $x^2+2x+2=(x+1)^2+1$.
Changement de variable ($C^1$) : $t=x+1\iff x=t-1$, $dx=dt$.
Bornes : $x=0\to t=1$ ; $x=1\to t=2$.
$\displaystyle\int_0^1\frac{dx}{x^2+2x+2}=\int_1^2\frac{dt}{1+t^2}=\big[\arctan t\big]_1^2=\boxed{\arctan2-\frac\pi4}$.""",
    "h4": r"""Formule (IPP, $u$ et $v$ de classe $C^1$ sur $[a,b]$) : $\displaystyle\int_a^bu\,v'=[uv]_a^b-\int_a^bu'v$.
1re IPP : $u(x)=\cos x$, $u'(x)=-\sin x$, $v'(x)=e^{2x}$, $v(x)=\dfrac12e^{2x}$.
$I=\left[\dfrac12e^{2x}\cos x\right]_0^{\pi/2}+\dfrac12\displaystyle\int_0^{\pi/2}e^{2x}\sin x\,dx=-\dfrac12+\dfrac12J$.
2e IPP : $u(x)=\sin x$, $u'(x)=\cos x$, même $v$ : $J=\left[\dfrac12e^{2x}\sin x\right]_0^{\pi/2}-\dfrac12I=\dfrac{e^\pi}2-\dfrac12I$.
Donc $I=-\dfrac12+\dfrac{e^\pi}4-\dfrac14I$, soit $\dfrac54I=\dfrac{e^\pi}4-\dfrac12$.
$I=\boxed{\dfrac{e^\pi-2}5}$.""",
    "h5": r"""Changement de variable ($C^1$) : $t=\sqrt{x+1}\iff x=t^2-1$ ($t\geqslant0$), $dx=2t\,dt$.
Bornes : $x=0\to t=1$ ; $x=3\to t=2$.
$\dfrac x{\sqrt{x+1}}=\dfrac{t^2-1}t$, donc $I=\displaystyle\int_1^2\frac{t^2-1}t\cdot2t\,dt=2\int_1^2(t^2-1)\,dt$.
$I=2\left[\dfrac{t^3}3-t\right]_1^2=2\left(\dfrac23+\dfrac23\right)=\boxed{\dfrac83}$.""",
    "h6": r"""Changement de variable ($C^1$) : $t=\sqrt{e^x-1}\iff x=\ln(t^2+1)$, $dx=\dfrac{2t\,dt}{t^2+1}$.
Bornes : $x=0\to t=0$ ; $x=\ln2\to t=1$.
$I=\displaystyle\int_0^1t\cdot\frac{2t\,dt}{t^2+1}=2\int_0^1\frac{t^2}{1+t^2}\,dt=2\int_0^1\left(1-\frac1{1+t^2}\right)dt$.
$I=2\big[t-\arctan t\big]_0^1=2\left(1-\dfrac\pi4\right)=\boxed{2-\dfrac\pi2}$.""",
    # exam parts only
    "x5a": r"""Sur $]0,+\infty[$, la fonction est continue, donc elle admet des primitives.
Forme reconnue : $u'e^u$ avec $u(x)=\sqrt x$, $u'(x)=\dfrac1{2\sqrt x}$, donc $\dfrac{e^{\sqrt x}}{\sqrt x}=2u'e^u$.
$F(x)=\boxed{2e^{\sqrt x}}$.
Vérification : $F'(x)=2\times\dfrac1{2\sqrt x}e^{\sqrt x}=\dfrac{e^{\sqrt x}}{\sqrt x}$.""",
    "x5b": r"""Sur $\mathbb R$, $x^6+1 > 0$ et la fonction est continue, donc elle admet des primitives.
Forme reconnue : $\dfrac{u'}u$ avec $u(x)=x^6+1$, $u'(x)=6x^5$, donc $\dfrac{x^5}{x^6+1}=\dfrac16\cdot\dfrac{u'}u$.
$F(x)=\boxed{\dfrac16\ln(x^6+1)}$.
Vérification : $F'(x)=\dfrac16\times\dfrac{6x^5}{x^6+1}=\dfrac{x^5}{x^6+1}$.""",
    "x5c": r"""Sur $\mathbb R$, la fonction constante $\ln2$ est continue.
Forme reconnue : constante $c\to cx$.
$F(x)=\boxed{x\ln2}$.
Vérification : $F'(x)=\ln2$.""",
}
