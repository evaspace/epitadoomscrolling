"""Teacher grading grids (« barème du prof ») for the « copie 20/20 » method mode.

One grid per method type, binary criteria summing to 20: after writing the copy on paper the student
ticks what the copy contains; every unticked criterion is a flagged mistake (event_log kind 'faute',
exo_id '<grid>:<index>') and is recalled on the next exercise of the same type.
Grids follow the official corrections: APIS S1 (TD4 Suites 2031, finals 2020-2029): theorem named, every sign justified,
quantifiers written, conclusion sentence; physics S1-S3: see GRILLES_PHYSIQUE; architecture S1-S3: see GRILLES_ARCHI;
electronics S1-S3: see GRILLES_ELEC; algorithmics S1-S3: see GRILLES_ALGO;
C programming: see GRILLES_PROG.
"""

# key -> (title, [(criterion, points, mistake flagged when unticked)])
GRILLES = {
    'definition': ("Définition avec quantificateurs", [
        ("Quantificateurs dans le bon ordre (par exemple $\\forall\\varepsilon > 0,\\ \\exists N\\in\\mathbb N,\\ \\forall n\\geqslant N$)", 6,
         "ordre des quantificateurs"),
        ("Chaque variable a son ensemble ($n\\in\\mathbb N$, $\\varepsilon > 0$, $\\ell\\in\\mathbb R$, $M\\in\\mathbb R$)", 4,
         "variable non quantifiée"),
        ("Inégalités strictes et larges exactes ($<$ ou $\\leqslant$ comme dans le cours)", 4, "strict et large confondus"),
        ("Exemple ou contre-exemple vérifié par un calcul, pas seulement donné", 4, "exemple non vérifié"),
        ("Cas particuliers séparés quand il y en a (par exemple $q=1$ et $q\\neq1$)", 2, "cas oublié"),
    ]),
    'ag': ("Suite arithmétique ou géométrique", [
        ("Nature justifiée : $u_{n+1}=u_n+r$ ou $u_{n+1}=q\\,u_n$ pour tout $n$", 4, "nature non justifiée"),
        ("Terme général écrit à partir du bon indice : $u_n=u_p+(n-p)r$ ou $u_n=u_pq^{n-p}$", 5, "décalage d'indice"),
        ("Somme : nombre de termes juste ($n-p+1$) et formule citée", 5, "nombre de termes faux"),
        ("Cas $q=1$ séparé de $q\\neq1$ (somme, limite, signe)", 2, "cas $q=1$ oublié"),
        ("Calcul mené jusqu'au bout et résultat encadré", 4, "résultat non encadré"),
    ]),
    'variation': ("Sens de variation", [
        ("Domaine écrit : « pour tout $n\\in\\mathbb N$ » (ou $n\\geqslant1$)", 2, "domaine oublié"),
        ("Méthode annoncée : différence $u_{n+1}-u_n$, quotient $\\frac{u_{n+1}}{u_n}$ ou $u_n=f(n)$", 2, "méthode non annoncée"),
        ("Méthode du quotient : $u_n > 0$ prouvé avant de comparer à $1$ (coche si tu as fait la différence)", 2,
         "quotient sans $u_n > 0$"),
        ("Calcul réduit jusqu'à une forme dont le signe se lit (même dénominateur, facteurs)", 5, "calcul non réduit"),
        ("Signe justifié facteur par facteur, pas seulement affirmé", 4, "signe affirmé sans preuve"),
        ("Tableau : signe de $u_{n+1}-u_n$ et flèches de $u_n$, avec le rang où le signe change", 3, "tableau de variations absent"),
        ("Conclusion : strictement ou au sens large, et à partir de quel rang", 2, "stricte et large confondues"),
    ]),
    'bornee': ("Suite bornée, encadrement", [
        ("But annoncé : trouver $m$ et $M$ réels avec $\\forall n,\\ m\\leqslant u_n\\leqslant M$", 3, "but non annoncé"),
        ("Chaque morceau encadré avec sa raison ($-1\\leqslant\\cos n\\leqslant1$, $n+1\\geqslant1$…)", 6, "encadrement non justifié"),
        ("Inégalités combinées légalement : on additionne, on ne soustrait pas, on multiplie par un positif", 5,
         "opération interdite sur des inégalités"),
        ("Bornes $m$ et $M$ explicites et indépendantes de $n$", 4, "borne qui dépend de $n$"),
        ("Conclusion « donc $(u_n)$ est bornée » (ou minorée, majorée)", 2, "conclusion absente"),
    ]),
    'limite': ("Calcul de limite", [
        ("Forme indéterminée nommée (« $\\frac\\infty\\infty$ », « $\\infty-\\infty$ », « $1^\\infty$ »)", 3, "forme indéterminée non nommée"),
        ("Bonne technique : terme dominant en facteur, quantité conjuguée, passage à $e^{n\\ln(\\cdot)}$", 6, "technique non montrée"),
        ("Limites usuelles et croissances comparées citées par leur nom", 5, "croissances comparées non citées"),
        ("Opérations sur les limites justifiées (somme, produit, quotient, composée)", 4, "opération non justifiée"),
        ("Résultat encadré : $\\lim u_n=\\dots$", 2, "résultat non encadré"),
    ]),
    'gendarmes': ("Gendarmes et comparaison", [
        ("Encadrement $a_n\\leqslant u_n\\leqslant b_n$ prouvé pour tout $n\\geqslant n_0$", 7, "encadrement non prouvé"),
        ("Limites de $a_n$ et $b_n$ calculées (égales), ou minorant qui tend vers $+\\infty$", 5, "limites des bornes non calculées"),
        ("Théorème nommé : gendarmes, ou minoration / majoration", 4, "théorème non nommé"),
        ("Le théorème donne l'existence de la limite : pas de « $\\lim u_n$ » écrit avant de l'avoir conclue", 2,
         "limite écrite avant d'exister"),
        ("Conclusion avec la valeur de la limite", 2, "conclusion absente"),
    ]),
    'arith_geo_rec': ("Suite arithmético-géométrique", [
        ("Point fixe : $\\ell=a\\ell+b$ résolu", 4, "point fixe non calculé"),
        ("$v_n=u_n-\\ell$ défini et $v_{n+1}=a\\,v_n$ calculé ligne à ligne", 6, "suite auxiliaire non prouvée géométrique"),
        ("$v_n=v_0a^n$ puis $u_n=\\ell+(u_0-\\ell)a^n$", 4, "retour à $u_n$ oublié"),
        ("Vérification sur $u_0$ ou $u_1$", 2, "formule non vérifiée"),
        ("Limite discutée selon $a$ ($|a| < 1$ : $u_n\\to\\ell$)", 4, "limite non discutée"),
    ]),
    'limite_monotone': ("Théorème de la limite monotone", [
        ("Monotonie prouvée (signe de $u_{n+1}-u_n$ justifié)", 6, "monotonie non prouvée"),
        ("Majorant (si croissante) ou minorant (si décroissante) prouvé, indépendant de $n$", 6, "majorant qui dépend de $n$"),
        ("Théorème de la limite monotone nommé", 4, "théorème non nommé"),
        ("Conclusion juste : $(u_n)$ converge et $\\ell\\leqslant M$, sans dire que la limite vaut le majorant", 4,
         "majorant pris pour la limite"),
    ]),
    'adjacentes': ("Suites adjacentes", [
        ("Définition rappelée : l'une croissante, l'autre décroissante, $v_n-u_n\\to0$", 3, "définition non rappelée"),
        ("Monotonie de $(u_n)$ prouvée", 5, "monotonie de $(u_n)$ non prouvée"),
        ("Monotonie de $(v_n)$ prouvée", 5, "monotonie de $(v_n)$ non prouvée"),
        ("$\\lim(v_n-u_n)=0$ calculée", 4, "limite de la différence oubliée"),
        ("Théorème nommé : même limite $\\ell$ et $u_n\\leqslant\\ell\\leqslant v_n$", 3, "conclusion du théorème absente"),
    ]),
    'recurrente': ("Suite récurrente $u_{n+1}=f(u_n)$", [
        ("Propriété $P(n)$ écrite en entier", 2, "$P(n)$ non écrite"),
        ("Initialisation vérifiée sur $u_0$", 2, "initialisation oubliée"),
        ("Hérédité : « soit $n\\in\\mathbb N$ tel que $P(n)$ », puis hypothèse utilisée et citée", 5,
         "« pour tout $n$ » supposé dans l'hérédité"),
        ("Passage de $u_n$ à $f(u_n)$ justifié (sens de variation de $f$ ou calcul)", 3, "passage à $f(u_n)$ non justifié"),
        ("Conclusion de la récurrence", 1, "récurrence non conclue"),
        ("Monotonie prouvée (signe de $u_{n+1}-u_n$)", 3, "monotonie non prouvée"),
        ("Limite : convergence établie d'abord, $f$ continue, $\\ell=f(\\ell)$, bon point fixe choisi grâce à l'encadrement", 4,
         "point fixe pris sans convergence"),
    ]),
    'extraites': ("Suites extraites", [
        ("Suites extraites choisies et exprimées ($u_{2n}$, $u_{2n+1}$…)", 6, "extraites mal exprimées"),
        ("Limite de chaque extraite calculée", 6, "limite d'une extraite oubliée"),
        ("Théorème cité : deux limites différentes, donc divergence ; même limite pour $u_{2n}$ et $u_{2n+1}$, donc convergence", 6,
         "théorème non cité"),
        ("Conclusion", 2, "conclusion absente"),
    ]),
    'landau': ("Comparaison : $o$, $O$, $\\sim$", [
        ("Critère annoncé : quotient $\\frac{u_n}{v_n}$, $v_n\\neq0$ à partir d'un rang", 3, "$v_n\\neq0$ non vérifié"),
        ("Termes dominants mis en facteur", 5, "terme dominant non factorisé"),
        ("Limite du quotient calculée", 5, "limite du quotient non calculée"),
        ("Toutes les relations conclues ($o$, $O$, $\\sim$, et $\\sim\\Rightarrow O$)", 5, "relation oubliée"),
        ("Aucune somme ni composée d'équivalents", 2, "somme d'équivalents"),
    ]),
    'demo': ("Démonstration du cours", [
        ("Hypothèses et but écrits avant de commencer", 3, "but non écrit"),
        ("Définition avec quantificateurs écrite puis utilisée", 5, "définition non utilisée"),
        ("Choix de $\\varepsilon$ ou de $N$ explicite et justifié", 5, "choix de $\\varepsilon$ ou $N$ non justifié"),
        ("Chaque implication justifiée", 5, "implication non justifiée"),
        ("Conclusion qui reprend l'énoncé", 2, "conclusion absente"),
    ]),
}

