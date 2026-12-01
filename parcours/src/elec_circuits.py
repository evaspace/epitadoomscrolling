"""Level path: S1 electronics, first partial (Ohm, nodes, meshes, equivalent resistance, dividers), promo 2031.

POOL holds every S1 continuous-regime exercise; this path, `elec_thevenin` (second partial) and the first levels of
`elec_sinus` (after Christmas) each pick theirs by id, so no path asks for what the next partial covers.


Calibrated on the Moodle course « S1 - Electronique - Promo 2030 » (`Concepts de base`, `Kit de survie régime sinusoïdal`),
TD1-4 and the B1 exams of October 2024 and October 2025 (`Examen1 Elec - InfoS1`). Exam circuits are redrawn as SVG
(`schema.py`, `FIGS`); every circuit is still described in words (series / parallel / node names) so that each
answer can be computed and the copy-for-AI text stays complete.
Units: V, A, Ω; k = 10^3 and m = 10^-3 are written inside the numbers (answers in the stated unit).
"""
import math

import schemdraw.elements as elm
from schemdraw.segments import Segment

from .schema import C, Fil, Inter, L, Point, R, SrcI, SrcU, ajoute, courant, fig, schema_echelle, tension

SUBJECT = {
    "id": "elec-s1-circuits",
    "ordre": 500,
    "matiere": "electronique",
    "semestre": "S1",
    "ecue": "Outils d'analyse de circuits",
    "titre": "1er partiel : nœuds, mailles, résistance équivalente",
    "chapitres_moodle": ["01_Outils d'analyse de circuits - Définitions, Lois et Théorèmes [2526_I_INF_FISE_S01_CN_OAC]", "02_Documents de cours", "05_Travaux Dirigés"],
    "td": "TD 1 d'électronique S1 (généralités, lois fondamentales)",
    "examens": ["Examen B1 d'électronique (octobre) et son rattrapage"],
}

NOTIONS_POOL = [
    {"id": "grandeurs", "titre": "Courant, tension, puissance",
     "formule": r"$Q=I\,t$ · $U_{AB}=V_A-V_B$ · $P=U\,I$ · $W=P\,t$ · récepteur : $U$ et $I$ en sens opposés · générateur : $U$ et $I$ dans le même sens",
     "exemple": r"$I=2$ A pendant $5$ s : $Q=10$ C",
     "cours": r"Le courant est un déplacement ordonné de charges (en ampères) ; la tension est une différence de potentiel entre deux points (en volts). Le courant qui entre dans un dipôle ressort du même dipôle avec la même intensité. Un dipôle reçoit de la puissance si $P=UI>0$ en convention récepteur."},
    {"id": "dipoles", "titre": "Dipôles : résistance, condensateur, bobine",
     "formule": r"$U=R\,I$ · $P=R\,I^2=U^2/R$ · $i=C\dfrac{du}{dt}$ · $u=L\dfrac{di}{dt}$ · interrupteur fermé : $U=0$ · ouvert : $I=0$ · en continu : condensateur $=$ circuit ouvert, bobine $=$ fil",
     "exemple": r"$R=2$ kΩ et $I=3$ mA : $U=6$ V",
     "cours": r"La loi d'Ohm lie la tension et le courant d'une résistance (effet Joule : $P=RI^2$). Un condensateur stocke des charges, une bobine stocke de l'énergie magnétique ; en régime continu établi, $du/dt=0$ et $di/dt=0$."},
    {"id": "kirchhoff", "titre": "Lois de Kirchhoff",
     "formule": r"nœuds : $\sum I_{\text{entrants}}=\sum I_{\text{sortants}}$ · mailles : $\sum U=0$ le long d'une maille orientée · mailles indépendantes $=b-n+1$",
     "exemple": r"$I_3=I_2+I_4$ au nœud $B$ ; $U_4+U_3-E=0$ dans la maille",
     "cours": r"Un nœud relie au moins trois branches ; une branche est la portion de circuit entre deux nœuds consécutifs ; une maille est un chemin fermé. La loi des nœuds exprime la conservation de la charge, la loi des mailles l'unicité du potentiel."},
    {"id": "association", "titre": "Associations de résistances",
     "formule": r"série : $R_{eq}=R_1+R_2$ (même courant) · parallèle : $\dfrac1{R_{eq}}=\dfrac1{R_1}+\dfrac1{R_2}$, deux résistances : $\dfrac{R_1R_2}{R_1+R_2}$ (même tension)",
     "exemple": r"$2$ kΩ en parallèle avec $2$ kΩ : $1$ kΩ",
     "cours": r"Deux dipôles sont en série s'ils sont parcourus par le même courant (ils ne sont pas simplement dans la même maille) ; ils sont en parallèle s'ils ont la même tension (même paire de nœuds). On remplace les associations pas à pas, en refaisant le schéma."},
    {"id": "diviseurs", "titre": "Ponts diviseurs",
     "formule": r"tension : $U_2=\dfrac{R_2}{R_1+R_2}E$ (résistances en série) · courant : $I_1=\dfrac{R_2}{R_1+R_2}I$ (résistances en parallèle)",
     "exemple": r"$E=15$ V, $R_1=1$ kΩ, $R_2=2$ kΩ : $U_2=10$ V",
     "cours": r"Le diviseur de tension s'applique à des résistances en série traversées par le même courant (sans courant de sortie), le diviseur de courant à des résistances en parallèle. Dans le diviseur de courant, le courant le plus grand passe dans la plus petite résistance."},
    {"id": "equivalences", "titre": "Générateurs réels, Thévenin et Norton",
     "formule": r"Thévenin : $E_{th}$ en série avec $R_{th}$ · Norton : $I_N$ en parallèle avec $R_N$ · $R_N=R_{th}$ · $E_{th}=R_{th}I_N$ · réel : $U=E-R\,I$ · $E_{th}$ : tension à vide · $I_N$ : courant de court-circuit",
     "exemple": r"$E=12$ V, $R=4$ Ω : $I_N=3$ A en parallèle avec $4$ Ω",
     "cours": r"Un réseau linéaire vu de deux bornes équivaut à un générateur de Thévenin (tension à vide, résistance obtenue en éteignant les sources : source de tension $\to$ fil, source de courant $\to$ circuit ouvert) ou de Norton. On enchaîne les équivalences pour simplifier un montage."},
    {"id": "millman", "titre": "Théorème de Millman",
     "formule": r"$V_A=\dfrac{\sum E_i/R_i+\sum \eta_i}{\sum 1/R_i}$ · branches $(E_i,R_i)$ ou résistances seules entre le nœud $A$ et la masse · $\eta_i$ : sources de courant entrant en $A$",
     "exemple": r"$E_1=12$ V, $R_1=2$ kΩ, $E_2=6$ V, $R_2=3$ kΩ, $R_3=6$ kΩ : $V_A=8$ V",
     "cours": r"Pour des branches en parallèle entre un nœud $A$ et une référence, la loi des nœuds donne le potentiel de $A$. Une branche sans source contribue seulement au dénominateur."},
    {"id": "sinus", "titre": "Grandeurs sinusoïdales",
     "formule": r"$u(t)=U_m\cos(\omega t+\varphi)$ · $\omega=2\pi f=\dfrac{2\pi}T$ · $U_{eff}=\dfrac{U_m}{\sqrt2}$ · valeur moyenne $=0$ · déphasage $\varphi=360°\dfrac{\Delta t}T$",
     "exemple": r"$f=50$ Hz : $T=20$ ms, $\omega=100\pi$ rad/s",
     "cours": r"Une grandeur sinusoïdale est définie par son amplitude, sa pulsation et sa phase à l'origine. La valeur efficace est celle d'une tension continue qui dissiperait la même puissance dans une résistance."},
    {"id": "complexes", "titre": "Impédances complexes",
     "formule": r"$Z_R=R$ · $Z_L=jL\omega$ · $Z_C=\dfrac1{jC\omega}$ · $|Z|=\sqrt{\text{Re}^2+\text{Im}^2}$ · $\omega_0=\dfrac1{\sqrt{LC}}$ · RC série : $\left|\dfrac{U_C}{U}\right|=\dfrac1{\sqrt{1+(RC\omega)^2}}$",
     "exemple": r"$L=10$ mH, $\omega=1000$ rad/s : $|Z_L|=10$ Ω",
     "cours": r"En régime sinusoïdal forcé, on remplace les grandeurs par leurs amplitudes complexes : les lois (Ohm, Kirchhoff, diviseurs, Thévenin, Millman) s'appliquent avec des impédances. Le module donne le rapport des amplitudes, l'argument le déphasage."},
]


def v(id, enonce, calc, ans, sol, src=None, duree=None):
    e = {"id": id, "kind": "value", "enonce": enonce, "calc": calc, "ans": ans, "sol": sol}
    if src:
        e["src"] = src
    if duree:
        e["duree"] = duree
    return e


def o(id, enonce, sol, src=None, duree=None):
    e = {"id": id, "kind": "open", "enonce": enonce, "sol": sol}
    if src:
        e["src"] = src
    if duree:
        e["duree"] = duree
    return e


X25 = "Examen B1 d'électronique, octobre 2025"
X24 = "Examen B1 d'électronique, octobre 2024"
TD1 = "TD 1 d'électronique (lois fondamentales)"
TD2 = "TD 2 d'électronique (Thévenin / Norton)"
TD3 = "TD 3 d'électronique (théorème de Millman)"
TD4 = "TD 4 d'électronique (régime sinusoïdal)"


# ---------------------------------------------------------------- circuit figures (redrawn from the exam subjects)

def _x24e2(d):
    d += (s := SrcU().endpoints((0, 0), (0, 5)))
    tension(d, s, "$2E$")
    d += (w := Fil().endpoints((0, 5), (2, 5)))
    courant(d, w, "$I$", debut=False)
    d += (r1 := R().endpoints((2, 5), (6, 5)).label("$R_1$", loc="bottom"))
    courant(d, r1, "$I_1$")
    d += Point().at((6, 5)).label("$A$", loc="top")
    d += (w := Fil().endpoints((9, 5), (6, 5)))
    courant(d, w, "$I'$", debut=False)
    d += (s := SrcU().endpoints((9, 0), (9, 5)))
    tension(d, s, "$E$", cote=False)
    d += (r3 := R().endpoints((6, 5), (6, 2.5)).label("$R_3$", loc="bottom"))
    courant(d, r3, "$I_3$", loc="bottom")
    d += Point().at((6, 2.5)).label("$B$", loc="right")
    d += (r2 := R().endpoints((6, 2.5), (2, 2.5)).label("$R_2$"))
    courant(d, r2, "$I_2$", debut=False)
    d += Fil().endpoints((2, 2.5), (2, 5))
    d += (r4 := R().endpoints((6, 2.5), (6, 0)).label("$R_4$", loc="bottom"))
    courant(d, r4, "$I_4$", debut=False, loc="bottom")
    d += Fil().endpoints((0, 0), (9, 0))


def _x24e31(d):
    d += (s := SrcI().endpoints((0, 0), (0, 5)))
    courant(d, s, "$I$", debut=False)
    d += Fil().endpoints((0, 5), (10, 5))
    d += (s := SrcU().endpoints((2.5, 5), (2.5, 2.5)))
    tension(d, s, "$2E$", cote=False)
    d += R().endpoints((2.5, 2.5), (2.5, 0)).label("$4R$", loc="bottom")
    d += Point().at((10, 5)).label("$A$", loc="right")
    d += (r := R().endpoints((10, 5), (10, 0)).label("$2R$", loc="bottom"))
    tension(d, r, "$U$", sens=-1, ofst=1)
    d += Point().at((10, 0)).label("$B$", loc="right")
    d += Fil().endpoints((0, 0), (4.5, 0))
    d += (s := SrcI().endpoints((4.5, 0), (7.5, 0)).label("$2I$", loc="bottom"))
    courant(d, s, "", debut=False)
    d += Fil().endpoints((7.5, 0), (10, 0))
    d += Fil().endpoints((4.5, 0), (4.5, 1.5))
    d += R().endpoints((4.5, 1.5), (7.5, 1.5)).label("$R$")
    d += Fil().endpoints((7.5, 1.5), (7.5, 0))


def _x24e31_th(d):
    d += (s := SrcU().endpoints((13, 0.5), (13, 4.5)))
    tension(d, s, "$E_{th}$")
    d += R().endpoints((13, 4.5), (17, 4.5)).label("$R_{th}$")
    d += Point().at((17, 4.5)).label("$A$", loc="right")
    d += (r := R().endpoints((17, 4.5), (17, 0.5)).label("$2R$", loc="bottom"))
    tension(d, r, "$U$", sens=-1, ofst=1)
    d += Point().at((17, 0.5)).label("$B$", loc="right")
    d += Fil().endpoints((17, 0.5), (13, 0.5))


def _x24e32(d):
    d += (s := SrcU().endpoints((0, 0), (0, 4)))
    tension(d, s, "$E$")
    d += R().endpoints((0, 4), (3, 4)).label("$4R$", loc="bottom")
    d += R().endpoints((3, 4), (3, 0)).label("$4R$", loc="bottom")
    d += R().endpoints((3, 4), (6, 4)).label("$R$", loc="bottom")
    d += Point().at((6, 4)).label("$A$", loc="top")
    d += (r := R().endpoints((6, 4), (6, 0)).label("$2R$", loc="top"))
    tension(d, r, "$U$", sens=-1)
    d += Point().at((6, 0)).label("$B$", loc="bottom")
    d += Fil().endpoints((6, 4), (9, 4))
    d += (s := SrcI().endpoints((9, 4), (9, 0)))
    courant(d, s, "$I$", debut=False)
    d += Fil().endpoints((0, 0), (3, 0))
    d += R().endpoints((3, 0), (6, 0)).label("$R$", loc="bottom")
    d += Fil().endpoints((6, 0), (9, 0))


def _x25e2(d):
    d += (s := SrcU().endpoints((0, 0), (0, 2)))
    tension(d, s, "$E$")
    d += Fil().endpoints((0, 2), (0, 4))
    d += (r1 := R().endpoints((0, 4), (5, 4)).label("$R_1$"))
    tension(d, r1, "$U$", sens=-1, cote=False, ofst=0.35)
    d += R().endpoints((0, 2.5), (5, 2.5)).label("$R_2$", loc="bottom")
    d += Fil().endpoints((5, 2.5), (5, 4))
    d += (w := Fil().endpoints((5, 4), (8, 4)))
    courant(d, w, "$I_4$", debut=False)
    d += R().endpoints((5, 2.5), (5, 0)).label("$R_3$", loc="bottom")
    d += R().endpoints((8, 4), (8, 0)).label("$R_4$", loc="bottom")
    d += Fil().endpoints((0, 0), (8, 0))


def _x25e3(d):
    d += (s := SrcU().endpoints((0, 0), (0, 6)))
    tension(d, s, "$E$")
    d += Fil().endpoints((0, 6), (8, 6))
    d += (r := R().endpoints((4, 3), (4, 6)).label("$6R$", loc="bottom"))
    tension(d, r, "$U_1$")
    d += (r := R().endpoints((4, 0), (4, 3)).label("$2R$", loc="bottom"))
    tension(d, r, "$U_3$")
    d += (r := R().endpoints((8, 3), (8, 6)).label("$6R$", loc="bottom"))
    tension(d, r, "$U_2$")
    d += Inter().endpoints((4, 3), (8, 3)).label("$K_2$", loc="bottom")
    d += Fil().endpoints((0, 0), (4, 0))
    d += Inter().endpoints((4, 0), (8, 0)).label("$K_1$", loc="bottom")
    d += Fil().endpoints((8, 0), (8, 3))


FIG_X24E2 = fig(_x24e2, "Schéma : source 2E à gauche, R1 en haut vers le nœud A, R3 de A vers B, R2 de B vers la gauche, R4 de B vers le bas, source E à droite ; courants I, I1, I2, I3, I4, I'")
FIG_X24E31 = (fig(_x24e31, "Schéma : source de courant I, branche 2E en série avec 4R, R en parallèle avec la source de courant 2I sur le fil du bas, 2R entre A et B (tension U)")
              + "\n\n" + fig(_x24e31_th, "Schéma équivalent demandé : source Eth en série avec Rth, chargée par 2R entre A et B (tension U)"))
FIG_X24E32 = fig(_x24e32, "Schéma : source E en série avec 4R, 4R vers le bas, R vers A, R sur le fil du bas vers B, 2R entre A et B (tension U), source de courant I de A vers B")
FIG_X25E2 = fig(_x25e2, "Schéma : source E, R1 et R2 en parallèle (tension U), puis R3 et R4 en parallèle vers la masse ; courant I4 dans R4")
FIG_X25E3 = fig(_x25e3, "Schéma : source E ; colonne du milieu 6R (U1) puis 2R (U3) ; colonne de droite 6R (U2) ; interrupteur K2 entre les milieux des colonnes, K1 entre les bas des colonnes")

# ---------------------------------------------------------------- simple circuits (literal labels: also valid for the variants)

def _dipole(make, u="U", i="I", nom="", bornes=("A", "B")):
    """One dipole between two terminals, receiver convention."""
    def draw(d):
        d += Point(open=True).at((0, 0)).label(f"${bornes[0]}$" if bornes else "", loc="left")
        d += (w := Fil().endpoints((0, 0), (1.5, 0)))
        if i:
            courant(d, w, f"${i}$", debut=False)
        d += (e := make().endpoints((1.5, 0), (4.5, 0)).label(f"${nom}$" if nom else "", loc="top"))
        if u:
            tension(d, e, f"${u}$", sens=-1, cote=False, ofst=0.7)
        d += Fil().endpoints((4.5, 0), (6, 0))
        d += Point(open=True).at((6, 0)).label(f"${bornes[1]}$" if bornes else "", loc="right")
    return draw


