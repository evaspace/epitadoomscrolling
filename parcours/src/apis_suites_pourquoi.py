"""Why each line of the S1 sequences copies is there and why it is true: one line here per line of the copy
(a `$$...$$` table belongs to the line before it). COPIES_VARIANTES: the copy of each variant, same line count."""

POURQUOI = {
    "td3": r"""« Pour tout $n$ » : l'égalité est demandée à tous les rangs. L'écrire avec $u_{n+1}$ et $u_n$ évite d'introduire une constante.
$\exists N$ est écrit avant $\forall n$ : le rang $N$ est choisi une fois, puis tout est figé. Dans l'autre ordre, la phrase serait toujours vraie.
On donne la formule et les premiers termes : le correcteur vérifie sans calculer. $\max(3-n,0)$ descend, puis reste bloqué à $0$.
Deux propriétés sont demandées, donc deux preuves : le rang $N=3$ pour « stationnaire », deux termes différents pour « non constante ».""",
    "td1": r"""Si $q > 1$, chaque multiplication par $q$ augmente le terme sans plafond.
Le cas $q=1$ est séparé : la suite est constante, sa limite est $1$ et non $0$.
Si $|q| < 1$, la valeur absolue est multipliée à chaque fois par un nombre plus petit que $1$. C'est le seul cas de limite nulle.
Pour $q=-1$ les termes alternent entre $1$ et $-1$ ; pour $q < -1$ ils grandissent en changeant de signe. Oublier ce cas coûte des points.
La formule divise par $1-q$ : elle est interdite pour $q=1$. Ce cas donne $n+1$ termes égaux à $1$. L'exposant $n+1$ est le nombre de termes.""",
    "td2": r"""On part de la formule du terme général : tout le signe se lit dans $u_0$ et $q^n$.
Cas à isoler d'abord : un produit par $0$ est nul, la question du signe ne se pose plus.
$q=0$ annule tout à partir de $n=1$, mais pas $u_0$ car $q^0=1$.
Multiplier $u_0$ par un nombre strictement positif ne change pas son signe.
On écrit $q=-|q|$ : le signe ne vient que de $(-1)^n$, qui vaut $1$ si $n$ est pair et $-1$ si $n$ est impair.""",
    "ag1": r"""On nomme la nature et la raison avant la formule : c'est elles qui donnent le droit d'écrire $u_n=u_0+nr$. Le premier terme est $u_0$, donc on ajoute $r$ exactement $n$ fois.
On remplace dans la formule avant de calculer : le correcteur voit $n=20$, $u_0=3$ et $r=4$. Résultat encadré.""",
    "ag2": r"""Géométrique : on multiplie par $q$ à chaque rang. En partant de $v_0$, on a multiplié $n$ fois, d'où l'exposant $n$.
La puissance se calcule avant le produit. $2^6=64$ est écrit : une étape visible est une étape notée.""",
    "ag3": r"""La formule est citée avec ses bornes : elle commence à $k=1$ et finit à $n$. Ici le dernier terme est $100$, donc $n=100$.
On remplace $n$ par $100$ aux deux endroits, puis on encadre.""",
    "ag4": r"""La raison différente de $1$ autorise la formule. De $0$ à $9$ il y a $9-0+1=10$ termes : c'est l'exposant.
L'exposant est $10$ et pas $9$. On change les deux signes pour finir avec des nombres positifs, puis on encadre.""",
    "ag5": r"""On ne connaît pas $u_0$ : on part de $u_3$. Entre le rang $3$ et le rang $7$, on ajoute $r$ quatre fois.
Une seule inconnue reste, on isole $r$ en montrant la soustraction.
Même formule depuis $u_3$ : il reste $50-3=47$ pas. Inutile de chercher $u_0$, c'est là que l'on se trompe.""",
    "td4": r"""Chaque terme est comparé au suivant, avec $\geqslant$ : deux termes égaux sont permis.
Même phrase, inégalité retournée : seule la comparaison change.
Strictement : l'égalité est interdite, donc $ > $ et non $\geqslant$.
Même remarque avec $ < $. Le large et le strict sont les deux erreurs les plus sanctionnées ici.
Un exemple se prouve : il monte au sens large, et l'égalité $u_1=u_0$ suffit à exclure « strictement ».""",
    "va1": r"""Annoncer la méthode : le correcteur sait ce que la suite du calcul doit donner.
Le calcul qui suit est vrai à tous les rangs, il faut le dire une fois.
On remplace $n$ par $n+1$ partout, on met au même dénominateur, on développe : $n^2+2n+1-n^2-2n=1$. La forme finale est une fraction dont le signe se lit.
Le signe est justifié morceau par morceau : numérateur positif, dénominateur positif, donc fraction positive.
Le tableau résume : différence positive, donc flèche montante, en partant de $u_0=0$.
Le mot « strictement » est autorisé parce que la différence est $ > 0$ et jamais nulle.""",
    "va2": r"""Produits et factorielles : on préfère le quotient. Il n'est comparable à $1$ que si $u_n > 0$, donc on le prouve avant.
Diviser par une fraction, c'est multiplier par son inverse. $(n+1)!=(n+1)\,n!$ et $2^{n+1}=2\times2^n$ : tout se simplifie.
On part de $n\geqslant1$ pour borner $n+1$, puis on multiplie par $u_n > 0$ : l'inégalité garde son sens.
Le tableau montre le cas d'égalité : $u_1=u_2=2$, puis ça descend.
Le quotient vaut $1$ en $n=1$ : on ne peut pas dire « strictement » dès le départ. Le préciser évite une phrase fausse.""",
    "va3": r"""Une somme s'étudie par différence : presque tous les termes vont se simplifier.
La somme jusqu'à $n+1$ a un seul terme de plus, celui de $k=n+1$. C'est un carré inversé, donc positif.
Différence positive : flèche montante depuis $u_1=1$.
$ > 0$ pour tout $n\geqslant1$, donc strictement.""",
    "va4": r"""Un polynôme s'étudie par différence : les carrés s'annulent.
On développe $(n+1)^2=n^2+2n+1$ et on garde les parenthèses devant le signe moins. Il reste $2n-3$, dont le signe se lit.
$n$ est entier : $2n-3$ s'annule en $\frac32$, jamais atteint. Le signe change donc entre $n=1$ et $n=2$.
Le tableau place le minimum au rang $2$, avec sa valeur $u_2=-4$.
On donne les valeurs du début pour prouver la descente, et le rang exact où la montée commence.
Réponse à la question posée : elle descend puis monte, donc ni croissante ni décroissante.""",
    "va5": r"""Une somme s'étudie par différence.
On écrit les deux sommes avec leurs bornes : $2(n+1)-1=2n+1$. Ici la borne du bas bouge aussi, c'est le piège.
Dire quels termes sont communs justifie leur disparition.
Restent deux termes ajoutés ($2n$ et $2n+1$) et un terme perdu ($n$). Comme $\frac1n=\frac2{2n}$, on obtient une fraction de signe visible.
Le dénominateur est positif et le numérateur vaut $-1$ : la fraction est négative.
Différence négative : flèche descendante depuis $u_1=1$.
Différence jamais nulle, donc strictement.""",
    "td5": r"""Le majorant $M$ est choisi d'abord, une fois pour tous les rangs : $\exists M$ vient avant $\forall n$.
Même phrase avec un minorant.
Majorée et minorée à la fois. La version avec $|u_n|$ n'utilise qu'un nombre, elle sert dans les preuves.
Deux preuves : $0$ minore ; et quel que soit le $M$ proposé, on donne un rang précis qui le dépasse.
Même méthode à l'envers : $0$ majore, et le rang donné passe sous n'importe quel $m$ car $n^2\geqslant n$.""",
    "td6": r"""$|u_n|=1$ est borné par $1$ : une ligne suffit.
Deux suites extraites de limites différentes interdisent une limite commune. C'est la preuve standard de divergence.
Calcul de la différence sur la formule, même dénominateur, résultat positif : « strictement » est prouvé.
On encadre le morceau variable, puis on prend $1$ moins ce morceau : les deux bornes sont explicites.""",
    "bo1": r"""On encadre chaque morceau séparément : $(-1)^n$ ne vaut que $1$ ou $-1$, et $n+1\geqslant1$.
On additionne deux encadrements de même sens : c'est permis. $-1+0=-1$ et $1+1=2$.
Conclusion demandée avec un majorant de $|u_n|$ indépendant de $n$.""",
    "bo2": r"""On fait apparaître le dénominateur au numérateur : $2n+1=2(n+3)-5$. Ainsi $n$ n'apparaît plus qu'une fois.
Le plus petit dénominateur est $3$ (en $n=0$), donc la fraction est au plus $\frac53$.
Le signe moins retourne l'encadrement : on soustrait le plus grand pour la borne du bas.
La question demande un minorant et un majorant : on les nomme tous les deux.""",
    "bo3": r"""On part de la définition : deux bornes qui ne dépendent pas de $n$.
Sens direct. On prend la plus grande des deux valeurs absolues : elle dépasse les deux bornes, d'où la chaîne d'inégalités.
Sens réciproque. $|u_n|\leqslant M$ veut dire $-M\leqslant u_n\leqslant M$ : on lit directement $m$ et $M'$.
Une équivalence se prouve dans les deux sens, puis se conclut.""",
    "bo4": r"""On compte les termes : dernier moins premier plus un. Sans ce nombre, on ne peut pas sommer.
L'inverse renverse l'ordre : le plus grand $k$ donne la plus petite fraction. La raison est écrite entre parenthèses.
On additionne $n$ fois la même borne de chaque côté, donc on multiplie par $n$.
Le minorant dépend encore de $n$ : on le remplace par un nombre fixe en majorant le dénominateur.
Les deux bornes sont des nombres : la suite est bornée.""",
    "bo5": r"""On nomme l'inégalité triangulaire, puis $|\cos|\leqslant1$ et $|\sin|\leqslant1$ : $1+2\times1=3$.
Diviser par un nombre au moins égal à $1$ ne peut que diminuer.
$M=3$ ne dépend pas de $n$ : c'est la définition de bornée.""",
    "td7": r"""Aussi près que l'on veut ($\forall\varepsilon$), à partir d'un certain rang ($\exists N$), pour tous les suivants ($\forall n$). L'ordre est noté.
Convergente : la limite existe et c'est un réel. On ajoute donc $\exists\ell\in\mathbb R$.
Ici le plafond $A$ remplace $\varepsilon$ : la suite dépasse tout plafond à partir d'un rang.
Même phrase, inégalité retournée : elle passe sous tout plancher.
Un exemple se justifie : deux suites extraites, deux limites différentes.""",
    "td8": r"""On donne la formule : $n$ force la montée, $2(-1)^n$ crée des reculs.
Minorer par une suite qui tend vers $+\infty$ suffit : c'est le théorème de comparaison, on le nomme.
On calcule la différence : $(-1)^{n+1}=-(-1)^n$, donc $-2-2=-4$ devant $(-1)^n$.
Un seul cas suffit pour casser la croissance.
« Sur aucun intervalle » : on montre qu'un recul arrive après n'importe quel rang $n_0$.""",
    "td9": r"""Deux formules selon la parité : les pairs montent, les impairs restent à $0$.
Pour tout $M$ on trouve un rang qui le dépasse : c'est la négation de « majorée ».
On nie la définition de $+\infty$ : un plafond ($A=1$) qui est raté après tout rang $N$.
Les pairs montent vers $+\infty$, les impairs descendent vers $-\infty$ : pas de borne d'un côté ni de l'autre.
On rappelle ce qu'imposerait chaque type de limite.
Chaque type est contredit : il ne reste rien, donc pas de limite.""",
    "li1": r"""Forme $\frac\infty\infty$ : on met le terme dominant $n^2$ en facteur en haut et en bas, puis on simplifie. $n\geqslant1$ autorise à diviser.
Chaque morceau a maintenant une limite connue.
Le dénominateur tend vers $1\neq0$ : la limite du quotient est le quotient des limites.""",
    "li2": r"""Le plus grand exposant est $n$ en haut et $n^2$ en bas : on factorise chacun, il reste $\frac1n$ devant.
On donne la limite des deux facteurs séparément : $\frac{2+0}{1+0}=2$.
Produit de deux limites finies : $0\times2=0$, aucune indétermination.""",
    "li3": r"""$n^3$ en haut, $n^2$ en bas : il reste un facteur $n$.
Le second facteur tend vers $\frac15$ : préciser qu'il est strictement positif donne le signe de l'infini.
Infini fois limite positive : $+\infty$, ce n'est pas une forme indéterminée.""",
    "li4": r"""$e^{-n}=\frac1{e^n}$ : on met sous la forme du cours, puissance sur exponentielle.
Le nom du théorème et sa condition ($q > 1$) donnent le point : l'exponentielle l'emporte sur toute puissance.""",
    "li5": r"""On coupe la fraction en deux : $\frac{3^n}{3^n}=1$ et $\frac{2^n}{3^n}=\left(\frac23\right)^n$.
La condition $-1 < q < 1$ est ce qui prouve la limite nulle : on l'écrit.
Somme de limites : $1+0$.""",
    "li6": r"""Multiplier par $\left(\frac23\right)^n$, c'est diviser par $\left(\frac32\right)^n$ : on obtient une exponentielle de base plus grande que $1$ en bas.
Théorème nommé, base vérifiée : $\frac32 > 1$.""",
    "li7": r"""Le théorème est nommé, la racine est écrite en puissance $\frac12$, et les deux exposants sont positifs : toutes les conditions sont là.""",
    "li8": r"""Le théorème est nommé avec sa condition : la factorielle l'emporte sur toute puissance $q^n$, même pour $q=5$.""",
    "fi1": r"""On nomme la forme indéterminée : cela justifie qu'un calcul est nécessaire.
$(a-b)(a+b)=a^2-b^2$ fait disparaître les racines. On multiplie en haut et en bas par le même nombre non nul.
Le dénominateur tend vers $+\infty$, son inverse vers $0$.""",
    "fi2": r"""On nomme la forme et la technique.
En haut, $a^2-b^2$ : les $n^2$ s'annulent, il reste $n$.
$\sqrt{n^2}=n$ car $n$ est positif. On simplifie par $n$ en haut et en bas.
La racine est continue en $1$ : on a le droit de passer à la limite dedans. Il reste $\frac1{1+1}$.""",
    "fi3": r"""$n$ est à la fois en base et en exposant : on passe toujours par $a^n=e^{n\ln a}$.
On reconnaît $\frac{\ln(1+x)}x$ : poser $x=\frac1n$ le rend visible, et $x\to0$ est vérifié.
L'exposant tend vers $1$ et l'exponentielle est continue : $e^1=e$.""",
    "fi4": r"""On nomme la forme. Avec $x=\frac1n$, $n=\frac1x$ : le produit devient le quotient du cours.
$x\to0$ a été dit : la limite usuelle s'applique et on la cite.""",
    "fi5": r"""$3^n$ grandit plus vite que $2^n$ : c'est lui qu'on factorise.
On met $3^n$ en facteur en haut et en bas, puis on simplifie.
Condition $-1 < q < 1$ écrite : le terme restant tend vers $0$.
Le dénominateur tend vers $1\neq0$ : le quotient des limites est permis.""",
    "td10": r"""On encadre d'abord un seul terme : $k$ va de $1$ à $n$. L'inverse renverse l'ordre car tout est positif.
$n$ termes : on additionne $n$ fois chaque borne, qui ne dépend pas de $k$.
On simplifie chaque borne et on montre qu'elles ont la même limite.
Théorème nommé : même limite des deux côtés, donc $u_n$ la suit.""",
    "ge1": r"""On encadre $\sin n$, puis on divise par $n$ : son signe positif est écrit, sinon l'inégalité pourrait se retourner.
Les deux bornes ont la même limite.
Théorème nommé, puis conclusion exactement dans les termes de la question.""",
    "ge2": r"""$\cos n$ est entre $-1$ et $1$ ; on ajoute $n$ partout.
On divise par $n$, positif : le sens est conservé.
Même limite $1$ des deux côtés.
Théorème nommé, résultat encadré.""",
    "ge3": r"""On encadre un terme : seul $k$ varie, entre $1$ et $n$. Diviser le nombre positif $n$ par plus grand donne plus petit.
$n$ termes, donc $n$ fois chaque borne : $n\times n=n^2$.
On simplifie par $n^2$ : les deux bornes tendent vers $1$.
Théorème nommé : la limite est $1$.""",
    "ge4": r"""Le pire cas est $(-1)^n=-1$ : on minore, puis on factorise pour éviter la forme $\infty-\infty$.
Deux facteurs tendent vers $+\infty$ : leur produit aussi.
Théorème de comparaison nommé : au-dessus d'une suite qui tend vers $+\infty$.""",
    "ge5": r"""Encadrement de la partie entière, à savoir par cœur : stricte à gauche, large à droite.
On divise par $n$ positif : le sens est conservé.
La borne de droite est constante : seule celle de gauche demande une limite.
Théorème nommé.""",
    "td11": r"""« Constante » revient à $u_1=u_0$ : si le premier pas ne bouge pas, les suivants non plus. La récurrence le justifie.
On résout en gardant des équivalences, puis on répond à la seconde question : c'est l'équation du point fixe.
On part de $v_{n+1}$, on remplace $u_{n+1}$, on réduit, on reconnaît $v_n$ : quatre égalités, rien d'affirmé.
Conclusion demandée, avec la raison.
Terme général depuis $v_0$, puis retour à $u_n=v_n+1$.
Condition $-1 < q < 1$ écrite, limite encadrée.""",
    "td12": r"""On remplace $u_k$ par sa formule, puis on sépare : la linéarité est nommée.
De $0$ à $5$ : six termes égaux à $1$.
Raison différente de $1$ et nombre de termes écrits : c'est ce qui justifie l'exposant $6$. Diviser par $\frac45$, c'est multiplier par $\frac54$.
$4\times\frac54=5$ ; $\frac5{15625}=\frac1{3125}$. Fraction exacte encadrée, pas d'arrondi.""",
    "td13": r"""On nomme l'événement : sans lui, aucune probabilité n'a de sens.
Le système complet est la condition de la formule des probabilités totales : on l'écrit avant de l'utiliser.
Deux façons d'avoir la bonne information : la recevoir bonne et la garder ($p$), la recevoir fausse et l'inverser ($1-p$).
On développe : $p\pi_n+1-p-\pi_n+p\pi_n$.
Méthode nommée, équation du point fixe. La division par $2-2p$ est permise car $p\neq1$.
On soustrait le point fixe : la suite devient géométrique. Le premier terme vient de $\pi_0=1$.
Terme général, puis on rajoute $\frac12$.
L'encadrement de $p$ donne celui de $2p-1$ : c'est la condition pour que la puissance tende vers $0$.""",
    "rg1": r"""Le point fixe est le nombre à soustraire pour obtenir une suite géométrique.
On part de $v_{n+1}$ et on arrive à $2v_n$ : c'est la preuve. $-3-3=-6=2\times(-3)$.
La raison vient du calcul, le premier terme de $u_0-3$.
$2\times2^n=2^{n+1}$, puis on rajoute $3$.
On remplace $n$ par $5$ : exposant $6$.""",
    "rg2": r"""Point fixe : l'équation est écrite et résolue.
On factorise par $\frac12$ pour reconnaître $v_n$.
Raison, premier terme $0-2=-2$, terme général, puis retour à $u_n$.
Condition sur la raison écrite avant la limite.""",
    "rg3": r"""$\ell-3\ell=2$, donc $\ell=-1$.
Soustraire $-1$, c'est ajouter $1$. On factorise par $3$.
Raison $3$, premier terme $0+1=1$, puis on retire $1$.
$3^4=81$.""",
    "rg4": r"""$u_n > 0$ donne le droit de prendre l'inverse. On coupe la fraction : $\frac{u_n}{u_n}=1$.
On part de $v_{n+1}$, on remplace $\frac1{u_{n+1}}$, on factorise par $8$ : $56=8\times7$.
Raison, premier terme, puis $8\times8^n=8^{n+1}$.
On isole $u_n$. La condition $v_n\neq1$ est vraie car $v_n=8^{n+1}\geqslant8$.
Tester $n=0$ redonne l'énoncé : l'erreur d'indice est exclue.""",
    "rg5": r"""On additionne les deux relations de l'énoncé sur le même dénominateur : $3+2=5$ pour chaque suite.
$x_{n+1}=x_n$ à tous les rangs : constante, donc égale à son premier terme.""",
    "td14": r"""La propriété est nommée et écrite en entier, avec son domaine.
On vérifie le premier rang demandé, $k=1$, en calculant les deux côtés.
On prend un $k$ quelconque et on suppose $P(k)$. L'hypothèse sert à remplacer $k!$ ; $k+1\geqslant2$ termine.
La conclusion reprend la propriété avec son quantificateur.
L'inverse renverse l'ordre de deux nombres positifs.
On isole $k=0$, on majore chaque terme, on somme une géométrique de raison $\frac12$ : $1+2-\frac1{2^{n-1}}$.
Les deux hypothèses sont citées : croissante (différence positive) et majorée. Puis le théorème est nommé.
On encadre pour tout $n\geqslant2$ puis on passe à la limite : le strict devient large.""",
    "td15": r"""Changement d'indice : la somme de $n+1$ à $2n$ est plus simple à comparer à la suivante.
On gagne $2n+1$ et $2n+2$, on perd $n+1$. Comme $\frac1{n+1}=\frac2{2n+2}$, la différence est positive.
Chaque terme est au plus le premier, $\frac1{n+1}$ ; il y en a $n$. Le majorant $1$ ne dépend pas de $n$.
Les deux hypothèses sont rappelées, le théorème est nommé.""",
    "lm1": r"""Un terme positif de plus : la suite monte.
On garde $k=1$ à part, car l'inégalité donnée n'est valable que pour $k\geqslant2$.
Les termes se simplifient deux à deux : il reste le premier et le dernier. Le majorant $2$ est un nombre fixe.
Hypothèses rappelées, théorème nommé, conclusion.""",
    "lm2": r"""Un terme positif de plus à chaque rang.
L'inégalité admise est inversée : l'ordre se retourne entre nombres positifs.
On isole $k=0$, puis somme géométrique de raison $\frac12$ : $1+2-\frac1{2^{n-1}}$, sous $3$.
Hypothèses rappelées, théorème nommé, conclusion.""",
    "lm3": r"""Décroissante et minorée : les deux hypothèses sont dites avant le nom du théorème.
On passe à la limite dans des inégalités larges : elles restent larges.
Une suite qui décroît reste au-dessus de sa limite : n'importe quel terme majore $\ell$. $u_2$ donne mieux que $1$.""",
    "lm4": r"""L'hypothèse commune aux deux cas : croissante.
Cas majoré : elle converge. La limite est la borne supérieure, pas un majorant quelconque.
Cas non majoré : rien ne l'arrête, elle tend vers $+\infty$.""",
    "td16": r"""Passer de $n$ à $n+1$ ajoute le terme $k=n$ : positif, donc croissante.
On ajoute la variation de $\frac1{3n^2}$, même dénominateur, on développe : $3+n^2-n^2-2n-1=2-2n$, négatif dès $n\geqslant2$.
Troisième condition, calculée. Les trois réunies donnent « adjacentes » et une limite commune.
La limite est entre les deux suites : l'erreur est au plus leur écart.
On choisit $n$ pour que cet écart passe sous $\varepsilon$.
$100/3\approx33{,}3$ et $6^2=36$ : $n=6$ est le premier rang. Les deux valeurs encadrent $\ell$.""",
    "ad1": r"""La question demande la définition : trois conditions, aucune de moins.
Condition 1, par différence réduite au même dénominateur.
Condition 2 : le plus grand dénominateur donne la plus petite fraction, la différence est négative.
Condition 3 : on soustrait puis on donne la limite.
Les trois conditions sont vérifiées, on conclut par le mot demandé.""",
    "ad2": r"""Définition demandée : les trois conditions.
Condition 1 : un terme positif de plus.
Condition 2 : $\frac1{n!}=\frac{n+1}{(n+1)!}$ met tout au même dénominateur ; $1-n$ est négatif dès $n=2$.
Condition 3 : l'écart tend vers $0$.
Le théorème des suites adjacentes donne la convergence : réponse à la deuxième question.
La limite est sous tous les $v_n$, en particulier $v_2$ : réponse à la troisième question, avec un nombre.""",
    "ad3": r"""On soustrait les deux relations, dans l'ordre $v$ moins $u$, sans oublier le moins devant toute la parenthèse.
Raison et premier terme, puis la formule.
Une puissance d'un nombre positif est positive. On traduit : $u_n < v_n$, utile pour la suite.""",
    "ad4": r"""On fait apparaître $w_n$ : $-2u_n+2v_n=2(v_n-u_n)$. Son signe est déjà connu.
Même calcul pour $v_n$ : $2u_n-2v_n=-2w_n$.
Troisième condition, avec la justification de la limite.
Théorème des suites adjacentes : une seule limite pour les deux.
On passe à la limite dans une égalité vraie à tous les rangs : $\ell+\ell=5$.""",
    "ad5": r"""Condition 1 : un terme positif de plus.
Condition 2 : $\frac1{n+1}-\frac1n=\frac{-1}{n(n+1)}$, puis même dénominateur. Le résultat est négatif.
Condition 3 : écart calculé et limite donnée.
Conclusion avec le mot de l'énoncé.""",
    "re1": r"""La propriété est nommée et écrite en entier avant de commencer.
On vérifie au premier rang, ici $0$.
On suppose $P(n)$ pour un $n$ quelconque, pas pour tous. On construit $u_{n+1}$ étape par étape ; la croissance de la racine garde le sens.
La conclusion ferme la récurrence.
Comparer les carrés évite la racine : pour deux nombres positifs, l'ordre des carrés est l'ordre des nombres. Les deux facteurs sont positifs.
Hypothèses rappelées, théorème nommé. L'encadrement passe à la limite, au sens large.
La continuité de $f$ est ce qui autorise à écrire $\ell=f(\ell)$. On élève au carré et on factorise.
$\ell=-1$ est exclu par le signe : on dit pourquoi on garde $2$.""",
    "re2": r"""Récurrence complète : propriété, premier rang, passage de $n$ à $n+1$, conclusion. Quotient de deux positifs.
Deux informations avant de résoudre : $\ell\geqslant0$ (le strict devient large) et $f$ continue, qui donne $\ell=f(\ell)$.
On ne divise pas par $\ell$, qui peut être nul : on factorise. Le signe élimine $-7$.
$u_n > 0$ est rappelé car il autorise le quotient. $u_n+8 > 8$ donc l'inverse est plus petit que $1$.
Hypothèses, nom du théorème, puis la seule valeur possible trouvée au (b).""",
    "re3": r"""Identité remarquable : $u_n^2-4u_n+4=(u_n-2)^2$. Un carré est toujours positif ou nul.
Propriété écrite en entier, premier rang vérifié.
On suppose $P(n)$ pour un $n$ et on construit $u_{n+1}$ : carré (nombres positifs), divisé par $4$, plus $1$. $\frac54 > 1$ termine.
La conclusion ferme la récurrence.
Croissante vient du (1), majorée du (2) : on réunit, on nomme, on encadre $\ell$.
Continuité, donc $\ell=f(\ell)$ ; une seule solution, $2$.""",
    "re4": r"""Propriété écrite en entier ; $\frac12$ est bien dans l'intervalle.
On suppose $P(n)$ et on encadre $1-u_n$ : produit de deux positifs, et multiplier par un nombre plus petit que $1$ diminue.
La conclusion ferme la récurrence.
Un carré non nul avec un moins : strictement négatif car $u_n\neq0$.
Hypothèses, théorème nommé, encadrement de la limite.
Continuité, donc $\ell=f(\ell)$ ; $\ell^2=0$ ne laisse que $0$.""",
    "re5": r"""« Si elle converge » : on ne l'a pas prouvé. La continuité donne $\ell=f(\ell)$.
On multiplie par $5$, on range, on factorise.
« Possibles » : on ne dit pas que la suite converge, seulement que ce sont les seules candidates.""",
    "ex1": r"""On remplace $n$ par $3n$ : $\frac{3n\pi}3=n\pi$, dont le sinus est nul.
$\frac{(6n+1)\pi}3=2n\pi+\frac\pi3$ ; la périodicité est nommée.
Théorème : si une suite converge, toutes ses extraites ont la même limite. On obtient deux valeurs, c'est absurde.
Réponse à la question.""",
    "ex2": r"""On regroupe un terme pair et un impair : $1-1=0$.
Avec $2n$ termes tout se compense ; avec $2n+1$ termes il reste le dernier, $1$.
On divise par l'indice de la suite, $2n$ puis $2n+1$.
Pairs et impairs couvrent tous les rangs : même limite des deux, donc $u_n$ converge. Une seule des deux ne suffirait pas.""",
    "ex3": r"""On sépare pairs et impairs pour faire disparaître $(-1)^n$, puis on simplifie chaque fraction.
Deux extraites, deux limites : on écrit $1\neq-1$ et on conclut.""",
    "ex4": r"""On choisit des indices qui donnent des angles simples : $\frac{4n\pi}2=2n\pi$ et $\frac{(4n+2)\pi}2=2n\pi+\pi$.
Deux extraites, deux limites différentes : divergence.""",
    "la1": r"""La condition permet de diviser : on l'écrit en premier.
Négligeable : le quotient tend vers $0$.
Dominée : le quotient reste borné. La seconde écriture évite la fraction.
Équivalente : le quotient tend vers $1$. C'est le quotient, pas la différence.""",
    "la2": r"""On divise par $u_n$ : il faut savoir qu'il n'est pas nul.
On met le terme dominant en facteur en haut et en bas : $\frac{n^2}{n^3}=\frac1n$.
$\frac{-2}{-1}=2$ : produit d'un terme qui tend vers $0$ et d'un terme qui tend vers $2$.
Quotient vers $0$ : c'est la définition de $o$. Un quotient qui converge est borné, d'où le $O$.
L'énoncé demande toutes les relations : on dit aussi celles qui sont fausses, avec la raison.""",
    "la3": r"""Le terme dominant est $e^n$ des deux côtés ; $\frac{e^{-n}}{e^n}=e^{-2n}$.
Théorème nommé pour $\frac{\sqrt n}{e^n}$ ; les deux limites sont nulles, le quotient tend vers $\frac11$.
Quotient vers $1$ : équivalentes. Un quotient qui converge vers un nombre non nul donne $O$ dans les deux sens.
Le $o$ demanderait une limite nulle du quotient, dans un sens ou dans l'autre.""",
    "la4": r"""$5^n-1$ est non nul dès $n=1$. On met $5^n$ en facteur en haut et en bas.
On vérifie que les raisons sont entre $-1$ et $1$ : numérateur vers $0+0$, dénominateur vers $1$.
Quotient vers $0$ : $o$, et donc $O$.
L'inverse d'un quotient positif qui tend vers $0$ tend vers $+\infty$, donc n'est pas borné : on exclut les autres relations.""",
    "la5": r"""On met $n^2$ en facteur : les parenthèses tendent toutes les deux vers $-2$.
Quotient vers $1$ : équivalentes, et $O$ dans les deux sens.
Pour un $o$, il faudrait une limite nulle.""",
    "la6": r"""On divise par le plus grand, $e^{2n}$, en haut et en bas.
Théorème nommé pour les deux termes : il reste $\frac0{1-0}$.
Quotient vers $0$ : $o$ et $O$. L'inverse n'est pas borné, donc pas de relation dans l'autre sens.
On coupe la fraction en deux puissances ; les raisons sont entre $-1$ et $1$.
Même conclusion : $o$ et $O$ dans un sens, rien dans l'autre.""",
    "de1": r"""On choisit un $\varepsilon$ précis : $1$ suffit, la définition est vraie pour tous.
On écrit $u_n=(u_n-\ell)+\ell$ et on nomme l'inégalité triangulaire.
Les premiers termes ne sont pas contrôlés : on les met dans le maximum. Il existe car ils sont en nombre fini.
Avant le rang $N$ par le maximum, après par l'inégalité : tous les rangs sont couverts.
Un contre-exemple suffit, avec ses deux preuves : bornée, et divergente.
La contraposée nie les deux côtés et échange leur ordre.""",
    "de2": r"""Toutes les hypothèses, dont « à partir d'un rang ». Les deux limites sont égales.
On veut prouver une limite : la preuve commence toujours par « soit $\varepsilon > 0$ ».
De la définition on ne garde que le côté utile : par en dessous.
De même par au-dessus. Le rang peut être différent, donc un autre nom.
Le maximum des trois rangs rend tout vrai en même temps. La chaîne enferme $u_n$.
$\varepsilon$ était quelconque : c'est la définition de la limite.""",
    "de3": r"""On suppose le contraire. $\varepsilon$ est choisi plus petit que la moitié de l'écart pour que les deux zones soient séparées.
On applique la définition deux fois avec ce même $\varepsilon$, deux rangs.
Au rang maximum les deux sont vraies. On fait passer la distance par $u_n$.
On divise par un nombre strictement positif et on obtient une absurdité : l'hypothèse est fausse.""",
    "de4": r"""On écrit la définition demandée, quantificateurs dans l'ordre.
On fixe $\varepsilon$ quelconque, puis on donne un rang explicite. La partie entière plus un dépasse strictement $\frac1\varepsilon$.
On vérifie que ce rang convient : $n\geqslant N$ donne $\frac1n\leqslant\frac1N$.
La définition est vérifiée, donc on conclut.""",
    "sh1": r"""Changement d'indice pour comparer deux sommes de même forme.
On gagne $2n+1$ et $2n+2$, on perd $n+1$ : différence positive, calcul entier.
On compte les termes, on encadre chacun, on multiplie par $n$ : les deux bornes demandées.
Hypothèses, théorème nommé, et l'encadrement passe à la limite au sens large.""",
    "sh2": r"""On cherche d'abord les limites possibles : elles servent aussi à factoriser la monotonie.
Propriété écrite en entier, premier rang vérifié.
On suppose $P(n)$ pour un $n$, puis carré de nombres positifs, plus $2$, divisé par $3$.
La conclusion ferme la récurrence.
La différence a les mêmes racines que l'équation du point fixe ; le signe de chaque facteur vient de la récurrence.
Hypothèses, théorème nommé. Décroissante : la limite est sous $u_0$, ce qui servira à choisir.
Continuité, donc $\ell=f(\ell)$ ; $2$ est exclu car $2 > \frac32$.""",
    "sh3": r"""Le dénominateur ne s'annule pas : on peut diviser.
On sort $n^2$ : $\ln(ab)=\ln a+\ln b$ et $\ln(n^2)=2\ln n$.
On divise par $\ln n$ : un terme qui tend vers $0$ sur un terme qui tend vers $+\infty$ tend vers $0$.
Limite finie et non nulle : $O$ dans les deux sens, pas de $o$.
Équivalente demande exactement $1$ : ici $2$, donc non.""",
    "sh4": r"""On passe de $2n$ à $2n+2$ : deux termes de plus, le positif est le plus grand.
On passe de $2n+1$ à $2n+3$ : deux termes de plus, le négatif est le plus grand.
Un seul terme les sépare, il tend vers $0$.
Les trois conditions sont réunies : théorème des suites adjacentes.
Pairs et impairs couvrent tous les rangs et ont la même limite.""",
    "sh5": r"""On nomme la forme et la technique.
$a^2-b^2$ en haut : les $n^2$ s'annulent, $3n-n=2n$.
$\sqrt{n^2}=n$ car $n\geqslant1$ : on simplifie par $n$.
La racine est continue en $1$, il reste $\frac22$.""",
}