# Physics (S1 to S3). Sources: the official corrections of annales/md (S1 midterms and finals 2022-2026: QCM then
# exercises where every answer gives the system, the law, the projection, the literal expression then the numbers;
# S2 midterms and finals 2021-2030: tennis shot, pendulum, bowl, Brayton and Carnot cycles), and for S2 electromagnetism,
# S3 Gauss and quantum the Moodle TD corrections the paths are built from (parcours/src/phys_*.py docstrings).
GRILLES_PHYSIQUE = {
    'ph_vecteurs': ("Vecteurs et produits", [
        ("Composantes écrites dans une base nommée ($\\vec u_x,\\vec u_y,\\vec u_z$)", 4, "base non nommée"),
        ("Produit scalaire : somme des produits des composantes, résultat écrit comme un nombre", 4, "produit scalaire écrit comme un vecteur"),
        ("Produit vectoriel : chaque composante calculée, résultat écrit comme un vecteur", 5, "composante du produit vectoriel fausse"),
        ("Norme : $\\sqrt{x^2+y^2+z^2}$ simplifiée", 3, "norme non simplifiée"),
        ("Vérification : $\\vec u\\wedge\\vec v$ orthogonal à $\\vec u$ et à $\\vec v$ (produit scalaire nul)", 2, "orthogonalité non vérifiée"),
        ("Résultat encadré, avec son unité s'il en a une", 2, "résultat non encadré"),
    ]),
    'ph_derivee': ("Dériver en fonction du temps", [
        ("Variable $t$ annoncée, constantes repérées ($\\omega$, $R$, $K$…)", 3, "constante dérivée comme une variable"),
        ("Règle nommée : composée ($\\cos\\omega t)'=-\\omega\\sin\\omega t$, produit, quotient", 5, "facteur $\\omega$ de la composée oublié"),
        ("Chaque composante dérivée séparément", 4, "composante oubliée"),
        ("Base mobile : $\\frac{d\\vec u_\\rho}{dt}=\\dot\\theta\\,\\vec u_\\theta$ dérivé, base cartésienne fixe", 5, "vecteur unitaire mobile non dérivé"),
        ("Résultat simplifié et encadré", 3, "résultat non simplifié"),
    ]),
    'ph_cinematique': ("Cinématique en cartésiennes", [
        ("Repère et base précisés", 2, "repère non précisé"),
        ("Trajectoire : $t$ éliminé ($\\cos^2+\\sin^2=1$ ou $t=\\frac{x}{v_0}$), nature nommée (droite, ellipse, parabole)", 4,
         "nature de la trajectoire non nommée"),
        ("$\\vec V$ : dérivée de $\\overrightarrow{OM}$ composante par composante", 4, "vitesse non dérivée composante par composante"),
        ("Norme $V=\\sqrt{\\dot x^2+\\dot y^2}$ simplifiée", 3, "norme non simplifiée"),
        ("$\\vec a$ : dérivée de $\\vec V$, reliée à $\\overrightarrow{OM}$ si l'énoncé le demande", 3, "accélération non dérivée"),
        ("Conditions initiales écrites pour fixer les constantes d'intégration", 2, "constante d'intégration oubliée"),
        ("Cohérence vérifiée (par exemple $\\dot y=-2\\dot x$ pour $y=2-2x$)", 2, "cohérence non vérifiée"),
    ]),
    'ph_projectile': ("Chute libre et projectile", [
        ("Référentiel terrestre, système, repère cartésien", 3, "référentiel ou système non précisé"),
        ("Deuxième loi de Newton : seul le poids, donc $\\vec a=(0,-g)$", 4, "loi de Newton non écrite"),
        ("$\\vec v$ par intégration, avec $\\vec v(0)$ écrit", 3, "vitesse initiale oubliée"),
        ("$\\overrightarrow{OM}$ par intégration, avec $\\overrightarrow{OM}(0)$ écrit", 3, "position initiale oubliée"),
        ("Trajectoire : $t=\\frac{x}{v_0}$ remplacé, parabole nommée", 3, "trajectoire non nommée"),
        ("Expression littérale puis valeur avec unité, comparée à la donnée (filet, ligne)", 3, "valeur non comparée à la donnée"),
        ("Limite du modèle : frottements de l'air négligés", 1, "limite du modèle oubliée"),
    ]),
    'ph_polaires': ("Polaires, cylindriques, Frenet", [
        ("$\\overrightarrow{OM}$ écrit dans la base mobile ($\\rho\\,\\vec u_\\rho+z\\,\\vec u_z$)", 3, "position mal écrite en base mobile"),
        ("$\\frac{d\\vec u_\\rho}{dt}=\\dot\\theta\\,\\vec u_\\theta$ et $\\frac{d\\vec u_\\theta}{dt}=-\\dot\\theta\\,\\vec u_\\rho$ cités", 4,
         "dérivée des vecteurs unitaires oubliée"),
        ("$\\vec V$ dérivé terme à terme, pas recopié du cours", 4, "vitesse recopiée sans dérivation"),
        ("$\\vec a$ dérivé, puis le cas de l'énoncé appliqué ($\\rho$ constant, $\\dot\\theta$ constant)", 4, "cas particulier non appliqué"),
        ("Normes calculées", 2, "norme oubliée"),
        ("Frenet : $a_T=\\frac{dV}{dt}$, $a_N=\\frac{V^2}{R_c}$, et cas limite vérifié ($K=0$ donne $R_c=R$)", 3, "cas limite non vérifié"),
    ]),
    'ph_newton': ("Lois de Newton", [
        ("Système et référentiel galiléen précisés", 2, "système ou référentiel non précisé"),
        ("Bilan des forces complet : chaque force avec son point d'application et sa direction, sur un schéma", 4, "force oubliée au bilan"),
        ("Deuxième loi écrite en vecteurs : $\\sum\\vec F_{ext}=m\\vec a$", 3, "loi de Newton non écrite en vecteurs"),
        ("Projection sur des axes nommés (le long du plan, normale), signes justifiés", 4, "erreur de signe en projection"),
        ("Hypothèses utilisées : fil inextensible et de masse négligeable, donc même $a$ et même $T$", 2, "hypothèse du fil non citée"),
        ("Expression littérale avant l'application numérique", 3, "application numérique sans expression littérale"),
        ("Application numérique avec unité", 2, "unité oubliée"),
    ]),
    'ph_statique': ("Moments et équilibre", [
        ("Bilan des forces avec points d'application (poids d'un corps homogène en son milieu)", 4, "point d'application faux"),
        ("Équilibre de translation : $\\sum\\vec F_{ext}=\\vec 0$ projeté sur deux axes", 4, "équilibre de translation non projeté"),
        ("Axe de rotation choisi, moments $\\pm F\\,d$ avec le bras de levier et le signe", 6, "bras de levier ou signe du moment faux"),
        ("Expression littérale puis application numérique avec unité", 4, "application numérique sans expression littérale"),
        ("Chaque inconnue conclue", 2, "inconnue non conclue"),
    ]),
    'ph_frenet': ("Newton en base de Frenet", [
        ("Forces représentées au point M (poids, réaction normale)", 3, "force oubliée au bilan"),
        ("$\\vec a=\\frac{dv}{dt}\\vec u_T+\\frac{v^2}{r}\\vec u_N$ écrit", 4, "accélération de Frenet non écrite"),
        ("Newton projeté sur $\\vec u_T$ et sur $\\vec u_N$, signes justifiés", 5, "erreur de signe en projection"),
        ("Vitesse remplacée par son expression ($V^2=2gr(1-\\cos\\theta)$)", 3, "vitesse non remplacée"),
        ("Condition physique traduite (décollement : $R=0$)", 3, "condition physique non traduite"),
        ("Résultat littéral encadré", 2, "résultat non encadré"),
    ]),
    'ph_travail': ("Travail et puissance", [
        ("Force constante et déplacement $\\overrightarrow{AB}$ identifiés", 3, "déplacement non identifié"),
        ("$W=\\vec F\\cdot\\overrightarrow{AB}=F\\,AB\\cos\\alpha$, angle entre la force et le déplacement", 5, "mauvais angle dans le travail"),
        ("Signe interprété : moteur, résistant, nul pour une force perpendiculaire ($\\vec R_N$)", 4, "signe du travail non interprété"),
        ("Poids : $W=mg(z_A-z_B)$, indépendant du chemin", 3, "travail du poids faux"),
        ("Puissance $P=\\vec F\\cdot\\vec v$ ou $\\frac{W}{\\Delta t}$ si demandée", 2, "puissance mal définie"),
        ("Application numérique en joules ou en watts", 3, "unité oubliée"),
    ]),
    'ph_energie': ("Théorèmes énergétiques", [
        ("Système, état initial et état final nommés", 3, "états initial et final non nommés"),
        ("Théorème nommé et ses conditions : énergie cinétique, ou conservation de $E_m$ si les forces sont conservatives", 5,
         "théorème appliqué hors de ses conditions"),
        ("Travail de chaque force calculé, travail nul justifié", 4, "travail d'une force oublié"),
        ("Équation écrite entre les deux points ($\\frac12mv_B^2=mgh$)", 3, "équation entre les deux points absente"),
        ("Expression littérale puis application numérique avec unité", 3, "application numérique sans expression littérale"),
        ("Vérification : signe et ordre de grandeur", 2, "résultat non vérifié"),
    ]),
    'ph_coulomb': ("Coulomb, champ, superposition", [
        ("Schéma : charges, distances, vecteurs unitaires", 3, "schéma absent"),
        ("Loi citée : $\\vec F=k\\frac{q_1q_2}{r^2}\\vec u$, $\\vec u$ de la charge source vers le point", 4, "vecteur unitaire mal orienté"),
        ("Signe des charges : sens attractif ou répulsif", 3, "sens de la force faux"),
        ("Superposition : somme des vecteurs, pas des normes", 4, "normes additionnées"),
        ("Projection sur les axes, symétrie utilisée pour annuler des composantes", 3, "symétrie non utilisée"),
        ("Application numérique avec unité (N, V/m)", 3, "unité oubliée"),
    ]),
    'ph_symetries': ("Symétries et invariances", [
        ("Plans de symétrie de la distribution cités : $\\vec E$ y est contenu", 6, "plan de symétrie oublié"),
        ("Plans d'antisymétrie cités : $\\vec E$ leur est perpendiculaire", 4, "antisymétrie confondue avec symétrie"),
        ("Invariances (translation, rotation) : variables dont $\\vec E$ ne dépend pas", 6, "invariance non justifiée"),
        ("Conclusion de la forme $\\vec E=E(r)\\,\\vec u_r$", 4, "conclusion absente"),
    ]),
    'ph_potentiel': ("Potentiel et énergie électrostatique", [
        ("Potentiel : $V=\\frac{kq}{r}$, somme algébrique, pas vectorielle", 5, "potentiel traité comme un vecteur"),
        ("Énergie : $E_p=qV$, ou somme sur les paires, chaque paire comptée une fois", 5, "paire comptée deux fois"),
        ("Référence précisée : potentiel nul à l'infini", 3, "référence du potentiel oubliée"),
        ("Lien $\\vec E=-\\overrightarrow{\\mathrm{grad}}\\,V$ (ou $dV=-\\vec E\\cdot d\\vec l$) avec le signe", 4, "signe du gradient oublié"),
        ("Application numérique avec unité (V, J)", 3, "unité oubliée"),
    ]),
    'ph_distribution': ("Distribution continue et intégrales", [
        ("Densité identifiée ($\\lambda$, $\\sigma$, $\\rho$) avec son unité", 3, "densité non identifiée"),
        ("Élément $dq=\\lambda\\,dl$, $\\sigma\\,dS$ ou $\\rho\\,d\\tau$ avec le bon élément d'intégration", 6, "élément d'intégration faux"),
        ("Bornes d'intégration justifiées", 4, "bornes fausses"),
        ("Symétrie utilisée avant d'intégrer (composantes qui s'annulent)", 3, "symétrie non utilisée"),
        ("Intégrale calculée, résultat vérifié (dimension ou cas limite)", 4, "résultat non vérifié"),
    ]),
    'ph_lorentz': ("Force de Lorentz", [
        ("$\\vec F=q(\\vec E+\\vec v\\wedge\\vec B)$ écrit", 4, "force de Lorentz non écrite"),
        ("Sens trouvé avec le signe de $q$ et le produit vectoriel", 3, "sens de la force faux"),
        ("Accélération par une tension : $\\frac12mv^2=|q|U$", 4, "vitesse d'entrée non calculée"),
        ("Newton : mouvement circulaire uniforme, $R=\\frac{mv}{|q|B}$", 5, "rayon de la trajectoire faux"),
        ("Application numérique avec unité", 2, "unité oubliée"),
        ("Résultat interprété (séparation des masses, point d'impact)", 2, "résultat non interprété"),
    ]),
    'ph_gauss': ("Théorème de Gauss", [
        ("Symétries : direction de $\\vec E$", 4, "direction de $\\vec E$ non justifiée"),
        ("Invariances : variables dont $E$ dépend", 3, "invariance non justifiée"),
        ("Surface de Gauss fermée, adaptée à la symétrie, décrite", 4, "surface de Gauss non fermée"),
        ("Flux : $E\\,S$ sur les faces utiles, flux nul justifié sur les autres", 4, "flux d'une face oublié"),
        ("$Q_{int}$ calculée zone par zone ($r < R$, $r > R$)", 3, "charge intérieure fausse"),
        ("$E(r)$ par zone, continuité vérifiée", 2, "zone oubliée"),
    ]),
    'ph_flux': ("Flux d'un champ", [
        ("Surface orientée, vecteur $d\\vec S$ écrit", 5, "surface non orientée"),
        ("Produit scalaire $\\vec E\\cdot d\\vec S$ calculé", 5, "produit scalaire oublié"),
        ("Intégrale face par face", 5, "face oubliée"),
        ("Signe du flux justifié (sortant ou entrant)", 3, "signe du flux faux"),
        ("Résultat avec unité ($\\mathrm{V\\cdot m}$)", 2, "unité oubliée"),
    ]),
    'ph_onde': ("Onde plane progressive monochromatique", [
        ("Forme $\\vec E=\\vec E_0\\cos(\\omega t-\\vec k\\cdot\\vec r)$, direction de propagation donnée", 5, "direction de propagation fausse"),
        ("Relations $k=\\frac{\\omega}{c}$, $\\lambda=\\frac{2\\pi}{k}$, $f=\\frac{\\omega}{2\\pi}$", 5, "relation de dispersion fausse"),
        ("Transversalité : $\\vec E\\perp\\vec k$ et $\\vec B=\\frac{\\vec k\\wedge\\vec E}{\\omega}$", 6, "champ $\\vec B$ mal orienté"),
        ("Application numérique avec unités", 4, "unité oubliée"),
    ]),
    'ph_gaz': ("Gaz parfait et énergie interne", [
        ("État listé ($P$, $V$, $T$, $n$) en unités SI : Pa, m³, K", 6, "unité non SI"),
        ("$PV=nRT$ cité", 4, "loi des gaz parfaits non citée"),
        ("Conversions faites : °C en K, L en m³, bar en Pa", 4, "conversion oubliée"),
        ("$U$ et capacités : $\\Delta U=C_v\\Delta T$, Mayer $C_p-C_v=nR$, $\\gamma=\\frac{C_p}{C_v}$", 3, "relation de Mayer oubliée"),
        ("Application numérique avec unité", 3, "unité oubliée"),
    ]),
    'ph_transfo': ("Transformations et premier principe", [
        ("Nature de chaque transformation nommée : isotherme, isobare, isochore, adiabatique", 3, "nature de la transformation non nommée"),
        ("Premier principe écrit : $\\Delta U=W+Q$", 3, "premier principe non écrit"),
        ("$W=-\\int P\\,dV$ calculé selon la transformation (isotherme : $-nRT\\ln\\frac{V_2}{V_1}$)", 4, "travail des forces de pression faux"),
        ("$Q$ et $\\Delta U$ de chaque étape, signe : reçu par le gaz si positif", 4, "convention de signe fausse"),
        ("Laplace ($PV^\\gamma$, $TV^{\\gamma-1}$ constants) seulement pour une adiabatique réversible", 3, "Laplace hors adiabatique réversible"),
        ("Application numérique avec unité, températures en K", 3, "température non convertie en K"),
    ]),
    'ph_calorimetrie': ("Calorimétrie et changement d'état", [
        ("Système isolé : $\\sum Q=0$ écrit", 6, "bilan $\\sum Q=0$ absent"),
        ("$Q=mc\\Delta T$ pour chaque corps, $Q=mL$ pour un changement d'état", 6, "chaleur latente oubliée"),
        ("Signe : $Q > 0$ reçu, $Q < 0$ cédé", 3, "convention de signe fausse"),
        ("Température finale entre les températures initiales (cohérence)", 3, "température finale incohérente"),
        ("Application numérique avec unité", 2, "unité oubliée"),
    ]),
    'ph_diagrammes': ("Diagramme de Clapeyron", [
        ("Axes : $P$ en ordonnée, $V$ en abscisse", 3, "axes inversés"),
        ("Isotherme en hyperbole, adiabatique plus raide", 6, "adiabatique moins raide que l'isotherme"),
        ("Sens du cycle : horaire pour un moteur, antihoraire pour un récepteur", 5, "sens du cycle faux"),
        ("Points nommés avec leurs $P$, $V$, $T$", 4, "point non nommé"),
        ("Aire du cycle $=|W|$", 2, "aire du cycle non reliée au travail"),
    ]),
    'ph_entropie': ("Entropie et deuxième principe", [
        ("$S$ fonction d'état : chemin réversible choisi entre les mêmes états", 5, "chemin réversible non choisi"),
        ("$\\Delta S=C_v\\ln\\frac{T_2}{T_1}+nR\\ln\\frac{V_2}{V_1}$ (ou $\\frac{Q}{T}$ à $T$ constante)", 5, "formule de $\\Delta S$ fausse"),
        ("$S_e=\\frac{Q}{T_{ext}}$, $S_c=\\Delta S-S_e\\geqslant0$", 6, "entropie créée non calculée"),
        ("Conclusion : réversible si $S_c=0$, irréversible sinon", 2, "conclusion absente"),
        ("Unité $\\mathrm{J\\cdot K^{-1}}$", 2, "unité oubliée"),
    ]),
    'ph_cycles': ("Machines et cycles", [
        ("Cycle tracé en Clapeyron, sens de parcours donné (moteur : horaire)", 3, "sens du cycle faux"),
        ("Températures des points par Laplace ou $PV=nRT$", 3, "température d'un point fausse"),
        ("$W$, $Q$, $\\Delta U$ de chaque transformation", 5, "transformation oubliée au bilan"),
        ("Bilan du cycle : $\\Delta U=0$ donc $W=-Q$", 3, "$\\Delta U=0$ non utilisé"),
        ("Rendement défini : $\\eta=\\frac{-W}{Q_{chaud}}$ (énergie utile sur énergie payée)", 3, "rendement mal défini"),
        ("Comparé à Carnot $1-\\frac{T_f}{T_c}$, application numérique", 3, "comparaison à Carnot absente"),
    ]),
    'ph_photon': ("Photon et effet photoélectrique", [
        ("$E=h\\nu=\\frac{hc}{\\lambda}$ cité", 4, "énergie du photon non citée"),
        ("Conversion eV et J ($1\\ \\mathrm{eV}=1{,}6\\times10^{-19}$ J)", 4, "conversion eV et J oubliée"),
        ("Effet photoélectrique : $h\\nu=W_0+E_{c,max}$, seuil $\\lambda_0=\\frac{hc}{W_0}$", 5, "travail d'extraction oublié"),
        ("Condition $h\\nu > W_0$ vérifiée avant de calculer $E_c$", 3, "seuil non vérifié"),
        ("Application numérique avec unité et ordre de grandeur", 4, "unité oubliée"),
    ]),
    'ph_bohr': ("Modèle de Bohr", [
        ("Coulomb égale $m\\frac{v^2}{r}$ et quantification $L=n\\hbar$ écrites", 5, "hypothèse de Bohr non écrite"),
        ("$r_n=\\frac{n^2a_0}{Z}$ et $E_n=-\\frac{13{,}6\\,Z^2}{n^2}$ eV", 5, "facteur $Z^2$ oublié"),
        ("Transition : $\\Delta E=E_p-E_n=h\\nu$, émission ou absorption dite", 5, "sens de la transition faux"),
        ("$\\lambda=\\frac{hc}{\\Delta E}$ calculée", 3, "longueur d'onde non calculée"),
        ("Application numérique avec unité", 2, "unité oubliée"),
    ]),
    'ph_debroglie': ("De Broglie et Heisenberg", [
        ("$\\lambda=\\frac{h}{p}$ avec $p=mv$ ou $\\sqrt{2mE_c}$", 6, "quantité de mouvement fausse"),
        ("$\\Delta x\\,\\Delta p\\geqslant\\frac{\\hbar}{2}$ cité", 6, "relation d'Heisenberg non citée"),
        ("Ordre de grandeur comparé à la taille du système (atome, noyau)", 5, "ordre de grandeur non comparé"),
        ("Application numérique avec unité", 3, "unité oubliée"),
    ]),
    'ph_fonction_onde': ("Fonction d'onde et mesures", [
        ("Normalisation : $\\int|\\psi|^2\\,dx=1$ écrite et utilisée", 5, "normalisation oubliée"),
        ("Probabilité : $\\int_a^b|\\psi|^2\\,dx$ avec les bonnes bornes", 5, "bornes de la probabilité fausses"),
        ("Moyennes : $\\langle x\\rangle=\\int x|\\psi|^2\\,dx$, $\\langle E\\rangle=\\sum|c_n|^2E_n$", 5, "moyenne mal définie"),
        ("Incertitude : $\\Delta x=\\sqrt{\\langle x^2\\rangle-\\langle x\\rangle^2}$", 3, "incertitude mal définie"),
        ("Résultat vérifié : probabilité entre 0 et 1", 2, "probabilité hors de $[0,1]$"),
    ]),
    'ph_schrodinger': ("Schrödinger et puits infini", [
        ("Équation de Schrödinger écrite dans le puits ($V=0$)", 4, "équation non écrite"),
        ("Conditions aux limites $\\psi(0)=\\psi(L)=0$ appliquées", 5, "conditions aux limites oubliées"),
        ("$k_n=\\frac{n\\pi}{L}$ puis $E_n=\\frac{n^2h^2}{8mL^2}$", 5, "quantification de $k$ fausse"),
        ("Normalisation : $A=\\sqrt{\\frac{2}{L}}$", 3, "constante de normalisation oubliée"),
        ("Boîte 2D : couples $(n_x,n_y)$ comptés pour la dégénérescence", 3, "dégénérescence mal comptée"),
    ]),
    'ph_qubit': ("Qubits et portes", [
        ("État normalisé : $|\\alpha|^2+|\\beta|^2=1$", 5, "état non normalisé"),
        ("Porte appliquée par produit matrice fois vecteur", 6, "produit matriciel faux"),
        ("Probabilités de mesure : $|\\alpha|^2$ et $|\\beta|^2$", 5, "probabilité de mesure fausse"),
        ("État final vérifié normé", 4, "état final non vérifié"),
    ]),
    'ph_probleme': ("Problème de physique", [
        ("Système, référentiel et hypothèses du modèle écrits", 3, "hypothèses non écrites"),
        ("Schéma ou bilan (forces, charges, transformations)", 3, "bilan absent"),
        ("Loi ou théorème nommé avant d'être appliqué", 4, "loi non nommée"),
        ("Expression littérale complète avant l'application numérique", 4, "application numérique sans expression littérale"),
        ("Homogénéité vérifiée", 2, "homogénéité non vérifiée"),
        ("Application numérique avec unité SI", 3, "unité oubliée"),
        ("Résultat interprété ou cas limite vérifié", 1, "résultat non interprété"),
    ]),
}
GRILLES.update(GRILLES_PHYSIQUE)