def _uab(sens, nom):
    def draw(d):
        d += Point(open=True).at((0, 0)).label("$A$", loc="left")
        d += (e := R().endpoints((0, 0), (4, 0)))
        tension(d, e, f"${nom}$", sens=sens, cote=False, ofst=0.7)
        d += Point(open=True).at((4, 0)).label("$B$", loc="right")
    return draw


def _ferme(d):
    d += Point(open=True).at((0, 0)).label("$A$", loc="left")
    d += Fil().endpoints((0, 0), (1.5, 0))
    d += Point().at((1.5, 0))
    d += (e := Fil().endpoints((1.5, 0), (3.5, 0)).label("$K$", loc="top"))
    d += Point().at((3.5, 0))
    tension(d, e, "$U$", sens=-1, cote=False, ofst=0.5)
    d += Fil().endpoints((3.5, 0), (5, 0))
    d += Point(open=True).at((5, 0)).label("$B$", loc="right")


def _noeud(d):
    for a, lab in (((-2.5, 0), "5 mA"), ((0, 2.5), "3 mA"), ((0, -2.5), "$I$")):
        d += (w := Fil().endpoints(a, (0, 0)))
        courant(d, w, lab)
    d += Point().at((0, 0))
    d += (w := Fil().endpoints((0, 0), (2.5, 0)))
    courant(d, w, "12 mA", debut=False)


def _serie(noms):
    def draw(d):
        d += Point(open=True).at((0, 0)).label("$A$", loc="left")
        for k, n in enumerate(noms):
            d += R().endpoints((3 * k, 0), (3 * k + 3, 0)).label(f"${n}$")
        d += Point(open=True).at((3 * len(noms), 0)).label("$B$", loc="right")
    return draw


def _parallele(noms):
    def draw(d):
        h = 1.7 * (len(noms) - 1)
        d += Point(open=True).at((-1, h / 2)).label("$A$", loc="left")
        d += Fil().endpoints((-1, h / 2), (0, h / 2))
        d += Fil().endpoints((0, 0), (0, h))
        d += Fil().endpoints((4, 0), (4, h))
        for k, n in enumerate(noms):
            d += R().endpoints((0, h - 1.7 * k), (4, h - 1.7 * k)).label(f"${n}$")
        d += Fil().endpoints((4, h / 2), (5, h / 2))
        d += Point(open=True).at((5, h / 2)).label("$B$", loc="right")
    return draw


def _r46(d):
    d += Point(open=True).at((-1, 1)).label("$A$", loc="left")
    d += Fil().endpoints((-1, 1), (0, 1))
    d += Fil().endpoints((0, 0), (0, 2))
    for k in range(4):
        d += R().endpoints((2.5 * k, 2), (2.5 * k + 2.5, 2)).label("10 Ω")
    d += R().endpoints((0, 0), (10, 0)).label("40 Ω")
    d += Fil().endpoints((10, 0), (10, 2))
    d += Fil().endpoints((10, 1), (11, 1))
    d += Point(open=True).at((11, 1)).label("$B$", loc="right")


def _div_courant(d):
    d += (s := SrcI().endpoints((0, 0), (0, 3)))
    courant(d, s, "$I$", debut=False)
    d += Fil().endpoints((0, 3), (6, 3))
    d += Fil().endpoints((0, 0), (6, 0))
    for x, k in ((3, 1), (6, 2)):
        d += (r := R().endpoints((x, 3), (x, 0)).label(f"$R_{k}$", loc="bottom"))
        courant(d, r, f"$I_{k}$")


def _thevenin(charge=None, e="E", r="R", u="U", courant_nom=None, r2=None):
    """Voltage source in series with a resistor, open terminals AB or a load between them."""
    def draw(d):
        d += (s := SrcU().endpoints((0, 0), (0, 3)))
        tension(d, s, f"${e}$")
        d += (z := R().endpoints((0, 3), (4, 3)).label(f"${r}$"))
        if courant_nom:
            courant(d, z, f"${courant_nom}$", debut=False)
        x = 4
        if r2:
            d += R().endpoints((4, 3), (7, 3)).label(f"${r2}$")
            x = 7
        d += Fil().endpoints((0, 0), (x, 0))
        d += Point(open=not charge).at((x, 3)).label("$A$", loc="top")
        d += Point(open=not charge).at((x, 0)).label("$B$", loc="bottom")
        d += (c := (R().label(f"${charge}$", loc="bottom") if charge else elm.Gap()).endpoints((x, 3), (x, 0)))
        if u:
            tension(d, c, f"${u}$", sens=-1, cote=False if not charge else True, ofst=0.7)
    return draw


def _ab(charge=None):
    """E, R1 in series, R2 between A and B, optional load R_L."""
    def draw(d):
        d += (s := SrcU().endpoints((0, 0), (0, 3)))
        tension(d, s, "$E$")
        d += R().endpoints((0, 3), (4, 3)).label("$R_1$")
        d += R().endpoints((4, 3), (4, 0)).label("$R_2$", loc="bottom")
        d += Fil().endpoints((4, 3), (6.5, 3))
        d += Fil().endpoints((0, 0), (6.5, 0))
        d += Point(open=not charge).at((6.5, 3)).label("$A$", loc="right")
        d += Point(open=not charge).at((6.5, 0)).label("$B$", loc="right")
        if charge:
            d += (r := R().endpoints((6.5, 3), (6.5, 0)).label(f"${charge}$", loc="bottom"))
            courant(d, r, "$I$")
    return draw


def _norton(i, r):
    def draw(d):
        d += (s := SrcI().endpoints((0, 0), (0, 3)))
        courant(d, s, f"${i}$", debut=False, loc="bottom")
        d += Fil().endpoints((0, 3), (5.5, 3))
        d += Fil().endpoints((0, 0), (5.5, 0))
        d += R().endpoints((3, 3), (3, 0)).label(f"${r}$", loc="bottom")
        d += Point(open=True).at((5.5, 3)).label("$A$", loc="right")
        d += Point(open=True).at((5.5, 0)).label("$B$", loc="right")
    return draw


def _millman(branches):
    """Branches between A (top rail) and the ground (bottom rail): (E, R), (None, R) or ('I', name) entering A."""
    def draw(d):
        for k, (e, r) in enumerate(branches):
            x = 3.2 * k
            if e == "I":
                d += (s := SrcI().endpoints((x, 0), (x, 5)))
                courant(d, s, f"${r}$", debut=False, loc="bottom")
            elif e is None:
                d += R().endpoints((x, 5), (x, 0)).label(f"${r}$", loc="bottom")
            else:
                d += (s := SrcU().endpoints((x, 0), (x, 2.4)))
                tension(d, s, f"${e}$")
                d += R().endpoints((x, 5), (x, 2.4)).label(f"${r}$", loc="bottom")
        w = 3.2 * (len(branches) - 1)
        fin = w + 1.5
        d += Fil().endpoints((0, 5), (fin, 5))
        d += Fil().endpoints((0, 0), (fin, 0))
        d += Point(open=True).at((fin, 5)).label("$A$", loc="right")
        d += elm.Ground().at((w / 2, 0))
    return draw


class _Courbe(elm.Element):
    def __init__(self, pts, ls="-", **kw):
        super().__init__(**kw)
        self.segments.append(Segment(pts, ls=ls))


def _sinusoide(dec=None):
    """u(t) over 1.5 period with T and U_m; with `dec`, a second curve i(t) late by dec periods."""
    def draw(d):
        P, A = 6, 1.6
        f = lambda x, x0: A * math.sin(2 * math.pi * (x - x0) / P)
        xs = [k * 0.06 for k in range(151)]
        d += elm.Line(arrow="->").endpoints((-0.5, 0), (10, 0)).label("$t$", loc="right")
        d += elm.Line(arrow="->").endpoints((0, -2.1), (0, 2.6))
        d += _Courbe([(x, f(x, 0)) for x in xs]).at((0, 0)).theta(0)
        d += elm.Label().at((2.6, 1.75)).label("$u(t)$")
        if dec:
            x0 = dec * P
            d += _Courbe([(x, 0.6 * f(x, x0)) for x in xs], ls="--").at((0, 0)).theta(0)
            d += elm.Label().at((4.3, 0.75)).label("$i(t)$")
            d += elm.Line(arrow="<->").endpoints((P, -0.35), (P + x0, -0.35)).label("$\\Delta t$", loc="bottom")
        else:
            d += elm.Line(arrow="<->").endpoints((1.5, 0), (1.5, A)).label("$U_m$", loc="bottom")
            d += elm.Line(arrow="<->").endpoints((0, -2.2), (P, -2.2)).label("$T$", loc="bottom")
            d += elm.Line(ls=":").endpoints((P, 0), (P, -2.2))
    return draw


def _x25e1(d):
    d += (s := SrcU().endpoints((0, 0), (0, 4)))
    tension(d, s, "$E$")
    d += (w := R().endpoints((0, 4), (4, 4)).label("$R_1$"))
    courant(d, w, "$I_1$", debut=False)
    d += Point().at((0, 4)).label("$A$", loc="top")
    d += Point().at((4, 4)).label("$B$", loc="bottom")
    d += Fil().endpoints((4, 4), (4, 6))
    d += (r := R().endpoints((8, 6), (4, 6)).label("$R_4$", loc="bottom"))
    courant(d, r, "$I_4$", debut=False)
    d += Fil().endpoints((8, 6), (8, 4))
    d += (r := R().endpoints((4, 4), (8, 4)).label("$R_5$", loc="bottom"))
    courant(d, r, "$I_5$", debut=False)
    d += Point().at((8, 4)).label("$C$", loc="right")
    d += (r := R().endpoints((4, 4), (4, 0)).label("$R_3$", loc="top"))
    courant(d, r, "$I_3$", debut=False)
    d += R().endpoints((8, 4), (8, 0)).label("$R_6$", loc="bottom")
    d += R().endpoints((0, 0), (4, 0)).label("$R_2$", loc="bottom")
    d += (w := Fil().endpoints((4, 0), (8, 0)))
    courant(d, w, "$I_6$", debut=False)
    d += Point().at((0, 0)).label("$G$", loc="bottom")
    d += Point().at((4, 0)).label("$F$", loc="bottom")
    d += Point().at((8, 0)).label("$D$", loc="bottom")


_DIP = "Schéma : dipôle entre A et B, courant I et tension U en convention récepteur"
FIG_R = fig(_dipole(R, nom="R"), "Schéma : résistance R entre A et B, courant I, tension U en convention récepteur")
FIG_C = fig(_dipole(C, u="u", i="i", nom="C"), "Schéma : condensateur C entre A et B, courant i, tension u en convention récepteur")
FIG_L = fig(_dipole(L, u="u", i="i", nom="L"), "Schéma : bobine L entre A et B, courant i, tension u en convention récepteur")
FIG_2P = fig(_parallele(["R_1", "R_2"]), "Schéma : R1 et R2 en parallèle entre A et B")
FIG_PDT = schema_echelle("E", [("s", "R", "R_1"), ("p", "R", "R_2")], "U_2")
FIG_PDC = fig(_div_courant, "Schéma : source de courant I qui alimente R1 (courant I1) et R2 (courant I2) en parallèle")
FIG_AB = fig(_ab(), "Schéma : source E, R1 en série, R2 entre les bornes A et B")
FIG_M2 = fig(_millman([("E_1", "R_1"), ("E_2", "R_2")]), "Schéma : branches E1-R1 et E2-R2 entre A et la masse")
FIG_SIN = fig(_sinusoide(), "Courbe : u(t) sinusoïdale, amplitude Um, période T")
FIG_RL = schema_echelle("u", [("s", "R", "R"), ("p", "L", "L")])

