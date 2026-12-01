"""Level path: S1 electronics, second partial (Thévenin / Norton equivalences, Millman), promo 2031.

Exercises come from `elec_circuits.POOL`, plus the TD 2 chains (official correction) and exercise 2 of January 2026.
"""
from . import elec_circuits as c
from .schema import Fil, Point, R, SrcI, SrcU, courant, fig, tension

SUBJECT = c.SUBJECT | {
    "id": "elec-s1-thevenin", "ordre": 505,
    "titre": "2e partiel : Thévenin, Norton, Millman",
    "td": "TD 2 et 3 d'électronique S1 (équivalences Thévenin/Norton, Millman)",
    "examens": ["Deuxième partiel d'électronique"],
}


def _rail(d, x0, x1, h=3):
    d += Fil().endpoints((x0, h), (x1, h))
    d += Fil().endpoints((x0, 0), (x1, 0))


def _charge(d, x, nom, u="U"):
    d += (r := R().endpoints((x, 3), (x, 0)).label(f"${nom}$", loc="bottom"))
    if u:
        tension(d, r, f"${u}$", sens=-1, ofst=1.1)


def _th(d, e, r, x=0):
    d += (s := SrcU().endpoints((x, 0), (x, 3)))
    tension(d, s, f"${e}$")
    d += R().endpoints((x, 3), (x + 3, 3)).label(f"${r}$")
    d += Fil().endpoints((x, 0), (x + 3, 0))


def _td2e1(d):
    _th(d, "E", "R")
    d += R().endpoints((3, 3), (3, 0)).label("$2R$", loc="bottom")
    d += R().endpoints((3, 3), (6, 3)).label("$R$")
    d += Fil().endpoints((3, 0), (6, 0))
    _charge(d, 6, "R")


def _td2e1_no(d):
    d += (s := SrcI().endpoints((0, 0), (0, 3)))
    courant(d, s, "$I_N$", debut=False, loc="bottom")
    _rail(d, 0, 4.5)
    d += R().endpoints((2.2, 3), (2.2, 0)).label("$R$", loc="bottom")
    d += R().endpoints((4.5, 3), (4.5, 0)).label("$2R$", loc="bottom")
    d += R().endpoints((4.5, 3), (7.5, 3)).label("$R$")
    d += Fil().endpoints((4.5, 0), (7.5, 0))
    _charge(d, 7.5, "R")


def _td2e1_no2(d):
    d += (s := SrcI().endpoints((0, 0), (0, 3)))
    courant(d, s, "$I_N$", debut=False, loc="bottom")
    _rail(d, 0, 3)
    d += R().endpoints((3, 3), (3, 0)).label(r"$\frac{2R}{3}$", loc="bottom")
    d += R().endpoints((3, 3), (6, 3)).label("$R$")
    d += Fil().endpoints((3, 0), (6, 0))
    _charge(d, 6, "R")


def _td2e1_th(d):
    _th(d, "E'", r"\frac{2R}{3}")
    d += R().endpoints((3, 3), (6, 3)).label("$R$")
    d += Fil().endpoints((3, 0), (6, 0))
    _charge(d, 6, "R")


def _td2e2(d):
    _th(d, "E", "R")
    _rail(d, 3, 8)
    d += (s := SrcI().endpoints((3, 3), (3, 0)))
    courant(d, s, "$I$", debut=False, loc="bottom")
    d += R().endpoints((5.5, 3), (5.5, 0)).label("$3R$", loc="bottom")
    _charge(d, 8, "5R")


def _td2e2_no(d):
    d += (s := SrcI().endpoints((0, 0), (0, 3)))
    courant(d, s, "$I_N$", debut=False, loc="bottom")
    _rail(d, 0, 9.5)
    d += R().endpoints((2.2, 3), (2.2, 0)).label("$R$", loc="bottom")
    d += (s := SrcI().endpoints((4.6, 3), (4.6, 0)))
    courant(d, s, "$I$", debut=False, loc="bottom")
    d += R().endpoints((7, 3), (7, 0)).label("$3R$", loc="bottom")
    _charge(d, 9.5, "5R")


def _x26e2(d):
    d += R().endpoints((0, 3), (0, 0)).label("$R$", loc="top")
    _rail(d, 0, 2)
    d += (s := SrcI().endpoints((2, 0), (2, 3)))
    courant(d, s, "$I_0$", debut=False, loc="bottom")
    d += R().endpoints((2, 3), (5, 3)).label("$R$")
    d += (s := SrcU().endpoints((5, 3), (8, 3)))
    tension(d, s, "$E$", sens=-1)
    d += Fil().endpoints((2, 0), (8, 0))
    _rail(d, 8, 13.4)
    d += R().endpoints((8, 3), (8, 0)).label("$6R$", loc="bottom")
    d += (s := SrcI().endpoints((10.6, 3), (10.6, 0)))
    courant(d, s, "$I_0$", debut=False, loc="bottom")
    d += Point().at((13.4, 3)).label("$A$", loc="right")
    d += Point().at((13.4, 0)).label("$B$", loc="right")
    _charge(d, 13.4, "4R")