# Computer architecture (S1 to S3). Sources: the official correction of the S2 final 2020 (annales/md: IEEE 754 step by step,
# zone decoding with AS and mirror images, JK synthesis by excitation table and Karnaugh, modulo N counter by reset, timing
# diagrams) and the course conventions and exam corrections cited by parcours/src/archi_*.py (unused address bit at 0,
# AS in every CS, active clock edge stated, 68000 sizes and flags as in the Contrôle and Partiel S3 2025/2026 corrections).
# Hexadecimal stays in backticks: a dollar sign would be read as LaTeX.
GRILLES_ARCHI = {
    'ar_conversion': ("Changement de base", [
        ("Base de chaque nombre notée (indice ou préfixe)", 3, "base non notée"),
        ("Poids des positions écrits ($\\sum a_i\\,b^i$) ou divisions successives posées", 5, "poids des positions faux"),
        ("Bits groupés par 3 (octal) ou par 4 (hexadécimal) en partant de la droite", 4, "groupement de bits faux"),
        ("Restes lus du dernier au premier", 4, "restes lus à l'envers"),
        ("Vérification par la conversion inverse", 4, "conversion non vérifiée"),
    ]),
    'ar_virgule': ("Nombres à virgule", [
        ("Partie entière et partie fractionnaire traitées séparément", 4, "parties non séparées"),
        ("Partie fractionnaire multipliée par 2 ligne à ligne, bits lus dans l'ordre", 6, "bits fractionnaires dans le désordre"),
        ("Arrêt justifié : résultat exact, nombre de bits demandé, ou période notée", 4, "arrêt non justifié"),
        ("Retour en décimal avec les poids $2^{-i}$", 4, "poids négatifs faux"),
        ("Résultat écrit avec sa base", 2, "base non notée"),
    ]),
    'ar_operation': ("Opérations en base 2 et 16", [
        ("Opérandes alignés à droite (sur la virgule)", 3, "opérandes mal alignés"),
        ("Retenues ou emprunts écrits au-dessus de chaque colonne", 6, "retenue oubliée"),
        ("Règle de la base appliquée par colonne ($1+1=10_2$ ; en hexa, au-delà de 15 on retire 16 et on retient 1)", 5,
         "règle de la base fausse"),
        ("Retenue sortante et taille du résultat dites", 3, "retenue sortante oubliée"),
        ("Vérification en décimal", 3, "opération non vérifiée"),
    ]),
    'ar_complement': ("Mots de n bits et complément à deux", [
        ("Taille $n$ annoncée", 3, "taille du mot oubliée"),
        ("Plage écrite : $0$ à $2^n-1$ non signé, $-2^{n-1}$ à $2^{n-1}-1$ signé", 4, "plage de valeurs fausse"),
        ("Complément à deux : inverser les bits puis ajouter 1 (ou poids $-2^{n-1}$ du bit de signe)", 5, "complément à deux faux"),
        ("Bit de signe lu avant de convertir", 3, "bit de signe ignoré"),
        ("Dépassement : retenue en non signé ; en signé, deux opérandes de même signe et résultat de signe opposé", 3,
         "retenue confondue avec dépassement"),
        ("Vérification en décimal", 2, "résultat non vérifié"),
    ]),
    'ar_ieee': ("Flottants IEEE 754", [
        ("Signe $S$ donné", 2, "signe oublié"),
        ("Normalisation écrite : $1{,}M\\times2^e$", 5, "nombre non normalisé"),
        ("Exposant biaisé : $E=e+127$ sur 8 bits (ou $e+1023$ sur 11 bits)", 5, "biais de l'exposant oublié"),
        ("Mantisse sur 23 bits, le 1 implicite retiré", 4, "1 implicite gardé dans la mantisse"),
        ("Cas particuliers : $E=0$ dénormalisé ($0{,}M\\times2^{-126}$), $E=255$ infini ou NaN", 2, "cas particulier non reconnu"),
        ("Résultat regroupé en hexadécimal (par exemple `3F400000`)", 2, "résultat non regroupé en hexa"),
    ]),
    'ar_table': ("Tables de vérité et formes canoniques", [
        ("$2^n$ lignes dans l'ordre binaire", 5, "ligne manquante"),
        ("Variable de poids fort à gauche, comme dans l'énoncé", 3, "ordre des variables changé"),
        ("Colonnes intermédiaires pour les sous-expressions", 4, "colonne intermédiaire absente"),
        ("Forme canonique : un minterme par ligne à 1 (ou un maxterme par ligne à 0)", 5, "minterme et maxterme confondus"),
        ("Notation $\\sum m$ ou $\\prod M$ avec les bons indices", 3, "indices faux"),
    ]),
    'ar_algebre': ("Simplifier par l'algèbre de Boole", [
        ("Une loi par ligne, nommée (absorption, De Morgan, distributivité, complément)", 8, "loi non nommée"),
        ("De Morgan appliqué sur toute la barre, $+$ et $\\cdot$ échangés", 4, "De Morgan appliqué à moitié"),
        ("Forme finale minimale", 4, "forme non minimale"),
        ("Vérification par la table de vérité ou par des valeurs", 4, "simplification non vérifiée"),
    ]),
    'ar_karnaugh': ("Tableau de Karnaugh", [
        ("Lignes et colonnes en code de Gray ($00,01,11,10$)", 4, "ordre binaire au lieu de Gray"),
        ("Cases remplies depuis la table, indices vérifiés", 3, "case mal placée"),
        ("Groupes de $2^k$ cases, les plus grands possibles, bords adjacents", 6, "groupe trop petit"),
        ("Indifférents utilisés seulement s'ils agrandissent un groupe", 3, "indifférent mal utilisé"),
        ("Chaque groupe écrit avec les variables qui ne changent pas", 2, "groupe mal lu"),
        ("Expression finale : somme des groupes, vérifiée sur une case", 2, "expression non vérifiée"),
    ]),
    'ar_probleme_logique': ("Problème de logique combinatoire", [
        ("Variables d'entrée et de sortie définies, avec le sens de la valeur 1", 4, "variable mal définie"),
        ("Table de vérité complète", 6, "table incomplète"),
        ("Cas impossibles mis en indifférents", 3, "cas impossible oublié"),
        ("Simplification par Karnaugh", 4, "sortie non simplifiée"),
        ("Expression ou schéma de chaque sortie", 3, "sortie oubliée"),
    ]),
    'ar_nand': ("Tout en portes NON-ET", [
        ("Double négation introduite sur l'expression minimale", 5, "double négation absente"),
        ("De Morgan : chaque $+$ devient un NON-ET de NON-ET", 6, "OU laissé dans le circuit"),
        ("NON réalisé par un NON-ET aux entrées reliées", 4, "porte NON laissée"),
        ("Schéma en NON-ET seulement, nombre de portes donné", 3, "nombre de portes non donné"),
        ("Vérification sur la table de vérité", 2, "circuit non vérifié"),
    ]),
    'ar_circuit': ("Circuits combinatoires", [
        ("Table de vérité du bloc (entrées, sorties)", 5, "table du bloc absente"),
        ("Expression de chaque sortie, simplifiée ($S=a\\oplus b\\oplus c$, $C=ab+c(a\\oplus b)$…)", 5, "expression de sortie fausse"),
        ("Liaisons entre blocs nommées : retenue vers l'étage suivant, entrées de sélection", 4, "liaison entre blocs fausse"),
        ("Bits de commande et leur effet expliqués (soustraction : $B\\oplus c$ et $C_0=c$)", 3, "bit de commande non expliqué"),
        ("Vérification sur un exemple chiffré", 3, "circuit non vérifié"),
    ]),
    'ar_bascule': ("Bascules et chronogrammes", [
        ("Type de bascule et front actif (montant ou descendant) écrits", 4, "front actif faux"),
        ("Table de fonctionnement citée (par exemple $JK=10$ : mise à 1)", 4, "table de la bascule non citée"),
        ("Entrées asynchrones (Pre, Clr) prioritaires sur l'horloge", 3, "entrée asynchrone ignorée"),
        ("$Q$ change seulement au front actif, entrées lues juste avant le front", 6, "changement hors du front actif"),
        ("État initial écrit", 3, "état initial oublié"),
    ]),
    'ar_compteur_async': ("Compteurs asynchrones", [
        ("Bascules en mode basculement ($J=K=1$)", 3, "bascules pas en basculement"),
        ("Horloge de chaque bascule : $Q_{i-1}$ ou $\\overline{Q_{i-1}}$ selon le front et le sens de comptage", 5, "horloge de bascule fausse"),
        ("Séquence et modulo écrits", 3, "modulo non écrit"),
        ("État transitoire détecté : le premier état à ne pas atteindre", 4, "mauvais état détecté"),
        ("Remise à zéro : NON-ET relié aux Clr et Pre voulus, les autres entrées asynchrones à 1", 5, "remise à zéro mal câblée"),
    ]),
    'ar_compteur_sync': ("Compteurs synchrones", [
        ("Table des transitions : état présent puis état suivant", 4, "transition fausse"),
        ("Table d'excitation de la bascule citée ($JK$ : $0\\to1$ donne $1\\Phi$)", 4, "table d'excitation non citée"),
        ("Entrées de chaque bascule pour chaque transition", 4, "entrée de bascule fausse"),
        ("États non utilisés en $\\Phi$", 2, "état non utilisé oublié"),
        ("Un Karnaugh par entrée", 4, "entrée non simplifiée"),
        ("Vérification : les états non utilisés reviennent dans le cycle", 2, "état bloquant non vérifié"),
    ]),
    'ar_registre': ("Registres à décalage", [
        ("Sens du décalage écrit", 4, "sens du décalage faux"),
        ("Entrée série ou chargement parallèle identifié", 4, "mode de chargement faux"),
        ("État du registre à chaque front, en tableau", 8, "état après un front faux"),
        ("Sortie lue au bon front", 4, "sortie mal lue"),
    ]),
    'ar_memoire': ("Mémoires et assemblage", [
        ("Capacité = profondeur × largeur, en bits ou en octets", 4, "capacité fausse"),
        ("Bits d'adresse : $\\log_2$ de la profondeur", 4, "nombre de bits d'adresse faux"),
        ("Bus de donnée : la largeur", 3, "bus de donnée faux"),
        ("Parallèle : largeur multipliée ; série : profondeur multipliée ; nombre de boîtiers", 5, "série et parallèle confondus"),
        ("Série : bits d'adresse en plus pour choisir le boîtier", 4, "sélection du boîtier oubliée"),
    ]),
    'ar_decodage': ("Décodage d'adresse", [
        ("Bits d'adresse de chaque composant ($2^k$ cases)", 3, "bits d'un composant faux"),
        ("Mode annoncé (zone ou linéaire), bits de sélection choisis parmi les poids forts", 3, "bits de sélection faux"),
        ("Équation de chaque CS, avec AS", 4, "AS oublié dans un CS"),
        ("Adresses basse et haute en hexadécimal, bits inutilisés à 0", 4, "adresse haute fausse"),
        ("Redondance : bits inutilisés $k$, donc $2^k$ images", 3, "nombre d'images faux"),
        ("Vérification : aucune zone ne se chevauche", 3, "chevauchement non vérifié"),
    ]),
    'ar_probleme': ("Sujet d'architecture", [
        ("Données converties, taille des mots annoncée", 3, "taille non annoncée"),
        ("Méthode du cours nommée (table, Karnaugh, table d'excitation, décodage)", 4, "méthode non nommée"),
        ("Chaque étape posée : retenues, tables, transitions", 6, "étape sautée"),
        ("Conventions du cours respectées : bit inutilisé à 0, AS, front actif", 3, "convention du cours oubliée"),
        ("Résultat dans la base ou la forme demandée", 2, "forme du résultat fausse"),
        ("Vérification", 2, "résultat non vérifié"),
    ]),
    'as_memoire': ("Registres et mémoire du 68000", [
        ("Big-endian : octet de poids fort à l'adresse la plus basse", 5, "ordre des octets inversé"),
        ("Taille .B, .W ou .L et nombre d'octets touchés", 5, "taille de l'opérande fausse"),
        ("Registres : Dn de donnée, An d'adresse, A7 pointeur de pile", 4, "Dn et An confondus"),
        ("Directives DC et DS : réservation et contenu", 3, "directive mal lue"),
        ("Valeurs écrites en hexadécimal", 3, "base du résultat oubliée"),
    ]),
    'as_move': ("MOVE et tailles", [
        ("Seuls les octets de la taille de l'opération changent dans Dn", 6, "registre entier modifié"),
        ("MOVEA.W : extension de signe sur 32 bits", 3, "extension de signe oubliée"),
        ("MOVEQ étend sur 32 bits, EXT recopie le bit de signe", 3, "MOVEQ ou EXT mal étendu"),
        ("Mémoire : adresses et octets en big-endian", 5, "image mémoire fausse"),
        ("Drapeaux après MOVE : N et Z mis à jour, V et C à 0", 3, "drapeaux de MOVE faux"),
    ]),
    'as_flags': ("Drapeaux et branchements", [
        ("Taille de l'opération annoncée", 3, "taille non annoncée"),
        ("Résultat tronqué à la taille", 4, "résultat non tronqué"),
        ("N : bit de poids fort ; Z : résultat nul", 4, "N ou Z faux"),
        ("C : retenue ou emprunt en non signé ; V : dépassement en signé", 5, "C et V confondus"),
        ("Branchement signé (BGT, BLT) ou non signé (BHI, BCS) choisi selon les données", 4, "branchement signé et non signé confondus"),
    ]),
    'as_adressage': ("Modes d'adressage", [
        ("Mode nommé", 3, "mode non nommé"),
        ("Adresse effective calculée : An + d16, An + d8 + Xn, avec extension de signe du déplacement", 6, "adresse effective fausse"),
        ("(An)+ et -(An) de la taille de l'opérande (A7 en .B : 2)", 5, "incrément de An faux"),
        ("Nouvelle valeur de An reportée", 3, "modification de An oubliée"),
        ("Contenu lu ou écrit en mémoire", 3, "contenu mémoire faux"),
    ]),
    'as_arith': ("Arithmétique, logique, décalages", [
        ("Taille de l'opération annoncée", 3, "taille non annoncée"),
        ("Résultat tronqué à la taille", 4, "résultat non tronqué"),
        ("MULU .W fois .W donne .L ; DIVU : quotient en poids faible, reste en poids fort", 4, "quotient et reste inversés"),
        ("Décalage ou rotation : bit sorti vers C (et X)", 4, "bit sorti perdu"),
        ("Drapeaux mis à jour", 3, "drapeaux oubliés"),
        ("Valeurs en hexadécimal", 2, "base du résultat oubliée"),
    ]),
    'as_programme': ("Programmes et sous-programmes", [
        ("Registres d'entrée et de sortie annoncés", 3, "registres d'entrée et de sortie non annoncés"),
        ("Boucle : compteur et condition d'arrêt justes (DBRA s'arrête à $-1$, donc $n-1$ au départ)", 5, "boucle décalée d'un tour"),
        ("Registres modifiés sauvés par MOVEM sur la pile puis restaurés", 4, "registre non sauvegardé"),
        ("Pile équilibrée : RTS retrouve son adresse de retour", 3, "pile déséquilibrée"),
        ("Cas limites traités (chaîne vide, valeur nulle)", 3, "cas limite oublié"),
        ("Chaque ligne commentée", 2, "code non commenté"),
    ]),
    'as_examen': ("Sujet d'assembleur 68000", [
        ("Taille de chaque instruction annoncée", 4, "taille non annoncée"),
        ("Registre ou mémoire modifié sur cette taille seulement", 4, "registre entier modifié"),
        ("Drapeaux N Z V C de chaque ligne", 4, "drapeau faux"),
        ("Adresses et octets en big-endian", 4, "ordre des octets inversé"),
        ("Valeurs en hexadécimal", 2, "base du résultat oubliée"),
        ("Programme vérifié à la main sur un petit exemple", 2, "programme non vérifié"),
    ]),
}
GRILLES.update(GRILLES_ARCHI)