COPIES_VARIANTES = {
    "ag1": r"""$(u_n)$ est arithmétique de raison $r=-2$, donc $\forall n\in\mathbb N,\ u_n=u_0+nr$.
$u_{15}=7+15\times(-2)=\boxed{-23}$.""",
    "ag2": r"""$(v_n)$ est géométrique de raison $q=3$, donc $\forall n\in\mathbb N,\ v_n=v_0q^n$.
$v_5=3\times3^5=3\times243=\boxed{729}$.""",
    "ag3": r"""On utilise $\displaystyle\sum_{k=1}^{n}k=\frac{n(n+1)}2$ avec $n=50$.
$1+2+\dots+50=\dfrac{50\times51}{2}=\boxed{1275}$.""",
    "ag4": r"""$(2^k)$ est géométrique de raison $2\neq1$ ; la somme compte $8$ termes ($k=0$ à $7$).
$\displaystyle\sum_{k=0}^{7}2^k=\frac{1-2^{8}}{1-2}=2^{8}-1=\boxed{255}$.""",
    "ag5": r"""$(u_n)$ est arithmétique de raison $r$, donc $u_6=u_2+4r$.
$4r=17-5=12$, donc $r=3$.
$u_{40}=u_2+(40-2)r=5+38\times3=\boxed{119}$.""",
    "li1": r"""Pour $n\geqslant1$ : $\dfrac{2n^2-1}{4n^2+n}=\dfrac{n^2\left(2-\frac1{n^2}\right)}{n^2\left(4+\frac1n\right)}=\dfrac{2-\frac1{n^2}}{4+\frac1n}$.
$\frac1{n^2}\to0$ et $\frac1n\to0$, donc le numérateur tend vers $2$ et le dénominateur vers $4$.
Par quotient, la limite vaut $\boxed{\frac12}$.""",
    "li2": r"""Pour $n\geqslant1$ : $\dfrac{3n+2}{n^3+1}=\dfrac{n\left(3+\frac2n\right)}{n^3\left(1+\frac1{n^3}\right)}=\dfrac1{n^2}\times\dfrac{3+\frac2n}{1+\frac1{n^3}}$.
$\frac1{n^2}\to0$ et $\dfrac{3+\frac2n}{1+\frac1{n^3}}\to3$.
Par produit, la limite vaut $\boxed{0}$.""",
    "li3": r"""Pour $n\geqslant1$ : $\dfrac{n^4+1}{2n^2+3}=n^2\times\dfrac{1+\frac1{n^4}}{2+\frac3{n^2}}$.
$n^2\to+\infty$ et $\dfrac{1+\frac1{n^4}}{2+\frac3{n^2}}\to\dfrac12 > 0$.
Par produit, la limite vaut $\boxed{+\infty}$.""",
    "li4": r"""$n^3e^{-n}=\dfrac{n^3}{e^n}$.
Par croissances comparées ($\frac{n^a}{q^n}\to0$ pour $q > 1$, ici $q=e$), la limite vaut $\boxed{0}$.""",
    "li5": r"""$\dfrac{5^n-4^n}{5^n}=1-\left(\dfrac45\right)^n$.
$-1 < \frac45 < 1$, donc $\left(\frac45\right)^n\to0$.
La limite vaut $\boxed{1}$.""",
    "li6": r"""$n^3\left(\dfrac12\right)^n=\dfrac{n^3}{2^n}$.
Par croissances comparées ($\frac{n^a}{q^n}\to0$ pour $q > 1$, ici $q=2$), la limite vaut $\boxed{0}$.""",
    "li7": r"""Par croissances comparées ($\frac{(\ln n)^a}{n^b}\to0$ pour $a > 0$, $b > 0$), avec $a=2$ et $b=1$ : la limite vaut $\boxed{0}$.""",
    "li8": r"""Par croissances comparées ($\frac{q^n}{n!}\to0$ pour tout réel $q$), avec $q=10$ : la limite vaut $\boxed{0}$.""",
    "fi1": r"""Forme indéterminée $\infty-\infty$ : on multiplie par la quantité conjuguée.
$\sqrt{n+3}-\sqrt n=\dfrac{(\sqrt{n+3}-\sqrt n)(\sqrt{n+3}+\sqrt n)}{\sqrt{n+3}+\sqrt n}=\dfrac{(n+3)-n}{\sqrt{n+3}+\sqrt n}=\dfrac3{\sqrt{n+3}+\sqrt n}$.
$\sqrt{n+3}+\sqrt n\to+\infty$, donc par quotient la limite vaut $\boxed{0}$.""",
    "fi2": r"""Forme indéterminée $\infty-\infty$ : quantité conjuguée.
$\sqrt{n^2+4n}-n=\dfrac{(n^2+4n)-n^2}{\sqrt{n^2+4n}+n}=\dfrac{4n}{\sqrt{n^2+4n}+n}$.
Pour $n\geqslant1$, $\sqrt{n^2+4n}=n\sqrt{1+\frac4n}$, donc $\sqrt{n^2+4n}-n=\dfrac4{\sqrt{1+\frac4n}+1}$.
$\sqrt{1+\frac4n}\to1$ (continuité de la racine), donc la limite vaut $\dfrac4{1+1}=\boxed{2}$.""",
    "fi3": r"""Forme indéterminée $1^\infty$ : pour $n\geqslant1$, $\left(1+\frac2n\right)^n=e^{n\ln\left(1+\frac2n\right)}$.
Avec $x=\frac2n\to0$ : $n\ln\left(1+\frac2n\right)=2\times\dfrac{\ln(1+x)}{x}\to2$ (limite usuelle).
Par continuité de l'exponentielle, la limite vaut $\boxed{e^2}$.""",
    "fi4": r"""Forme indéterminée $\infty\times0$. Avec $x=\frac3n\to0$ : $n\sin\frac3n=3\times\dfrac{\sin x}{x}$.
$\dfrac{\sin x}{x}\xrightarrow[x\to0]{}1$ (limite usuelle), donc la limite vaut $\boxed{3}$.""",
    "fi5": r"""On factorise par le terme dominant $3^n$ :
$\dfrac{2\times3^n+2^n}{3^n+1}=\dfrac{3^n\left(2+\left(\frac23\right)^n\right)}{3^n\left(1+\left(\frac13\right)^n\right)}=\dfrac{2+\left(\frac23\right)^n}{1+\left(\frac13\right)^n}$.
$-1 < \frac23 < 1$ et $-1 < \frac13 < 1$, donc $\left(\frac23\right)^n\to0$ et $\left(\frac13\right)^n\to0$.
Par quotient, la limite vaut $\dfrac{2}{1}=\boxed{2}$.""",
    "ge2": r"""Pour tout $n\geqslant1$ : $-1\leqslant\sin n\leqslant1$, donc $2n-1\leqslant2n+\sin n\leqslant2n+1$.
En divisant par $n > 0$ : $2-\dfrac1n\leqslant\dfrac{2n+\sin n}n\leqslant2+\dfrac1n$.
$2-\frac1n\to2$ et $2+\frac1n\to2$.
Par le théorème des gendarmes, la limite vaut $\boxed{2}$.""",
    "rg1": r"""Point fixe : $\ell=3\ell-4\iff\ell=2$.
Posons $v_n=u_n-2$. Pour tout $n$ : $v_{n+1}=3u_n-4-2=3(u_n-2)=3v_n$.
$(v_n)$ est géométrique de raison $3$, de premier terme $v_0=4-2=2$.
Donc $v_n=2\times3^n$ et $u_n=2+2\times3^n$.
$u_4=2+2\times81=\boxed{164}$.""",
    "rg2": r"""Point fixe : $\ell=\frac\ell3+2\iff\ell=3$.
Posons $v_n=u_n-3$. Pour tout $n$ : $v_{n+1}=\frac{u_n}3+2-3=\frac13(u_n-3)=\frac13v_n$.
$(v_n)$ est géométrique de raison $\frac13$, de premier terme $v_0=-2$, donc $u_n=3-2\left(\frac13\right)^n$.
$-1 < \frac13 < 1$, donc $\left(\frac13\right)^n\to0$ et $\lim u_n=\boxed{3}$.""",
    "rg3": r"""Point fixe : $\ell=2\ell+1\iff\ell=-1$.
Posons $v_n=u_n+1$. Pour tout $n$ : $v_{n+1}=2u_n+1+1=2(u_n+1)=2v_n$.
$(v_n)$ est géométrique de raison $2$, de premier terme $v_0=2$, donc $v_n=2\times2^n=2^{n+1}$ et $u_n=2^{n+1}-1$.
$u_5=64-1=\boxed{63}$.""",
    "sh5": r"""Forme indéterminée $\infty-\infty$ : quantité conjuguée.
$\sqrt{n^2+5n}-\sqrt{n^2+n}=\dfrac{(n^2+5n)-(n^2+n)}{\sqrt{n^2+5n}+\sqrt{n^2+n}}=\dfrac{4n}{\sqrt{n^2+5n}+\sqrt{n^2+n}}$.
Pour $n\geqslant1$, en factorisant par $n$ : $=\dfrac{4}{\sqrt{1+\frac5n}+\sqrt{1+\frac1n}}$.
Les deux racines tendent vers $1$, donc la limite vaut $\dfrac4{1+1}=\boxed{2}$.""",
}
# number-specific explanations of the base that do not fit the variant
POURQUOI_VARIANTES = {
    "ag1": r"""On nomme la nature et la raison avant la formule : c'est elles qui donnent le droit d'écrire $u_n=u_0+nr$. Le premier terme est $u_0$, donc on ajoute $r$ exactement $n$ fois.
On remplace dans la formule avant de calculer, avec des parenthèses autour de $-2$ : $7-30=-23$.""",
    "ag2": r"""Géométrique : on multiplie par $q$ à chaque rang. En partant de $v_0$, on a multiplié $n$ fois, d'où l'exposant $n$.
La puissance se calcule avant le produit : $3^5=243$.""",
    "ag3": r"""La formule est citée avec ses bornes : elle commence à $k=1$ et finit à $n$. Ici le dernier terme est $50$, donc $n=50$.
On remplace $n$ par $50$ aux deux endroits, puis on encadre.""",
    "ag4": r"""La raison différente de $1$ autorise la formule. De $0$ à $7$ il y a $7-0+1=8$ termes : c'est l'exposant.
L'exposant est $8$ et pas $7$. Le dénominateur vaut $-1$ : on change les deux signes, puis on encadre.""",
    "ag5": r"""On ne connaît pas $u_0$ : on part de $u_2$. Entre le rang $2$ et le rang $6$, on ajoute $r$ quatre fois.
Une seule inconnue reste, on isole $r$ en montrant la soustraction.
Même formule depuis $u_2$ : il reste $40-2=38$ pas. Inutile de chercher $u_0$.""",
    "li1": r"""Forme $\frac\infty\infty$ : on met le terme dominant $n^2$ en facteur en haut et en bas, puis on simplifie. $n\geqslant1$ autorise à diviser.
Chaque morceau a maintenant une limite connue.
Le dénominateur tend vers $4\neq0$ : la limite du quotient est le quotient des limites, $\frac24$.""",
    "li2": r"""Le plus grand exposant est $n$ en haut et $n^3$ en bas : on factorise chacun, il reste $\frac1{n^2}$ devant.
On donne la limite des deux facteurs séparément : $\frac{3+0}{1+0}=3$.
Produit de deux limites finies : $0\times3=0$, aucune indétermination.""",
    "li3": r"""$n^4$ en haut, $n^2$ en bas : il reste un facteur $n^2$.
Le second facteur tend vers $\frac12$ : préciser qu'il est strictement positif donne le signe de l'infini.
Infini fois limite positive : $+\infty$, ce n'est pas une forme indéterminée.""",
    "li5": r"""On coupe la fraction en deux : $\frac{5^n}{5^n}=1$ et $\frac{4^n}{5^n}=\left(\frac45\right)^n$.
La condition $-1 < q < 1$ est ce qui prouve la limite nulle : on l'écrit.
Différence de limites : $1-0$.""",
    "li6": r"""Multiplier par $\left(\frac12\right)^n$, c'est diviser par $2^n$ : on obtient une exponentielle de base plus grande que $1$ en bas.
Théorème nommé, base vérifiée : $2 > 1$.""",
    "li7": r"""Le théorème est nommé et les deux exposants, $2$ et $1$, sont positifs : toutes les conditions sont là.""",
    "li8": r"""Le théorème est nommé avec sa condition : la factorielle l'emporte sur toute puissance $q^n$, même pour $q=10$.""",
    "fi2": r"""On nomme la forme et la technique.
En haut, $a^2-b^2$ : les $n^2$ s'annulent, il reste $4n$.
$\sqrt{n^2}=n$ car $n$ est positif. On simplifie par $n$ en haut et en bas.
La racine est continue en $1$ : on a le droit de passer à la limite dedans. Il reste $\frac4{1+1}$.""",
    "fi3": r"""$n$ est à la fois en base et en exposant : on passe toujours par $a^n=e^{n\ln a}$.
Avec $x=\frac2n$, $n=\frac2x$ : on reconnaît $\frac{\ln(1+x)}x$ multiplié par $2$, et $x\to0$ est vérifié.
L'exposant tend vers $2$ et l'exponentielle est continue : $e^2$.""",
    "fi4": r"""On nomme la forme. Avec $x=\frac3n$, $n=\frac3x$ : le produit devient trois fois le quotient du cours.
$x\to0$ a été dit : la limite usuelle s'applique et on la cite.""",
    "ge2": r"""$\sin n$ est entre $-1$ et $1$ ; on ajoute $2n$ partout.
On divise par $n$, positif : le sens est conservé.
Même limite $2$ des deux côtés.
Théorème nommé, résultat encadré.""",
    "rg1": r"""Le point fixe est le nombre à soustraire pour obtenir une suite géométrique.
On part de $v_{n+1}$ et on arrive à $3v_n$ : c'est la preuve. $-4-2=-6=3\times(-2)$.
La raison vient du calcul, le premier terme de $u_0-2$.
Terme général, puis on rajoute $2$. $2\times3^n$ ne se simplifie pas en $6^n$.
On remplace $n$ par $4$ : $3^4=81$.""",
    "rg2": r"""Point fixe : l'équation est écrite et résolue.
On factorise par $\frac13$ pour reconnaître $v_n$.
Raison, premier terme $1-3=-2$, terme général, puis retour à $u_n$.
Condition sur la raison écrite avant la limite.""",
    "rg3": r"""$\ell-2\ell=1$, donc $\ell=-1$.
Soustraire $-1$, c'est ajouter $1$. On factorise par $2$.
Raison $2$, premier terme $1+1=2$, puis on retire $1$.
$2^6=64$.""",
    "sh5": r"""On nomme la forme et la technique.
$a^2-b^2$ en haut : les $n^2$ s'annulent, $5n-n=4n$.
$\sqrt{n^2}=n$ car $n\geqslant1$ : on simplifie par $n$.
La racine est continue en $1$, il reste $\frac42$.""",
}