F1 = fig(_td2e1, "Schéma du TD 2 : E en série avec R, 2R vers le bas, R en série, puis R de sortie (tension U)")
F1N = fig(_td2e1_no, "Schéma : source de courant IN en parallèle avec R et 2R, puis R en série et R de sortie (tension U)")
F1P = fig(_td2e1_no2, "Schéma : source de courant IN en parallèle avec 2R/3, puis R en série et R de sortie (tension U)")
F1T = fig(_td2e1_th, "Schéma : source E' en série avec 2R/3 puis R, et R de sortie (tension U)")
F2 = fig(_td2e2, "Schéma du TD 2 : E en série avec R, source de courant I vers le bas, 3R, puis 5R (tension U)")
F2N = fig(_td2e2_no, "Schéma : source IN vers le haut, R, source I vers le bas, 3R et 5R (tension U), tous en parallèle")
F3 = fig(_x26e2, "Schéma : R en parallèle avec I0 (vers le haut), puis R et source E (flèche vers la gauche) en série, puis 6R, source I0 (vers le bas) et 4R entre A et B (tension U)")

_TH_NO = r"Thévenin $(E,R)$ série $\leftrightarrow$ Norton $I_N=\dfrac ER$ parallèle avec le même $R$"
c._n("t1", r"But : trouver $U$. Étape 1 : je transforme $E$ en série avec $R$ en Norton. $I_N$ (en nombre de $\frac ER$) ?", "1", "1",
     r"Source de tension en série avec une résistance : c'est un Thévenin. Norton : $I_N=E/R$, et $R$ passe en parallèle. Je redessine.",
     r"""Équivalence Thévenin/Norton : $E$ en série avec $R$ devient $I_N$ en parallèle avec $R$.
$\boxed{I_N=\dfrac ER}$.""", _TH_NO, c.TD2 + ", montage 1", figure=F1)
c._n("t2", r"Étape 2 : $R$ et $2R$ sont maintenant en parallèle. Résistance équivalente (en nombre de $R$) ?", "Rational(2,3)", "Rational(2,3)",
     r"$\dfrac{R\times2R}{R+2R}=\dfrac{2R}3$. C'était impossible avant l'étape 1 : $R$ n'était pas en parallèle avec $2R$.",
     r"""$R$ et $2R$ sont en parallèle : $R'=\dfrac{R\times2R}{R+2R}$.
Donc $\boxed{R'=\dfrac{2R}3}$.""", c._A, c.TD2 + ", montage 1", figure=F1N)
c._n("t3", r"Étape 3 : je repasse en Thévenin, avec $I_N=\frac ER$. $E'$ (en nombre de $E$) ?", "Rational(2,3)", "Rational(2,3)",
     r"$E'=R'I_N=\dfrac{2R}3\times\dfrac ER=\dfrac23E$, en série avec $R'=\dfrac{2R}3$.",
     r"""Équivalence Norton/Thévenin : $E'=R'\,I_N=\dfrac{2R}3\times\dfrac ER$.
Donc $\boxed{E'=\dfrac23E}$, en série avec $\dfrac{2R}3$.""", _TH_NO, c.TD2 + ", montage 1", figure=F1P)
c._n("t4", r"Étape 4 : $E'=\frac23E$. $U$ (en nombre de $E$) ?", "Rational(2,3)*1/(Rational(2,3)+1+1)", "Rational(1,4)",
     r"Tout est en série : pont diviseur, $U=\dfrac{R}{\frac23R+R+R}\times\dfrac23E=\dfrac38\times\dfrac23E=\dfrac E4$.",
     r"""Les trois résistances sont en série : pont diviseur de tension, $U=\dfrac{R}{\frac23R+R+R}\,E'=\dfrac38\times\dfrac23E$.
Donc $\boxed{U=\dfrac E4}$.""", c._V, c.TD2 + ", montage 1", figure=F1T)
c._n("t5", r"But : trouver $U$. Tout se met en parallèle : quel générateur transformes-tu, en quoi ?", None, None,
     r"$E$ en série avec $R$ : Thévenin. Je le transforme en Norton, $I_N=\dfrac ER$ en parallèle avec $R$. La source $I$ est déjà une source de courant : je n'y touche pas.",
     r"""Équivalence Thévenin/Norton : $E$ en série avec $R$ devient $\boxed{I_N=\dfrac ER}$ en parallèle avec $R$.
La source $I$ reste telle quelle.""", _TH_NO, c.TD2 + ", montage 2", figure=F2)
c._n("t6", r"Étape 2 : $R$, $3R$ et $5R$ en parallèle. Résistance équivalente (en nombre de $R$) ?", "1/(1+Rational(1,3)+Rational(1,5))", "Rational(15,23)",
     r"$\dfrac1{R'}=\dfrac1R+\dfrac1{3R}+\dfrac1{5R}=\dfrac{15+5+3}{15R}=\dfrac{23}{15R}$, donc $R'=\dfrac{15}{23}R$.",
     r"""$R$, $3R$ et $5R$ sont en parallèle : $\dfrac1{R'}=\dfrac1R+\dfrac1{3R}+\dfrac1{5R}=\dfrac{23}{15R}$.
Donc $\boxed{R'=\dfrac{15}{23}R}$.""", r"$\dfrac1{R_{eq}}=\sum\dfrac1{R_i}$", c.TD2 + ", montage 2", duree=4, figure=F2N)
c._n("t7", r"Étape 3 : donner $U$ en fonction de $E$, $I$ et $R$, avec $R'=\frac{15}{23}R$ et $I_N=\frac ER$.", None, None,
     r"$I_N$ monte vers le haut du circuit, $I$ en descend : courant total $\dfrac ER-I$. Loi d'Ohm : $U=R'\left(\dfrac ER-I\right)=\dfrac{15}{23}(E-RI)$.",
     r"""Sources de courant en parallèle, de sens opposés : courant total $\dfrac ER-I$ dans $R'$.
Loi d'Ohm : $U=R'\left(\dfrac ER-I\right)=\dfrac{15}{23}R\left(\dfrac ER-I\right)$.
Donc $\boxed{U=\dfrac{15}{23}(E-RI)}$.""", _TH_NO + r" · $U=RI$", c.TD2 + ", montage 2", duree=5, figure=F2N)
c._n("jz1", r"Combien de nœuds, de branches et de mailles dans ce circuit ?", None, None, r"$3$ nœuds, $6$ branches, $10$ mailles.",
     r"""$\boxed{3\text{ nœuds, }6\text{ branches, }10\text{ mailles}}$.""", "nœud : au moins $3$ branches · branche : entre deux nœuds · maille : chemin fermé",
     c.X26 + ", ex. 2", duree=5, figure=F3)