# Electronics (S1 to S3). Sources: the official correction of the S2 final 2020 (annales/md: sine reference, qualitative
# study at very low and very high frequency first, transfer function, normalised form, Bode asymptotes, -3 dB at the cutoff)
# and the TD and exam corrections cited by parcours/src/elec_*.py (B1 2024-2025, B3 March 2026, February 2023 test with
# s(t) = beta + (s0 - beta) exp(-t/tau), diode TD corrections, transistor exam of March 2026).
GRILLES_ELEC = {
    'el_grandeurs': ("Courant, tension, puissance", [
        ("Convention fléchée pour chaque dipôle (récepteur ou générateur)", 5, "convention non fléchée"),
        ("$P=UI$, signe interprété : puissance reçue ou fournie", 5, "signe de la puissance non interprété"),
        ("Préfixes convertis (k, m, µ)", 4, "préfixe non converti"),
        ("Résultat avec unité", 3, "unité oubliée"),
        ("Bilan vérifié : puissance fournie = puissance reçue", 3, "bilan de puissance non vérifié"),
    ]),
    'el_kirchhoff': ("Lois d'Ohm et de Kirchhoff", [
        ("Schéma fléché : sens de chaque courant et de chaque tension", 4, "sens non fléché"),
        ("Loi d'Ohm $U=RI$ en convention récepteur", 3, "loi d'Ohm en mauvaise convention"),
        ("Loi des nœuds écrite à chaque nœud utile", 4, "loi des nœuds oubliée"),
        ("Loi des mailles avec les signes du sens de parcours", 4, "signe faux dans une maille"),
        ("Système résolu, courant négatif interprété (sens réel opposé)", 3, "signe négatif non interprété"),
        ("Résultat avec unité", 2, "unité oubliée"),
    ]),
    'el_resistances': ("Associations et ponts diviseurs", [
        ("Série et parallèle identifiés (parallèle : mêmes deux nœuds)", 6, "série et parallèle confondus"),
        ("$R_{eq}$ par étapes, schéma redessiné à chaque étape", 5, "étape d'association sautée"),
        ("Pont diviseur : même courant dans les deux résistances (rien en sortie) vérifié", 5, "pont diviseur chargé"),
        ("$U_2=\\frac{R_2}{R_1+R_2}E$ écrit", 2, "formule du diviseur fausse"),
        ("Résultat avec unité", 2, "unité oubliée"),
    ]),
    'el_thevenin': ("Thévenin et Norton", [
        ("Dipôle AB isolé : la charge est retirée", 3, "charge laissée"),
        ("$E_{th}$ : tension à vide entre A et B", 5, "tension à vide fausse"),
        ("$R_{th}$ : sources éteintes (tension par un fil, courant par un circuit ouvert)", 5, "source mal éteinte"),
        ("Norton : $I_N=\\frac{E_{th}}{R_{th}}$, même $R$", 3, "équivalence Norton fausse"),
        ("Charge remise, grandeur demandée calculée", 2, "charge non remise"),
        ("Résultat avec unité", 2, "unité oubliée"),
    ]),
    'el_millman': ("Théorème de Millman", [
        ("Nœud de référence (masse) choisi", 4, "masse non choisie"),
        ("$V=\\frac{\\sum E_i/R_i}{\\sum 1/R_i}$ écrit", 6, "formule de Millman fausse"),
        ("Branche sans générateur : $E_i=0$ ; source de courant ajoutée au numérateur", 4, "branche oubliée"),
        ("Signe de chaque générateur selon son orientation", 3, "signe d'un générateur faux"),
        ("Application numérique avec unité", 3, "unité oubliée"),
    ]),
    'el_complexe': ("Régime sinusoïdal et impédances", [
        ("Amplitude, pulsation et phase lues, référence (sinus) précisée", 4, "référence de phase oubliée"),
        ("Amplitude complexe : module et argument", 4, "amplitude complexe fausse"),
        ("$Z_R=R$, $Z_L=jL\\omega$, $Z_C=\\frac{1}{jC\\omega}$", 4, "impédance fausse"),
        ("Associations : série additionnée, parallèle par les inverses", 3, "association d'impédances fausse"),
        ("Module et argument calculés, quadrant de l'argument vérifié", 3, "argument dans le mauvais quadrant"),
        ("Retour à $s(t)$", 2, "retour au temps oublié"),
    ]),
    'el_filtre_qual': ("Étude qualitative d'un filtre", [
        ("TBF : bobine = fil, condensateur = circuit ouvert ; THF : l'inverse", 6, "TBF et THF inversés"),
        ("Gain en TBF et en THF calculés sur le schéma simplifié", 5, "gain limite non calculé"),
        ("Nature déduite (passe-bas, passe-haut, passe-bande)", 4, "nature du filtre fausse"),
        ("Ordre donné (degré du dénominateur)", 3, "ordre faux"),
        ("Gain maximal en dB", 2, "gain en dB oublié"),
    ]),
    'el_transfert': ("Fonction de transfert et Bode", [
        ("Étude qualitative TBF et THF faite d'abord", 3, "étude qualitative absente"),
        ("$\\underline H(j\\omega)$ calculé (diviseur, Thévenin), associations justes", 4, "fonction de transfert fausse"),
        ("Forme normalisée : $A_0$, $\\omega_c$ (ou $\\omega_0$ et $z$) identifiés", 4, "forme normalisée non identifiée"),
        ("$G_{dB}=20\\log|\\underline H|$ et $\\varphi=\\arg\\underline H$", 3, "gain en dB faux"),
        ("Asymptotes : pente de $\\pm20$ dB/décade par ordre, intersection en $\\omega_c$", 3, "pente d'asymptote fausse"),
        ("En $\\omega_c$ : $-3$ dB sous l'asymptote (résonance si $z < \\frac{1}{\\sqrt2}$)", 2, "point à $-3$ dB oublié"),
        ("Cohérence avec l'étude qualitative", 1, "incohérence avec TBF et THF"),
    ]),
    'el_transitoire': ("Régimes transitoires", [
        ("$i=C\\frac{du}{dt}$ ou $u=L\\frac{di}{dt}$ écrit", 3, "relation du composant oubliée"),
        ("Continuité : $u_C$ (ou $i_L$) continue en $t=0$", 4, "continuité non utilisée"),
        ("Conditions initiales en $0^-$ puis $0^+$", 3, "condition initiale fausse"),
        ("Régime permanent : condensateur ouvert, bobine fil, valeur finale", 3, "valeur finale fausse"),
        ("Équation différentielle par la loi des mailles : $\\tau\\frac{ds}{dt}+s=\\beta$", 3, "équation différentielle fausse"),
        ("$s(t)=\\beta+(s_0-\\beta)e^{-t/\\tau}$, $\\tau=RC$ ou $\\frac{L}{R}$", 3, "constante de temps fausse"),
        ("Vérification de $s(0)$ et $s(\\infty)$", 1, "solution non vérifiée"),
    ]),
    'el_diode': ("Circuits à diodes", [
        ("Hypothèse d'état posée (passante ou bloquée)", 4, "hypothèse non posée"),
        ("Modèle annoncé (idéal, seuil $V_0$, résistance)", 3, "modèle non annoncé"),
        ("Calcul mené dans l'hypothèse", 4, "calcul hors hypothèse"),
        ("Vérification : passante si $I > 0$, bloquée si $V_D < V_0$, sinon hypothèse rejetée", 5, "hypothèse non vérifiée"),
        ("Transfert : zones de $V_e$ et points de basculement", 2, "zone de fonctionnement oubliée"),
        ("Résultat avec unité", 2, "unité oubliée"),
    ]),
    'el_redressement': ("Redressement", [
        ("Diodes passantes à chaque alternance identifiées", 5, "diode passante fausse"),
        ("Chemin du courant tracé", 4, "chemin du courant faux"),
        ("Tension de sortie avec la chute $V_0$ ($2V_0$ dans un pont de Graetz)", 5, "chute de tension oubliée"),
        ("Chronogramme sur une période", 4, "chronogramme absent"),
        ("Valeur maximale de la sortie", 2, "valeur maximale fausse"),
    ]),
    'el_zener': ("Diode Zéner", [
        ("Trois états : direct, bloqué, Zéner (en inverse)", 5, "état Zéner mal placé"),
        ("Hypothèse puis vérification ($I_Z > 0$, $|V|\\geqslant V_Z$)", 5, "hypothèse non vérifiée"),
        ("Écrêtage : seuils par zone de $V_e$", 3, "seuil d'écrêtage faux"),
        ("Stabilisateur : $I_Z=I_R-I_{charge}$, $R$ choisie pour garder $I_Z\\geqslant I_{Z,min}$", 4, "courant de Zéner faux"),
        ("Puissance $P=V_ZI_Z$ comparée au maximum", 3, "puissance non vérifiée"),
    ]),
    'el_bipolaire': ("Transistor bipolaire en continu", [
        ("État des jonctions BE et BC", 3, "jonction mal analysée"),
        ("Mode supposé : bloqué, linéaire ou saturé", 3, "mode non supposé"),
        ("Maille d'entrée : $I_B=\\frac{V-V_{BE}}{R_B}$", 4, "maille d'entrée fausse"),
        ("Mode linéaire : $I_C=\\beta I_B$", 3, "$I_C=\\beta I_B$ hors mode linéaire"),
        ("Vérification : $V_{CE} > V_{CE,sat}$ et $I_C < I_{C,sat}$, sinon saturé", 4, "saturation non vérifiée"),
        ("Droite de charge et point de repos", 3, "point de repos faux"),
    ]),
    'el_commutation': ("Transistor en commutation", [
        ("Bloqué ou saturé pour chaque combinaison d'entrées", 6, "état du transistor faux"),
        ("Saturation prouvée : $\\beta I_B\\geqslant I_{C,sat}$", 6, "saturation non prouvée"),
        ("Table de vérité de la porte", 5, "table de vérité fausse"),
        ("Niveaux logiques en volts", 3, "niveau logique faux"),
    ]),
    'el_petits_signaux': ("Petits signaux et amplificateur", [
        ("Continu et variable séparés (condensateurs en court-circuit en variable)", 4, "continu et variable mélangés"),
        ("Schéma équivalent : $h_{11}$, $\\beta i_b$, sources continues éteintes", 5, "schéma équivalent faux"),
        ("$R_i$ et $R_o$ définies puis calculées", 4, "résistance d'entrée ou de sortie fausse"),
        ("$A_v=\\frac{v_s}{v_e}$ avec son signe", 4, "signe du gain oublié"),
        ("Darlington $\\beta=\\beta_1\\beta_2$, cascade : gains multipliés avec la charge de l'étage suivant", 3, "charge de l'étage suivant oubliée"),
    ]),
    'el_cmos': ("Portes CMOS", [
        ("NMOS passant si $V_{GS} > V_T$, PMOS passant si $V_{GS} < -V_T$", 4, "conduction NMOS et PMOS inversée"),
        ("Réseau N : série pour un ET, parallèle pour un OU (sortie complémentée)", 5, "réseau N faux"),
        ("Réseau P dual du réseau N", 5, "réseau P non dual"),
        ("Sortie reliée à VDD ou à la masse, jamais aux deux", 3, "court-circuit VDD masse"),
        ("Table de vérité vérifiée", 3, "table de vérité fausse"),
    ]),
    'el_probleme': ("Sujet d'électronique", [
        ("Schéma fléché, nœuds nommés", 3, "schéma non fléché"),
        ("Méthode nommée (Kirchhoff, Thévenin, Millman, hypothèse sur la diode)", 4, "méthode non nommée"),
        ("Expression littérale avant l'application numérique", 4, "application numérique sans expression littérale"),
        ("Hypothèses vérifiées (état d'un composant, pont à vide)", 3, "hypothèse non vérifiée"),
        ("Unités et préfixes", 3, "unité oubliée"),
        ("Cohérence vérifiée (TBF et THF, bilan de puissance, $s(\\infty)$)", 3, "cohérence non vérifiée"),
    ]),
}
GRILLES.update(GRILLES_ELEC)