POOL = [
    {"n": 1, "titre": "Courant, tension, puissance", "notions": ["grandeurs"], "exos": [
        v("r11", r"Un courant de $2$ A traverse un fil pendant $5$ s. Charge transportée (en C) ?", "2*5", "10", r"$Q=It=10$ C.", duree=1),
        v("r12", r"Un courant de $3$ mA circule pendant $2$ s. Charge en mC ?", "3*2", "6", r"$Q=It=6$ mC.", duree=1),
        v("r13", r"Une tension de $12$ V et un courant de $0{,}5$ A. Puissance reçue (en W) ?", "12*Rational(1,2)", "6", r"$P=UI=6$ W.", duree=1),
        v("r14", r"Puissance de $6$ W pendant $10$ s. Énergie (en J) ?", "6*10", "60", r"$W=Pt=60$ J.", duree=1),
        v("r15", r"$V_A=5$ V et $V_B=2$ V. Tension $U_{AB}$ (en V) ?", "5-2", "3", r"$U_{AB}=V_A-V_B=3$ V.", duree=1),
        v("r16", r"$V_A=1$ V et $V_B=4$ V. Tension $U_{BA}$ (en V) ?", "4-1", "3", r"$U_{BA}=V_B-V_A=3$ V.", duree=1),
        o("r17", r"Rappeler les conventions récepteur et générateur : sens relatif de $U$ et de $I$, signe de la puissance $UI$.",
          r"Convention récepteur : $U$ et $I$ en sens opposés ; $P=UI>0$ signifie que le dipôle reçoit de la puissance. Convention générateur : $U$ et $I$ dans le même sens ; $P=UI>0$ signifie qu'il en fournit. Le courant qui entre dans un dipôle ressort avec la même intensité.", src=X25 + ", ex. 1", duree=4),
    ]},
    {"n": 2, "titre": "Loi d'Ohm et dipôles", "notions": ["dipoles", "grandeurs"], "exos": [
        v("r21", r"Une résistance de $2$ kΩ est traversée par $3$ mA. Tension (en V) ?", "2*3", "6", r"$U=RI=2\,\text{kΩ}\times3\,\text{mA}=6$ V.", duree=1),
        v("r22", r"Une résistance de $5$ kΩ sous $10$ V. Courant (en mA) ?", "10/5", "2", r"$I=U/R=2$ mA.", duree=1),
        v("r23", r"Une résistance de $100$ Ω parcourue par $0{,}1$ A. Puissance dissipée (en W) ?", "100*Rational(1,10)**2", "1", r"$P=RI^2=100\times0{,}01=1$ W.", duree=2),
        v("r24", r"Condensateur de $1\,\mu$F : $du/dt=1000$ V/s. Courant (en mA) ?", "1*1000/1000", "1", r"$i=C\,du/dt=10^{-6}\times10^3=10^{-3}$ A $=1$ mA.", duree=2),
        v("r25", r"Bobine de $10$ mH : $di/dt=200$ A/s. Tension (en V) ?", "10*200/1000", "2", r"$u=L\,di/dt=0{,}01\times200=2$ V.", duree=2),
        v("r26", r"Tension aux bornes d'un interrupteur fermé (en V) ?", "0", "0", r"Un interrupteur fermé est un fil : $U=0$.", duree=1),
        o("r27", r"En régime continu établi, par quoi peut-on remplacer un condensateur ? une bobine ? Pourquoi ?",
          r"Condensateur : circuit ouvert, car $i=C\,du/dt=0$ quand $u$ est constante. Bobine : fil (court-circuit), car $u=L\,di/dt=0$ quand $i$ est constant.", duree=4),
    ]},
    {"n": 3, "titre": "Lois de Kirchhoff", "notions": ["kirchhoff", "dipoles"], "exos": [
        v("r31", r"Au nœud $B$ : $I_3=I_2+I_4$ avec $I_3=2$ mA et $I_4=7$ mA. $I_2$ (en mA) ?", "2-7", "-5", r"$I_2=I_3-I_4=-5$ mA : le courant circule en sens contraire de la flèche.", src=X24 + ", ex. 2", duree=2),
        v("r32", r"Même circuit : $R_2=2$ kΩ traversée par $I_2=-5$ mA. $U_2$ (en V) ?", "2*(-5)", "-10", r"$U_2=R_2I_2=-10$ V.", src=X24 + ", ex. 2", duree=2),
        v("r33", r"Même circuit : $U_3=4$ V et $I_3=2$ mA. $R_3$ (en kΩ) ?", "4/2", "2", r"$R_3=U_3/I_3=2$ kΩ.", src=X24 + ", ex. 2", duree=2),
        v("r34", r"Même circuit : $E=6$ V et la maille $E\to R_3\to R_4$ donne $U_4+U_3-E=0$ ; $U_3=4$ V. $U_4$ (en V) ?", "6-4", "2", r"$U_4=E-U_3=2$ V.", src=X24 + ", ex. 2", duree=2),
        v("r35", r"Trois courants arrivent à un nœud : $5$ mA, $3$ mA et $I$ ; un seul sort : $12$ mA. $I$ (en mA) ?", "12-5-3", "4", r"$5+3+I=12$ donc $I=4$ mA.", duree=2),
        v("r36", r"Circuit à $4$ nœuds et $6$ branches. Nombre de mailles indépendantes ?", "6-4+1", "3", r"$b-n+1=6-4+1=3$.", src=X24 + ", ex. 2", duree=2),
        o("r37", r"Dans le montage $E$, $R_1$, $R_2$ en série, deux dipôles appartiennent à la même maille : sont-ils forcément en série ? Justifier.",
          r"Non. Deux dipôles sont en série s'ils sont traversés par le même courant, c'est-à-dire sans nœud entre eux. Appartenir à la même maille ne suffit pas : si un nœud sépare les deux, les courants peuvent différer.", src=X25 + ", ex. 1", duree=4),
    ]},
    {"n": 4, "titre": "Associations de résistances", "notions": ["association", "kirchhoff"], "exos": [
        v("r41", r"$R_1=2$ kΩ en série avec $R_2=3$ kΩ. $R_{eq}$ (en kΩ) ?", "2+3", "5", r"$R_{eq}=R_1+R_2=5$ kΩ.", duree=1),
        v("r42", r"$2$ kΩ en parallèle avec $2$ kΩ. $R_{eq}$ (en kΩ) ?", "2*2/(2+2)", "1", r"$\dfrac{R_1R_2}{R_1+R_2}=1$ kΩ.", duree=1),
        v("r43", r"$6$ kΩ en parallèle avec $3$ kΩ. $R_{eq}$ (en kΩ) ?", "6*3/(6+3)", "2", r"$\dfrac{18}{9}=2$ kΩ.", duree=1),
        v("r44", r"Trois résistances de $6$ Ω, $3$ Ω et $2$ Ω en parallèle. $R_{eq}$ (en Ω) ?", "1/(Rational(1,6)+Rational(1,3)+Rational(1,2))", "1", r"$1/R_{eq}=\tfrac16+\tfrac13+\tfrac12=1$ donc $R_{eq}=1$ Ω.", duree=2),
        v("r45", r"$R_1=R_2=2$ kΩ en parallèle, puis en série avec $R_3=R_4=1$ kΩ en parallèle. $R_{eq}$ (en kΩ) ?", "2*2/(2+2)+1*1/(1+1)", "Rational(3,2)", r"$R_{12}=1$ kΩ, $R_{34}=0{,}5$ kΩ, $R_{eq}=R_{12}+R_{34}=1{,}5$ kΩ.", src=X25 + ", ex. 2", duree=3),
        v("r46", r"Quatre résistances de $10$ Ω en série, l'ensemble en parallèle avec $40$ Ω. $R_{eq}$ (en Ω) ?", "40*40/(40+40)", "20", r"Série : $40$ Ω ; parallèle avec $40$ Ω : $20$ Ω.", duree=2),
        o("r47", r"Citer les deux critères pour reconnaître des résistances en série et en parallèle, puis en déduire la méthode de réduction d'un circuit.",
          r"Série : même courant (aucun nœud entre elles). Parallèle : même tension (mêmes deux nœuds). Méthode : repérer une association évidente, la remplacer par la résistance équivalente, refaire le schéma, recommencer jusqu'à une seule résistance $R_{eq}$.", src=X25 + ", ex. 2", duree=5),
    ]},
    {"n": 5, "titre": "Ponts diviseurs", "notions": ["diviseurs", "association"], "exos": [
        v("r51", r"$E=15$ V, $R_1=1$ kΩ en série avec $R_2=2$ kΩ. Tension aux bornes de $R_2$ (en V) ?", "15*2/(1+2)", "10", r"$U_2=\dfrac{R_2}{R_1+R_2}E=10$ V.", duree=2),
        v("r52", r"Un courant $I=9$ mA se partage entre $R_1=1$ kΩ et $R_2=2$ kΩ en parallèle. Courant dans $R_1$ (en mA) ?", "9*2/(1+2)", "6", r"$I_1=\dfrac{R_2}{R_1+R_2}I=6$ mA.", duree=2),
        v("r53", r"Même montage : courant dans $R_2$ (en mA) ?", "9*1/(1+2)", "3", r"$I_2=\dfrac{R_1}{R_1+R_2}I=3$ mA.", duree=2),
        v("r54", r"$E=15$ V ; $R_1=R_2=2$ kΩ en parallèle, en série avec $R_3=R_4=1$ kΩ en parallèle. Tension $U$ aux bornes de $R_1\parallel R_2$ (en V) ?", "15*1/(1+Rational(1,2))", "10", r"$U=\dfrac{R_{12}}{R_{12}+R_{34}}E=\dfrac{1}{1{,}5}\times15=10$ V.", src=X25 + ", ex. 2", duree=3),
        v("r55", r"Même montage : courant $I_4$ dans $R_4$ (en mA) ?", "(15-10)/1", "5", r"Tension aux bornes de $R_3\parallel R_4$ : $E-U=5$ V ; $I_4=5\text{ V}/1\text{ kΩ}=5$ mA.", src=X25 + ", ex. 2", duree=3),
        v("r56", r"Diviseur $E=12$ V, $R_1=R_2=1$ kΩ (sortie sur $R_2$, à vide : $6$ V). On branche une charge de $1$ kΩ en parallèle sur $R_2$. Nouvelle tension de sortie (en V) ?", "12*Rational(1,2)/(1+Rational(1,2))", "4", r"$R_2\parallel R_c=0{,}5$ kΩ : $U=\dfrac{0{,}5}{1+0{,}5}\times12=4$ V au lieu de $6$ V.", duree=3),
        o("r57", r"Établir la formule du diviseur de tension pour deux résistances en série sous $E$.",
          r"Même courant $I=\dfrac{E}{R_1+R_2}$ dans les deux résistances (association série). Loi d'Ohm : $U_2=R_2I=\dfrac{R_2}{R_1+R_2}E$.", duree=4),
    ]},
    {"n": 6, "titre": "Générateurs réels et équivalences", "notions": ["equivalences", "dipoles"], "exos": [
        v("r61", r"Générateur réel : $E=12$ V, $r=2$ Ω, courant débité $3$ A. Tension de sortie (en V) ?", "12-2*3", "6", r"$U=E-rI=6$ V.", duree=1),
        v("r62", r"Thévenin $E=12$ V, $R=4$ Ω. Courant de Norton $I_N$ (en A) ?", "12/4", "3", r"$I_N=E/R=3$ A (avec $R_N=4$ Ω en parallèle).", duree=1),
        v("r63", r"Norton $I_N=2$ A, $R=5$ Ω. Tension de Thévenin (en V) ?", "2*5", "10", r"$E_{th}=R\,I_N=10$ V.", duree=1),
        v("r64", r"Thévenin $E=10$ V, $R=5$ Ω, chargé par $R_c=5$ Ω. Tension aux bornes de la charge (en V) ?", "10*5/(5+5)", "5", r"Diviseur de tension : $U=\dfrac{R_c}{R+R_c}E=5$ V.", duree=2),
        v("r65", r"Générateur de tension $E=6$ V avec $R_1=3$ Ω en série ; $R_2=6$ Ω en parallèle sur la sortie. Tension de Thévenin vue de la sortie (en V) ?", "6*6/(3+6)", "4", r"Tension à vide : diviseur $\dfrac{R_2}{R_1+R_2}E=4$ V.", duree=2),
        v("r66", r"Même montage : résistance de Thévenin (source éteinte) (en Ω) ?", "3*6/(3+6)", "2", r"$R_{th}=R_1\parallel R_2=2$ Ω.", duree=2),
        o("r67", r"Indiquer comment « éteindre » une source de tension idéale et une source de courant idéale pour calculer $R_{th}$.",
          r"Source de tension idéale éteinte : remplacée par un fil (court-circuit, $E=0$). Source de courant idéale éteinte : remplacée par un circuit ouvert ($\eta=0$).", src=TD2, duree=3),
    ]},
    {"n": 7, "titre": "Thévenin et Norton : calculs", "notions": ["equivalences", "diviseurs"], "exos": [
        v("r71", r"Source $E=12$ V, $R_1=6$ Ω en série, $R_2=3$ Ω entre les bornes $A$ et $B$. Tension de Thévenin $E_{th}$ de $AB$ (en V) ?", "12*3/(6+3)", "4", r"$E_{th}=\dfrac{R_2}{R_1+R_2}E=4$ V.", src=TD2, duree=3),
        v("r72", r"Même montage : $R_{th}$ de $AB$ (en Ω) ?", "6*3/(6+3)", "2", r"$R_{th}=R_1\parallel R_2=2$ Ω.", src=TD2, duree=2),
        v("r73", r"Même montage : courant de Norton $I_N$ (en A) ?", "4/2", "2", r"$I_N=E_{th}/R_{th}=2$ A (on retrouve $E/R_1=2$ A).", src=TD2, duree=2),
        v("r74", r"Même montage chargé par $R_L=2$ Ω entre $A$ et $B$. Courant dans $R_L$ (en A) ?", "4/(2+2)", "1", r"$I=\dfrac{E_{th}}{R_{th}+R_L}=1$ A.", src=TD2, duree=2),
        v("r75", r"Source de courant $I=3$ A en parallèle avec $R_1=4$ Ω. Tension $E$ de son équivalent de Thévenin (en V) ?", "3*4", "12", r"$E=R_1I=12$ V en série avec $R_1=4$ Ω.", duree=2),
        v("r76", r"On place $R_2=4$ Ω en série avec cet équivalent de Thévenin. Résistance de Thévenin totale (en Ω) ?", "4+4", "8", r"$R_1+R_2=8$ Ω.", duree=1),
        o("r77", r"Expliquer la méthode générale d'enchaînement des équivalences Thévenin/Norton sur un circuit à plusieurs branches (exemple du sujet d'octobre 2024).",
          r"1. Transformer chaque générateur de Thévenin en Norton (ou l'inverse) pour obtenir des branches de même type. 2. Regrouper les résistances en parallèle et additionner les sources de courant en parallèle (en tenant compte du sens). 3. Revenir en Thévenin : $E_{th}=R_{eq}\,I_{eq}$. 4. Terminer avec un diviseur de tension. Dans le sujet : $E_{th}=2RI-2E$, $R_{th}=5R$, puis $U=\dfrac47(RI-E)$.", src=X24 + ", ex. 3", duree=12),
    ]},
    {"n": 8, "titre": "Théorème de Millman", "notions": ["millman", "equivalences"], "exos": [
        v("r81", r"Entre $A$ et la masse : $(E_1=12$ V, $R_1=2$ kΩ$)$, $(E_2=6$ V, $R_2=3$ kΩ$)$ et $R_3=6$ kΩ. $V_A$ (en V) ?", "(12/2+6/3)/(Rational(1,2)+Rational(1,3)+Rational(1,6))", "8", r"Numérateur : $6+2=8$ mA ; dénominateur : $\tfrac12+\tfrac13+\tfrac16=1$ mS ; $V_A=8$ V.", src=TD3, duree=4),
        v("r82", r"Entre $A$ et la masse : $(E=10$ V, $R=5$ kΩ$)$, $R_3=5$ kΩ et une source de courant de $2$ mA entrant en $A$. $V_A$ (en V) ?", "(10/5+2)/(Rational(1,5)+Rational(1,5))", "10", r"Numérateur : $2+2=4$ mA ; dénominateur : $0{,}4$ mS ; $V_A=10$ V.", src=TD3, duree=4),
        v("r83", r"Deux branches $(E,R)$ identiques entre $A$ et la masse. $V_A$ avec $E=9$ V (en V) ?", "(9/1+9/1)/(1+1)", "9", r"Deux sources identiques en parallèle : $V_A=E=9$ V.", duree=2),
        v("r84", r"Entre $A$ et la masse : $(E=10$ V, $R=1$ kΩ$)$ et $(E'=-10$ V, $R'=1$ kΩ$)$. $V_A$ (en V) ?", "(10-10)/(1+1)", "0", r"Les courants se compensent : $V_A=0$.", duree=2),
        v("r85", r"Entre $A$ et la masse : $(E=12$ V, $R=4$ kΩ$)$ seule. $V_A$ (en V) ?", "(12/4)/(Rational(1,4))", "12", r"Aucun courant ne circule (rien d'autre) : $V_A=E$.", duree=2),
        o("r86", r"Démontrer la formule de Millman pour deux branches $(E_1,R_1)$ et $(E_2,R_2)$ entre $A$ et la masse.",
          r"Loi des nœuds en $A$ : $\dfrac{E_1-V_A}{R_1}+\dfrac{E_2-V_A}{R_2}=0$. On regroupe : $V_A\left(\dfrac1{R_1}+\dfrac1{R_2}\right)=\dfrac{E_1}{R_1}+\dfrac{E_2}{R_2}$, d'où $V_A=\dfrac{E_1/R_1+E_2/R_2}{1/R_1+1/R_2}$.", src=TD3, duree=6),
    ]},
    {"n": 9, "titre": "Grandeurs sinusoïdales", "notions": ["sinus"], "exos": [
        v("r91", r"Fréquence $50$ Hz. Période (en ms) ?", "1000/50", "20", r"$T=1/f=20$ ms.", src=TD4, duree=1),
        v("r92", r"Période $2$ ms. Fréquence (en Hz) ?", "1000/2", "500", r"$f=1/T=500$ Hz.", src=TD4, duree=1),
        v("r93", r"Fréquence $50$ Hz. Pulsation en unités de $\pi$ rad/s ?", "2*50", "100", r"$\omega=2\pi f=100\pi$ rad/s.", src=TD4, duree=1),
        v("r94", r"Amplitude $U_m=10\sqrt2$ V. Valeur efficace (en V) ?", "10*sqrt(2)/sqrt(2)", "10", r"$U_{eff}=U_m/\sqrt2=10$ V.", src=TD4, duree=1),
        v("r95", r"Valeur efficace $230$ V. Amplitude $U_m$ (en V) ?", "230*sqrt(2)", "230*sqrt(2)", r"$U_m=U_{eff}\sqrt2=230\sqrt2\approx325$ V.", duree=2),
        v("r96", r"Période $20$ ms, retard $2$ ms entre $u$ et $i$. Déphasage (en degrés) ?", "360*2/20", "36", r"$\varphi=360°\times\Delta t/T=36°$.", src=TD4, duree=2),
        v("r97", r"Valeur moyenne d'une tension sinusoïdale de période $T$ sur une période (en V) ?", "0", "0", r"Les alternances positive et négative se compensent.", duree=1),
    ]},
    {"n": 10, "titre": "Impédances complexes", "notions": ["complexes", "sinus"], "exos": [
        v("ra1", r"Bobine $L=10$ mH, $\omega=1000$ rad/s. $|Z_L|$ (en Ω) ?", "Rational(10,1000)*1000", "10", r"$|Z_L|=L\omega=10$ Ω.", src=TD4, duree=2),
        v("ra2", r"Condensateur $C=100\,\mu$F, $\omega=1000$ rad/s. $|Z_C|$ (en Ω) ?", "1/(Rational(100,10**6)*1000)", "10", r"$|Z_C|=\dfrac1{C\omega}=10$ Ω.", src=TD4, duree=2),
        v("ra3", r"$R=10$ Ω en série avec la bobine ci-dessus ($Z_L=10j$). $|Z|$ (en Ω) ?", "sqrt(10**2+10**2)", "10*sqrt(2)", r"$|Z|=\sqrt{10^2+10^2}=10\sqrt2$ Ω.", src=TD4, duree=2),
        v("ra4", r"Même circuit RL : déphasage de la tension sur le courant (en degrés) ?", "45", "45", r"$\arg Z=\arctan(L\omega/R)=\arctan1=45°$.", src=TD4, duree=2),
        v("ra5", r"RLC série idéal : $L=10$ mH, $C=100\,\mu$F. Pulsation de résonance $\omega_0$ (en rad/s) ?", "1/sqrt(Rational(10,1000)*Rational(100,10**6))", "1000", r"$\omega_0=\dfrac1{\sqrt{LC}}=\dfrac1{\sqrt{10^{-6}}}=1000$ rad/s.", src=TD4, duree=3),
        v("ra6", r"Filtre RC (sortie sur $C$) avec $RC\omega=1$. Rapport $|U_C/U|$ au carré ?", "1/(1+1)", "Rational(1,2)", r"$|U_C/U|=\dfrac1{\sqrt{1+(RC\omega)^2}}=\dfrac1{\sqrt2}$, donc le carré vaut $\tfrac12$.", src=TD4, duree=3),
        o("ra7", r"Donner l'impédance complexe d'une résistance, d'une bobine et d'un condensateur, et le comportement limite à $\omega\to0$ et $\omega\to\infty$.",
          r"$Z_R=R$, $Z_L=jL\omega$, $Z_C=\dfrac1{jC\omega}$. À $\omega\to0$ (continu) : bobine $\to$ fil ($Z_L\to0$), condensateur $\to$ circuit ouvert ($Z_C\to\infty$). À $\omega\to\infty$ : bobine $\to$ circuit ouvert, condensateur $\to$ fil.", src=TD4, duree=5),
    ]},
    {"n": 11, "titre": "Niveau examen : sujet B1 octobre 2025", "notions": ["grandeurs", "association", "diviseurs", "kirchhoff"], "examen": True, "exos": [
        o("rx1", r"Exercice 1 : questions de cours (courant, tension, générateur, dipôles en série, mailles, associations dans un circuit à 6 résistances).",
          r"Courant : déplacement ordonné de charges. Tension : différence de potentiels. Le courant sortant d'un générateur est égal au courant entrant (vrai). Deux dipôles parcourus par le même courant sont en série. Appartenir à la même maille ne permet rien de conclure sur série ou parallèle.", src=X25 + ", ex. 1 (3 points)", duree=10),
        v("rx2", r"Exercice 2 : $R_1\parallel R_2$ en série avec $R_3\parallel R_4$ sous $E$. $R_1=R_2=2$ kΩ, $R_3=R_4=1$ kΩ, $E=15$ V. Tension aux bornes de $R_1\parallel R_2$ (en V) ?", "15*1/(1+Rational(1,2))", "10", r"$R_{12}=1$ kΩ, $R_{34}=0{,}5$ kΩ : $U=\dfrac{R_{12}}{R_{12}+R_{34}}E=10$ V.", src=X25 + ", ex. 2 (9 points)", duree=10),
        v("rx3", r"Même exercice : courant $I_4$ dans $R_4$ (en mA) ?", "(15-10)/1", "5", r"$U'=E-U=5$ V aux bornes de $R_3\parallel R_4$ ; $I_4=U'/R_4=5$ mA.", src=X25 + ", ex. 2", duree=5),
        o("rx4", r"Exercice 2 : nombre de nœuds, de branches et de mailles du circuit $E$, $R_1\parallel R_2$, $R_3\parallel R_4$ ; expression littérale de $U$ et $I_4$.",
          r"$3$ nœuds, $5$ branches, $6$ mailles (au total). $U=\dfrac{R_1R_2(R_3+R_4)}{R_1R_2(R_3+R_4)+R_3R_4(R_1+R_2)}E$ et $I_4=\dfrac{R_3(R_1+R_2)}{R_1R_2(R_3+R_4)+R_3R_4(R_1+R_2)}E$.", src=X25 + ", ex. 2", duree=15),
        o("rx5", r"Exercice 3 : circuit avec deux interrupteurs $K_1$ et $K_2$ ; trouver $U_1,U_2,U_3$ pour chaque position (ouvert/fermé) en fonction de $E$.",
          r"Méthode : redessiner le circuit pour chacune des quatre positions, identifier les résistances en série (même courant) et utiliser un diviseur de tension. Résultats : $K_1,K_2$ ouverts : $U_1=\tfrac34E$, $U_2=0$, $U_3=\tfrac14E$ ; $K_1$ ouvert, $K_2$ fermé : $\tfrac35E,\tfrac35E,\tfrac25E$ ; $K_1$ fermé, $K_2$ ouvert : $\tfrac34E,E,\tfrac14E$ ; tous fermés : $E,E,0$.", src=X25 + ", ex. 3 (9 points)", duree=20),
    ]},
    {"n": 12, "titre": "Niveau examen : sujet B1 octobre 2024", "notions": ["kirchhoff", "equivalences", "diviseurs"], "examen": True, "exos": [
        v("ry1", r"Exercice 2 : $I_3=2$ mA, $U_3=4$ V. $R_3$ (en kΩ) ?", "4/2", "2", r"$R_3=U_3/I_3=2$ kΩ.", src=X24 + ", ex. 2 (6,5 points)", duree=3),
        v("ry2", r"Même exercice : $I_2=I_3-I_4$ avec $I_4=7$ mA. $I_2$ (en mA) ?", "2-7", "-5", r"Loi des nœuds en $B$ : $I_2=-5$ mA.", src=X24 + ", ex. 2", duree=3),
        v("ry3", r"Même exercice : $U_2$ avec $R_2=2$ kΩ (en V) ?", "2*(-5)", "-10", r"$U_2=R_2I_2=-10$ V.", src=X24 + ", ex. 2", duree=3),
        v("ry4", r"Même exercice : $E=6$ V, $U_4=E-U_3$ (en V) ?", "6-4", "2", r"Loi des mailles : $U_4+U_3-E=0$ donc $U_4=2$ V.", src=X24 + ", ex. 2", duree=3),
        o("ry5", r"Exercice 3.1 (schéma du sujet : source $2E$ avec $4R$, $2R$ et $R$, source de courant $I$ ; $U$ aux bornes de $2R$) : donner l'équivalent de Thévenin $(E_{th},R_{th})$ puis $U$.",
          r"Norton/Thévenin enchaînés : $E_{th}=2RI-2E$ et $R_{th}=5R$. Diviseur de tension : $U=\dfrac{2R}{2R+5R}E_{th}=\dfrac27(2RI-2E)=\dfrac47(RI-E)$.", src=X24 + ", ex. 3 (11 points)", duree=15),
        o("ry6", r"Exercice 3.2 (schéma du sujet : $E$ avec $4R$, $2R$, $4R$, $R$ et source de courant $I$) : donner $U$ en fonction de $E$, $I$ et $R$.",
          r"On transforme $E,4R$ en source de courant $E/(4R)$ en parallèle avec $4R$, on associe les résistances en parallèle, on revient en Thévenin puis un diviseur donne $U=\dfrac{E-8RI}{6}$.", src=X24 + ", ex. 3", duree=15),
    ]},
]


