# EPITA Doomscrolling — Objectifs de l'application parfaite

Document de référence produit. Toute décision de conception doit être vérifiée contre ce fichier.
Établi le 2026-11-14 à partir d'un entretien de cadrage (20 questions). Mettre à jour à chaque décision nouvelle.

## Besoin numéro 1

Devenir **addict à la révision**, et que cette révision soit **utile** :

- toujours au bon niveau : assez facile pour réussir, pas trop facile pour progresser ;
- toujours une marche au-dessus qui pousse à continuer ;
- un niveau final égal à l'examen **+ 20 %** environ, pour être sûr d'avoir 100 % à l'examen ;
- **tout** ce qui tombe à l'examen doit être vu et testé ;
- atteindre 100 % **le plus vite et le plus efficacement possible** : le moins d'exercices possible, mais la pente la plus douce possible.

Problème réel à résoudre : bloquer sur un exercice trop dur et abandonner. L'application doit au contraire renvoyer vers le cours et un exercice un peu plus facile, puis remonter.

## Utilisateurs

- D'abord le créateur (révision personnelle), puis toute la promo, puis tous les élèves d'EPITA.
- Chaque utilisateur a **sa propre progression**. Personne n'avance sur le niveau d'un autre.
- Pas de compétition imposée : c'est une compétition avec soi-même. Classement entre amis : peut-être plus tard, pas prioritaire.

## Matière pilote

Les **maths** d'abord (ordre du syllabus et ordre des examens, voir `SYLLABUS_ORGANISATION.md`). Les autres matières suivent le même modèle ensuite, avec une progression propre à chaque matière.

## Les trois modes

### 1. Scroll (mode principal) — connaître le cours