# Algorithmics (S1 to S3). No algo correction is transcribed in annales/md: sources are the official corrections and exam
# rules cited by parcours/src/algo_*.py (annex of the Python subjects: only len, range, append, pop() and raise Exception;
# Caml B1: no predefined function except failwith and invalid_arg; heap, BST, AVL and B-tree corrections of the P2, C3 and
# B4 exams; hashing corrections of the C3 2016-2021; graph partiels P3 2017-2021; THLR TD corrections 2026).
GRILLES_ALGO = {
    'al_python': ("Fonction Python, règles de l'examen", [
        ("Nom et paramètres exactement ceux de l'énoncé", 2, "signature changée"),
        ("Seules les fonctions de l'annexe (`len`, `range`, `append`, `pop()`) : pas de tranche, pas de test `in`, "
         "pas d'opérateur sur les listes", 5, "fonction hors annexe"),
        ("Préconditions : `raise Exception(...)` quand l'énoncé le demande", 3, "exception oubliée"),
        ("Boucle juste : bornes de `range`, `while` arrêté dès que c'est trouvé", 4, "borne de boucle fausse"),
        ("`return` dans tous les cas (pas de `None` oublié)", 2, "retour oublié"),
        ("Cas limites essayés à la main : liste vide, un élément, élément en tête et en fin", 3, "cas limite non testé"),
        ("Indentation et noms lisibles", 1, "code illisible"),
    ]),
    'al_trace': ("Exécuter un programme à la main", [
        ("Tableau des variables à chaque tour de boucle", 8, "trace sans tableau"),
        ("Valeurs de `range` justes (borne de fin exclue)", 4, "borne de `range` incluse"),
        ("Sortie exacte, au caractère près", 4, "sortie inexacte"),
        ("Nombre de tours ou complexité justifiés", 4, "complexité non justifiée"),
    ]),
    'al_dicho': ("Recherche dichotomique", [
        ("Milieu $m=(g+d)//2$", 4, "milieu mal calculé"),
        ("Bornes mises à jour comme dans la version du cours", 5, "mise à jour des bornes fausse"),
        ("Condition d'arrêt écrite", 4, "boucle sans fin"),
        ("Comparaisons comptées sur l'arbre de décision", 4, "comparaisons mal comptées"),
        ("Cas de l'élément absent traité", 3, "élément absent non traité"),
    ]),
    'al_tri': ("Tris", [
        ("Invariant de boucle énoncé", 5, "invariant absent"),
        ("Bornes des deux boucles justes", 5, "borne de boucle fausse"),
        ("Tri en place ou nouvelle liste, comme l'énoncé le demande", 4, "liste modifiée au lieu d'une copie"),
        ("Trace sur l'exemple de l'énoncé", 4, "trace absente"),
        ("Complexité donnée", 2, "complexité oubliée"),
    ]),
    'al_taa_sig': ("Types abstraits : signature et axiomes", [
        ("Profils : chaque opération avec domaine et codomaine", 5, "profil faux"),
        ("Hiérarchie : type défini et types utilisés", 3, "hiérarchie oubliée"),
        ("Opérations classées : internes et observateurs", 3, "opération mal classée"),
        ("Complétude : chaque observateur appliqué à chaque opération interne", 5, "axiome manquant"),
        ("Préconditions écrites avec « est-défini »", 4, "précondition oubliée"),
    ]),
    'al_taa_eval': ("Types abstraits : évaluer un terme", [
        ("Un axiome par ligne, nommé", 8, "axiome non nommé"),
        ("Terme réécrit en entier à chaque étape", 4, "étape sautée"),
        ("Précondition vérifiée, sinon « indéfini »", 4, "précondition violée non vue"),
        ("Résultat dans la forme du cours ($\\langle a, b\\rangle$, empiler imbriqués)", 4, "forme du résultat fausse"),
    ]),
    'al_caml': ("Fonction Caml", [
        ("Type de la fonction écrit (`val f : int -> int`)", 3, "type faux"),
        ("Aucune fonction prédéfinie sauf `failwith` et `invalid_arg`", 4, "fonction prédéfinie utilisée"),
        ("Cas d'arrêt avant l'appel récursif", 4, "cas d'arrêt manquant"),
        ("Filtrage exhaustif (`[]` et `e :: l`)", 3, "filtrage non exhaustif"),
        ("Erreurs : `invalid_arg` si un paramètre est invalide, `failwith` sinon, message de l'énoncé", 3, "mauvaise exception"),
        ("Fonction chapeau ou accumulateur pour éviter un calcul répété", 2, "calcul répété"),
        ("Exemple rejoué : réponse du toplevel", 1, "exemple non rejoué"),
    ]),
    'al_arbre_mesures': ("Arbres : mesures et parcours", [
        ("Définitions du cours : hauteur de la racine $=0$, LCE, LCI, PMI $=$ LCI / nombre de nœuds internes", 6,
         "définition du cours fausse"),
        ("Chaque nœud compté une fois (tableau)", 4, "nœud compté deux fois"),
        ("Parcours : ordre annoncé (préfixe, infixe, suffixe, largeur), liste complète", 5, "ordre de parcours faux"),
        ("Numérotation hiérarchique : fils $2n$ et $2n+1$", 3, "numéro hiérarchique faux"),
        ("Vérification par une relation (taille $=$ internes $+$ feuilles)", 2, "mesure non vérifiée"),
    ]),
    'al_arbre_code': ("Fonction récursive sur un arbre", [
        ("Arbre vide (`None`) traité d'abord", 4, "arbre vide oublié"),
        ("Appels sur `left` et `right` (ou sur chaque fils), résultats combinés", 5, "sous-arbre oublié"),
        ("Largeur : file, seuls les fils non vides enfilés", 3, "file mal gérée"),
        ("Règles de l'annexe respectées", 3, "fonction hors annexe"),
        ("Retour dans tous les cas", 2, "retour oublié"),
        ("Testé sur la figure de l'énoncé", 3, "code non testé sur la figure"),
    ]),
    'al_general': ("Arbres généraux", [
        ("Premier fils - frère droit : fils vers la gauche, frère vers la droite", 6, "fils et frère inversés"),
        ("N-uplets : (clé, liste des fils)", 4, "n-uplet mal formé"),
        ("Forme linéaire parenthésée complète", 4, "parenthèse oubliée"),
        ("Mesures : arité moyenne, hauteur", 4, "mesure fausse"),
        ("Vérifié sur la figure", 2, "conversion non vérifiée"),
    ]),
    'al_tas': ("Tas", [
        ("Arbre parfait dans un vecteur : fils en $2i$ et $2i+1$, père en $i//2$", 5, "indices du tas faux"),
        ("Ajout : en dernière place puis remontée", 5, "remontée oubliée"),
        ("Suppression : dernier à la racine puis descente vers le plus petit fils", 5, "descente vers le mauvais fils"),
        ("Vecteur écrit après chaque opération", 3, "étape non écrite"),
        ("Taille mise à jour", 2, "taille oubliée"),
    ]),
    'al_abr': ("Arbres binaires de recherche", [
        ("Propriété d'ABR vérifiée", 4, "propriété d'ABR non vérifiée"),
        ("Ajout en feuille : comparaison à chaque nœud de la descente", 4, "descente fausse"),
        ("Suppression : feuille, un fils, deux fils remplacé selon la convention du cours", 5, "remplaçant faux"),
        ("Ajout en racine : coupure en deux sous-arbres", 3, "coupure fausse"),
        ("Arbre redessiné après chaque opération", 4, "étape non dessinée"),
    ]),
    'al_avl': ("AVL", [
        ("Déséquilibres recalculés de la feuille vers la racine", 5, "déséquilibre non recalculé"),
        ("Premier nœud à $\\pm2$ identifié", 4, "mauvais nœud rééquilibré"),
        ("Rotation nommée (rd, rg, rgd, rdg), simple ou double selon le fils", 6, "simple et double rotation confondues"),
        ("Arbre et déséquilibres après chaque rotation", 3, "étape non dessinée"),
        ("Suppression : vérification poursuivie jusqu'à la racine", 2, "remontée arrêtée trop tôt"),
    ]),
    'al_barbre': ("B-arbres", [
        ("Nombre de clés par nœud selon le degré du cours", 5, "nombre de clés hors limites"),
        ("Insertion : éclatement des nœuds pleins à la descente", 5, "éclatement oublié"),
        ("Suppression : rotation si le frère est riche, sinon fusion, à la descente", 5, "rotation et fusion confondues"),
        ("Arbre redessiné après chaque opération", 3, "étape non dessinée"),
        ("Clés triées dans chaque nœud", 2, "nœud non trié"),
    ]),
    'al_graphe_base': ("Graphes : degrés et représentations", [
        ("Degré : somme d'une ligne (et d'une colonne si le graphe est orienté)", 5, "degré faux"),
        ("$\\sum$ des degrés $=2|A|$ vérifié", 4, "somme des degrés non vérifiée"),
        ("$M^k[i][j]$ = nombre de chemins de longueur $k$", 5, "puissance de matrice mal lue"),
        ("Listes d'adjacence triées, taille $n+m$", 4, "liste d'adjacence fausse"),
        ("Orienté ou non orienté précisé", 2, "orientation oubliée"),
    ]),
    'al_graphe_parcours': ("Parcours de graphes", [
        ("Sommets pris dans l'ordre croissant en cas d'égalité", 4, "ordre des voisins faux"),
        ("Structure : file en largeur, pile ou récursion en profondeur", 4, "file et pile confondues"),
        ("Sommet marqué dès sa découverte", 4, "sommet visité deux fois"),
        ("Ordre, distances, préfixe et suffixe écrits", 4, "ordre de parcours faux"),
        ("Forêt couvrante et types d'arcs (couvrant, retour, avant, croisé)", 4, "type d'arc faux"),
    ]),
    'al_connexite': ("Connexité", [
        ("Composantes par parcours ou par trouver-réunir", 5, "composante oubliée"),
        ("Vecteur des pères : on réunit les racines, pas les sommets", 5, "réunion des sommets au lieu des racines"),
        ("Warshall : $k$ dans la boucle extérieure", 5, "ordre des boucles de Warshall faux"),
        ("Vecteur final et nombre de composantes", 5, "vecteur final faux"),
    ]),
    'al_hachage': ("Hachage", [
        ("$h(x)$ calculé pour chaque clé, en tableau", 4, "valeur de hachage fausse"),
        ("Collision repérée", 3, "collision non vue"),
        ("Méthode appliquée : chaînage, pas $d$ en linéaire, $h_2$ en double, coalescent depuis le bas", 6, "résolution de collision fausse"),
        ("Table écrite après chaque insertion", 3, "étape non écrite"),
        ("Facteur de charge $\\alpha=\\frac{n}{m}$ et coût moyen", 2, "coût moyen faux"),
        ("Table finale vérifiée valide", 2, "table non vérifiée"),
    ]),
    'al_mots': ("Mots et langages", [
        ("Définitions citées ($|u|$, $|u|_a$, préfixe, facteur)", 5, "définition fausse"),
        ("$\\varepsilon$ compté (préfixe et facteur de tout mot)", 4, "$\\varepsilon$ oublié"),
        ("Distance d'édition : tableau complet", 5, "tableau d'édition incomplet"),
        ("Ensemble énuméré en entier ou écrit en compréhension", 4, "élément oublié"),
        ("Vérification", 2, "résultat non vérifié"),
    ]),
    'al_regex': ("Expressions rationnelles", [
        ("Langage décrit en français", 4, "langage non décrit"),
        ("Mot testé par un découpage écrit", 5, "découpage non écrit"),
        ("Cas limites : $\\varepsilon$, une seule lettre", 5, "cas limite oublié"),
        ("Contre-exemple pour montrer que deux expressions diffèrent", 4, "contre-exemple absent"),
        ("Priorités : étoile, puis concaténation, puis $+$", 2, "priorité des opérateurs fausse"),
    ]),
    'al_automate': ("Automates", [
        ("États, initial, finals et transitions listés", 4, "état initial ou final oublié"),
        ("Lecture d'un mot : chemin d'états écrit", 4, "chemin non écrit"),
        ("DFA complet : état puits ajouté", 4, "état puits oublié"),
        ("Complément : finals échangés sur un DFA complet seulement", 4, "complément d'un automate non complet"),
        ("États accessibles et co-accessibles", 2, "état inutile gardé"),
        ("Vérifié sur un mot accepté et un mot refusé", 2, "automate non vérifié"),
    ]),
    'al_construction': ("Algorithmes sur les automates", [
        ("Algorithme nommé (Thompson, retour arrière, sous-ensembles, Moore, BMC)", 3, "algorithme non nommé"),
        ("Chaque étape en tableau (clôtures, sous-ensembles, classes)", 7, "étape sautée"),
        ("État initial et états finals recalculés", 4, "état final faux"),
        ("États inaccessibles non créés", 3, "état inaccessible créé"),
        ("Résultat vérifié sur un mot", 3, "résultat non vérifié"),
    ]),
    'al_etoile': ("Lemme de l'étoile", [
        ("Lemme énoncé avec ses quantificateurs ($\\exists N,\\ \\forall w,\\ \\exists x,y,z,\\ \\forall k$)", 6,
         "quantificateurs du lemme faux"),
        ("Mot choisi en fonction de $N$", 4, "mot indépendant de $N$"),
        ("Tous les découpages traités", 5, "découpage oublié"),
        ("$xy^kz$ hors du langage pour un $k$", 3, "$k$ non exhibé"),
        ("Conclusion : langage non rationnel", 2, "conclusion absente"),
    ]),
    'al_probleme': ("Sujet d'algorithmique", [
        ("Signature et structure de l'énoncé respectées", 3, "signature changée"),
        ("Règles de l'examen respectées (annexe)", 4, "règle de l'examen violée"),
        ("Méthode du cours nommée", 3, "méthode non nommée"),
        ("Étapes posées (traces, tableaux, arbres redessinés)", 5, "étape sautée"),
        ("Cas limites traités", 3, "cas limite oublié"),
        ("Vérifié sur l'exemple de l'énoncé", 2, "exemple non vérifié"),
    ]),
}
GRILLES.update(GRILLES_ALGO)