# statements that refer to an exam figure show it first
FIGS = {**dict.fromkeys(["r31", "r32", "r33", "r34", "ry1", "ry2", "ry3", "ry4"], FIG_X24E2),
        "ry5": FIG_X24E31, "ry6": FIG_X24E32, "rx5": FIG_X25E3,
        **dict.fromkeys(["r45", "r54", "r55", "rx2", "rx3", "rx4"], FIG_X25E2),
        **dict.fromkeys(["r11", "r12"], fig(_dipole(R, u=None), "Schéma : dipôle entre A et B traversé par le courant I")),
        **dict.fromkeys(["r13", "r14"], fig(_dipole(R), _DIP)),
        "r15": fig(_uab(-1, "U_{AB}"), "Schéma : dipôle entre A et B, flèche de la tension UAB vers A"),
        "r16": fig(_uab(1, "U_{BA}"), "Schéma : dipôle entre A et B, flèche de la tension UBA vers B"),
        **dict.fromkeys(["r21", "r22", "r23"], FIG_R), "r24": FIG_C, "r25": FIG_L,
        "r26": fig(_ferme, "Schéma : interrupteur K fermé entre A et B, tension U"),
        "r35": fig(_noeud, "Schéma : nœud où entrent 5 mA, 3 mA et I, et d'où sort 12 mA"),
        "r36": FIG_X24E2, "r37": schema_echelle("E", [("s", "R", "R_1"), ("p", "R", "R_2")]),
        "r41": fig(_serie(["R_1", "R_2"]), "Schéma : R1 et R2 en série entre A et B"),
        **dict.fromkeys(["r42", "r43"], FIG_2P),
        "r44": fig(_parallele(["R_1", "R_2", "R_3"]), "Schéma : R1, R2 et R3 en parallèle entre A et B"),
        "r46": fig(_r46, "Schéma : quatre résistances de 10 Ω en série, l'ensemble en parallèle avec 40 Ω entre A et B"),
        **dict.fromkeys(["r51", "r57"], FIG_PDT), **dict.fromkeys(["r52", "r53"], FIG_PDC),
        "r56": schema_echelle("E", [("s", "R", "R_1"), ("p", "R", "R_2"), ("p", "R", "R_c")], "U"),
        "r61": fig(_thevenin(r="r", courant_nom="I"), "Schéma : générateur réel, E en série avec r, courant I, tension de sortie U entre A et B"),
        "r62": fig(_thevenin(u=None), "Schéma : générateur de Thévenin, E en série avec R, bornes A et B"),
        "r63": fig(_norton("I_N", "R"), "Schéma : générateur de Norton, source de courant IN en parallèle avec R, bornes A et B"),
        "r64": fig(_thevenin(charge="R_c"), "Schéma : E en série avec R, chargé par Rc entre A et B, tension U"),
        **dict.fromkeys(["r65", "r66", "r71", "r72", "r73"], FIG_AB),
        "r74": fig(_ab("R_L"), "Schéma : source E, R1 en série, R2 puis RL entre A et B, courant I dans RL"),
        "r75": fig(_norton("I", "R_1"), "Schéma : source de courant I en parallèle avec R1, bornes A et B"),
        "r76": fig(_thevenin(u=None, r="R_1", r2="R_2"), "Schéma : E en série avec R1 puis R2, bornes A et B"),
        "r77": FIG_X24E31,
        "r82": fig(_millman([("E", "R"), (None, "R_3"), ("I", "2\\ mA")]), "Schéma : branche E-R, R3 et source de courant de 2 mA entrant en A, entre A et la masse"),
        "r83": fig(_millman([("E", "R"), ("E", "R")]), "Schéma : deux branches E-R identiques entre A et la masse"),
        "r84": fig(_millman([("E", "R"), ("E'", "R'")]), "Schéma : branches E-R et E'-R' entre A et la masse"),
        "r85": fig(_millman([("E", "R")]), "Schéma : une seule branche E-R entre A et la masse"), "r86": FIG_M2,
        **dict.fromkeys(["r91", "r92", "r93", "r94", "r95", "r97"], FIG_SIN),
        "r96": fig(_sinusoide(0.1), "Courbes : u(t) et i(t) sinusoïdales, i(t) en retard de Δt"),
        "ra1": FIG_L, "ra2": FIG_C, **dict.fromkeys(["ra3", "ra4"], FIG_RL),
        "ra5": schema_echelle("u", [("s", "R", "R"), ("s", "L", "L"), ("p", "C", "C")]),
        "ra6": schema_echelle("U", [("s", "R", "R"), ("p", "C", "C")], "U_C"),
        "rx1": fig(_x25e1, "Schéma : E, R1 de A vers B, R4 et R5 entre B et C, R3 de B vers F, R6 de C vers D, R2 entre G et F ; courants I1, I3, I4, I5, I6")}

def _v(enonce, calc, ans, sol):
    return {"enonce": enonce, "calc": calc, "ans": ans, "sol": sol}


VARIANTS = {
    "r11": [_v(r"Un courant de $4$ A traverse un fil pendant $3$ s. Charge (en C) ?", "4*3", "12", r"$Q=It=12$ C.")],
    "r13": [_v(r"Une tension de $5$ V et un courant de $2$ A. Puissance reçue (en W) ?", "5*2", "10", r"$P=UI=10$ W.")],
    "r21": [_v(r"Une résistance de $3$ kΩ est traversée par $4$ mA. Tension (en V) ?", "3*4", "12", r"$U=RI=12$ V.")],
    "r22": [_v(r"Une résistance de $4$ kΩ sous $20$ V. Courant (en mA) ?", "20/4", "5", r"$I=U/R=5$ mA.")],
    "r23": [_v(r"Une résistance de $50$ Ω parcourue par $0{,}2$ A. Puissance (en W) ?", "50*Rational(1,5)**2", "2", r"$P=RI^2=2$ W.")],
    "r41": [_v(r"$R_1=4$ kΩ en série avec $R_2=6$ kΩ. $R_{eq}$ (en kΩ) ?", "4+6", "10", r"$10$ kΩ.")],
    "r42": [_v(r"$6$ kΩ en parallèle avec $6$ kΩ. $R_{eq}$ (en kΩ) ?", "6*6/(6+6)", "3", r"$3$ kΩ.")],
    "r43": [_v(r"$12$ kΩ en parallèle avec $4$ kΩ. $R_{eq}$ (en kΩ) ?", "12*4/(12+4)", "3", r"$48/16=3$ kΩ.")],
    "r51": [_v(r"$E=12$ V, $R_1=1$ kΩ en série avec $R_2=3$ kΩ. Tension aux bornes de $R_2$ (en V) ?", "12*3/(1+3)", "9", r"$U_2=\tfrac34\times12=9$ V.")],
    "r52": [_v(r"Un courant $I=12$ mA se partage entre $R_1=1$ kΩ et $R_2=3$ kΩ en parallèle. Courant dans $R_1$ (en mA) ?", "12*3/(1+3)", "9", r"$I_1=\tfrac{3}{4}\times12=9$ mA.")],
    "r61": [_v(r"Générateur réel : $E=10$ V, $r=1$ Ω, courant $4$ A. Tension de sortie (en V) ?", "10-1*4", "6", r"$U=E-rI=6$ V.")],
    "r62": [_v(r"Thévenin $E=20$ V, $R=5$ Ω. Courant de Norton (en A) ?", "20/5", "4", r"$I_N=4$ A.")],
    "r71": [_v(r"Source $E=18$ V, $R_1=3$ Ω en série, $R_2=6$ Ω entre $A$ et $B$. $E_{th}$ (en V) ?", "18*6/(3+6)", "12", r"$\tfrac{6}{9}\times18=12$ V.")],
    "r81": [_v(r"Entre $A$ et la masse : $(E_1=10$ V, $R_1=1$ kΩ$)$, $(E_2=5$ V, $R_2=1$ kΩ$)$, $R_3=\infty$ (absente). $V_A$ (en V) ?", "(10+5)/(1+1)", "Rational(15,2)", r"$V_A=\dfrac{10+5}{1+1}=7{,}5$ V.")],
    "r91": [_v(r"Fréquence $100$ Hz. Période (en ms) ?", "1000/100", "10", r"$T=10$ ms.")],
    "r96": [_v(r"Période $10$ ms, retard $1$ ms. Déphasage (en degrés) ?", "360*1/10", "36", r"$36°$.")],
}
for _lvl in POOL:
    for _e in _lvl["exos"]:
        if _e["id"] in VARIANTS:
            _e["variants"] = VARIANTS[_e["id"]]


EXTRA_PARTS = []

QUIZ_POOL = [
    {"notion": "grandeurs", "type": "qcm", "q": r"Un déplacement ordonné de charges électriques est :", "choix": [r"un courant", r"une tension", r"une résistance", r"une puissance"], "bonne": 0},
    {"notion": "grandeurs", "type": "vf", "q": r"Le courant qui sort d'un générateur est égal à celui qui y entre.", "bonne": True},
    {"notion": "dipoles", "type": "qcm", "q": r"En régime continu établi, un condensateur se comporte comme :", "choix": [r"un circuit ouvert", r"un fil", r"une résistance nulle", r"une source"], "bonne": 0},
    {"notion": "dipoles", "type": "vf", "q": r"Un interrupteur fermé impose une tension nulle à ses bornes.", "bonne": True},
    {"notion": "kirchhoff", "type": "qcm", "q": r"Une branche est :", "choix": [r"une portion de circuit entre deux nœuds consécutifs", r"un fil reliant deux dipôles", r"un chemin fermé", r"une résistance"], "bonne": 0},
    {"notion": "kirchhoff", "type": "vf", "q": r"Deux dipôles de la même maille sont toujours en série.", "bonne": False},
    {"notion": "association", "type": "qcm", "q": r"Deux résistances de $2$ kΩ en parallèle valent :", "choix": [r"$1$ kΩ", r"$4$ kΩ", r"$2$ kΩ", r"$0{,}5$ kΩ"], "bonne": 0},
    {"notion": "association", "type": "vf", "q": r"Dipôles en série : même courant.", "bonne": True},
    {"notion": "diviseurs", "type": "qcm", "q": r"$U_2=\dfrac{R_2}{R_1+R_2}E$ est la formule :", "choix": [r"du diviseur de tension", r"du diviseur de courant", r"de Millman", r"de Norton"], "bonne": 0},
    {"notion": "diviseurs", "type": "vf", "q": r"Dans un diviseur de courant, la plus petite résistance reçoit le plus grand courant.", "bonne": True},
    {"notion": "equivalences", "type": "qcm", "q": r"Pour éteindre une source de courant idéale, on la remplace par :", "choix": [r"un circuit ouvert", r"un fil", r"une résistance de $1$ Ω", r"une source de tension"], "bonne": 0},
    {"notion": "equivalences", "type": "vf", "q": r"$R_N=R_{th}$ pour un même réseau.", "bonne": True},
    {"notion": "millman", "type": "qcm", "q": r"Le théorème de Millman donne :", "choix": [r"le potentiel d'un nœud commun à des branches en parallèle", r"la résistance équivalente", r"la fréquence de coupure", r"la puissance dissipée"], "bonne": 0},
    {"notion": "millman", "type": "vf", "q": r"Une branche sans source contribue seulement au dénominateur de Millman.", "bonne": True},
    {"notion": "sinus", "type": "qcm", "q": r"La valeur efficace d'une sinusoïde d'amplitude $U_m$ est :", "choix": [r"$U_m/\sqrt2$", r"$U_m\sqrt2$", r"$U_m/2$", r"$2U_m$"], "bonne": 0},
    {"notion": "sinus", "type": "vf", "q": r"La valeur moyenne d'une sinusoïde pure est nulle.", "bonne": True},
    {"notion": "complexes", "type": "qcm", "q": r"L'impédance d'une bobine est :", "choix": [r"$jL\omega$", r"$1/(jL\omega)$", r"$L/\omega$", r"$R$"], "bonne": 0},
    {"notion": "complexes", "type": "vf", "q": r"L'impédance d'un condensateur tend vers l'infini en continu.", "bonne": True},
]

_G = r"$Q=It$ · $P=UI$ · $W=Pt$ · $U_{AB}=V_A-V_B$"
_D = r"$U=RI$ · $P=RI^2$"
_DC = r"$i=C\,du/dt$ · $u=L\,di/dt$"
_K = r"nœuds : $\sum I_e=\sum I_s$ · mailles : $\sum U=0$ · indépendantes $=b-n+1$"
_A = r"série : $\sum R$ · parallèle : $\dfrac{R_1R_2}{R_1+R_2}$"
_V = r"$U_2=\dfrac{R_2}{R_1+R_2}E$ · $I_1=\dfrac{R_2}{R_1+R_2}I$"
_T = r"$E_{th}=R_{th}I_N$ · $R_N=R_{th}$ · éteindre : tension $\to$ fil, courant $\to$ ouvert"
_M = r"$V_A=\dfrac{\sum E_i/R_i+\sum\eta_i}{\sum1/R_i}$"
_S = r"$T=1/f$ · $\omega=2\pi f$ · $U_{eff}=U_m/\sqrt2$ · $\varphi=360°\,\Delta t/T$"
_Z = r"$Z_L=jL\omega$ · $Z_C=1/(jC\omega)$ · $\omega_0=1/\sqrt{LC}$ · $|Z|=\sqrt{\text{Re}^2+\text{Im}^2}$"