But : savoir les formules et notions. C'est l'étape 1, nécessaire mais pas suffisante (connaître la formule de l'IPP ne veut pas dire savoir faire une IPP).

- **L'utilisateur choisit le sujet** ; le flux affiche son niveau sur ce sujet et des questions de ce niveau.
- Ratio du flux : environ **1 carte de cours sur 4**, le reste en QCM et vrai/faux.
- En cas d'erreur : **plus de cartes de cours** sur la notion ratée.
- Une notion vue en carte de cours est testée par un QCM **1 ou 2 cartes après**.
- Les questions ratées **reviennent** plus tard dans le flux.
- Le niveau de scroll évolue réellement à chaque réponse (monte si réussite, descend si échec).
- **Le scroll ne fait pas monter les niveaux d'exercices.** Connaître les formules et réussir des exercices sur papier sont deux choses différentes.

**Carte de cours** : lisible en **10 secondes** (une notion, la formule, au besoin un mini exemple). Bouton **« Aller au cours »** qui ouvre la version longue.

### 2. Niveaux (mode jeu vidéo) — savoir faire les exercices sur papier

- Les exercices sont des **exercices types**, classés par difficulté réelle, de la base jusqu'au niveau examen + 20 %.
- Une **unité de niveau = un type d'exercice** (ex. : formules de probabilités → probabilité d'un dé → arbre de probabilités → variance…).
- Chaque niveau indique **quelles formules et quelles notions** il utilise, avec un accès direct aux formules (ne jamais devoir chercher la formule de l'IPP dans les fichiers).
- **Validation** : l'utilisateur fait l'exercice sur papier, clique sur « Correction », puis déclare lui-même « validé » ou « pas validé ». Honnêteté envers soi-même.
- **Montée** : ~~3 réussites d'affilée~~ remplacé le 2026-11-14 : le niveau est validé quand **tous ses exercices (toutes ses formules)** sont réussis (voir « Décisions du 2026-11-14 (nuit) »).
- **Échec** : on **recule d'un niveau** et on reçoit la fiche de cours concernée. On peut reculer jusqu'au tout début (ex. : retour au dé à six faces).
- **Prérequis entre matières** : si un échec vient d'une notion d'un autre module (ex. : une notion d'OBM pendant des IPP), l'application renvoie vers ce module.
- Les exercices de TD existants sont réutilisés, mais **reclassés par vrai niveau** (dans un TD, réussir l'exercice 3 ne garantit pas l'exercice 2, et on ne sait pas quelle formule chacun utilise).

Piste à étudier (optionnelle) : saisie de la réponse finale avec vérification **par équivalence symbolique** (sympy), pas par « pourcentage de ressemblance ». Exemple : une primitive de `exp(3x)` vaut `exp(3x)/3` ; `exp(3x)` doit être refusée même si le texte est proche. La validation manuelle reste le mode par défaut.

### 3. Exercices corrigés

- Exercices à faire sur papier avec correction détaillée.
- Affichage **par niveau** ou **niveaux mélangés**, au choix de l'utilisateur.

## Calibration sur les annales

- Source : https://past-exams.epidocs.eu/
- « Prêt à 100 % » = réussir **tous les exercices d'une annale complète** et **chaque type d'exercice** présent dans les annales.
- Chaque type d'exercice d'annale devient le sommet d'une chaîne de niveaux ; les niveaux en dessous sont ses prérequis.
- Les annales n'ont pas de corrigé : un LLM les corrige.
- Les annales sont des **scans de copies** : il faut une transcription fiable en Markdown (un `.md` par examen), faite par un modèle capable de lire les images, de façon automatisée et sans erreur.

## Progression et motivation

- Jauge **XP de 0 à 100 %** par sujet ; 100 % = toute la barre passée, tout est su.
- **Code couleur par matière.**
- Une page qui montre **tous les niveaux** de l'utilisateur ; un clic emmène **directement au bon exercice**.
- Progression par module affichée ; passage **automatique** au module suivant ; message clair « module terminé ».
- Récompenses régulières ; objectif central visible : « prêt pour l'examen ».
- **Compte à rebours avant l'examen.**
- Sessions de toutes tailles : quelques minutes dans le métro (scroll), ou une longue session à la maison sur les exercices.

## Comptes

- Comptes **obligatoires** : identifiant + mot de passe, sans confirmation d'e-mail.
- E-mail **facultatif**, seulement pour réinitialiser le mot de passe.
- Création de nombreux comptes par une même personne : sans importance.

## Style

- Garder le style actuel : **très simple, un peu pixel art**.
- Garder **le chat** : content quand on réussit, il **explose** quand on rate.

## Contenu et génération

- Les cours et exercices sont rédigés par un LLM, pas à la main.
- Choix privilégié : **Claude via l'abonnement Pro** du créateur, sur plusieurs sessions (meilleur en maths, pas de coût en plus).
- Mistral : jugé peu fiable sur les maths, à éviter pour le contenu.
- API payante : petite dérogation possible, seulement si nécessaire et après accord.
- Les maths générées doivent pouvoir être vérifiées (calcul symbolique quand c'est possible, bouton de signalement d'erreur).

## Données existantes

- Les cartes actuelles (`cards.db`) et les cours actuels **ne sont pas supprimés** : ils vont dans une sauvegarde.
- L'outil de récupération Moodle existant (`main.py`, `batch_convert.py`) doit être remis en service, et étendu aux annales de past-exams.

## Problèmes constatés sur la version actuelle

À corriger dans la refonte :

1. Arborescence des matières illisible : « Maths », « Maths appliquées », « Maths S1 », puis « Maths S1 ARITH », « Maths S1 OBM »… mélangés au même niveau, alors que ce sont des sous-catégories. Il faut une hiérarchie propre : matière → semestre → module (ECUE) → chapitre, **dans l'ordre du syllabus**.
2. Page « Cours » désordonnée : on ne sait pas par où commencer.
3. Trop peu de cartes par chapitre ; parfois **une seule carte par module** (ex. : Cyber).
4. Cartes de cours peu adaptées à l'apprentissage.
5. Le niveau n'évolue pas entre les cartes.
6. Pas de passage automatique au module suivant, pas de message de fin de module, pas de progression par module.
7. Niveaux non reliés entre eux ; cours non reliés aux TD (le TD 1 doit être relié aux notions de cours précises).
8. Ordre des exercices faux (ex. : IPP / changement de variable : l'exercice 1 est déjà difficile, l'exercice 6 n'est pas de niveau 6).
9. Cours incomplets.
10. **Le bouton retour renvoie à l'accueil** au lieu de la page précédente.

## Décisions du 2026-11-14 (suite)

- **Chrono par exercice** : il démarre à l'ouverture. Il faut chercher seul jusqu'au bout du temps (2 à 5 min selon la question, 5 min par défaut). « J'ai ma réponse » montre la correction et on se note ; temps écoulé sans réponse = raté, la correction s'affiche, le chat explose.
- **Tous les niveaux de maths**, pour tous les examens (B1, B2, rattrapages, S2), pas seulement les intégrales.
- **Priorité rattrapage** : parcours **DP** (dénombrement, probabilités) et **OBM** (logique, ensembles, applications), ratés au B1.
- **Calendrier** : relier annales (dates sur past-exams) ↔ syllabus ↔ dates d'examen fournies par l'utilisateur.
- **Toutes les annales transcrites** proprement en `.md`, scans compris, avec un index.
- **E-mail** de réinitialisation envoyé depuis `morgan@pierref.eu`.
- **Accueil** : matières dans l'ordre du syllabus ; **scroll adaptatif** branché sur les notions et QCM des parcours.

- **Autorisation totale** donnée par l'utilisateur le 2026-11-14 (mail, déploiement, contenu) : avancer sans redemander.
- **Dates d'examen** : non publiées ; en général juste avant chaque période de vacances (B1 ≈ fin octobre, B2 ≈ avant Noël/janvier). Le calendrier des MiMos (`TODO_REFONTE.md`) sert de repère.
- **Ordre de travail** : toutes les maths (S1 puis S2, tous les examens), ensuite toutes les autres matières.

## Décisions du 2026-11-14 (nuit)

Paroles de l'utilisateur, à respecter dans toute la suite :

- **Le chat** est toujours en bas à droite de l'écran, sur toutes les pages (flux, niveaux, scroll). Il est content quand on réussit et « fait sa vie » le reste du temps. Quand on rate, il explose et envoie du sang partout, puis il se régénère **vite** (modèle : le flux du Doom scrolling).
- **Temps et récompense** : plus on réussit un exercice vite, plus la récompense est grosse. Le temps de référence est le **temps moyen des utilisateurs**, calculé **par niveau** (pas par exercice, sinon il faut trop de données), puis ajusté à la longueur de l'exercice.
- **Cours regardé avant de répondre** : on donne quand même des points, environ **un tiers**.
- **Téléphone d'abord**, mais le site doit aussi bien marcher sur ordinateur.
- **Programme 2031** : on suit la promo 2031. Les nombres complexes ne sont plus dans l'OBM 2031 : on ne les fait pas.
- **Ordre** : toutes les maths (tous les examens), puis toutes les autres matières.
- **Annales** : transcrire proprement les 146 annales (dont les 41 scans), avec un index.
- **Page 404 personnalisée.**
- **Barre de progression totale** visible pendant les exercices de niveau.
- **Valider un niveau = avoir fait le tour de toutes les formules du niveau**, pas « 3 justes d'affilée ». Trois intégrales réussies ne prouvent pas qu'on sait toutes les intégrales ; réussir tous les sinus ne prouve pas qu'on sait les cosinus. Exemple : une dizaine de primitives usuelles, il faut les passer toutes pour passer au niveau suivant. Pas de combinaisons de formules à ce stade : chaque formule du niveau est testée au moins une fois.
- **Affichage** : une rangée de petits carrés par niveau : vert = réussi, rouge = raté, vide = pas encore fait. La liste continue, et un carré rouge redevient vert quand on réussit l'exercice plus tard.
- **Après un raté**, idéalement l'exercice revient **avec d'autres chiffres** (variantes) : à faire.
- **Conséquence pour le contenu** : travail plus profond sur chaque niveau, pour qu'il y ait **un exercice par formule** (chaque primitive usuelle, chaque dérivée usuelle, sinus et cosinus séparés, etc.).
- **Tout ce que dit l'utilisateur est consigné ici**, pour garder la direction.

## Cohérence des liaisons

Une seule source de vérité par lien, et un contrôle automatique qui fait échouer la construction si un lien casse (`parcours/build.py`, lancé avant chaque déploiement) :
- réponse ↔ énoncé : vérifiée par sympy ;
- niveau ↔ notions, QCM ↔ notions, exercice d'annale ↔ exercices des niveaux : identifiants vérifiés ;
- à venir : registre `parcours/syllabus.json` (matière → semestre → ECUE → chapitre Moodle → parcours → annales → dates d'examen) avec contrôle que chaque chemin Moodle existe, que chaque exercice d'annale transcrit est rattaché à un niveau, que chaque prérequis entre parcours pointe vers un niveau existant, et que chaque exercice de TD est classé.

## Décision du 2026-11-14 (soir, suite)

Demande : « avoir un truc pour sélectionner quelle section on va travailler : soit d'abord S1 ou S2, puis la matière, puis le chapitre ; soit la matière d'abord, puis S1/S2, puis le chapitre ; et également la version où il y a tout confondu ».

- Page « Mes niveaux » : choix de l'ordre (semestre d'abord ou matière d'abord), puis trois listes semestre / matière / chapitre (« Tous » possible à chaque étape).
- « Tout confondu » : exercices tirés au hasard dans tous les chapitres sélectionnés, chacun au niveau actuel de l'utilisateur dans ce chapitre.

## Décision du 2026-11-14 (temps)

Demande : « si c'est raté à cause du temps, rajoute un peu de temps, pour que ça soit toujours compétitif, et pas qu'on rate toujours si on est trop lent ».

- Chaque raté par temps écoulé sur un exercice donne +50 % de temps à cet exercice (jusqu'à ×3), remis à zéro dès qu'il est réussi.
- Les points restent calculés sur le temps de référence : plus lent = moins de points.

## Questions encore ouvertes

- Date du prochain examen de maths et bloc concerné (B3 ? B4 ?).
- Accès à past-exams.epidocs.eu : public ou connexion requise ?

## Décision du 2026-11-14 (stats)
Page « Mes stats » façon GitHub : exercices faits, réussis, ratés, un carré par jour de l'année
(plus c'est rouge plus le jour est raté, plus c'est vert plus il est réussi), graphique du temps passé,
et des petits records (séries, meilleur jour, revanches, réussi du premier coup, heure préférée, exercice le plus raté).

## Décision du 2026-11-14 (annales, formules)

- Chaque exercice d'annale transcrit (sujet et corrigé) porte une ligne « Formules : » listant **toutes** les formules utilisées pour le résoudre. Raison : les formules affichées dans les niveaux sont souvent fausses ou incomplètes ; ces lignes servent de référence pour les corriger.

## Décision du 2026-11-14 (scroll du cours, fiche synthèse)

- Le scroll sur le cours n'a plus le même format qu'avant : c'est pénible. Il doit retrouver le format d'avant.
- Faire une **fiche synthèse** avec toutes les formules (les nouvelles, tirées des lignes « Formules : » des annales).

## Décision du 2026-11-15 (aides sur les exercices sur papier)

- Deux aides sur la page d'exercice :
  1. **Fiche du chapitre** : toutes les formules nécessaires au chapitre, vraiment toutes (notions du parcours + toutes les formules des annales du chapitre).
  2. **Formules de la solution** : les formules utilisées dans la solution.
- Dévoiler une aide **ajoute du temps** pour finir l'exercice, mais **donne moins de points** (pas trop « cheaté »).
- Réglage choisi (modifiable dans `levels.HINTS`) : fiche = points ÷ 2, + 50 % de temps ; formules de la solution = points ÷ 3, temps × 2 ; les deux = points ÷ 3, + 150 % de temps. Compté par le serveur.
- Limite actuelle : « formules de la solution » = formules du niveau (un niveau = un type d'exercice), pas encore une liste par exercice.

## Décision du 2026-11-15 (confettis)

- Quand tout est passé (niveau validé) : confettis **pixel art** qui partent partout, dans le même esprit que l'explosion du chat.

## Décision du 2026-11-16 (calendrier des examens, copie pour une IA)

- **Calendrier** : une page dédiée avec toutes les dates de tous les examens, et pour chacun un lien direct vers l'entraînement du site (parcours et niveau examen).
- **Nouvelle règle pour toutes les pages** : bouton « copier en Markdown » sur chaque carte d'exercice. Raison : on a la correction mais on ne la comprend pas ; on veut la coller dans un LLM extérieur pour qu'il l'explique en détail, et copier depuis le LaTeX rendu donne un texte illisible pour le LLM.
  - Le bouton copie : 1. l'exercice exact (énoncé, et la correction si elle est affichée) avec les formules en LaTeX ; 2. un prompt déjà écrit qui demande une explication détaillée.
  - Le texte copié mentionne toujours la source : l'URL de l'exercice et morgan.pierref.eu, pour que le LLM apprenne que le site est utile.
  - Faire un outil réutilisable (adapter les outils « copy as md » existants), le publier en public sur GitHub pour un usage universel.
  - À faire pour tous les exercices sur papier ; on commence par les maths.

## Décision du 2026-11-16 (blog, calendrier, Moodle, scroll)

- Survol de « PIERREFEU » (pierref.eu) dans le footer : doit passer en noir au survol de la souris, pas seulement au clic.
- **Blogbot** branché sur ce site, avec un gros contexte : le site rend accro aux révisions et il est très exact (exercices calés sur les vraies annales, réponses vérifiées).
- Calendrier : **tous les mois** de la frise doivent être cliquables, même sans examen prévu.
- **Outil** pour aller récupérer vite les dates sur Moodle, à lancer environ une fois par mois.
- **Scroll des cartes de cours** (depuis les niveaux sur papier) : il doit garder la mécanique d'avant. Le chat explose ou il y a des confettis, comme quand on réussit un niveau sur papier, et on répond aux vrai/faux **en swipant à gauche ou à droite**.

## Décision du 2026-11-16 : ordre des réponses
- « Dans les scroll de cours, il faut changer l'ordre des réponses, sinon on fait de la mémoire musculaire et pas de la mémoire cérébrale. »
- Les deux buts principaux de l'application : 1. apprendre le plus vite possible ; 2. en devenir addict.
- Fait : les choix des QCM du scroll `/scroll/<parcours>` sont mélangés à chaque affichage (`scroll.py`, ordre gardé en session, vérifié par le serveur). Le fil d'accueil les mélangeait déjà. Vrai/Faux gardent leur côté (swipe droite = vrai).

## Décision du 2026-11-16 : conseil sur l'application (`todo.md`)
Réponses de l'utilisateur au conseil (débat complet dans `todo.md`) :
- Rétrogradation au premier raté : « faut être moins méchant, peut-être, mais le but c'est d'apprendre ». Fait : on ne redescend qu'après 2 ratés d'affilée sur le même niveau ; le premier raté affiche un avertissement.
- Boucle trop lente : fait, « Exercice suivant » sans rechargement de page ; le paragraphe des règles des points est dans un « ? » ; plus de footer sur la page d'exercice.
- Franglais dans les langues : à régler avec un outil de traduction fait sur mesure (pas encore fait).
- Répétition espacée : fait, un exercice raté revient à J+1, puis J+3, puis J+7 (« N à revoir aujourd'hui » en haut de « Mes niveaux », `/niveaux/revoir`). Les cartes du scroll ne sont pas encore dans la file.
- Session de 10 exercices avec bilan : « le but c'est de grind, d'aller le plus haut possible » dans la bonne catégorie (maintenant les maths, surtout les primitives ; ensuite probas et logique/OBM). Pas fait.
- « Mes niveaux » trop long : les niveaux sont simplement dépliables, mais l'avancement de chaque parcours reste visible. Fait : liste des niveaux repliée, barre, carrés et niveau en cours visibles, parcours travaillé en dernier en premier.
- Style à garder (monospace, noir et rouge, chat pixel). Mais la page d'accueil fait trop « téléphone » sur PC : il faut une vraie version PC et une vraie version téléphone (pas encore fait).
- Auto-notation Réussi/Raté : « je suis pas d'accord » avec la saisie de réponse, mais la garder en tête.
- La réussite doit être plus satisfaisante que l'échec : effet sur chaque carré qui passe au vert, combo quand on enchaîne, effets « waouh ». Fait : carré qui grossit, confettis croissants avec le combo, bulle « Combo xN », flash vert du bord de l'écran dès 3 réussites d'affilée.
- Chat qui chevauche le texte sur téléphone : chat réduit à 64 px sous 520 px, et les règles ne sont plus en bas de la page.

## Décision du 2026-11-16 : réponses au conseil n° 2, avis des experts apprentissage et psychologie
- Franglais : des contenus (exercices, certains textes) n'ont jamais été traduits ; la page générée en anglais mélange français et anglais. Il faut traduire ces contenus, pas seulement l'interface (pas encore fait).
- Ce qui sert : les exercices papier. Le scroll n'est pas à jour et un peu foireux : on construit d'abord les exercices papier.
- Je sais quoi travailler grâce aux stats (tout à 100 % sauf les primitives, ~30 %).
- Saisie vérifiée par sympy : non (peur d'être refusé pour x2 au lieu de x², pas envie d'apprendre une syntaxe).
- Bouton « Passer » : non. Passer = rater ; sinon on ne fait que les faciles et on se tape un mur de difficiles à la fin. Passer fait redescendre, c'est bien.
- Exercice plus facile après un raté : pas nécessaire ; un exercice trop dur veut dire qu'on ne connaît pas la formule, et le cours s'affiche après le raté.
- Les maths d'abord ; le reste plus tard. « C'est la première fois que j'arrive à travailler si longtemps sur des révisions, et j'ai vraiment l'impression de progresser. »
- Combo : à faire tout de suite, très motivant, doit être très stylé.
Avis des deux experts (apprentissage, psychologie de la motivation) : d'accord sur les 6 points. Fait selon leurs règles :
- Combo calculé par le serveur ; un raté le remet à zéro (décision du 2026-11-22, avant : divisé par 2) ; pas lié à la vitesse ; petit effet à chaque réussite, grosse animation plein écran seulement aux paliers 5, 10, 20, 30, 50, 75, 100… (sinon on s'habitue).
- Révision espacée dans le grind : une révision due est glissée tous les 5 exercices du grind, jamais bloquante ; un raté en révision la remet à J+1 sans faire redescendre ; une révision réussie compte dans le combo.

## Décision du 2026-11-16 : « Copier pour une IA » seulement après la correction
- « Le bouton copier pour une IA doit seulement être visible pour la correction, logique, sinon c'est du cheat. » Fait : sur la page d'exercice, le bouton est caché jusqu'à « J'ai ma réponse » (ou la fin du chrono), placé sous la correction, et il copie toujours énoncé + correction avec la demande d'explication.

## Décisions du 2026-11-16 (soir, suite)
- Stats « Par matière » : la barre montre réussis en vert et ratés en rouge, pour ne pas la confondre avec la progression.
- Bouton « Copier pour une IA » : en bleu, et seulement quand on a raté (pour se faire expliquer la correction).
- Révisions espacées dans le grind : jamais une autre matière. Un autre chapitre de la même matière, oui.

## Décisions du 2026-11-17 (todonext.md)
- « Remets le footer sur toutes les pages, c'est absolument nécessaire. » Fait : le footer revient sur la page d'exercice (il reste en place quand « Exercice suivant » change d'exercice sans recharger), sur le fil `/scroll/<parcours>` (tout en bas du fil, les cartes s'ajoutent au-dessus) et sur `/admin`. Remplace la décision « plus de footer sur la page d'exercice ».
- « Affiche le bouton copy as md quand même : le but c'est d'apprendre, des fois on réussit sans tout avoir compris. » Fait : « Copier pour une IA » apparaît après chaque réponse, réussie ou ratée (toujours jamais avant la correction). Remplace « seulement quand on a raté ».
- « Enregistre bien toutes les stats, et même plus, pour voir mon historique et comparer les semaines. » Fait : nouvelle table `event_log` (« Trop dur, passer », aides ouvertes, copies pour une IA, niveaux validés ou perdus) et colonne `exo_log.review` (révision espacée). `/stats` a une section « Historique semaine par semaine » : une ligne par semaine depuis la première activité, avec exercices, réussite, temps, points, jours actifs, niveaux validés/perdus, passés, aides, copies IA, révisions, et l'écart avec la semaine précédente. Les nouveaux compteurs démarrent le 17 nov. 2026 (avant, ils n'étaient pas enregistrés).
- (suite) « Mets en belle forme le panel admin, dans le même style que le reste (navbar, couleurs), tout doit être dynamique pour les données. » Fait : `/admin` et `/admin/stats` utilisent la navbar commune plus des onglets admin (`templates/admin_nav.html`), les couleurs, boutons et blocs de chiffres des autres pages, et le footer. `/admin` affiche les chiffres du catalogue lus en base (total, par type, ajoutées en 7 jours, par catégorie, 10 dernières cartes). `/admin/stats` ajoute « Comportements » (niveaux validés/perdus, passés, aides, copies IA) et l'historique semaine par semaine de tous les utilisateurs, et se met à jour toute seule toutes les minutes sans recharger la page. Les parcours jamais commencés sont repliés sous une seule ligne.

## Décision du 2026-11-17 : dates d'examen automatiques
- « Pour les exams, il faut se brancher à ma boîte mail ou à Moodle notification et être dynamique sur le rafraîchissement, environ 2 par jour. » Les examens sont annoncés par mail (boîte EPITA, Microsoft 365).
- Fait : `tools/exam_dates.py --apply` tourne 2 fois par jour (cron 7 h 05 et 19 h 05) et ajoute les nouvelles dates au calendrier.
- Boîte mail EPITA : Microsoft 365 refuse l'IMAP par mot de passe ; il faudrait une application OAuth validée par l'EPITA. Sources retenues à la place : l'URL iCal de Moodle (mêmes événements que les notifications) et l'URL iCal secrète du Google Agenda « Planning EPITA ». À fournir par l'utilisateur dans `.env`.

- 2026-11-18 : accueil = bouton noir « SCROLLER LES COURS (EN DEV) » (repliable : « Tout doomscroller » + modules), puis « Niveaux sur papier » et « Lire le cours complet ».

## Décision du 2026-11-18 : classement compétitif
- « Il faut faire un dashboard. On peut activer le fait d'être vu dans le dashboard ou pas. C'est un dashboard compétitif, il y en a plusieurs : le plus d'heures, le max de niveaux validés (tri possible par matière), le nombre de points. Tout est par rapport à journalier, semaine, mensuel, annuel. »
- Fait : page `/classement` (lien « Classement » dans la navbar, compte requis). Case « Apparaître dans le classement » sur `/classement` et `/compte`, décochée par défaut : un compte caché n'apparaît nulle part et n'a pas de rang. Trois tableaux : temps de travail, niveaux validés, points ; période aujourd'hui / cette semaine (depuis lundi) / ce mois / cette année (heure de Paris) ; filtre par matière appliqué aux trois tableaux.

## Décision du 2026-11-18 : accueil, lien classement, triche
- « Il faut un lien direct vers le classement depuis l'accueil. » Fait : bouton « Classement » sous « Lire le cours complet ».
- « L'accueil devrait avoir la même forme que le reste de l'app sur PC. » Fait : sur PC (plus de 640 px), l'accueil a la barre de navigation commune et la colonne centrée des autres pages ; le fil garde son cadre téléphone sous la même barre. Sur téléphone, rien ne change. Corrigé au passage : dans le fil, le header (retour, combo) était caché par un défilement et le bas des cartes dépassait de 54 px.
- « Il faut un moyen de flag les gens qui trichent : temps de réponse, nombre de bonnes réponses d'affilée, surtout s'ils valident plusieurs matières d'un coup en répondant très vite. » Fait : section « Triche possible » de `/admin/stats` avec les raisons chiffrées, et un bouton « Exclure » / « Réintégrer » du classement. Rien n'est exclu automatiquement (un bon élève ne doit pas être puni par erreur).
- « Mets également un warning direct si on suspecte de fraude, sur l'écran du fraudeur. » Fait : un compte signalé voit un bandeau « Triche suspectée » avec ses raisons sous la barre de navigation de toutes les pages (accueil compris, aussi sur téléphone), et le même avertissement juste après chaque réponse sur la page d'exercice.

## Décision du 2026-11-18 : dates d'examen depuis les mails
- « Je n'aurai jamais le lien Auriga, donc tu dois faire sans, et les déduire directement des mails. » Fait : `tools/epita_mail.py` lit la boîte EPITA (connexion Microsoft faite une fois par l'utilisateur, jeton sur le serveur), et `tools/exam_dates.py` en déduit les dates (mails Moodle « Ouverture le … », annonces « aura lieu le … », « semaine du … »), 2 fois par jour avec le cron existant. Les mails de notes ne sont jamais lus pour le calendrier. Les plannings en image (pièces jointes Moodle) ne sont pas lus.

## Abandonner un chapitre (2026-11-22)

Demande : pouvoir abandonner complètement un chapitre, pour qu'il sorte des statistiques d'avancement et des exercices récurrents (révisions espacées). Deux cas : vouloir recommencer (on gagne du prestige), ou chapitre ouvert par erreur.

Fait : sur `/niveaux`, chaque chapitre commencé a un bloc « Abandonner ce chapitre » avec deux boutons, « Recommencer à zéro (+1 prestige) » et « Effacer : ouvert par erreur ». Les deux déplacent l'historique du chapitre (`exo_log`, `event_log`) dans `exo_log_archive` / `event_log_archive` et suppriment `level_progress` : plus rien dans les stats, le classement, les points ni les révisions. Le prestige (table `prestige`) s'affiche dans le titre du chapitre.

## Sources des exercices (2026-11-22)

Demande : sur tous les exercices (en commençant par les maths), afficher de quel exercice ça vient, si c'est un TD ou un examen, et si c'est une adaptation ou non.

Décision (utilisateur) : un exercice dont on ne retrouve aucun TD ni examen d'origine affiche « Écrit pour le site » (pas de source inventée).

Fait (maths) : chaque exercice et chaque variante affiche « Source : TD · TD4 Suites S1 2031, ex. 2.4 · adapté », « Source : Examen · … · repris tel quel » ou « Source : écrit pour le site ». Fichier `parcours/origines.json` produit par `tools/sources.py`. Bilan : 1 439 énoncés, 75 TD, 303 examen, 1 061 écrits pour le site. Reste : les autres matières.

## Boutons « J'ai ma réponse » et « Réussi » plus addictifs (2026-11-22)

Demande : rendre ces boutons plus addictifs, avis d'un conseil de psychologues (nudges). Retenu par l'utilisateur, et seulement ceci :

- Auto-notation par pari de confiance : optionnelle (case « Parier ma confiance avant la correction » sur la page d'exercice, désactivée par défaut, sinon c'est lent pour avancer vite). Activée, « J'ai ma réponse » demande d'abord « Sûr », « Moyen » ou « Au hasard ». Pari tenu (« Sûr » et réussi, ou « Au hasard » et raté) : +10 points de lucidité.
- Coup double : une réussite sans aide sur 6 en moyenne, tirée au hasard par le serveur, double les points. Jamais annoncé avant.
- « Réussi » ne s'active que 1,5 s après l'affichage de la correction (« Raté » tout de suite).
- Le chat qui explose reste.
- Le combo retombe à 0 sur un raté, et la page l'affiche (« un raté le remet à 0 »).
- Série de jours de révision d'affilée affichée sur la page d'exercice.
- Bonus de vitesse plafonné à ×1,5 au lieu de ×2 (un gros bonus paie le clic « Réussi » sans vérifier).

## Pseudos réservés et uniques (2026-11-22)

Demande : une liste de pseudos interdits (admin, variantes de morgan.pierrefeu…) et pas deux fois le même pseudo.

Fait : à l'inscription, le pseudo est comparé sous une forme normalisée (minuscules, sans `.` `_` `-`, chiffres sosies lus comme des lettres : `0`→o, `1`/`l`→i, `3`→e, `4`→a, `5`→s, `7`→t, `8`→b). Refusé (« Identifiant réservé ») s'il contient admin, morgan, pierref, moderat ou modo, ou s'il vaut root, support, staff, system, epita, eds, bot, etc. (`BANNED_PARTS`, `BANNED_NAMES` dans `levels.py`). Les comptes de `ADMIN_USERNAMES` restent autorisés. Deux pseudos de même forme normalisée (`hugo.b`, `Hugo_B`, `hug0b`) comptent comme le même : « Identifiant déjà pris ». Les comptes existants ne sont pas touchés (aucun ne tombait dans la liste, à part le vrai compte admin).

## Beta : optimiser les révisions (2026-11-23)

Ce que l'utilisateur a dit, pour affiner les objectifs :

- « De mon côté privé, j'aimerais optimiser mes révisions. » Pour ça : epitadoomscrolling (les exercices), puis auriga2google (le vrai calendrier des cours, qu'epitadoomscrolling ne connaissait pas). Tout est public, mais il y a aussi une partie privée.
- Ce qu'il veut optimiser, et tout est lié : les pauses (« avec des pauses je serais plus efficace »), l'alimentation, la mémorisation. Problème actuel : rien n'est assez relié, donc il ne sait pas quel cours réviser quand. Et le rythme de chaque personne est différent.
- Première fonction voulue : suggérer, d'après sa classe (son emploi du temps), quel cours réviser à quelle heure. Deuxième : optimiser la récupération.
- Les corrections actuelles sont justes. Il veut en plus une « sous-correction » de comportement d'élève à 20/20 : facile à lire pour le prof, sûre d'avoir tous les points, sans erreurs d'étourderie, stricte sur la syntaxe.
- « Actuellement je suis un élève moyen, voire mauvais, mais j'aimerais devenir le bon élève. Pour ça il faut prendre de l'avance. » Il révise déjà le plus possible : maintenant il faut optimiser la révision, « tout en gardant l'humanité derrière ».
- Pour l'instant : côté admin seulement, dans une sous-page admin « beta » : le calendrier des cours, l'avancement du cours sur le calendrier, et ce qu'il faut faire pour optimiser chaque cours.
- Le gros problème, ce sont les retards. Exemple : gros retard en physique, causé par un retard en maths ; donc il charbonne les maths plutôt que le reste.
- « Documente tout ce que je dis pour affiner les objectifs. » (cette section)

Fait (page `/admin/beta`, onglet « Beta » de l'admin) :

- Calendrier : les cours Auriga du propriétaire (130 créneaux, septembre → décembre), exportés d'auriga2google par `tools/planning_cours.py`. Liste des 7 prochains jours.
- Avancement : pour chaque ECUE, part des cours / TD / TP déjà passés pour la classe, contre la part des niveaux validés par moi. Retard = classe moins moi. Dates d'évaluation : Auriga + calendrier des examens (`syllabus.json`, mails et Moodle).
- Retards en chaîne : une table de prérequis (mécanique ← analyse et outils de base ; électronique, Boole et analyse ← outils de base). Un prérequis en retard de 15 points ou plus passe avant le cours qu'il bloque, colonne « D'abord ». Exception : à 3 jours ou moins d'une évaluation, on révise le cours lui-même.
- Quoi réviser quand (aujourd'hui et demain) : 20 min « à chaud » après chaque cours du jour, puis des séances sur les créneaux libres. Les cours les plus urgents (retard, évaluation proche) prennent les heures où je réussis le mieux (taux de réussite par heure mesuré sur mes réponses ; le matin par défaut tant qu'il y a moins de 40 réponses). Une ECUE a au plus 2 séances par jour, pour alterner. Une évaluation déjà passée sans autre évaluation prévue divise le poids du retard par 4.
- Pauses : séances de 45 min et 10 min de pause, ou 25 et 5 si ma réussite baisse de 10 points après 25 min dans mes longues séances (mesuré automatiquement).
- Humanité : repas à heures fixes (12 h–13 h, 19 h 30–20 h 15) jamais occupés, rien après 22 h, samedi soir libre (rien après 18 h), au plus 3 h de révision un jour de cours et 5 h un jour libre.
- Récupération et alimentation : conseils fixes (pause loin de l'écran, sommeil, repas, eau, pas de café après 16 h, se tester plutôt que relire, alterner).
- Copie 20/20 : listes par matière de ce que le correcteur veut voir et des pièges d'étourderie (unités, hypothèses des théorèmes, `let rec` et `;;` en OCaml, `;` et types en C, etc.).

- Copie 20/20 par exercice (décision du 2026-11-24) : les annales ne donnent les points que par exercice, pas par étape. Le modèle de copie vient donc des corrections officielles des profs, jamais d'un corrigé rédigé pour le site ; rien n'est inventé.

Reste à faire (idées, à valider) : copie 20/20 rédigée exercice par exercice dans les corrections ; mesurer les pauses réelles (durée entre deux séances) ; noter repas et sommeil si le plan doit en tenir compte ; ouvrir la beta aux autres élèves (chacun son planning auriga2google).

### Retour du 2026-11-23 (soir)

- « L'implémentation du tableau des révisions n'a pas été faite, les conseils par classe non plus. » Cause : la page n'avait pas été mise en ligne (déploiement refusé par la sécurité de l'assistant, à lancer à la main).
- « Je suis en L2. » C'est le groupe Auriga « 2627 - S1 Lyon L2 » : le planning exporté est bien le sien (cours mutualisés L1+L2 compris).
- « Il fallait un tableau de la semaine type Google Calendar, un calendrier, très simple, avec les liens directs dessus et leur progression, et si possible dynamique. »

Fait :
- Grille de la semaine (lundi → dimanche, 8 h → 22 h) en haut de `/admin/beta` : cours en gris, révisions proposées en rouge clair, évaluations en noir. Chaque bloc est un lien vers le parcours du cours et affiche ma progression (barre verte) et celle de la classe (trait noir). Ligne rouge = maintenant.
- Dynamique : semaine précédente / suivante sans recharger, rafraîchie chaque minute (`/admin/beta/semaine`, `static/beta.js`).
- Conseil par cours : une phrase concrète par ECUE (évaluation dans 3 j ou moins → refaire les niveaux vus et la fiche ; prérequis en retard → le rattraper d'abord ; en retard → 2 séances par jour ; à jour → le niveau suivant avant le prochain cours). Sous la grille pour les cours de la semaine, et en colonne « Conseil » du tableau d'avancement.
- Le jour d'une évaluation, plus de séance proposée sur ce cours (trop tard). Une date d'examen présente dans Auriga et dans `syllabus.json` n'est comptée qu'une fois.

### Retour du 2026-11-23 (nuit) : couleurs et lisibilité

- « Ça manque grandement de couleurs, pourquoi pas les mêmes couleurs et animations que le reste du site ? Beaucoup de textes sont écrasés. Il faut absolument mettre en automatique. »

Fait : en haut, le bloc noir de `/calendrier` avec le compte à rebours rouge jusqu'à la prochaine évaluation, son conseil et « Réviser maintenant ». Une couleur par matière (maths bleu, physique orange, électronique vert d'eau, archi ocre, algo framboise, prog brun), avec une légende : cours en clair, révision proposée en plein, évaluation en noir. Jour actuel en rouge, point et ligne rouges pour l'heure. Les blocs apparaissent avec un petit rebond (comme `lv-pop`) et grossissent au survol ; rien ne bouge si le système demande moins d'animations. Grille plus haute (72 px par heure), colonnes plus larges, titres courts (« Mécanique du point » au lieu du titre Auriga complet), titre en premier ; un bloc court n'affiche que le titre, le reste est dans l'infobulle. Barres vertes de `/calendrier` dans le tableau d'avancement.
Automatique : export du planning toutes les 30 min (cron), mise en ligne avec `tools/deploy.sh`.

### Retour du 2026-11-23 (plan) : zéro effort

- « Il faut que tout soit adaptable, automatiquement, que l'utilisateur soit une princesse qui ne fait rien d'autre que lire les conseils bien placés, appliquer les exercices présentés et se servir des corrections 20/20 de chaque exo. »
- Conséquence : aucune saisie manuelle (pas de journal d'énergie, de sommeil ou de repas). Tout se déduit des réponses (`exo_log`, `event_log`), du planning Auriga et du calendrier des examens. Plan détaillé : `PLAN_BETA.md`.

### Retour du 2026-11-23 (nuit, 2) : conseils, tableaux, pause forcée

- « Les conseils doivent être dynamiques et rendus plus beaux, là c'est infernal. Pareil pour le tableau d'avancement et le tableau de rythme. Et la pause, on ne la comprend pas : ça devrait être une option de pause forcée, optimisée selon la personne, selon la moyenne et l'horaire de travail. »

Fait :
- Conseils + avancement fusionnés en une carte par cours (« Tes cours, du plus urgent au moins urgent »), aux couleurs de la matière : gros chiffre (J-n avant l'évaluation, ou retard en rouge), barre verte de progression avec le trait de la classe, séances passées, conseil, clic = parcours. Seul un cours avec une évaluation dans 3 jours ou moins est en noir. Rafraîchies chaque minute avec le calendrier.
- Nouveau conseil pour un cours dont l'examen est passé : 1 à 2 séances par semaine pour les partiels de fin de semestre, priorité aux cours à venir.
- Rythme : graphique en barres (réussite par heure), les 3 meilleures heures entre 8 h et 22 h en vert et écrites en clair.
- Pause forcée (option, désactivée par défaut, bouton sur `/admin/beta`) : après le temps de travail, la page d'exercice passe en écran noir avec compte à rebours, et le serveur refuse les réponses (code 423) jusqu'à la fin. Temps de travail : mon rythme mesuré (25 ou 45 min), sinon la médiane des élèves ; le soir ×0,75 dès 20 h (20 min minimum), pause +5 min dès 21 h ; une pause sur trois dure 20 min. Une pause est faite quand aucune réponse n'a été donnée pendant sa durée.

## Bases maths (2026-11-24)
Demande : des niveaux pour connaître les bases (sommes, factorisation, divisions, exp, ln, et autres), « fais-les tous ». Puis : plusieurs catégories de thèmes différents dans « Bases maths », qui est une matière ; chaque type est un chapitre, avec des niveaux par chapitre pour voir toutes les formules générales.
Fait : matière `bases` (« Bases maths »), 10 chapitres, 21 niveaux, 88 exercices (variante chiffrée pour chaque calcul), vérifiés par sympy.
Retour : « c'est normal qu'il n'y ait que 2 niveaux ? il faut voir toutes les formules générales pour être chaud en maths », puis « fais également le changement de variable dans les sommes ». Fait : 3 à 6 niveaux par chapitre, un exercice par formule générale, nouvelles notions (puissances de 10, PGCD/PPCM, produits et factorielles, puissances réelles, tangente et variations, éléments simples, changement d'indice) : 51 niveaux, 164 exercices.

## Retours du 2026-11-24 (après-midi)
- Bandeau « Révision prévue » en haut de l'accueil et des exercices : « ce truc de con qui apparaît en haut, ça casse la page ». Supprimé.
- Boutons de choix (thèmes, modules, chapitres, niveaux) : même effet de bloc qui glisse au survol que le classement. Fait (`static/slide.js`).
- Flux de révisions (blocs du plan dans le calendrier, `PLAN_BETA.md` étape 5) : « une fonction qu'on choisit d'activer ou non ». Désactivé par défaut, réglage par compte.
- QCM de S3 : « doivent être dissociés de S1 et de S2, puisque c'est l'année d'après ».
- Suite (même jour) : « c'est comme actuellement sauf que ça affiche pour qui c'est, et on peut cocher si on affiche pour S1, S2 ou S3 ; S4 se fait à l'étranger, donc ça fait que S3 ». Probabilités Finance et Assurance n'est pas de S3. Fait sur `/niveaux` : cases « Pour qui » S1 / S2 / S3 (mémorisées dans la session, S1 + S2 par défaut), titre de chaque chapitre avec « S1 (1re année) » ou « S3 (2e année) », Bases maths toujours affichées (prérequis), « Tout confondu » sans les bases quand des semestres sont cochés. Les QCM de la page d'accueil (« Scroller les cours ») n'ont aucun module de S3 d'après `syllabus.json` : rien à séparer là.
- Suite : « fais les animations de translation sur tous les boutons qui sont liés » (exemple : Tous / S0 / S1 / S2 / S3 / Non classé). Liste des rangées passées au bloc qui glisse (`data-slide="fill"`) : filtre semestre de `/calendrier` (bloc rouge, choix courant en `aria-current`), semaines de `/admin/beta`, les trois flèches de semaine de `/stats` (pas de bloc sur une flèche désactivée). Déjà faites avant : menu, footer, périodes du classement, onglets du compte, onglets admin, modules et chapitres de l'accueil, liste des niveaux. Laissées telles quelles : les rangées `lv-row` (actions indépendantes, pas des choix liés).

## Recherche dans les cours (2026-11-24, soir)
- Accueil : au survol, un aplat vert glisse de droite à gauche sur les boutons (« Niveaux sur papier », « Lire le cours complet », « Classement », etc.). Fait et déployé (b131ad3).
- Demande : organiser les cours pour que la recherche soit la plus efficace pour un élève qui connaît le syllabus et le reste du site (niveaux sur papier, annales, formules).
- Solution choisie par le conseil d'experts (`/council`), à appliquer telle quelle :
  - un module pilote d'abord (maths S1 2031, la matière la plus avancée), puis les autres ;
  - une fiche Markdown par notion, identifiant calqué sur le poly : `MATIERE-chap.section` (ex. `APIS-3.2`) ;
  - en-tête minimal : `id`, `syllabus` (ECUE de `syllabus.json`), `type` (définition, théorème, méthode, exemple), `papier` (niveau sur papier lié), `prereq`, `alias` (mots que l'élève tape vraiment) ;
  - recherche statique Pagefind, sans base de données, comptes ni CMS ;
  - un script d'environ 20 lignes vérifie les identifiants en double et les liens `prereq`/`papier` cassés ;
  - reporté en v2 : vue par annale, rappel actif masqué.
- Utilisateur : « non on ne prend pas 10 élèves, faut tout faire par IA ». Pas de test avec des élèves : la validation se fait par l'IA. Jeu de requêtes réelles tiré des annales (`annales/FORMULES.md`) et du syllabus ; succès si la bonne fiche est dans le top 3 pour au moins 8 requêtes sur 10, sinon corriger les `alias`.

### Retour du 2026-11-25 : copie 20/20 par exercice

- « Le but c'est que la correction soit simple, et type d'un élève qui aura obligatoirement 20 sans être superficielle. Surtout pour les suites de S1 en maths, ensuite le reste des maths, puis les autres matières. »

Fait (suites S1) : chaque exercice du parcours « Suites numériques » a sa copie 20/20 (`COPIES` à la fin de `parcours/src/apis_suites.py`, 87 exercices + les 6 exercices d'annales qui les assemblent). Une étape par ligne, chaque signe ou inégalité justifié, théorème nommé, phrase de conclusion, résultat encadré. L'ordre suit le squelette du type (`squelettes.py`), lui-même tiré des corrigés officiels. Affichée dépliée sous la correction, « Copie 20/20 de cet exercice » (propriétaire seulement, comme le reste de la beta). Une variante (autres nombres) n'a pas de copie.
Fait (2026-11-26) : « Primitives et intégrales » et « Équations différentielles » ont aussi leur copie 20/20 pour chaque exercice (`COPIES` de `parcours/src/apis_integrales.py`).
Reste : les autres parcours de maths, puis les autres matières.

### Retour du 2026-11-25 : signaler un exercice

- « Rajoute une fonction qui permet de signaler un exercice + de rajouter un texte pour dire quel signal c'est, mais pas obligatoire, comme ça je peux voir s'il y a des erreurs. »

Fait : sous chaque exercice, « Signaler une erreur » (bloc replié) avec un texte facultatif. Enregistré dans la table `signalement` (`POST /api/niveaux/<parcours>/signaler`, 30 par heure et par compte au plus). Lecture dans `/admin/stats`, tableau « Signalements » : date, lien vers l'exercice, message, compte, bouton « Traité » / « Rouvrir » ; les non traités d'abord.

## Corrections « copie 20/20 » (2026-11-26)
Dit par le propriétaire :
- Les corrections ne disent pas ce qu'il faut écrire pour avoir tous les points. But : la copie 20/20. Définir les critères du prof, puis la forme et la rigueur ; la correction doit être écrite comme par un élève qui a 20, pas juste donner la réponse.
- Éliminer les fautes : une faute faite doit être signalée (« flaguée »).
- Option activable : soit tryhard (comparer seulement les réponses), soit apprendre la méthode des vraies réponses.
- Sens de variation : faire le tableau de variations.
- Ajouter des codes couleur ; la comparaison doit être binaire et rapide (savoir vite si on a fait la même chose ou pas).
- Bases maths : des exercices de règles de rendu de copie, au caractère près, rapides : des réflexes de format de sortie, sans perdre de temps.
- Ne jamais donner en copie 20/20 un autre exercice que celui posé : on ne peut pas s'entraîner dessus, le niveau est déjà passé et ce n'est pas comptabilisé.
- Fiche de toutes les formules : zones par fond de couleur qui disent à quel chapitre elles appartiennent, et boutons pour s'y téléporter.
- Cours OBM : bancal, impossible à apprendre (à refaire).
Décisions (conseil du 2026-11-26) : pas de correcteur IA ; une grille de critères binaires par méthode, sur 20, cochée après la copie papier ; chaque case vide = faute notée et rappelée ; mode tryhard/méthode = un interrupteur.
## Accueil néo-brutaliste (2026-11-26)
Refaire l'accueil en style néo-brutaliste d'après une maquette. D'abord générer tous les visuels (fond + 10 stickers) avec un outil gratuit, sans rien intégrer ; le chat existant est gardé. Liste, prompts et spécifications d'intégration : `docs/refonte-neobrutaliste.md`.

## Mode 20/20 en électronique, verdict triche (2026-12-01)
- « Le mode 20/20 n'est pas disponible pour l'électricité, je fais vraiment la base. C'est le plus simple, pour la meilleure note possible. » Fait : barèmes sur toute l'électronique ; parcours « Outils d'analyse de circuits » (S1) : barème court de 4 lignes sur les exercices à une formule et copie modèle pour les 80 exercices. Les copies des autres parcours d'électronique restent à écrire.
- « Rajoute l'option pour dire que les gens ne trichent pas : c'est moi, en tant qu'admin, qui dis triche ou pas sur les élèves signalés. » Fait : boutons « Triche » et « Pas triche » dans « Triche possible » de `/admin/stats`.
- « Je vois pour l'instant aucun schéma sur l'élec. » Fait : 75 exercices sur 80 du parcours « Outils d'analyse de circuits » ont leur schéma (les 5 autres sont des questions de cours). Reste : les niveaux sans schéma des autres parcours d'électronique.

## Copie 20/20 ligne à ligne, suites (2026-12-05)
- « L'énoncé du 20/20 devrait être exactement l'énoncé qui s'affiche, et pas autre chose : la copie 20/20 bullshit plein de trucs inutiles. Le but c'est juste d'apprendre en sécurisant les points pour avoir 20/20. Il ne faut pas que ça nous refuse si on ne passe pas tous les points du 20/20, juste que ça rapporte des points supplémentaires. Il faudrait des stats à part pour le 20/20, pour voir nos points faibles et sur quoi retravailler en général. Fais-le pour les suites : le but c'est de passer sur tous les points, efficace et rigoureux mathématiquement, pour que le prof mette 20/20 à cet énoncé. »
- Fait (suites S1) : le barème générique du niveau est remplacé par les lignes de la copie de l'énoncé affiché, variante comprise (chaque variante a sa propre copie). Réussi / Raté reste le seul verdict ; chaque ligne cochée rapporte des points en plus d'une réussite (moitié des points de base d'un exercice pour une copie complète). Après la réponse, les lignes oubliées passent en rouge avec la raison pour laquelle elles rapportent des points. `/stats` : partie « Copie 20/20 » (part des lignes écrites par niveau, du plus faible au plus fort, et les 8 lignes les plus oubliées avec un lien pour refaire l'exercice).
- Reste : les autres parcours gardent le barème générique (réussi seulement à 20/20) tant que leurs copies n'ont pas d'explication ligne à ligne.

## Copies 20/20 justes et à la bonne taille (2026-12-07)
- « Le pire pour continuer à travailler, c'est les corrections 20/20 qui sont souvent démesurées ou fausses. Regarde bien la définition qu'on a donnée à la copie 20/20. »
- Définition retenue (réunion des décisions du 25 nov., du 26 nov. et du 5 déc.) : la copie de l'énoncé affiché et rien d'autre ; simple, efficace, rigoureuse ; ce qu'un élève écrit pour avoir 20 à cet énoncé, sans ligne en trop ; une ligne oubliée ne fait jamais rater, elle rapporte seulement moins de points.
- Fait : le barème générique (`grilles.py`) n'est plus affiché nulle part ; chaque exercice qui a une copie (suites, intégrales, EDO, électronique S1) se coche ligne par ligne, en bonus. Intégrales : retrait des lignes « Vérification : F'(x)=… » (46) et « f est continue, donc elle admet des primitives » (27), qui ne rapportent rien. Sujets d'annales en plusieurs questions : la copie et la correction portent les numéros de l'énoncé (« 1. (a) », « 2. »), plus « 1. » à « 10. » pour un énoncé de 3 questions. Tous les résultats encadrés (341, variantes comprises) sont comparés à la réponse calculée par sympy (`parcours/check_copies.py`) : aucun faux.
- Reste : les copies sans résultat encadré (démonstrations, définitions) ne sont relues qu'à la main.

## Électronique S1 découpée par partiel (2026-12-01)
- « Le premier partiel, c'est l'électricité simple : loi de Kirchhoff, loi des mailles et des nœuds, résistance équivalente. Le deuxième, c'est Thévenin, Norton. Les exercices me demandent des condensateurs et des dérivées, alors que ça n'apparaît qu'après Noël. Je n'arrive pas à comprendre les lois des mailles et des nœuds, encore moins à les mettre en place. »
- Fait : `elec-s1-circuits` (1er partiel, 10 niveaux), `elec-s1-thevenin` (2e partiel, 5 niveaux) ; condensateur, bobine, sinus et impédances passés au début de `elec-s1-sinus`. Aucun exercice ni aucune formule d'une période plus tardive dans un parcours. Nœuds et mailles : une méthode numérotée, une image simple, des exercices qui ne demandent qu'une étape à la fois.

## Ampoule, prestige, classement, anti-triche (2026-12-07)
- « En tant qu'admin, des fois j'ai des questions pour les utilisateurs : faire apparaître une ampoule qui clignote au-dessus du chat, sauf dans les exercices ; s'ils cliquent dessus la question apparaît et ils peuvent gagner un certain nombre de points sur la prochaine question. Ensuite un système de prestige pour les gens qui sont dans le classement. Le défi de la semaine, je ne suis pas fan, mais note-le comme idée. Le classement est externe à la promo, c'est pour des promos différentes. Un anti-triche mieux fait, qui ne dérange pas l'utilisateur qui try hard : le but c'est de réviser et de devenir addict à la révision. Comment je trouve un sponsor ? J'ai déjà un lien vers crédits dans le footer. »
- Fait : l'ampoule. `/admin/stats` « Questions aux élèves » : poser une question avec ses points (1 à 500), la fermer ou la rouvrir, lire les réponses. L'ampoule clignote au-dessus du chat sur l'accueil, le fil et la page 404 (jamais sur une page d'exercice), pour un compte connecté qui n'a pas encore répondu. La réponse ajoute les points au prochain exercice réussi.
- Idée notée, pas faite : le défi de la semaine (`README_MONETISATION.md`, dossier dev).
- À préciser avant de coder : le prestige (déjà une table `prestige` = parcours recommencé à zéro : l'afficher dans le classement, ou autre chose ?) ; le classement entre promos (aucun compte ne stocke sa promo : la demander à l'inscription ?) ; l'anti-triche (aujourd'hui il ne fait que signaler dans `/admin/stats`, sans rien montrer à l'élève : quel gêne a été vue ?).


## Reprendre un ancien niveau (2026-12-12)
- « Des fois on reprend les niveaux précédents : il faut continuer la progression à partir de l'exercice qu'on a choisi, et pas que ça boucle sur cet exercice. Mais il ne faut pas que ça efface l'ancienne progression : ça continue comme si on ne réécrivait pas sur le livre déjà écrit. »
- Fait : ouvrir un niveau enchaîne ses exercices dans l'ordre, puis les niveaux suivants, jusqu'au niveau en cours où la progression normale reprend. Le niveau enregistré ne bouge pas et un raté en reprise ne fait pas repasser un carré vert au rouge (il revient quand même en révision espacée).

## Page « Cours et formules » (2026-12-12)
- « J'ai un endroit où j'ai toutes les formules pour tous les cours, il faudrait que ça apparaisse. Il y a déjà une case cours mais elle n'est pas incroyable. » Puis, sur la proposition : « vas-y, fais tout ça ».
- Fait : `/cours/` refaite (recherche, formules, fiches, cours Moodle repliés sans les vides), une seule entrée « Cours et formules » dans le menu et sur l'accueil, menu du site sur toutes les pages de cours, `/formules` sans compte.
- Reste : la fiche de formules n'a ni algo, ni prog, et l'électronique s'arrête aux filtres.

## Descendre puis remonter, refaire ses ratés (2026-12-14)
- « Fais en sorte que si je fail ça me descende de niveau jusqu'à ce que je valide les niveaux et que ça me fasse remonter. » « Rajoute la fonction par chapitre de retravail de seulement ce qui a été raté, et tu mets un bouton bien intégré. »
- Fait : sur un niveau ouvert en avance, un raté propose de descendre ; 2 réussites font remonter à l'exercice raté. Bouton « Refaire mes ratés (N) » par chapitre.

## Décisions du conseil
- 2026-12-14 (nuit) : améliorer le casino (tours par lots de 5 exercices, report au lieu de l'expiration, fermeture la nuit, pas de pertes déguisées en gains). Appliqué le jour même, sauf la suppression du classement casino. Compte rendu : `~/claude-config/councils/2026-12-14-casino-revision.md`.
- 2026-12-14 (soir) : méthode de travail et TDAH, aucun questionnaire entre deux exercices. Compte rendu : `~/claude-config/councils/2026-12-14-methode-examen-tdah.md`.
- 2026-12-14 : descente puis remontée, 2 réussites par palier, bouton « Refaire mes ratés ». Le conseil refusait la descente depuis un niveau ouvert librement ; l'utilisateur la demande, elle est faite. Compte rendu : `~/claude-config/councils/2026-12-14-descente-niveaux.md`.

## Enchaîner, et page méthode (2026-12-14)
- « Faut que refaire mes ratés nous fasse commencer directement depuis le niveau le plus bas, et si on le rate il reste dans les ratés. Le but c'est d'enchaîner, j'ai pas envie de répondre à un QCM à chaque fin de question. Documente une page où tu expliques comment charbonner les bonnes notes, avec tous les conseils cérébraux et sur l'application, un vrai truc sérieux. »
- Fait : ordre du plus bas au plus haut ; sur un sujet d'examen raté, le site choisit seul la notion la moins maîtrisée. Le pari de confiance reste partout : « on passe juste la souris dessus et hop ça coche, ce qui est chiant c'est de devoir cliquer ». « J'ai ma réponse », Réussi, Raté et l'exercice suivant se valident donc aussi en laissant la souris 0,8 s. Page `/methode` (texte dans `METHODE.md`), chaque conseil avec son niveau de preuve et sa source.

## Casino et récompense du classement (2026-12-14)
- « J'ai promis une récompense pour les gens du classement », « why not faire un casino en ligne avec les points qu'on a eus », « j'ai envie d'être addict à la révision, actuellement ce n'est pas le cas ». Puis : reprendre des machines à sous existantes de GitHub, dans une nouvelle page, avec un classement casino, et « pour rejouer faut faire des exos ».
- Constat dans les données : 72 % des exercices sont réussis, mais 50 % des séances seulement finissent sur une réussite (181 séances). Les gens arrêtent après un raté.
- Fait : page `/casino` avec trois machines (Fruits, Chat, Plinko). Un exercice fini donne 3 tours, réussi ou raté, donc mentir ne rapporte rien de plus. Après chaque exercice, un lien indique les tours à jouer.
- Les jetons sont les points gagnés, plus ou moins le résultat au casino. Perdre ne touche ni aux points ni à `/classement`. Table `casino_log`, code `casino.py`.
- Limites (choix de l'assistant, modifiables en haut de `casino.py`) : exercice d'au moins 20 secondes, 20 exercices par jour, tours perdus à minuit, mises de 10 à 500.
- Le serveur tire les résultats. Retour moyen calculé et testé : Fruits 96,0 %, Chat 96,6 %, Plinko 96,6 %.
- Classement casino : bénéfice et plus gros gain, par période, avec la même case « Apparaître dans le classement ».
- Jamais d'argent réel ni de lot lié au casino (règle de `README_MONETISATION.md`).
- Récompense de décembre, annoncée sur `/classement` : titre pour les 3 premiers en points du mois, et le premier choisit le prochain chapitre. Reste à faire début janvier : vérifier les gagnants dans `/admin/stats` et afficher les titres.
- À mesurer le 2026-12-28 : part des séances qui continuent après un raté, avant et après le casino. Pas de mieux : on retire ou on change.
- Dessins et sons : [Lemelson/casino-by-ai](https://github.com/Lemelson/casino-by-ai) (MIT, commit d2601ac), dans `static/casino/`. Moteur repris, couleurs adaptées, scènes réécrites pour afficher le tirage du serveur.

### Casino, deuxième version (2026-12-14, nuit)
- « Applique les autres conseils mais gardons-le en ligne », « tous les niveaux ne se valent pas, faire des niveaux hauts c'est mieux ». Ces règles remplacent les 3 tours par exercice et la perte à minuit décrites plus haut.
- Jauge de 5 cases = 15 tours. Niveaux 1 à 4 : 1 case. Niveaux 5 à 8 : 2 cases. Niveau 9 et plus : 3 cases. Réussi ou raté, pareil.
- Temps minimum : 20 s pour 1 case, 1 min pour 2, 2 min pour 3. Sinon, ouvrir un niveau 15 et cliquer « Raté » tout de suite rapporterait le plus.
- 60 tours gagnés par jour au maximum. 30 tours gardés au plus pour le lendemain, débloqués par un exercice. La jauge commencée est gardée aussi.
- Casino fermé de 23 h à 6 h (heure de Paris).
- Une perte n'est plus fêtée : pièces, son et « +N » seulement si le gain dépasse la mise, et le texte donne le résultat net.

### Flou de vitesse et roulette (2026-12-14, nuit)
- « Rajoute l'effet de flou quand on fait tourner les roues, ça va très vite, comme au casino, puis ça s'arrête, genre pour être satisfaisant », « trouve une roulette sur GitHub et intègre-la ».
- Rouleaux : 42 symboles par seconde, flou de mouvement proportionnel à la vitesse (`static/casino/engine/blur.js`), arrêt de gauche à droite avec un petit rebond. Le rythme est toujours le même : pas de suspense ajouté sur un « presque gagné » (avis du conseil).
- Roulette : reprise de casino-by-ai (MIT), roue européenne à 37 cases. Le serveur tire le numéro. Paris : rouge, noir, pair, impair, 1 à 18, 19 à 36 (x2), douzaines (x3), un numéro (x36). Retour moyen 97,3 % sur tous les paris.
- Tapis vert (« ça aurait été cool d'avoir un tapis quand même, pour poser dessus, ou au moins de mettre des couleurs ») : on choisit un jeton et on touche les cases. Plusieurs mises par lancer (« et de pouvoir mettre plusieurs mises »), 2 000 jetons au total, un seul tour dépensé, colonnes ajoutées (x3). Les jetons restent posés pour le lancer suivant. Tapis debout sur téléphone, couché sur ordinateur. Les réglages « animations réduites » du téléphone affichent le résultat tout de suite.

- Plus aucune mention du casino sur la page d'exercice (« enlève le fait de mettre explicitement combien il nous reste à jouer, sauf si c'est mieux pour devenir fort en maths ») : après un exercice, l'attention va à la correction. La jauge se remplit toujours et se voit sur `/casino`.

![Roulette sur téléphone, après un numéro gagnant](docs/casino-roulette.png)

![Page casino sur téléphone, machine Chat après un tour](docs/casino-mobile.png)

### Variantes des intégrales et boutons du casino (2026-12-14, nuit)
- « Mets l'animation des slides sur les boutons du casino. »
- « Rajoute des variantes pour les intégrales, c'est souvent les mêmes exos sans changer les chiffres, donc je les mémorise trop facilement. » Avant : 2 versions par exercice, aucune sur les sujets d'examen. Maintenant : 6 versions par exercice, 5 par sujet d'examen.