# Programming (C). Source: the Minimake 1.0.1 subject (/opt/pierref/pepexator/documentation/pepex-subject.md: flags
# -Wall -Wextra -fsanitize=address -g, tests passed with no leaks, error cases, stop at the first non-zero exit code,
# fflush before fork). prog-s1-c-debut has no EPITA material on the server: it reuses the same compile and memory rules.
GRILLES_PROG = {
    'pr_c': ("Programme C", [
        ("Compile sans avertissement avec `-Wall -Wextra -fsanitize=address -g`", 4, "avertissement à la compilation"),
        ("Types justes (`int`, `size_t`, `char`), pas de conversion implicite douteuse", 3, "type faux"),
        ("Chaque `malloc` vérifié (`NULL`) et libéré : aucune fuite", 5, "fuite mémoire"),
        ("Chaînes terminées par `'\\0'`, taille $+1$ allouée", 3, "`'\\0'` oublié"),
        ("Aucun accès hors du tableau (bornes de boucle)", 3, "accès hors du tableau"),
        ("Sortie exacte, retour à la ligne compris", 2, "sortie inexacte"),
    ]),
    'pr_fichiers': ("Minimake : fichiers, options et erreurs", [
        ("`fopen` vérifié (`NULL` donne une erreur), fichier fermé", 4, "`fopen` non vérifié"),
        ("`getline` : ligne libérée, `'\\n'` final retiré", 3, "ligne de `getline` non libérée"),
        ("Cas d'erreur du sujet : `-f` sans fichier, fichier illisible, aucune cible, cible ou dépendance non définie", 5,
         "cas d'erreur du sujet oublié"),
        ("Message sur `stderr` et code de retour du sujet", 4, "code de retour faux"),
        ("Aucune fuite (vérifié avec ASan)", 2, "fuite mémoire"),
        ("Test ajouté à la testsuite (arguments, `exit_code`, sortie)", 2, "test non ajouté"),
    ]),
    'pr_processus': ("Minimake : processus", [
        ("`fork` vérifié ($-1$)", 3, "`fork` non vérifié"),
        ("Enfant : `exec`, puis sortie 127 si `exec` échoue", 5, "enfant qui continue après `exec` raté"),
        ("Parent : `waitpid`, code lu avec `WIFEXITED` et `WEXITSTATUS`", 5, "code de retour mal lu"),
        ("Règle arrêtée à la première commande au code non nul", 3, "règle non arrêtée"),
        ("`fflush(stdout)` et `fflush(stderr)` avant `fork`", 3, "`fflush` oublié"),
        ("Commande affichée avant d'être exécutée", 1, "commande non affichée"),
    ]),
}
GRILLES.update(GRILLES_PROG)