FORMULES_POOL = {
    "r11": _G, "r12": _G, "r13": _G, "r14": _G, "r15": _G, "r16": _G, "r17": _G,
    "r21": _D, "r22": _D, "r23": _D, "r24": _DC, "r25": _DC, "r26": r"interrupteur fermé : $U=0$", "r27": _DC,
    "r31": _K, "r32": _K + " · " + _D, "r33": _D, "r34": _K, "r35": _K, "r36": _K, "r37": _K + " · série : même courant",
    "r41": _A, "r42": _A, "r43": _A, "r44": r"$\dfrac1{R_{eq}}=\sum\dfrac1{R_i}$", "r45": _A, "r46": _A, "r47": _A,
    "r51": _V, "r52": _V, "r53": _V, "r54": _V + " · " + _A, "r55": _V + " · " + _D, "r56": _V + " · " + _A, "r57": _V + " · " + _D,
    "r61": r"réel : $U=E-rI$", "r62": _T, "r63": _T, "r64": _T + " · " + _V, "r65": _T + " · " + _V, "r66": _T + " · " + _A, "r67": _T,
    "r71": _T + " · " + _V, "r72": _T + " · " + _A, "r73": _T, "r74": _T + " · " + _D, "r75": _T, "r76": _A, "r77": _T + " · " + _V,
    "r81": _M, "r82": _M, "r83": _M, "r84": _M, "r85": _M, "r86": _M + " · " + _K,
    "r91": _S, "r92": _S, "r93": _S, "r94": _S, "r95": _S, "r96": _S, "r97": r"valeur moyenne d'une sinusoïde $=0$",
    "ra1": _Z, "ra2": _Z, "ra3": _Z, "ra4": _Z + r" · $\arg Z=\arctan(\text{Im}/\text{Re})$", "ra5": _Z, "ra6": _Z, "ra7": _Z,
    "rx1": _G + " · " + _K, "rx2": _V + " · " + _A, "rx3": _V + " · " + _D, "rx4": _V + " · " + _A, "rx5": _V + " · " + _A,
    "ry1": _D, "ry2": _K, "ry3": _D, "ry4": _K, "ry5": _T + " · " + _V, "ry6": _T + " · " + _V,
}

ajoute(POOL, FIGS)
# the variant of r81 has no R3: one figure each
for _e in POOL[7]["exos"]:
    if _e["id"] == "r81":
        _e["enonce"] = fig(_millman([("E_1", "R_1"), ("E_2", "R_2"), (None, "R_3")]),
                           "Schéma : branches E1-R1, E2-R2 et R3 entre A et la masse") + "\n\n" + _e["enonce"]
        for _v81 in _e["variants"]:
            _v81["enonce"] = FIG_M2 + "\n\n" + _v81["enonce"]