c._n("jz2", r"Exprimer $U$ en fonction de $E$, $I_0$ et $R$.", None, None,
     r"Norton vers Thévenin à gauche, somme des tensions et des résistances en série, retour en Norton, somme des courants et des résistances en parallèle, loi d'Ohm : $U=-\dfrac6{11}(RI_0+E)$.",
     r"""On utilise les équivalences Thévenin/Norton, en refaisant le schéma à chaque étape.
$I_0$ en parallèle avec $R$ : Thévenin, $RI_0$ en série avec $R$.
En série avec $R$ et $E$ (sens opposé) : $RI_0-E$ en série avec $2R$.
Norton : source de courant $\dfrac{RI_0-E}{2R}$ en parallèle avec $2R$.
La deuxième source $I_0$ est de sens opposé : courant total $\dfrac{RI_0-E}{2R}-I_0=-\dfrac{RI_0+E}{2R}$.
$2R$, $6R$ et $4R$ sont en parallèle : $\dfrac1{R'}=\dfrac1{2R}+\dfrac1{6R}+\dfrac1{4R}=\dfrac{11}{12R}$, donc $R'=\dfrac{12R}{11}$.
Loi d'Ohm : $U=\dfrac{12R}{11}\times\left(-\dfrac{RI_0+E}{2R}\right)$, donc $\boxed{U=-\dfrac6{11}(RI_0+E)}$.""",
     _TH_NO + r" · $U=RI$", c.X26 + ", ex. 2 (7,5 points)", duree=20, figure=F3)

LEVELS = c.choisis(
    ("Générateurs réels, passer de Thévenin à Norton", ["equivalences"], "r61 r62 r63 r75 r67 r64", False),
    ("Trouver Thévenin et Norton d'un montage", ["equivalences"], "r65 r66 r71 r72 r73 r74 r76", False),
    ("Enchaîner les équivalences, pas à pas", ["equivalences"], "t1 t2 t3 t4 t5 t6 t7 r77", False),
    ("Théorème de Millman", ["millman"], "r81 r82 r83 r84 r85 r86", False),
    ("Niveau examen : octobre 2024 ex. 3, janvier 2026 ex. 2", ["equivalences"], "ry5 ry6 jz1 jz2", True),
)
NOTIONS = [
    {**c._np["equivalences"], "cours": F1 + "\n\n" + r"""Idée : deux boîtes différentes qui se comportent pareil vues de leurs deux bornes.

Thévenin : une source de tension $E$ en série avec $R$. Norton : une source de courant $I_N=\frac ER$ en parallèle avec le même $R$.

1. Je repère la source et la résistance collée à elle.
2. Série gênante : je passe en Norton. Parallèle gênant : je passe en Thévenin.
3. Je redessine le circuit.
4. J'associe : en parallèle, les courants s'additionnent (avec leur sens) ; en série, les tensions s'additionnent (avec leur sens).
5. Je recommence jusqu'à une seule maille, puis pont diviseur ou loi d'Ohm.

Directement : $E_{th}$ est la tension à vide (charge retirée). $R_{th}$ se calcule sources éteintes : source de tension remplacée par un fil, source de courant par un circuit ouvert. La résistance dont on cherche la tension ne se transforme jamais."""},
    c._np["millman"],
]
QUIZ = [q for q in c.QUIZ_POOL if q["notion"] in ("equivalences", "millman")]
EXTRA_PARTS = []
FORMULES = c.extrait(LEVELS, c.FORMULES_POOL)
COPIES = c.extrait(LEVELS, c.COPIES_POOL)