# (subject, level) -> grid; exercise ids override (definitions inside method levels, exam exercises)
NIVEAUX = {
    ('maths-s1-apis-suites', 1): 'ag', ('maths-s1-apis-suites', 2): 'variation', ('maths-s1-apis-suites', 3): 'bornee',
    ('maths-s1-apis-suites', 4): 'limite', ('maths-s1-apis-suites', 5): 'limite', ('maths-s1-apis-suites', 6): 'gendarmes',
    ('maths-s1-apis-suites', 7): 'arith_geo_rec', ('maths-s1-apis-suites', 8): 'limite_monotone', ('maths-s1-apis-suites', 9): 'adjacentes',
    ('maths-s1-apis-suites', 10): 'recurrente', ('maths-s1-apis-suites', 11): 'extraites', ('maths-s1-apis-suites', 12): 'landau',
    ('maths-s1-apis-suites', 13): 'demo',
}

def _niveaux(subject, *grids):
    """Grids listed level by level, from level 1."""
    return {(subject, n): g for n, g in enumerate(grids, 1)}


NIVEAUX |= {
    **_niveaux('physique-s1-meca', 'ph_vecteurs', 'ph_derivee', 'ph_cinematique', 'ph_cinematique', 'ph_projectile', 'ph_polaires',
               'ph_polaires', 'ph_polaires', 'ph_newton', 'ph_newton', 'ph_newton', 'ph_statique', 'ph_frenet', 'ph_probleme', 'ph_probleme'),
    **_niveaux('physique-s2-energie', 'ph_travail', 'ph_travail', 'ph_travail', 'ph_energie', 'ph_energie', 'ph_energie', 'ph_energie',
               'ph_energie', 'ph_newton', 'ph_probleme', 'ph_probleme'),
    **_niveaux('physique-s2-em', 'ph_coulomb', 'ph_coulomb', 'ph_coulomb', 'ph_symetries', 'ph_coulomb', 'ph_potentiel', 'ph_potentiel',
               'ph_potentiel', 'ph_distribution', 'ph_coulomb', 'ph_lorentz', 'ph_lorentz', 'ph_probleme', 'ph_probleme'),
    **_niveaux('physique-s2-thermo', 'ph_gaz', 'ph_gaz', 'ph_transfo', 'ph_calorimetrie', 'ph_calorimetrie', 'ph_transfo', 'ph_transfo',
               'ph_transfo', 'ph_diagrammes', 'ph_entropie', 'ph_cycles', 'ph_cycles', 'ph_probleme', 'ph_probleme'),
    **_niveaux('physique-s3-em', 'ph_vecteurs', 'ph_distribution', 'ph_coulomb', 'ph_potentiel', 'ph_lorentz', 'ph_onde', 'ph_symetries',
               'ph_flux', 'ph_gauss', 'ph_gauss', 'ph_gauss', 'ph_gauss', 'ph_gauss', 'ph_potentiel', 'ph_distribution', 'ph_probleme',
               'ph_probleme', 'ph_probleme'),
    **_niveaux('physique-s3-quantique', 'ph_photon', 'ph_bohr', 'ph_photon', 'ph_photon', 'ph_bohr', 'ph_bohr', 'ph_debroglie',
               'ph_fonction_onde', 'ph_fonction_onde', 'ph_schrodinger', 'ph_fonction_onde', 'ph_schrodinger', 'ph_qubit', 'ph_probleme',
               'ph_probleme'),
    **_niveaux('archi-s1-numeration', 'ar_conversion', 'ar_conversion', 'ar_conversion', 'ar_virgule', 'ar_operation', 'ar_operation',
               'ar_operation', 'ar_complement', 'ar_complement', 'ar_complement', 'ar_ieee', 'ar_ieee', 'ar_probleme', 'ar_probleme'),
    **_niveaux('archi-s1-boole', 'ar_table', 'ar_algebre', 'ar_algebre', 'ar_algebre', 'ar_table', 'ar_karnaugh', 'ar_karnaugh',
               'ar_karnaugh', 'ar_probleme_logique', 'ar_nand', 'ar_probleme', 'ar_probleme'),
    **_niveaux('archi-s1-circuits', 'ar_circuit', 'ar_circuit', 'ar_circuit', 'ar_circuit', 'ar_circuit', 'ar_probleme_logique',
               'ar_probleme', 'ar_probleme'),
    **_niveaux('archi-s2-sequentielle', 'ar_bascule', 'ar_bascule', 'ar_compteur_async', 'ar_compteur_async', 'ar_compteur_sync',
               'ar_compteur_sync', 'ar_compteur_sync', 'ar_registre', 'ar_probleme', 'ar_probleme'),
    **_niveaux('archi-s2-microprocesseur', 'ar_memoire', 'ar_memoire', 'ar_memoire', 'ar_memoire', 'ar_memoire', 'ar_decodage',
               'ar_decodage', 'ar_decodage', 'ar_decodage', 'ar_decodage', 'ar_decodage', 'ar_probleme', 'ar_probleme'),
    **_niveaux('archi-s3-assembleur-68000', 'ar_complement', 'as_memoire', 'as_memoire', 'as_move', 'as_flags', 'as_adressage',
               'as_adressage', 'as_move', 'as_arith', 'as_arith', 'as_flags', 'as_programme', 'as_programme', 'as_programme',
               'as_programme', 'as_examen', 'as_examen', 'as_examen', 'as_examen'),
    **_niveaux('elec-s1-circuits', 'el_grandeurs', 'el_kirchhoff', 'el_kirchhoff', 'el_resistances', 'el_resistances', 'el_thevenin',
               'el_thevenin', 'el_millman', 'el_complexe', 'el_complexe', 'el_probleme', 'el_probleme'),
    **_niveaux('elec-s1-sinus', 'el_complexe', 'el_complexe', 'el_complexe', 'el_complexe', 'el_complexe', 'el_thevenin',
               'el_filtre_qual', 'el_transfert', 'el_transfert', 'el_transfert', 'el_probleme', 'el_probleme'),
    **_niveaux('elec-s2-filtres', 'el_transfert', 'el_filtre_qual', 'el_filtre_qual', 'el_transfert', 'el_transfert', 'el_transfert',
               'el_transfert', 'el_transfert', 'el_transfert', 'el_transfert', 'el_transfert', 'el_probleme'),
    **_niveaux('elec-s2-transitoires', 'el_transitoire', 'el_transitoire', 'el_transitoire', 'el_transitoire', 'el_transitoire',
               'el_transitoire', 'el_transitoire', 'el_transitoire', 'el_thevenin', 'el_transitoire', 'el_millman', 'el_probleme'),
    **_niveaux('elec-s2-diodes', 'el_diode', 'el_diode', 'el_diode', 'el_diode', 'el_diode', 'el_diode', 'el_redressement',
               'el_redressement', 'el_zener', 'el_zener', 'el_zener', 'el_probleme'),
    **_niveaux('electronique-s3-transistors', 'el_kirchhoff', 'el_bipolaire', 'el_bipolaire', 'el_bipolaire', 'el_bipolaire',
               'el_bipolaire', 'el_bipolaire', 'el_commutation', 'el_petits_signaux', 'el_petits_signaux', 'el_petits_signaux',
               'el_cmos', 'el_cmos', 'el_cmos', 'el_probleme', 'el_probleme', 'el_cmos', 'el_probleme'),
    **_niveaux('algo-s1-taa', 'al_taa_sig', 'al_taa_sig', 'al_taa_sig', 'al_taa_eval', 'al_taa_eval', 'al_taa_eval',
               'al_taa_eval', 'al_taa_eval', 'al_taa_sig', 'al_taa_eval', 'al_taa_sig', 'al_probleme', 'al_dicho',
               'al_probleme', 'al_probleme'),
    **_niveaux('algo-s1-caml', 'al_caml', 'al_caml', 'al_caml', 'al_caml', 'al_caml', 'al_caml', 'al_caml', 'al_caml',
               'al_caml', 'al_caml', 'al_caml', 'al_caml', 'al_probleme', 'al_probleme'),
    **_niveaux('algo-s1-python', 'al_python', 'al_python', 'al_python', 'al_python', 'al_python', 'al_python', 'al_python',
               'al_dicho', 'al_python', 'al_python', 'al_python', 'al_tri', 'al_probleme', 'al_probleme', 'al_probleme'),
    **_niveaux('algo-s2-matrices', 'al_python', 'al_python', 'al_python', 'al_python', 'al_python', 'al_python', 'al_python',
               'al_python', 'al_python', 'al_probleme', 'al_probleme'),
    **_niveaux('algo-s2-abg', 'al_arbre_code', 'al_arbre_mesures', 'al_arbre_mesures', 'al_arbre_mesures', 'al_arbre_mesures',
               'al_arbre_mesures', 'al_arbre_code', 'al_arbre_code', 'al_arbre_code', 'al_arbre_code', 'al_arbre_code',
               'al_arbre_code', 'al_general', 'al_probleme', 'al_probleme', 'al_probleme'),
    **_niveaux('algo-s2-recherche', 'al_tas', 'al_tas', 'al_tas', 'al_abr', 'al_abr', 'al_abr', 'al_abr', 'al_abr', 'al_abr',
               'al_avl', 'al_avl', 'al_avl', 'al_probleme', 'al_probleme', 'al_probleme'),
    **_niveaux('algo-s3-arbres', 'al_arbre_mesures', 'al_abr', 'al_general', 'al_general', 'al_arbre_mesures',
               'al_arbre_code', 'al_barbre', 'al_barbre', 'al_barbre', 'al_barbre', 'al_barbre', 'al_barbre', 'al_probleme',
               'al_probleme'),
    **_niveaux('algo-s3-graphes', 'al_trace', 'al_graphe_parcours', 'al_graphe_base', 'al_graphe_base', 'al_graphe_base',
               'al_graphe_parcours', 'al_graphe_parcours', 'al_graphe_parcours', 'al_connexite', 'al_connexite', 'al_python',
               'al_python', 'al_probleme', 'al_probleme'),
    **_niveaux('algo-s3-hachage', 'al_trace', 'al_trace', 'al_hachage', 'al_hachage', 'al_hachage', 'al_hachage',
               'al_hachage', 'al_hachage', 'al_hachage', 'al_hachage', 'al_hachage', 'al_hachage', 'al_hachage', 'al_hachage',
               'al_hachage'),
    **_niveaux('algo-s3-thlr', 'al_mots', 'al_mots', 'al_mots', 'al_mots', 'al_mots', 'al_mots', 'al_regex', 'al_regex',
               'al_regex', 'al_automate', 'al_automate', 'al_automate', 'al_construction', 'al_construction', 'al_automate',
               'al_construction', 'al_construction', 'al_etoile', 'al_construction', 'al_automate', 'al_probleme',
               'al_probleme'),
    **_niveaux('prog-s1-c-debut', *['pr_c'] * 8),
    **_niveaux('prog-s2-c-minimake', 'pr_c', 'pr_fichiers', 'pr_c', 'pr_fichiers', 'pr_c', 'pr_fichiers', 'pr_c', 'pr_fichiers',
               'pr_processus', 'pr_processus', 'pr_fichiers', 'pr_fichiers', 'pr_fichiers'),
}