# 20/20 student copies: law named, literal expression, numbers, boxed result with its unit (style of the official B1 corrections)
COPIES_POOL = {
    # level 1
    "r11": r"""Définition du courant (constant) : $Q=I\,t$.
$Q=2\times5$, donc $\boxed{Q=10\ \text{C}}$.""",
    "r12": r"""Définition du courant (constant) : $Q=I\,t$.
$Q=3\ \text{mA}\times2\ \text{s}$, donc $\boxed{Q=6\ \text{mC}}$.""",
    "r13": r"""Puissance en convention récepteur : $P=U\,I$.
$P=12\times0{,}5$, donc $\boxed{P=6\ \text{W}}$ ($P > 0$ : puissance reçue).""",
    "r14": r"""Énergie à puissance constante : $W=P\,t$.
$W=6\times10$, donc $\boxed{W=60\ \text{J}}$.""",
    "r15": r"""Définition de la tension : $U_{AB}=V_A-V_B$.
$U_{AB}=5-2$, donc $\boxed{U_{AB}=3\ \text{V}}$.""",
    "r16": r"""Définition de la tension : $U_{BA}=V_B-V_A$ (première lettre moins deuxième).
$U_{BA}=4-1$, donc $\boxed{U_{BA}=3\ \text{V}}$.""",
    "r17": r"""Convention récepteur : flèches de $U$ et de $I$ en sens opposés. Si $P=UI > 0$, le dipôle reçoit de la puissance.
Convention générateur : flèches de $U$ et de $I$ dans le même sens. Si $P=UI > 0$, le dipôle fournit de la puissance.
Dans les deux cas, si $P < 0$, c'est l'inverse.""",
    # level 2
    "r21": r"""Loi d'Ohm (convention récepteur) : $U=R\,I$.
$U=2\ \text{k}\Omega\times3\ \text{mA}$, donc $\boxed{U=6\ \text{V}}$ (kΩ $\times$ mA $=$ V).""",
    "r22": r"""Loi d'Ohm (convention récepteur) : $U=R\,I$, donc $I=\dfrac UR$.
$I=\dfrac{10\ \text{V}}{5\ \text{k}\Omega}$, donc $\boxed{I=2\ \text{mA}}$ (V $/$ kΩ $=$ mA).""",
    "r23": r"""Effet Joule : $P=U\,I$ et $U=R\,I$ (loi d'Ohm), donc $P=R\,I^2$.
$P=100\times0{,}1^2$, donc $\boxed{P=1\ \text{W}}$.""",
    "r24": r"""Condensateur (convention récepteur) : $i=C\,\dfrac{du}{dt}$.
$i=10^{-6}\times10^3=10^{-3}\ \text{A}$, donc $\boxed{i=1\ \text{mA}}$.""",
    "r25": r"""Bobine (convention récepteur) : $u=L\,\dfrac{di}{dt}$.
$u=10\times10^{-3}\times200$, donc $\boxed{u=2\ \text{V}}$.""",
    "r26": r"""Un interrupteur fermé est équivalent à un fil : ses deux bornes sont au même potentiel.
Donc $\boxed{U=0\ \text{V}}$.""",
    "r27": r"""En régime continu établi, les tensions et les courants sont constants : leurs dérivées sont nulles.
Condensateur : $i=C\,\dfrac{du}{dt}=0$, donc on le remplace par un circuit ouvert.
Bobine : $u=L\,\dfrac{di}{dt}=0$, donc on la remplace par un fil.""",
    # level 3
    "r31": r"""Loi des nœuds en $B$ : $I_3=I_2+I_4$, donc $I_2=I_3-I_4$.
$I_2=2-7$, donc $\boxed{I_2=-5\ \text{mA}}$.
$I_2 < 0$ : le courant circule en réalité dans le sens contraire de la flèche.""",
    "r32": r"""Loi d'Ohm (convention récepteur) : $U_2=R_2\,I_2$.
$U_2=2\ \text{k}\Omega\times(-5\ \text{mA})$, donc $\boxed{U_2=-10\ \text{V}}$.""",
    "r33": r"""Loi d'Ohm (convention récepteur) : $U_3=R_3\,I_3$, donc $R_3=\dfrac{U_3}{I_3}$.
$R_3=\dfrac{4\ \text{V}}{2\ \text{mA}}$, donc $\boxed{R_3=2\ \text{k}\Omega}$.""",
    "r34": r"""Loi des mailles : $U_4+U_3-E=0$, donc $U_4=E-U_3$.
$U_4=6-4$, donc $\boxed{U_4=2\ \text{V}}$.""",
    "r35": r"""Loi des nœuds (somme des courants entrants $=$ somme des courants sortants) : $5+3+I=12$ (en mA).
Donc $\boxed{I=4\ \text{mA}}$.""",
    "r36": r"""Nombre de mailles indépendantes : $b-n+1$, avec $b=6$ branches et $n=4$ nœuds.
$6-4+1$, donc $\boxed{3\text{ mailles indépendantes}}$.""",
    "r37": r"""Non, on ne peut rien dire en général.
Deux dipôles sont en série s'ils sont parcourus par le même courant.
Être dans la même maille ne suffit pas : si un nœud les sépare, une partie du courant peut partir dans une autre branche.
Ici, $E$, $R_1$ et $R_2$ sont en série parce qu'aucun nœud ne les sépare, pas parce qu'ils sont dans la même maille.""",
    # level 4
    "r41": r"""$R_1$ et $R_2$ sont en série (même courant) : $R_{eq}=R_1+R_2$.
$R_{eq}=2+3$, donc $\boxed{R_{eq}=5\ \text{k}\Omega}$.""",
    "r42": r"""Les deux résistances sont en parallèle (même tension) : $R_{eq}=\dfrac{R_1R_2}{R_1+R_2}$.
$R_{eq}=\dfrac{2\times2}{2+2}$, donc $\boxed{R_{eq}=1\ \text{k}\Omega}$.""",
    "r43": r"""Les deux résistances sont en parallèle (même tension) : $R_{eq}=\dfrac{R_1R_2}{R_1+R_2}$.
$R_{eq}=\dfrac{6\times3}{6+3}=\dfrac{18}{9}$, donc $\boxed{R_{eq}=2\ \text{k}\Omega}$.""",
    "r44": r"""Les trois résistances sont en parallèle (même tension) : $\dfrac1{R_{eq}}=\dfrac1{R_1}+\dfrac1{R_2}+\dfrac1{R_3}$.
$\dfrac1{R_{eq}}=\dfrac16+\dfrac13+\dfrac12=\dfrac{1+2+3}6=1\ \Omega^{-1}$, donc $\boxed{R_{eq}=1\ \Omega}$.""",
    "r45": r"""$R_1$ et $R_2$ sont en parallèle : $R_{12}=\dfrac{R_1R_2}{R_1+R_2}=\dfrac{2\times2}{2+2}=1\ \text{k}\Omega$.
$R_3$ et $R_4$ sont en parallèle : $R_{34}=\dfrac{R_3R_4}{R_3+R_4}=\dfrac{1\times1}{1+1}=0{,}5\ \text{k}\Omega$.
$R_{12}$ et $R_{34}$ sont en série : $R_{eq}=R_{12}+R_{34}=1+0{,}5$.
Donc $\boxed{R_{eq}=1{,}5\ \text{k}\Omega}$.""",
    "r46": r"""Les quatre résistances sont en série : $R_s=4\times10=40\ \Omega$.
$R_s$ est en parallèle avec $R=40\ \Omega$ : $R_{eq}=\dfrac{R_sR}{R_s+R}=\dfrac{40\times40}{40+40}$.
Donc $\boxed{R_{eq}=20\ \Omega}$.""",
    "r47": r"""Série : les résistances sont parcourues par le même courant (aucun nœud entre elles). $R_{eq}=R_1+R_2$.
Parallèle : les résistances ont la même tension (mêmes deux nœuds). $R_{eq}=\dfrac{R_1R_2}{R_1+R_2}$.
Méthode : repérer une association série ou parallèle, la remplacer par sa résistance équivalente, refaire le schéma, puis recommencer jusqu'à une seule résistance $R_{eq}$.""",
    # level 5
    "r51": r"""$R_1$ et $R_2$ sont en série : pont diviseur de tension, $U_2=\dfrac{R_2}{R_1+R_2}\,E$.
$U_2=\dfrac{2}{1+2}\times15$, donc $\boxed{U_2=10\ \text{V}}$.""",
    "r52": r"""$R_1$ et $R_2$ sont en parallèle : pont diviseur de courant, $I_1=\dfrac{R_2}{R_1+R_2}\,I$ (l'autre résistance au numérateur).
$I_1=\dfrac{2}{1+2}\times9$, donc $\boxed{I_1=6\ \text{mA}}$.""",
    "r53": r"""$R_1$ et $R_2$ sont en parallèle : pont diviseur de courant, $I_2=\dfrac{R_1}{R_1+R_2}\,I$ (l'autre résistance au numérateur).
$I_2=\dfrac{1}{1+2}\times9$, donc $\boxed{I_2=3\ \text{mA}}$.
Vérification : $I_1+I_2=6+3=9\ \text{mA}=I$ (loi des nœuds).""",
    "r54": r"""$R_1$ et $R_2$ sont en parallèle : $R_{12}=\dfrac{R_1R_2}{R_1+R_2}=\dfrac{2\times2}{2+2}=1\ \text{k}\Omega$.
$R_3$ et $R_4$ sont en parallèle : $R_{34}=\dfrac{R_3R_4}{R_3+R_4}=\dfrac{1\times1}{1+1}=0{,}5\ \text{k}\Omega$.
$R_{12}$ et $R_{34}$ sont en série : pont diviseur de tension, $U=\dfrac{R_{12}}{R_{12}+R_{34}}\,E$.
$U=\dfrac{1}{1+0{,}5}\times15$, donc $\boxed{U=10\ \text{V}}$.""",
    "r55": r"""Pont diviseur de tension (question précédente) : $U=10\ \text{V}$.
Loi des mailles : la tension aux bornes de $R_4$ est $U'=E-U=15-10=5\ \text{V}$.
Loi d'Ohm : $I_4=\dfrac{U'}{R_4}=\dfrac{5\ \text{V}}{1\ \text{k}\Omega}$, donc $\boxed{I_4=5\ \text{mA}}$.""",
    "r56": r"""La charge $R_c$ prend du courant : $R_1$ et $R_2$ ne sont plus en série, on associe d'abord $R_2$ et $R_c$.
$R_2$ et $R_c$ sont en parallèle : $R'=\dfrac{R_2R_c}{R_2+R_c}=\dfrac{1\times1}{1+1}=0{,}5\ \text{k}\Omega$.
$R_1$ et $R'$ sont en série : pont diviseur de tension, $U=\dfrac{R'}{R_1+R'}\,E=\dfrac{0{,}5}{1+0{,}5}\times12$.
Donc $\boxed{U=4\ \text{V}}$.""",
    "r57": r"""$R_1$ et $R_2$ sont en série : elles sont parcourues par le même courant $I$.
Loi des mailles : $E-U_1-U_2=0$.
Loi d'Ohm : $U_1=R_1I$ et $U_2=R_2I$, donc $E=(R_1+R_2)\,I$, soit $I=\dfrac{E}{R_1+R_2}$.
Or $U_2=R_2I$, donc $\boxed{U_2=\dfrac{R_2}{R_1+R_2}\,E}$.""",
    # level 6
    "r61": r"""Générateur réel (loi des mailles) : $U=E-r\,I$.
$U=12-2\times3$, donc $\boxed{U=6\ \text{V}}$.""",
    "r62": r"""Équivalence Thévenin/Norton : $I_N=\dfrac{E}{R}$, avec la même résistance $R=4\ \Omega$ en parallèle.
$I_N=\dfrac{12}{4}$, donc $\boxed{I_N=3\ \text{A}}$.""",
    "r63": r"""Équivalence Thévenin/Norton : $E_{th}=R\,I_N$, avec la même résistance $R=5\ \Omega$ en série.
$E_{th}=5\times2$, donc $\boxed{E_{th}=10\ \text{V}}$.""",
    "r64": r"""$R$ et $R_c$ sont en série : pont diviseur de tension, $U=\dfrac{R_c}{R+R_c}\,E$.
$U=\dfrac{5}{5+5}\times10$, donc $\boxed{U=5\ \text{V}}$.""",
    "r65": r"""$E_{th}$ est la tension à vide : rien n'est branché en sortie, donc $R_1$ et $R_2$ sont en série.
Pont diviseur de tension : $E_{th}=\dfrac{R_2}{R_1+R_2}\,E=\dfrac{6}{3+6}\times6$.
Donc $\boxed{E_{th}=4\ \text{V}}$.""",
    "r66": r"""On éteint la source de tension : on la remplace par un fil.
Vues de la sortie, $R_1$ et $R_2$ sont en parallèle : $R_{th}=\dfrac{R_1R_2}{R_1+R_2}=\dfrac{3\times6}{3+6}$.
Donc $\boxed{R_{th}=2\ \Omega}$.""",
    "r67": r"""Source de tension idéale éteinte : $E=0$, donc on la remplace par un fil.
Source de courant idéale éteinte : $\eta=0$, donc on la remplace par un circuit ouvert.""",
    # level 7
    "r71": r"""$E_{th}$ est la tension à vide entre $A$ et $B$ : $R_1$ et $R_2$ sont alors en série.
Pont diviseur de tension : $E_{th}=\dfrac{R_2}{R_1+R_2}\,E=\dfrac{3}{6+3}\times12$.
Donc $\boxed{E_{th}=4\ \text{V}}$.""",
    "r72": r"""On éteint la source de tension : on la remplace par un fil.
Vues de $AB$, $R_1$ et $R_2$ sont en parallèle : $R_{th}=\dfrac{R_1R_2}{R_1+R_2}=\dfrac{6\times3}{6+3}$.
Donc $\boxed{R_{th}=2\ \Omega}$.""",
    "r73": r"""Équivalence Thévenin/Norton : $I_N=\dfrac{E_{th}}{R_{th}}$.
$I_N=\dfrac{4}{2}$, donc $\boxed{I_N=2\ \text{A}}$.
Vérification : en court-circuit $R_2$ est court-circuitée, $I_N=\dfrac{E}{R_1}=\dfrac{12}{6}=2\ \text{A}$.""",
    "r74": r"""On remplace le montage par son générateur de Thévenin : $R_{th}$ et $R_L$ sont en série.
Loi d'Ohm : $I=\dfrac{E_{th}}{R_{th}+R_L}=\dfrac{4}{2+2}$.
Donc $\boxed{I=1\ \text{A}}$.""",
    "r75": r"""Équivalence Norton/Thévenin : $E=R_1\,I$, avec $R_1=4\ \Omega$ en série.
$E=4\times3$, donc $\boxed{E=12\ \text{V}}$.""",
    "r76": r"""$R_1$ et $R_2$ sont en série : $R_{th}=R_1+R_2$.
$R_{th}=4+4$, donc $\boxed{R_{th}=8\ \Omega}$.""",
    "r77": r"""But : arriver à un seul générateur de Thévenin $(E_{th},R_{th})$, en refaisant le schéma à chaque étape.
1. Générateur de Thévenin $(E,R)$ en parallèle avec une autre branche : on le transforme en Norton ($I_N=\frac ER$, même $R$).
2. En parallèle : on additionne les sources de courant (avec leur sens) et on associe les résistances.
3. Norton en série avec une autre branche : on le transforme en Thévenin ($E_{th}=R\,I_N$, même $R$), puis on additionne les tensions (avec leur sens) et les résistances.
4. On termine par un pont diviseur de tension.
Sujet d'octobre 2024 : $E_{th}=2RI-2E$, $R_{th}=5R$, donc $\boxed{U=\dfrac{2R}{2R+5R}\,E_{th}=\dfrac47(RI-E)}$.""",
    # level 8
    "r81": r"""Théorème de Millman au nœud $A$ (référence : la masse) : $V_A=\dfrac{\frac{E_1}{R_1}+\frac{E_2}{R_2}+\frac{0}{R_3}}{\frac1{R_1}+\frac1{R_2}+\frac1{R_3}}$.
$V_A=\dfrac{\frac{12}2+\frac63}{\frac12+\frac13+\frac16}=\dfrac{6+2}{1}$ (en mA et mS), donc $\boxed{V_A=8\ \text{V}}$.""",
    "r82": r"""Théorème de Millman au nœud $A$ (référence : la masse), source de courant $\eta$ entrant en $A$ : $V_A=\dfrac{\frac{E}{R}+\frac{0}{R_3}+\eta}{\frac1R+\frac1{R_3}}$.
$V_A=\dfrac{\frac{10}5+2}{\frac15+\frac15}=\dfrac{4}{0{,}4}$ (en mA et mS), donc $\boxed{V_A=10\ \text{V}}$.""",
    "r83": r"""Théorème de Millman au nœud $A$ (référence : la masse) : $V_A=\dfrac{\frac ER+\frac ER}{\frac1R+\frac1R}=\dfrac{2E/R}{2/R}=E$.
Donc $\boxed{V_A=9\ \text{V}}$.""",
    "r84": r"""Théorème de Millman au nœud $A$ (référence : la masse) : $V_A=\dfrac{\frac ER+\frac{E'}{R'}}{\frac1R+\frac1{R'}}$.
$V_A=\dfrac{\frac{10}1+\frac{-10}1}{\frac11+\frac11}=\dfrac{0}{2}$ (en mA et mS), donc $\boxed{V_A=0\ \text{V}}$.""",
    "r85": r"""Théorème de Millman au nœud $A$ (référence : la masse), une seule branche : $V_A=\dfrac{E/R}{1/R}=E$.
Donc $\boxed{V_A=12\ \text{V}}$.
Vérification : aucun courant ne circule, donc la tension aux bornes de $R$ est nulle.""",
    "r86": r"""On prend la masse comme référence des potentiels. On note $I_1$ et $I_2$ les courants entrant en $A$.
Loi d'Ohm dans chaque branche : $I_1=\dfrac{E_1-V_A}{R_1}$ et $I_2=\dfrac{E_2-V_A}{R_2}$.
Loi des nœuds en $A$ : $I_1+I_2=0$, donc $\dfrac{E_1-V_A}{R_1}+\dfrac{E_2-V_A}{R_2}=0$.
On regroupe : $V_A\left(\dfrac1{R_1}+\dfrac1{R_2}\right)=\dfrac{E_1}{R_1}+\dfrac{E_2}{R_2}$.
Donc $\boxed{V_A=\dfrac{\frac{E_1}{R_1}+\frac{E_2}{R_2}}{\frac1{R_1}+\frac1{R_2}}}$.""",
    # level 9
    "r91": r"""$T=\dfrac1f$.
$T=\dfrac1{50}=0{,}02\ \text{s}$, donc $\boxed{T=20\ \text{ms}}$.""",
    "r92": r"""$f=\dfrac1T$.
$f=\dfrac1{2\times10^{-3}}$, donc $\boxed{f=500\ \text{Hz}}$.""",
    "r93": r"""$\omega=2\pi f$.
$\omega=2\pi\times50$, donc $\boxed{\omega=100\pi\ \text{rad/s}}$.""",
    "r94": r"""Grandeur sinusoïdale : $U_{eff}=\dfrac{U_m}{\sqrt2}$.
$U_{eff}=\dfrac{10\sqrt2}{\sqrt2}$, donc $\boxed{U_{eff}=10\ \text{V}}$.""",
    "r95": r"""Grandeur sinusoïdale : $U_{eff}=\dfrac{U_m}{\sqrt2}$, donc $U_m=U_{eff}\sqrt2$.
Donc $\boxed{U_m=230\sqrt2\ \text{V}}$, soit environ $325\ \text{V}$.""",
    "r96": r"""Déphasage : $\varphi=360^\circ\times\dfrac{\Delta t}{T}$ (une période correspond à $360^\circ$).
$\varphi=360^\circ\times\dfrac{2}{20}$, donc $\boxed{\varphi=36^\circ}$.""",
    "r97": r"""Valeur moyenne sur une période : $\dfrac1T\displaystyle\int_0^T U_m\cos(\omega t+\varphi)\,dt=\dfrac{U_m}{T\omega}\big[\sin(\omega t+\varphi)\big]_0^T$.
Comme $\omega T=2\pi$, $\sin(2\pi+\varphi)-\sin\varphi=0$.
Donc $\boxed{\text{valeur moyenne}=0\ \text{V}}$.""",
    # level 10
    "ra1": r"""Bobine : $\underline Z_L=jL\omega$, donc $|\underline Z_L|=L\omega$.
$|\underline Z_L|=10\times10^{-3}\times1000$, donc $\boxed{|\underline Z_L|=10\ \Omega}$.""",
    "ra2": r"""Condensateur : $\underline Z_C=\dfrac1{jC\omega}$, donc $|\underline Z_C|=\dfrac1{C\omega}$.
$|\underline Z_C|=\dfrac1{100\times10^{-6}\times1000}=\dfrac1{0{,}1}$, donc $\boxed{|\underline Z_C|=10\ \Omega}$.""",
    "ra3": r"""$R$ et $L$ sont en série : $\underline Z=R+jL\omega=10+10j$.
$|\underline Z|=\sqrt{R^2+(L\omega)^2}=\sqrt{10^2+10^2}$, donc $\boxed{|\underline Z|=10\sqrt2\ \Omega}$.""",
    "ra4": r"""$R$ et $L$ sont en série : $\underline U=\underline Z\,\underline I$ avec $\underline Z=R+jL\omega=10+10j$.
Le déphasage de la tension sur le courant est $\varphi=\arg\underline Z$.
$\text{Re}(\underline Z)=10 > 0$, donc $\varphi=\arctan\dfrac{L\omega}{R}=\arctan1$.
Donc $\boxed{\varphi=45^\circ}$ (la tension est en avance sur le courant).""",
    "ra5": r"""RLC série : $\underline Z=R+j\left(L\omega-\dfrac1{C\omega}\right)$. À la résonance, la partie imaginaire est nulle : $L\omega_0=\dfrac1{C\omega_0}$.
Donc $\omega_0=\dfrac1{\sqrt{LC}}$.
$LC=10\times10^{-3}\times100\times10^{-6}=10^{-6}$, donc $\omega_0=\dfrac1{10^{-3}}$.
Donc $\boxed{\omega_0=1000\ \text{rad/s}}$.""",
    "ra6": r"""$R$ et $C$ sont en série : pont diviseur de tension, $\dfrac{\underline U_C}{\underline U}=\dfrac{\underline Z_C}{R+\underline Z_C}=\dfrac{\frac1{jC\omega}}{R+\frac1{jC\omega}}=\dfrac1{1+jRC\omega}$.
Module au carré : $\left|\dfrac{\underline U_C}{\underline U}\right|^2=\dfrac1{1+(RC\omega)^2}$.
Avec $RC\omega=1$ : $\boxed{\left|\dfrac{\underline U_C}{\underline U}\right|^2=\dfrac12}$ (sans unité).""",
    "ra7": r"""$\underline Z_R=R$, $\underline Z_L=jL\omega$, $\underline Z_C=\dfrac1{jC\omega}$.
Résistance : $R$ ne dépend pas de $\omega$, elle reste inchangée.
Quand $\omega\to0$ : $|\underline Z_L|=L\omega\to0$, la bobine est un fil ; $|\underline Z_C|=\dfrac1{C\omega}\to+\infty$, le condensateur est un circuit ouvert.
Quand $\omega\to+\infty$ : $|\underline Z_L|\to+\infty$, la bobine est un circuit ouvert ; $|\underline Z_C|\to0$, le condensateur est un fil.""",
    # level 11 (official correction, October 2025)
    "rx1": r"""Un courant est un déplacement ordonné de charges électriques.
Une tension est une différence de potentiels entre deux points.
Le courant qui sort d'un générateur est le même que celui qui y rentre : vrai.
Deux dipôles parcourus par le même courant sont en série.
Deux dipôles de la même maille : on ne peut rien dire.
Circuit à six résistances du sujet : $R_1$ et $R_2$ sont en série (même courant : celui qui traverse le générateur).""",
    "rx2": r"""$R_1$ et $R_2$ sont en parallèle : $R_{12}=\dfrac{R_1R_2}{R_1+R_2}=\dfrac{2\times2}{2+2}=1\ \text{k}\Omega$.
$R_3$ et $R_4$ sont en parallèle : $R_{34}=\dfrac{R_3R_4}{R_3+R_4}=\dfrac{1\times1}{1+1}=0{,}5\ \text{k}\Omega$.
$R_{12}$ et $R_{34}$ sont en série : pont diviseur de tension, $U=\dfrac{R_{12}}{R_{12}+R_{34}}\,E$.
$U=\dfrac{1}{1+0{,}5}\times15$, donc $\boxed{U=10\ \text{V}}$.""",
    "rx3": r"""On note $U'$ la tension aux bornes de $R_4$.
Loi des mailles : $U'=E-U=15-10=5\ \text{V}$.
Loi d'Ohm : $I_4=\dfrac{U'}{R_4}=\dfrac{5\ \text{V}}{1\ \text{k}\Omega}$, donc $\boxed{I_4=5\ \text{mA}}$.""",
    "rx4": r"""$3$ nœuds, $5$ branches ($E$, $R_1$, $R_2$, $R_3$, $R_4$), $6$ mailles.
$R_1$ et $R_2$ sont en parallèle : $R_{12}=\dfrac{R_1R_2}{R_1+R_2}$. $R_3$ et $R_4$ sont en parallèle : $R_{34}=\dfrac{R_3R_4}{R_3+R_4}$.
$R_{12}$ et $R_{34}$ sont en série : pont diviseur de tension, $U=\dfrac{R_{12}}{R_{12}+R_{34}}\,E$.
On multiplie en haut et en bas par $(R_1+R_2)(R_3+R_4)$ :
$\boxed{U=\dfrac{R_1R_2(R_3+R_4)}{R_1R_2(R_3+R_4)+R_3R_4(R_1+R_2)}\,E}$.
Loi des mailles : $U'=E-U=\dfrac{R_3R_4(R_1+R_2)}{R_1R_2(R_3+R_4)+R_3R_4(R_1+R_2)}\,E$.
Loi d'Ohm : $I_4=\dfrac{U'}{R_4}$, donc $\boxed{I_4=\dfrac{R_3(R_1+R_2)}{R_1R_2(R_3+R_4)+R_3R_4(R_1+R_2)}\,E}$.""",
    "rx5": r"""On redessine le circuit dans chaque cas (interrupteur ouvert : pas de courant ; fermé : fil). Colonne du milieu : $6R$ ($U_1$) puis $2R$ ($U_3$). Colonne de droite : $6R$ ($U_2$).
$K_1$ ouvert, $K_2$ ouvert : aucun courant dans la branche de droite, donc $U_2=0$. $6R$ et $2R$ en série, pont diviseur : $U_1=\dfrac{6R}{8R}E=\dfrac34E$ et $U_3=\dfrac{2R}{8R}E=\dfrac14E$.
$K_1$ ouvert, $K_2$ fermé : les deux $6R$ sont en parallèle, soit $3R$, en série avec $2R$. Pont diviseur : $U_1=U_2=\dfrac{3R}{5R}E=\dfrac35E$ et $U_3=\dfrac25E$.
$K_1$ fermé, $K_2$ ouvert : la branche de droite est directement sous $E$, donc $U_2=E$. Au milieu, $6R$ et $2R$ en série : $U_1=\dfrac34E$ et $U_3=\dfrac14E$.
$K_1$ fermé, $K_2$ fermé : $2R$ est court-circuitée, donc $U_3=0$, et $U_1=U_2=E$.
$$\begin{array}{c|c|c|c|c} K_1 & K_2 & U_1 & U_2 & U_3 \\ \hline O & O & \frac34E & 0 & \frac14E \\ O & F & \frac35E & \frac35E & \frac25E \\ F & O & \frac34E & E & \frac14E \\ F & F & E & E & 0 \end{array}$$""",
    # level 12 (official correction, October 2024)
    "ry1": r"""Loi d'Ohm (convention récepteur) : $U_3=R_3\,I_3$, donc $R_3=\dfrac{U_3}{I_3}$.
$R_3=\dfrac{4\ \text{V}}{2\ \text{mA}}$, donc $\boxed{R_3=2\ \text{k}\Omega}$.""",
    "ry2": r"""Loi des nœuds en $B$ : $I_3=I_2+I_4$, donc $I_2=I_3-I_4$.
$I_2=2-7$, donc $\boxed{I_2=-5\ \text{mA}}$.
$I_2 < 0$ : le courant circule en réalité dans le sens contraire de la flèche.""",
    "ry3": r"""Loi d'Ohm (convention récepteur) : $U_2=R_2\,I_2$.
$U_2=2\ \text{k}\Omega\times(-5\ \text{mA})$, donc $\boxed{U_2=-10\ \text{V}}$.""",
    "ry4": r"""Loi des mailles : $U_4+U_3-E=0$, donc $U_4=E-U_3$.
$U_4=6-4$, donc $\boxed{U_4=2\ \text{V}}$.""",
    "ry5": r"""On utilise les équivalences Thévenin/Norton, en refaisant le schéma à chaque étape. Le dipôle $AB$ est isolé : $2R$ est retirée.
Branche $2E$ en série avec $4R$ : Norton, source de courant $\dfrac{2E}{4R}=\dfrac{E}{2R}$ en parallèle avec $4R$.
En parallèle avec la source $I$ : source de courant $I-\dfrac{E}{2R}$ en parallèle avec $4R$.
Retour en Thévenin : $4R\left(I-\dfrac{E}{2R}\right)=4RI-2E$ en série avec $4R$.
Source $2I$ en parallèle avec $R$ : Thévenin, $2RI$ en série avec $R$, en sens opposé.
En série : $E_{th}=4RI-2E-2RI$ et $R_{th}=4R+R$, donc $\boxed{E_{th}=2RI-2E}$ et $\boxed{R_{th}=5R}$.
On remet $2R$, en série avec $R_{th}$ : pont diviseur de tension, $U=\dfrac{2R}{2R+5R}\,E_{th}=\dfrac27(2RI-2E)$.
Donc $\boxed{U=\dfrac47(RI-E)}$.""",
    "ry6": r"""On utilise les équivalences Thévenin/Norton, en refaisant le schéma à chaque étape.
$E$ en série avec $4R$ : Norton, source de courant $\dfrac{E}{4R}$ en parallèle avec $4R$.
Les deux $4R$ sont en parallèle : $2R$. Retour en Thévenin : $2R\times\dfrac{E}{4R}=\dfrac E2$ en série avec $2R$.
En série avec les deux $R$ : $\dfrac E2$ en série avec $2R+R+R=4R$.
Norton : source de courant $\dfrac{E/2}{4R}=\dfrac{E}{8R}$ en parallèle avec $4R$ et avec $2R$.
$4R$ et $2R$ en parallèle : $\dfrac{4R\times2R}{4R+2R}=\dfrac{4R}3$. La source $I$ sort de $A$ : le courant total entrant en $A$ est $\dfrac{E}{8R}-I$.
Loi d'Ohm : $U=\dfrac{4R}3\left(\dfrac{E}{8R}-I\right)$, donc $\boxed{U=\dfrac{E-8RI}{6}}$.""",
}


# ---------------------------------------------------------------- guided exercises on nodes and meshes

X26 = "Examen 2 d'électronique, janvier 2026"
NOUVEAUX = {}


def _n(id, enonce, calc, ans, sol, copie, formule, src=None, duree=3, figure=None):
    """New exercise with its copy and formula; calc None = open question."""
    e = v(id, enonce, calc, ans, sol, src, duree) if calc else o(id, enonce, sol, src, duree)
    if figure:
        e["enonce"] = figure + "\n\n" + e["enonce"]
    NOUVEAUX[id] = e
    COPIES_POOL[id], FORMULES_POOL[id] = copie, formule


def _meme_sens(d):
    d += Point(open=True).at((0, 0)).label("$A$", loc="left")
    d += (w := Fil().endpoints((0, 0), (1.5, 0)))
    courant(d, w, "$I$", debut=False)
    d += (e := R().endpoints((1.5, 0), (4.5, 0)).label("$R$"))
    tension(d, e, "$U$", cote=False, ofst=0.7)
    d += Point(open=True).at((4.5, 0)).label("$B$", loc="right")


def _noeud3(d):
    d += (w := Fil().endpoints((-3, 0), (0, 0)))
    courant(d, w, "$I_1$")
    d += (w := Fil().endpoints((0, 0), (2.5, 1.8)))
    courant(d, w, "$I_2$", debut=False)
    d += (w := Fil().endpoints((0, 0), (2.5, -1.8)))
    courant(d, w, "$I_3$", debut=False)
    d += Point().at((0, 0)).label("$A$", loc="top")


def _separe(d):
    d += (w := Fil().endpoints((-2, 0), (0, 0)))
    courant(d, w, "$I$")
    d += Point().at((0, 0))
    d += elm.Label().at((-0.45, 0.35)).label("$A$")
    d += Fil().endpoints((0, -1.3), (0, 1.3))
    for y, k in ((1.3, 1), (-1.3, 2)):
        d += (r := R().endpoints((0, y), (4.5, y)).label(f"$R_{k}$"))
        courant(d, r, f"$I_{k}$")
    d += Fil().endpoints((4.5, -1.3), (4.5, 1.3))
    d += Point().at((4.5, 0))
    d += elm.Label().at((4.95, 0.35)).label("$B$")
    d += (w := Fil().endpoints((4.5, 0), (6.5, 0)))
    courant(d, w, "$I'$", debut=False)


def _maille1(d):
    d += (s := SrcU().endpoints((0, 0), (0, 3.5)))
    tension(d, s, "$E$")
    d += (r := R().endpoints((0, 3.5), (5, 3.5)).label("$R_1$"))
    courant(d, r, "$I$")
    tension(d, r, "$U_1$", sens=-1, cote=False, ofst=0.6)
    d += (r := R().endpoints((5, 3.5), (5, 0)).label("$R_2$", loc="top"))
    tension(d, r, "$U_2$", sens=-1, ofst=0.8)
    d += Fil().endpoints((5, 0), (0, 0))


def _maille2(avec_i=False):
    def draw(d):
        d += (s := SrcU().endpoints((0, 0), (0, 3.5)))
        tension(d, s, "$E_1$")
        d += (r := R().endpoints((0, 3.5), (5, 3.5)).label("$R_1$"))
        courant(d, r, "$I$")
        if not avec_i:
            tension(d, r, "$U_1$", sens=-1, cote=False, ofst=0.6)
        d += (s := SrcU().endpoints((5, 0), (5, 3.5)))
        tension(d, s, "$E_2$", cote=False)
        if avec_i:
            d += R().endpoints((5, 0), (0, 0)).label("$R_2$")
        else:
            d += Fil().endpoints((5, 0), (0, 0))
    return draw


def _deux_mailles(d):
    d += (s := SrcU().endpoints((0, 0), (0, 3.5)))
    tension(d, s, "$E$")
    d += (r := R().endpoints((0, 3.5), (4.5, 3.5)).label("$R_1$"))
    courant(d, r, "$I_1$", debut=False)
    tension(d, r, "$U_1$", sens=-1, cote=False, ofst=0.6)
    d += Point().at((4.5, 3.5)).label("$A$", loc="top")
    d += Fil().endpoints((4.5, 3.5), (8, 3.5))
    d += (r := R().endpoints((4.5, 3.5), (4.5, 0)).label("$R_2$", loc="bottom"))
    courant(d, r, "$I_2$")
    d += (r := R().endpoints((8, 3.5), (8, 0)).label("$R_3$", loc="top"))
    courant(d, r, "$I_3$")
    tension(d, r, "$U$", sens=-1, ofst=0.9)
    d += Point().at((4.5, 0)).label("$B$", loc="bottom")
    d += Fil().endpoints((0, 0), (8, 0))


def _td1e2(d):
    d += Fil().endpoints((0, 0), (0, 3))
    d += (r := R().endpoints((0, 3), (5, 3)).label("$R_1$", loc="bottom"))
    courant(d, r, "$I_1$", sens=-1, loc="top")
    tension(d, r, "$U_1$")
    d += Point().at((5, 3)).label("$F$", loc="top")
    d += (r := R().endpoints((5, 3), (10, 3)).label("$R_2$", loc="bottom"))
    tension(d, r, "$U_2$", sens=-1)
    d += Fil().endpoints((10, 3), (10, 0))
    d += Point().at((0, 0)).label("$A$", loc="left")
    d += (r := R().endpoints((0, 0), (3.33, 0)).label("$R_3$", loc="bottom"))
    courant(d, r, "$I_2$", loc="bottom")
    tension(d, r, "$U_3$", sens=-1)
    d += Point().at((3.33, 0)).label("$D$", loc="bottom")
    d += (r := R().endpoints((3.33, 0), (6.66, 0)).label("$R_4$", loc="bottom"))
    tension(d, r, "$U_4$")
    d += Point().at((6.66, 0)).label("$C$", loc="bottom")
    d += (r := R().endpoints((6.66, 0), (10, 0)).label("$R_5$", loc="bottom"))
    tension(d, r, "$U_5$", sens=-1)
    d += Point().at((10, 0)).label("$B$", loc="right")
    d += elm.Line(arrow="->").endpoints((3.5, 0.4), (4.8, 2.6)).label("$U_7$", loc="top")
    d += elm.Line(arrow="->").endpoints((5.2, 2.6), (6.5, 0.4)).label("$U_6$", loc="top")
    d += (w := Fil().endpoints((0, -2.5), (0, 0)))
    courant(d, w, "$I$")
    d += (s := SrcU().endpoints((0, -2.5), (10, -2.5)))
    tension(d, s, "$E$", sens=-1, cote=False, ofst=0.8)
    d += Fil().endpoints((10, -2.5), (10, 0))


def _td1e1(d):
    d += Fil().endpoints((0, 0), (0, 6.5))
    d += R().endpoints((0, 6.5), (6, 6.5)).label("$R_1$")
    d += R().endpoints((0, 4.7), (6, 4.7)).label("$R_2$")
    d += Fil().endpoints((6, 6.5), (6, 4.7))
    d += R().endpoints((6, 4.7), (6, 2)).label("$R_3$", loc="top")
    d += (r := R().endpoints((0, 2), (3, 2)).label("$R_4$", loc="bottom"))
    d += R().endpoints((3, 2), (6, 2)).label("$R_5$", loc="bottom")
    d += (g := elm.Gap().endpoints((0, 2), (6, 2)))
    tension(d, g, "$U$", sens=-1, ofst=0.6, length=3)
    d += Point().at((0, 4.7))
    d += Point().at((6, 4.7))
    d += Point().at((0, 2))
    d += Point().at((6, 2))
    d += (w := Fil().endpoints((1.2, 0), (0.4, 0)))
    courant(d, w, "$I$", debut=False)
    d += Fil().endpoints((0.4, 0), (0, 0))
    d += (s := SrcU().endpoints((1.2, 0), (6, 0)))
    tension(d, s, "$E$", sens=-1, cote=False, ofst=0.8)
    d += Fil().endpoints((6, 0), (6, 2))


def _court(d):
    d += Point(open=True).at((-1, 0.8)).label("$A$", loc="left")
    d += Fil().endpoints((-1, 0.8), (0, 0.8))
    d += Fil().endpoints((0, 0), (0, 1.7))
    d += R().endpoints((0, 1.7), (4, 1.7)).label("$R$")
    d += Fil().endpoints((0, 0), (4, 0)).label("fil")
    d += Fil().endpoints((4, 0), (4, 1.7))
    d += Fil().endpoints((4, 0.8), (5, 0.8))
    d += Point(open=True).at((5, 0.8)).label("$B$", loc="right")


def _ouvert(d):
    d += (s := SrcU().endpoints((0, 0), (0, 3)))
    tension(d, s, "$E$")
    d += (r := R().endpoints((0, 3), (4, 3)).label("$R$"))
    courant(d, r, "$I$", debut=False)
    d += Inter().endpoints((4, 3), (4, 0)).label("$K$", loc="bottom")
    d += Fil().endpoints((4, 0), (0, 0))


F_N3 = fig(_noeud3, "Schéma : nœud A, I1 arrive, I2 et I3 repartent")
F_SEP = fig(_separe, "Schéma : I arrive en A et se partage en I1 (R1) et I2 (R2) ; tout se regroupe en B, d'où part I'")
F_M1 = fig(_maille1, "Schéma : une maille, source E à gauche (flèche vers le haut), R1 en haut (U1 vers la gauche), R2 à droite (U2 vers le haut), courant I")
F_M2 = fig(_maille2(), "Schéma : une maille, source E1 à gauche et source E2 à droite (flèches vers le haut), R1 en haut (U1 vers la gauche), courant I")
F_M2I = fig(_maille2(True), "Schéma : une maille, source E1 à gauche, source E2 à droite (flèches vers le haut), R1 en haut, R2 en bas, courant I")
F_2M = fig(_deux_mailles, "Schéma : E, R1 (I1, U1) vers le nœud A, puis R2 (I2) et R3 (I3) entre A et B, tension U aux bornes de R3")
F_T12 = fig(_td1e2, "Schéma du TD 1 : R1 de A à F, R2 de F à B, R3 de A à D, R4 de D à C, R5 de C à B, source E entre A et B ; flèches U1 vers F, U2 vers F, U3 vers A, U4 vers C, U5 vers C, U6 de F à C, U7 de D à F ; I et I1 arrivent en A, I2 en repart")
F_T11 = fig(_td1e1, "Schéma du TD 1 : R1 et R2 côte à côte, puis R3 ; en dessous R4 puis R5 (tension U) ; source E en bas, courant I")

_LN = r"nœud : $\sum I_{\text{entrants}}=\sum I_{\text{sortants}}$"
_LM = r"maille : flèche dans mon sens $+$, contre mon sens $-$, total $=0$"
_LO = r"$U=RI$ (flèches de $U$ et $I$ opposées)"

# Ohm
_n("h1", r"Une résistance a $12$ V à ses bornes et $3$ mA qui la traversent. $R$ (en kΩ) ?", "12/3", "4",
   r"$U=RI$, donc $R=U/I=12/3=4$ kΩ (V $/$ mA $=$ kΩ).",
   r"""Loi d'Ohm (convention récepteur) : $U=R\,I$, donc $R=\dfrac UI$.
$R=\dfrac{12\ \text{V}}{3\ \text{mA}}$, donc $\boxed{R=4\ \text{k}\Omega}$.""", _LO, figure=FIG_R)
_n("h2", r"$R=2$ kΩ, $I=3$ mA, mais la flèche de $U$ est dans le même sens que celle de $I$. $U$ (en V) ?", "-2*3", "-6",
   r"Flèches opposées : $U=RI$. Même sens : $U=-RI=-6$ V. Le signe vient seulement des flèches.",
   r"""$U$ et $I$ sont fléchés dans le même sens (convention générateur) : la loi d'Ohm s'écrit $U=-R\,I$.
$U=-2\ \text{k}\Omega\times3\ \text{mA}$, donc $\boxed{U=-6\ \text{V}}$.""", r"même sens : $U=-RI$",
   figure=fig(_meme_sens, "Schéma : résistance R entre A et B, courant I de A vers B et tension U fléchée vers B"))
_n("h3", r"L'interrupteur $K$ est ouvert. Courant $I$ (en mA) ?", "0", "0", r"Interrupteur ouvert : le chemin est coupé, $I=0$.",
   r"""L'interrupteur est ouvert : aucun courant ne peut traverser la branche.
Donc $\boxed{I=0\ \text{mA}}$.""", "interrupteur ouvert : $I=0$", duree=1, figure=fig(_ouvert, "Schéma : source E, résistance R et interrupteur K ouvert en série, courant I"))

# nodes
_n("n1", r"Au nœud $A$ : quels courants entrent, quels courants sortent ? Écrire la loi des nœuds.", None, None,
   r"""1. Je regarde la pointe de chaque flèche. $I_1$ pointe vers $A$ : il entre. $I_2$ et $I_3$ s'éloignent de $A$ : ils sortent.
2. Ce qui entre $=$ ce qui sort : $I_1=I_2+I_3$.""",
   r"""$I_1$ entre en $A$ ; $I_2$ et $I_3$ sortent de $A$.
Loi des nœuds en $A$ : $\boxed{I_1=I_2+I_3}$.""", _LN, figure=F_N3)
_n("n2", r"Même nœud : $I_1=5$ mA et $I_2=2$ mA. $I_3$ (en mA) ?", "5-2", "3", r"$I_1=I_2+I_3$, donc $I_3=I_1-I_2=3$ mA.",
   r"""Loi des nœuds en $A$ : $I_1=I_2+I_3$, donc $I_3=I_1-I_2$.
$I_3=5-2$, donc $\boxed{I_3=3\ \text{mA}}$.""", _LN, duree=2, figure=F_N3)
_n("n3", r"Même nœud : $I_1=2$ mA et $I_2=6$ mA. $I_3$ (en mA) ?", "2-6", "-4",
   r"$I_3=I_1-I_2=2-6=-4$ mA. Négatif n'est pas une faute : le courant va dans l'autre sens que la flèche.",
   r"""Loi des nœuds en $A$ : $I_1=I_2+I_3$, donc $I_3=I_1-I_2$.
$I_3=2-6$, donc $\boxed{I_3=-4\ \text{mA}}$.
$I_3 < 0$ : le courant circule en réalité dans le sens contraire de la flèche.""", _LN, duree=2, figure=F_N3)
_n("n4", r"$I=9$ mA arrive en $A$ et $I_1=6$ mA. $I_2$ (en mA) ?", "9-6", "3", r"En $A$ : $I$ entre, $I_1$ et $I_2$ sortent. $I=I_1+I_2$, donc $I_2=3$ mA.",
   r"""Loi des nœuds en $A$ : $I=I_1+I_2$, donc $I_2=I-I_1$.
$I_2=9-6$, donc $\boxed{I_2=3\ \text{mA}}$.""", _LN, duree=2, figure=F_SEP)
_n("n5", r"Même schéma : $I'$ qui repart de $B$ (en mA), avec $I_1=6$ mA et $I_2=3$ mA ?", "6+3", "9", r"En $B$ : $I_1$ et $I_2$ entrent, $I'$ sort. $I'=I_1+I_2=9$ mA : on retrouve $I$.",
   r"""Loi des nœuds en $B$ : $I_1+I_2=I'$.
$I'=6+3$, donc $\boxed{I'=9\ \text{mA}}$ (on retrouve $I$).""", _LN, duree=2, figure=F_SEP)
_n("n6", r"Au nœud $A$ du schéma : $I_1=-1{,}84$ A et $I_2=0{,}84$ A. $I$ (en A) ?", "Rational(84,100)+Rational(184,100)", "Rational(67,25)",
   r"En $A$ : $I$ et $I_1$ entrent, $I_2$ sort. $I+I_1=I_2$, donc $I=I_2-I_1=0{,}84-(-1{,}84)=2{,}68$ A. J'écris la loi avec les flèches, je remplace les valeurs (signe compris) seulement après.",
   r"""Loi des nœuds en $A$ : $I+I_1=I_2$, donc $I=I_2-I_1$.
$I=0{,}84-(-1{,}84)$, donc $\boxed{I=2{,}68\ \text{A}}$.""", _LN, TD1 + ", ex. 2", figure=F_T12)

# meshes
_n("m1", r"Je parcours la maille dans le sens des aiguilles d'une montre, en partant du bas à gauche. Écrire la loi des mailles.", None, None,
   r"""1. Je monte par $E$ : sa flèche va vers le haut, dans mon sens : $+E$.
2. Je vais à droite par $R_1$ : la flèche $U_1$ va vers la gauche, contre moi : $-U_1$.
3. Je descends par $R_2$ : la flèche $U_2$ va vers le haut, contre moi : $-U_2$.
4. Retour au départ, total nul : $E-U_1-U_2=0$.""",
   r"""Loi des mailles (sens horaire) : $\boxed{E-U_1-U_2=0}$.""", _LM, TD1 + ", ex. 3", figure=F_M1)