EXOS = {
    'maths-s1-apis-suites': {
        **dict.fromkeys(('td1', 'td3', 'td4', 'td5', 'td6', 'td7', 'td8', 'td9', 'la1', 'lm4'), 'definition'),
        'bo3': 'demo', 'td13': 'arith_geo_rec', 'td14': 'recurrente',
        'sx1': 'adjacentes', 'sx2': 'limite_monotone', 'sx3': 'landau', 'sx4': 'recurrente', 'sx5': 'recurrente',
        'sx6': 'adjacentes', 'sh1': 'limite_monotone', 'sh2': 'recurrente', 'sh3': 'landau', 'sh4': 'adjacentes',
        'sh5': 'limite',
    },
}


def cle(subject, n, exo_id):
    """Grid key of an exercise, or None."""
    return EXOS.get(subject, {}).get(exo_id) or NIVEAUX.get((subject, n))


def pour(subject, n, exo_id):
    """{cle, titre, criteres: [(text, points, faute)]} for the exercise, or None."""
    k = cle(subject, n, exo_id)
    return k and {'cle': k, 'titre': GRILLES[k][0], 'criteres': GRILLES[k][1]}


def faute_texte(code):
    """'variation:5' -> mistake label, or None if unknown."""
    k, _, i = code.partition(':')
    try:
        return GRILLES[k][1][int(i)][2]
    except (KeyError, ValueError, IndexError):
        return None


def fautes_valides(k, indices):
    """Indices of unticked criteria sent by the browser, kept only if they exist in grid k."""
    n = len(GRILLES.get(k, ('', []))[1])
    return sorted({i for i in indices if isinstance(i, int) and 0 <= i < n})


assert all(sum(c[1] for c in g[1]) == 20 for g in GRILLES.values()), 'every grid is out of 20'
assert set(NIVEAUX.values()) | {v for e in EXOS.values() for v in e.values()} <= set(GRILLES)