_n("m2", r"Même maille : $E=12$ V et $U_1=5$ V. $U_2$ (en V) ?", "12-5", "7", r"$E-U_1-U_2=0$, donc $U_2=E-U_1=7$ V.",
   r"""Loi des mailles (sens horaire) : $E-U_1-U_2=0$, donc $U_2=E-U_1$.
$U_2=12-5$, donc $\boxed{U_2=7\ \text{V}}$.""", _LM, duree=2, figure=F_M1)
_n("m3", r"$E_1=10$ V et $E_2=4$ V. $U_1$ (en V) ?", "10-4", "6",
   r"Sens horaire : je monte par $E_1$ ($+E_1$), je vais contre $U_1$ ($-U_1$), je descends contre la flèche de $E_2$ ($-E_2$). $E_1-U_1-E_2=0$, donc $U_1=6$ V.",
   r"""Loi des mailles (sens horaire) : $E_1-U_1-E_2=0$, donc $U_1=E_1-E_2$.
$U_1=10-4$, donc $\boxed{U_1=6\ \text{V}}$.""", _LM, figure=F_M2)
_T12 = r"$E=240$ V, $U_1=-184$ V, $U_4=-110$ V, $U_5=46$ V. "
_n("m4", _T12 + r"Maille $E$, $R_1$, $R_2$ : $U_2$ (en V) ?", "240-184", "56",
   r"Je pars de $B$ : $E$ dans mon sens ($+E$, jusqu'à $A$), $U_1$ dans mon sens ($+U_1$, jusqu'à $F$), $U_2$ contre moi ($-U_2$, retour en $B$). $E+U_1-U_2=0$, donc $U_2=240-184=56$ V.",
   r"""Loi des mailles ($B$, $A$, $F$, $B$) : $E+U_1-U_2=0$, donc $U_2=E+U_1$.
$U_2=240+(-184)$, donc $\boxed{U_2=56\ \text{V}}$.""", _LM, TD1 + ", ex. 2", figure=F_T12)
_n("m5", _T12 + r"Maille $E$, $R_3$, $R_4$, $R_5$ : $U_3$ (en V) ?", "240-110-46", "84",
   r"De $B$ à $A$ : $+E$. De $A$ à $D$ : contre $U_3$. De $D$ à $C$ : avec $U_4$. De $C$ à $B$ : contre $U_5$. $E-U_3+U_4-U_5=0$, donc $U_3=240-110-46=84$ V.",
   r"""Loi des mailles ($B$, $A$, $D$, $C$, $B$) : $E-U_3+U_4-U_5=0$, donc $U_3=E+U_4-U_5$.
$U_3=240+(-110)-46$, donc $\boxed{U_3=84\ \text{V}}$.""", _LM, TD1 + ", ex. 2", figure=F_T12)
_n("m6", _T12 + r"Maille $E$, $R_1$, flèche $U_6$, $R_5$ : $U_6$ (en V) ?", "46-240+184", "-10",
   r"De $B$ à $A$ : $+E$. De $A$ à $F$ : $+U_1$. De $F$ à $C$ : $+U_6$. De $C$ à $B$ : $-U_5$. $E+U_1+U_6-U_5=0$, donc $U_6=46-240+184=-10$ V.",
   r"""Loi des mailles ($B$, $A$, $F$, $C$, $B$) : $E+U_1+U_6-U_5=0$, donc $U_6=U_5-E-U_1$.
$U_6=46-240-(-184)$, donc $\boxed{U_6=-10\ \text{V}}$.""", _LM, TD1 + ", ex. 2", figure=F_T12)

# nodes, meshes and Ohm together
_n("k1", r"$E=12$ V, $R_1=1$ kΩ, $R_2=2$ kΩ. Courant $I$ (en mA) ?", "12/(1+2)", "4",
   r"""1. Maille : $E-U_1-U_2=0$.
2. Ohm : $U_1=R_1I$ et $U_2=R_2I$.
3. Je remplace : $E=(R_1+R_2)I$.
4. $I=12/3=4$ mA.""",
   r"""Loi des mailles (sens horaire) : $E-U_1-U_2=0$.
Loi d'Ohm : $U_1=R_1I$ et $U_2=R_2I$, donc $E=(R_1+R_2)\,I$.
$I=\dfrac{E}{R_1+R_2}=\dfrac{12}{1+2}$, donc $\boxed{I=4\ \text{mA}}$.""", _LM + " · " + _LO, figure=F_M1)
_n("k2", r"$E_1=10$ V, $E_2=4$ V, $R_1=1$ kΩ, $R_2=2$ kΩ. Courant $I$ (en mA) ?", "(10-4)/(1+2)", "2",
   r"Maille : $E_1-R_1I-E_2-R_2I=0$, donc $E_1-E_2=(R_1+R_2)I$ et $I=6/3=2$ mA.",
   r"""Loi des mailles (sens horaire) et loi d'Ohm : $E_1-R_1I-E_2-R_2I=0$.
$I=\dfrac{E_1-E_2}{R_1+R_2}=\dfrac{10-4}{1+2}$, donc $\boxed{I=2\ \text{mA}}$.""", _LM + " · " + _LO, duree=4, figure=F_M2I)
_D2 = r"$E=12$ V, $R_1=2$ kΩ, $R_2=6$ kΩ, $R_3=3$ kΩ, $I_1=3$ mA. "
_n("k3", _D2 + r"Étape 1 : $U_1$ (en V) ?", "2*3", "6", r"Loi d'Ohm sur $R_1$ : $U_1=R_1I_1=6$ V.",
   r"""Loi d'Ohm : $U_1=R_1\,I_1$.
$U_1=2\ \text{k}\Omega\times3\ \text{mA}$, donc $\boxed{U_1=6\ \text{V}}$.""", _LO, duree=2, figure=F_2M)
_n("k4", _D2 + r"Étape 2 : $U$ (en V), sachant $U_1=6$ V ?", "12-6", "6", r"Grande maille : $E-U_1-U=0$, donc $U=6$ V.",
   r"""Loi des mailles ($E$, $R_1$, $R_3$) : $E-U_1-U=0$, donc $U=E-U_1$.
$U=12-6$, donc $\boxed{U=6\ \text{V}}$.""", _LM, duree=2, figure=F_2M)
_n("k5", _D2 + r"Étape 3 : $I_2$ (en mA), sachant $U=6$ V ?", "6/6", "1", r"$R_2$ est entre $A$ et $B$ comme $R_3$ : même tension $U$. $I_2=U/R_2=1$ mA.",
   r"""$R_2$ et $R_3$ sont en parallèle : la tension aux bornes de $R_2$ est aussi $U$.
Loi d'Ohm : $I_2=\dfrac{U}{R_2}=\dfrac{6\ \text{V}}{6\ \text{k}\Omega}$, donc $\boxed{I_2=1\ \text{mA}}$.""", _LO, duree=2, figure=F_2M)
_n("k6", _D2 + r"Étape 4 : $I_3$ (en mA), sachant $I_2=1$ mA ?", "3-1", "2", r"Nœud $A$ : $I_1=I_2+I_3$, donc $I_3=2$ mA. Contrôle : $R_3I_3=6$ V $=U$.",
   r"""Loi des nœuds en $A$ : $I_1=I_2+I_3$, donc $I_3=I_1-I_2$.
$I_3=3-1$, donc $\boxed{I_3=2\ \text{mA}}$.
Vérification : $R_3I_3=3\times2=6\ \text{V}=U$.""", _LN, duree=2, figure=F_2M)

# equivalent resistance of a full circuit
_T11 = r"$R_1=R_2=4R$, $R_3=R_4=R$, $R_5=2R$. "
_n("q1", _T11 + r"Étape 1 : $R_4$ et $R_5$. Résistance équivalente (en nombre de $R$) ?", "1+2", "3", r"Aucun nœud entre $R_4$ et $R_5$ : série, $R+2R=3R$.",
   r"""$R_4$ et $R_5$ sont en série (même courant) : $R_{45}=R_4+R_5=R+2R$.
Donc $\boxed{R_{45}=3R}$.""", _A, TD1 + ", ex. 1", figure=F_T11)
_n("q2", _T11 + r"Étape 2 : $R_1$ et $R_2$. Résistance équivalente (en nombre de $R$) ?", "4*4/(4+4)", "2", r"Mêmes deux nœuds : parallèle, $\dfrac{4R\times4R}{8R}=2R$.",
   r"""$R_1$ et $R_2$ sont en parallèle (mêmes deux nœuds) : $R_{12}=\dfrac{R_1R_2}{R_1+R_2}=\dfrac{4R\times4R}{4R+4R}$.
Donc $\boxed{R_{12}=2R}$.""", _A, TD1 + ", ex. 1", figure=F_T11)
_n("q3", _T11 + r"Étape 3 : $R_{12}=2R$ avec $R_3$. Résistance équivalente (en nombre de $R$) ?", "2+1", "3", r"Une fois $R_1$ et $R_2$ remplacées, $R_{12}$ et $R_3$ sont en série : $3R$.",
   r"""$R_{12}$ et $R_3$ sont en série (même courant) : $R_{123}=R_{12}+R_3=2R+R$.
Donc $\boxed{R_{123}=3R}$.""", _A, TD1 + ", ex. 1", figure=F_T11)
_n("q4", _T11 + r"Étape 4 : $R_{eq}$ vue du générateur (en nombre de $R$) ?", "3*3/(3+3)", "Rational(3,2)", r"$R_{123}=3R$ et $R_{45}=3R$ ont les mêmes deux nœuds (ceux du générateur) : parallèle, $\dfrac{9R^2}{6R}=\dfrac32R$.",
   r"""$R_{123}$ et $R_{45}$ sont en parallèle (mêmes deux nœuds) : $R_{eq}=\dfrac{3R\times3R}{3R+3R}$.
Donc $\boxed{R_{eq}=\dfrac32R}$.""", _A, TD1 + ", ex. 1", figure=F_T11)
_n("q5", _T11 + r"Étape 5 : courant $I$ débité par le générateur (en nombre de $\frac ER$) ?", "1/Rational(3,2)", "Rational(2,3)", r"Le circuit se résume à $E$ et $R_{eq}$ : $I=\dfrac{E}{R_{eq}}=\dfrac{2E}{3R}$.",
   r"""Loi d'Ohm sur la résistance équivalente : $E=R_{eq}\,I$, donc $I=\dfrac{E}{\frac32R}$.
Donc $\boxed{I=\dfrac{2E}{3R}}$.""", _LO, TD1 + ", ex. 1", figure=F_T11)
_n("q6", r"Une résistance $R$ en parallèle avec un fil. Résistance équivalente (en Ω) ?", "0", "0", r"Le fil impose la même tension nulle : $R$ est court-circuitée, tout le courant passe par le fil.",
   r"""Le fil impose une tension nulle aux bornes de $R$ : $R$ est court-circuitée.
Donc $\boxed{R_{eq}=0\ \Omega}$.""", r"court-circuit : $R_{eq}=0$", duree=1, figure=fig(_court, "Schéma : résistance R en parallèle avec un fil entre A et B"))
_n("ry0", r"Combien de nœuds, de branches et de mailles dans ce circuit ?", None, None,
   r"Nœuds (au moins $3$ fils) : $4$. Branches (d'un nœud au suivant) : $6$. Mailles (chemins fermés) : $7$.",
   r"""$\boxed{4\text{ nœuds, }6\text{ branches, }7\text{ mailles}}$.""", "nœud : au moins $3$ branches · branche : entre deux nœuds · maille : chemin fermé",
   X24 + ", ex. 2", figure=FIG_X24E2)


TOUS = {e["id"]: e for lvl in POOL for e in lvl["exos"]}


def choisis(*niveaux):
    """Levels from (title, notions, 'id id id', exam?) with the exercises of TOUS and NOUVEAUX."""
    return [{"n": k, "titre": t, "notions": ns, "exos": [(TOUS | NOUVEAUX)[i] for i in ids.split()], **({"examen": True} if x else {})}
            for k, (t, ns, ids, x) in enumerate(niveaux, 1)]


def extrait(levels, d):
    """Entries of d (FORMULES or COPIES) for the exercises of these levels."""
    return {e["id"]: d[e["id"]] for lvl in levels for e in lvl["exos"] if e["id"] in d}


LEVELS = choisis(
    ("Courant, tension, puissance", ["grandeurs"], "r11 r12 r13 r14 r15 r16 r17", False),
    ("Loi d'Ohm", ["ohm"], "r21 r22 r23 h1 h2 r26 h3", False),
    ("Loi des nœuds, pas à pas", ["noeuds"], "n1 n2 n3 n4 n5 r35 r31 n6", False),
    ("Loi des mailles, pas à pas", ["mailles"], "m1 m2 m3 r34 m4 m5 m6", False),
    ("Nœuds, mailles et Ohm ensemble", ["noeuds", "mailles", "ohm"], "k1 k2 k3 k4 k5 k6 r32 r33", False),
    ("Résistances en série et en parallèle", ["association"], "r41 r42 r43 r44 r37 r47", False),
    ("Résistance équivalente d'un circuit", ["association", "ohm"], "r45 r46 q1 q2 q3 q4 q5 q6", False),
    ("Ponts diviseurs", ["diviseurs", "association"], "r51 r52 r53 r54 r55 r56 r57", False),
    ("Niveau examen : sujet B1 octobre 2025", ["association", "diviseurs", "mailles", "noeuds"], "rx1 rx2 rx3 rx4 rx5", True),
    ("Niveau examen : sujet B1 octobre 2024, ex. 2", ["noeuds", "mailles", "ohm"], "ry0 ry1 ry2 ry3 ry4", True),
)
_np = {n["id"]: n for n in NOTIONS_POOL}
NOTIONS = [
    _np["grandeurs"],
    {"id": "ohm", "titre": "Loi d'Ohm",
     "formule": r"$U=R\,I$ (flèches de $U$ et $I$ opposées) · même sens : $U=-R\,I$ · $P=R\,I^2$ · interrupteur fermé : $U=0$ · ouvert : $I=0$",
     "exemple": r"$R=2$ kΩ et $I=3$ mA : $U=6$ V",
     "cours": r"Unités à retenir : kΩ $\times$ mA $=$ V ; V $/$ kΩ $=$ mA ; V $/$ mA $=$ kΩ. Dans une résistance, on dessine la flèche de $U$ dans le sens opposé à celle de $I$, et la formule est $U=RI$ sans signe moins."},
    {"id": "noeuds", "titre": "Loi des nœuds",
     "formule": r"ce qui entre $=$ ce qui sort : $\sum I_{\text{entrants}}=\sum I_{\text{sortants}}$",
     "exemple": r"$I_1$ entre, $I_2$ et $I_3$ sortent : $I_1=I_2+I_3$",
     "cours": F_N3 + "\n\n" + r"""Image : l'eau dans des tuyaux. À un croisement, l'eau qui arrive repart entièrement.

Un nœud est un point où au moins trois fils se rejoignent.

1. Je choisis un nœud.
2. Je regarde la pointe de chaque flèche : elle pointe vers le nœud, le courant entre ; elle s'éloigne, il sort.
3. J'écris : somme de ceux qui entrent $=$ somme de ceux qui sortent.
4. J'isole le courant cherché, puis je remplace par les nombres.

Un résultat négatif n'est pas une faute : le courant va dans l'autre sens que la flèche. On ne change pas la flèche."""},
    {"id": "mailles", "titre": "Loi des mailles",
     "formule": r"je fais le tour d'une boucle : flèche dans mon sens $+$, contre mon sens $-$, total $=0$",
     "exemple": r"$E-U_1-U_2=0$",
     "cours": F_M1 + "\n\n" + r"""Image : une randonnée en boucle. Je monte, je descends, et je reviens à la même altitude : le total est nul.

Une maille est un chemin fermé.

1. Je choisis une boucle, un point de départ et un sens de parcours (par exemple celui des aiguilles d'une montre).
2. À chaque flèche de tension rencontrée : dans mon sens, j'écris $+$ ; contre mon sens, j'écris $-$. Je ne regarde pas les courants.
3. Retour au départ : le total vaut $0$.
4. J'isole la tension cherchée, puis je remplace par les nombres.
5. S'il faut un courant, je remplace chaque tension de résistance par $RI$.

Sur le schéma : je monte par $E$ ($+E$), je vais contre $U_1$ ($-U_1$), je descends contre $U_2$ ($-U_2$), donc $E-U_1-U_2=0$."""},
    _np["association"], _np["diviseurs"],
]
_fait = {"grandeurs": "grandeurs", "association": "association", "diviseurs": "diviseurs"}
QUIZ = [q for q in QUIZ_POOL if q["notion"] in _fait]
QUIZ += [{**q, "notion": n} for q in QUIZ_POOL for n, mot in (("ohm", "interrupteur"), ("noeuds", "Une branche"), ("mailles", "même maille"))
         if q["notion"] in ("dipoles", "kirchhoff") and mot in q["q"]]
QUIZ += [
    {"notion": "ohm", "type": "qcm", "q": r"$2$ kΩ traversée par $3$ mA :", "choix": [r"$6$ V", r"$6$ kV", r"$1{,}5$ V", r"$6$ mV"], "bonne": 0},
    {"notion": "noeuds", "type": "qcm", "q": r"$I_1$ entre, $I_2$ et $I_3$ sortent. La loi des nœuds est :", "choix": [r"$I_1=I_2+I_3$", r"$I_1+I_2=I_3$", r"$I_1+I_2+I_3=0$", r"$I_1=I_2=I_3$"], "bonne": 0},
    {"notion": "mailles", "type": "qcm", "q": r"Je rencontre une flèche de tension contre mon sens de parcours. J'écris :", "choix": [r"$-$", r"$+$", r"rien", r"$=$"], "bonne": 0},
]
FORMULES = extrait(LEVELS, FORMULES_POOL)
COPIES = extrait(LEVELS, COPIES_POOL)
