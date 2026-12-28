# Quickstart Causality

Ce guide donne assez de structure pour lancer un premier playtest de **Causality**.

**Causality est un jeu de rôle coopératif d’enquête causale pour 2 à 5 joueurs et un maître de jeu.** Dans cet univers, le temps n’existe pas : les personnages perçoivent l’enchaînement cohérent des causalités, que le **System** permet de dérouler à l’inverse puis de réexécuter.

Le System associe un ordinateur quantique aux propriétés de masse et d’énergie d’un micro-trou noir. Sa création découle de l’application fictionnelle du **théorème de causalité générale**, qui substitue la causalité à la composante temporelle dans l’unification de la mécanique quantique et de l’espace-temps.

Le System ouvre la **Causality Gate**, centrée sur la **Main Timeline**, et donne accès au **Time Flow**. Les joueurs explorent des **Branch**, nom court des **Branched Timelines**, puis tentent un **Merge** pour revenir au **Now** partagé. Leurs Rewind Dice représentent des **capsules d’énergie noire**. Les Branch non intégrées pèsent sur leur charge cognitive, représentée par la **Charge mentale**.

Pour expliquer le rejeu causal, utilisez l’image d’un écoulement réversible dans un fluide visqueux. Le [socle d’univers](./univers-et-system.md) contient la référence vidéo et le vocabulaire complet.

Causality est inspire de [Continuum: Roleplaying in the Yet](http://www.aetherco.com/continuum/), avec une premisse differente : les joueurs enquetent sur des chaines causales et rejouent des Branched Timelines au lieu de voyager physiquement dans le temps.

## Premier scenario

Utilisez [Protocole Fievre de Verre](./scenarios/protocole-fievre-de-verre-preparation-mj.md) comme scenario recommande pour debuter. Il contient un replay starter simple sans Time Offender, puis un replay complet qui montre tout le set de regles.

## Materiel necessaire

- 1 Game Master.
- 2 a 5 joueurs.
- Un tableau blanc, une grande feuille ou un tableau numerique partage.
- Des fiches ou post-it pour les Facts, Evidence, Branched Timelines et conflits.
- Un set classique de des D&D pour chaque Investigator : d4, d6, d8, d10, d10 percentile, d12 et d20.
- Les Rewind Dice utilisent le d4, d6, d8, d10, d12 et d20 : chacun représente une capsule d’énergie noire dépensée pour tenter d’ouvrir une Branch.
- Les jets d'action au pourcentage utilisent le d10 percentile. La face `00` vaut `0`, pas `100`.
- Les jets de degats utilisent le d4, d6, d8 et d10.

## Mise en place de table

Dessinez une Main Timeline avec exactement 20 Time Units Atomic, puis marquez le Now comme Time Unit 0. Le Time Flow a toujours 20 Time Units preparees avant le present.

Dans la fiction, le System ouvre la Causality Gate sur cette Main Timeline. Cette ouverture rend la carte accessible ; les tentatives d’ouverture de Branch utilisent ensuite les capsules et les règles de Rewind habituelles.

```text
TU20 -- TU19 -- TU18 -- ... -- TU02 -- TU01 -- TU00 / Now
plus ancien                                plus proche present
```

La Time Unit 20 est l'etat causal prepare le plus ancien. La Time Unit 1 est l'etat causal prepare le plus proche du present. Le Now est la Time Unit 0 au debut de la partie. Chaque Time Unit est Atomic : les joueurs ne peuvent pas rewind dans une sous-periode d'une Time Unit ni choisir un point entre deux Time Units. Le scenario definit seulement ce que chaque Time Unit complete represente : heures, jours, annees ou siecles.

## Deux timelines

- **Timeline cachée du MJ** : le MJ possède sa chronologie complète de référence, avec les événements préparés, les faits, leurs conditions et dépendances, les indices et la vérité du scénario. Elle n’est pas montrée aux joueurs.
- **Main Timeline visible des joueurs** : au début, elle ne contient que les faits déjà révélés et confirmés. Les joueurs la reconstruisent progressivement lorsque le MJ décrit ce qu’ils perçoivent ou qu’un Merge établit un nouveau fait. Les indices découverts sont partagés ; les hypothèses restent distinctes des faits confirmés. Les Branched Timelines ouvertes par les joueurs sont tracées à côté.

```mermaid
flowchart TD
  H01["Timeline cachée du MJ<br/>Chronologie complète, faits et indices préparés"] --> H02["MJ révèle les éléments perceptibles"]
  H02 --> H03["Main Timeline visible des joueurs<br/>Uniquement les faits révélés et confirmés"]
```

## Une timeline commune, deux côtés

Dessinez une ligne pour la Main Timeline visible de tous. Le MJ s’installe d’un côté de la ligne et les joueurs de l’autre.

- **Côté MJ :** le MJ écrit lui-même les faits, indices et éléments qu’il révèle, du côté de la ligne qui lui est réservé, à la Time Unit correspondante.
- **Côté joueurs :** les joueurs écrivent leurs propres éléments (faits qu’ils établissent, indices qu’ils découvrent et conséquences de leurs interventions) de leur côté de la ligne. Ils y tracent et annotent également leurs Branched Timelines.
- **Un crayon de couleur différente par participant :** il est recommandé que le MJ et chaque joueur aient leur propre couleur. Cela permet de voir immédiatement qui a écrit ou modifié quoi, où et quand. On peut aussi ajouter des initiales pour faciliter la lecture en noir et blanc.

**Matériel de table (issu du premier playtest).** Utilisez du papier sur lequel on peut écrire, idéalement deux feuilles A4 paysage jointes à TU10, ou une grande feuille. Inscrivez chaque numéro de Time Unit des deux côtés de la ligne, dans des orientations opposées : chacun peut lire la même Time Unit depuis sa place. Réservez une zone d’écriture et de tracé à chaque côté.

- Le MJ écrit au crayon graphite les faits et indices qu’il révèle, au bon TU. La timeline cachée reste sur une feuille distincte, hors de la vue des joueurs.
- Chaque joueur choisit une couleur de base et inscrit ses initiales au départ de la Branch. Des couleurs secondaires sont possibles (par exemple bleu et jaune pour un même joueur) à condition d’identifier la Branch et de conserver sa légende. Le rouge, le bleu, le jaune et le graphite ne représentent aucune règle de résolution.
- Tracez la Branch depuis le TU choisi jusqu’au Now ; notez les événements, les indices et les interventions sur cette Branch. Si elle reste ouverte ou échoue, conservez sa trace. Ne transférez un fait de Branch sur la Main Timeline qu’après validation du Merge par le MJ.
- Notez les indices avec leur référence, leur TU et leur origine (Main ou ID de Branch). Distinguez les hypothèses des faits confirmés ; ne confondez pas un indice découvert avec une conclusion. Sur la fiche personnelle, notez les ressources, les objets acquis ou dépensés, les blessures et les indices.

Le Quickstart PDF comprend des plateaux vierges à imprimer (Main Timeline partagée et timeline cachée du MJ, deux feuilles chacun) et une fiche de suivi des indices et de l’inventaire. Les repères et symboles de suivi sont des aides de jeu, pas de nouvelles règles.

```mermaid
flowchart TD
  B01["Côté MJ<br/>Éléments révélés par le MJ"] --> B02["Main Timeline visible de tous<br/>TU20 → TU00 / Now"]
  B02 --> B03["Côté joueurs<br/>Leurs éléments et leurs Branches"]
  B03 --> B04["Un crayon de couleur par participant<br/>MJ et chaque joueur"]
```

## Preparation du Game Master

Préparez la timeline cachée du MJ et une Causal Table cachée :

| ID | Conditions | Fact | Evidence |
|---|---|---|---|
| F01 | Une condition qui doit etre vraie | Un Fact qui arrive | Trace produite par le Fact |
| F02 | F01 est vrai | Un Fact plus tardif | Un fichier, objet, temoin, souvenir ou enregistrement |

Gardez la table complete cachee. Ne revelez que les Facts que les joueurs peuvent prouver.

Preparez un dossier initial avec quelques indices. Utilisez ces indices pour placer les premiers Facts confirmes sur la Main Timeline.

Si le scenario utilise un **Time Offender**, definissez-le comme un PNJ adversaire controle par le Game Master avec un ou plusieurs objectifs opposes aux joueurs. Un Time Offender utilise un System qui fonctionne comme celui des Investigators ; ce System adverse est generalement appele **Counter-System**. Decidez quels Facts il protege ou attaque, quelle Evidence peut le reveler, quelles ressources de Counter-System il peut depenser, et s'il agit seul, avec d'autres Time Offenders ou contre eux.

## Creation des personnages

Donnez a chaque Investigator :

- un nom et un role ;
- une Charge mentale egale a 0 ;
- 10 Health ;
- un set classique de des D&D, dont les Rewind Dice representent l'energie personnelle du System.

Pour un premier test, tous les Investigators sont des humains de base. Ajustez seulement si le scenario demande des personnages exceptionnels.

## Fonctionnement d'un tour

```mermaid
flowchart TD
  T01["1. MJ décrit la situation<br/>Révèle faits et indices perceptibles"] --> T02["2. Joueur choisit une action"]
  T02 --> T03["A. Bond dans le passé<br/>Depuis le Now, dépenser un Rewind Die"]
  T02 --> T04["B. Merge d'une Branch<br/>Vers le Now"]
  T02 --> T05["C. Action humaine<br/>Ici, dans le lieu et l'époque du personnage"]
  T03 --> T06["3. MJ résout et décrit<br/>Conséquences, faits et indices"]
  T04 --> T06
  T05 --> T06
  T06 --> T07["4. Recalcul de la Charge mentale"]
  T07 --> T08["Joueur suivant"]
  T08 --> T01
```

À chaque tour, le maître de jeu (MJ) et le joueur suivent la même boucle.

1. **Le MJ décrit la situation.** Il indique ce que le personnage perçoit, révèle les indices accessibles et inscrit sur la timeline concernée les faits qu’il souhaite révéler. La chronologie cachée et les faits non découverts restent réservés au MJ.
2. **Le joueur choisit ce que fait son personnage.** Il dispose de trois types d’action :
   - **Faire un bond dans le passé depuis le Now** : choisir une Time Unit et dépenser un Rewind Die pour tenter d’ouvrir une Branched Timeline.
   - **Tenter un Merge vers le Now** : intégrer les conséquences d’une Branched Timeline dans la Main Timeline.
   - **Agir normalement** : toute action réalisable par un humain dans le lieu et l’époque où se trouve son personnage (observer, se déplacer, interroger, chercher un indice, tenter de résoudre un conflit, etc.).
3. **Le MJ résout la situation.** Il applique les règles si nécessaire, décrit les conséquences et les éléments que le personnage peut désormais percevoir, et met à jour la timeline et les indices concernés.
4. **Fin du tour.** Recalculer la Charge mentale du personnage actif, puis passer au joueur suivant.

### Exemple de tour

> Alice a 0 de Charge mentale, 10 Health, et possede encore son d8 et son d12. Le MJ décrit le dossier : la Main Timeline montre un blanc en TU14 et des indices révèlent une anomalie d’horodatage. Alice décide de faire un bond depuis le Now vers TU14.
>
> Elle depense son **d12** et obtient **9**. La distance de rewind est 14, donc le Rewind Percentage est `(9 / 14) x 100 ≈ 64.29%` : **reussite partielle avec consequence**.
>
> Le Game Master lance un **d10** sur la table des consequences negatives et obtient **4** : Alice arrive dans la bonne Time Unit, mais au mauvais endroit. Elle est dehors au lieu d'etre dans le batiment.
>
> Alice decrit ce que fait son personnage : elle trouve une entree laterale et recupere un manifeste cargo. Le Game Master note la Branched Timeline (proprietaire : Alice, depart : TU14, Rewind Die : d12, Evidence : manifeste cargo, statut : ouverte).
>
> A la fin de son tour, Alice a 1 Branched Timeline non Merged, 0 Major Conflict et 0 Minor Conflict. Sa Charge mentale est `30 x 1 = 30`. Le MJ décrit le résultat, puis le joueur suivant joue.

Quand un joueur ouvre une Branched Timeline, il depense et lance un Rewind Die, dessine la Branched Timeline depuis la Time Unit choisie, puis decrit ce que son personnage fait dans cet etat rejoue.

## Rewind Dice

Le Time Flow a toujours 20 Time Units Atomic. N'importe quel Rewind Die peut etre utilise pour n'importe quelle distance de rewind de `1` a `20` Time Units. Les gros des sont plus surs sur les rewinds longs, mais ils ne sont pas requis.

| Rewind Die | Valeurs possibles |
|---|---|
| d4 | 1-4 |
| d6 | 1-6 |
| d8 | 1-8 |
| d10 | 1-10 |
| d12 | 1-12 |
| d20 | 1-20 |

Pour ouvrir une Branched Timeline, choisissez une Time Unit cible, comptez la distance de rewind depuis le Now, puis depensez un Rewind Die disponible.

Apres avoir depense le de, lancez-le et calculez le Rewind Percentage :

```text
Rewind Percentage = (resultat du Rewind Die / distance de rewind) x 100
```

Les hauts resultats sont meilleurs, car le de doit couvrir la distance depuis le Now. Le resultat peut depasser `100%`; toute valeur de `80%` ou plus reste une reussite critique.

| Rewind Percentage | Resultat |
|---:|---|
| 80% ou plus | Reussite critique |
| 50% ≤ Rewind Percentage < 80% | Reussite partielle avec consequence |
| 20% < Rewind Percentage < 50% | Echec partiel |
| 20% ou moins | Echec critique |

Sur une reussite partielle, la Branched Timeline s'ouvre, mais lancez un d10 pour une consequence negative.

| d10 | Consequence negative |
|---|---|
| 1 | Les personnes proches sont effrayees. |
| 2 | Les autorites locales ou la securite remarquent quelque chose d'anormal. |
| 3 | L'Investigator est poursuivi. |
| 4 | L'Investigator arrive dans la bonne Time Unit, mais au mauvais endroit. |
| 5 | L'Investigator arrive separe de ses allies ou sans un outil attendu. |
| 6 | La Branched Timeline s'ouvre plus proche du Now que prevu ; reduisez la Time Unit cible du resultat du Rewind Die, sans passer sous Time Unit 0. |
| 7 | La premiere action laisse une preuve visible de l'intervention. |
| 8 | La premiere action cree un Minor Conflict avec la Main Timeline connue. |
| 9 | Un temoin important change de comportement apres avoir vu l'Investigator. |
| 10 | La premiere action cree un Major Conflict avec la Main Timeline connue. |

Sur un echec partiel, l'action echoue et aucune Branched Timeline stable ne s'ouvre. Le Rewind Die est quand meme depense, mais le joueur lance un d10 pour obtenir un gain mineur.

| d10 | Gain mineur |
|---|---|
| 1 | Revelez un detail sensoriel d'une Evidence pertinente, sans nommer l'Evidence. |
| 2 | Confirmez qu'une personne, un lieu, un objet ou un groupe nomme apparait dans un Fact pertinent. |
| 3 | Marquez une Evidence comme fausse, trompeuse, plantee ou incomplete. |
| 4 | Revelez la Time Unit qui contient un Fact pertinent, sans reveler le Fact. |
| 5 | Revelez une Condition requise par le Fact cible, sans dire si elle est deja satisfaite. |
| 6 | Revelez un type d'Evidence manquant necessaire pour prouver ou merger le Fact cible. |
| 7 | Si un Time Offender est implique, revelez une trace de sa methode, de son outil, d'un changement de route ou de son etat de conscience. |
| 8 | Revelez l'evenement anterieur requis en termes fictionnels : qui doit agir, ce qui doit arriver, ou quel objet/lieu doit exister avant que le Fact cible devienne vrai. Ne revelez pas les ID internes des Facts. |
| 9 | Revelez un conflit qui serait cree si l'Investigator forcait cette branche ratee a s'ouvrir. |
| 10 | Revelez une personne, un lieu, un objet ou un dossier concret que l'Investigator peut examiner ensuite, lie a une Condition, un Fact, une Evidence ou une trace de Time Offender connue. |

Sur un echec critique, aucune Branched Timeline stable ne s'ouvre, aucun gain mineur n'est lance, et le Rewind Die est depense.

## Branched Timelines

Une Branched Timeline est une execution causale alternative. Les Facts qu'elle contient sont reels pour le personnage qui les vit, mais ils ne sont pas vrais sur la Main Timeline partagee tant que la Branched Timeline n'est pas Merged.

Notez chaque Branched Timeline avec :

- proprietaire ;
- Time Unit de depart ;
- Facts nouveaux ou modifies ;
- Evidence produite ;
- conflits ;
- statut.

N'effacez pas les Branched Timelines. Elles comptent pour la memoire, le stress et la divergence finale.

## Merges

Quand un joueur tente un Merge, le Game Master verifie ce que la Branched Timeline change :

- Facts crees ;
- Facts supprimes ;
- Facts modifies ;
- Conditions changees ;
- dependencies cassees ;
- Evidence qui apparait ou disparait.

Si la Branched Timeline permet toujours au Now d'avoir du sens, les changements compatibles peuvent etre ajoutes a la Main Timeline.

## Conflits

### Minor Conflict

Un Minor Conflict change un detail local ou non essentiel.

Le joueur choisit quelle version il veut imposer, puis fait un jet d'action au pourcentage :

```text
resultat final = resultat brut du d10 percentile - Charge mentale
resultat final >= seuil = succes
resultat final < seuil = echec
```

En cas de succes, la version choisie est appliquee. En cas d'echec, la version opposee est appliquee.

### Major Conflict

Un Major Conflict casse un Fact essentiel ou rend le mystere impossible.

Les Major Conflicts ne peuvent pas etre resolus par un simple jet. Les joueurs doivent creer une autre cause, ouvrir une Branched Timeline corrective anterieure, ou changer la situation pour rendre le Fact central a nouveau possible.

## Charge mentale

A la fin du tour de chaque joueur, recalculez sa Charge mentale :

```text
Charge mentale
= modificateur du tour
```

Le modificateur du tour est :

```text
modificateur du tour
= 30 x Branched Timelines non Merged
+ 40 x Major Conflicts non resolus
+ 20 x Minor Conflicts non resolus
+ autres penalites actives de Charge mentale
```

Le joueur doit toujours garder une Charge mentale inferieure a `100` a la fin de son tour. Si le calcul atteint `100` ou plus, le personnage sombre dans la folie et ne peut plus maintenir une coherence avec le Now observable.

Pour un jet d'action au pourcentage sans seuil propre, utilisez ces seuils :

| Difficulte | Seuil |
|---|---:|
| Tres facile | 0 |
| Facile | 20 |
| Moyen | 50 |
| Difficile | 70 |
| Tres difficile | 90 |
| Impossible | 100 |

La Charge mentale est toujours soustraite au resultat brut avant comparaison au seuil.

Les realites non Merged existent encore dans la memoire du personnage. Trop de Branched Timelines non Merged rendent l'imposition d'une coherence plus difficile.

## Combat rapide

Tous les combats sont resolus a echelle humaine. Chaque attaque declaree et acceptee par la fiction touche automatiquement. Ne lancez pas pour toucher ; lancez seulement le de de degats.

Chaque Investigator commence avec 10 Health.

| Attaque | Degats |
|---|---|
| Mains nues | d4 |
| Objet improvise | d6 |
| Lame ou arme non letale | d8 |
| Arme letale | d10 |

Quand la Health atteint 0, la cible sort de la scene. La consequence exacte depend de l'arme et de la fiction : assommee, gravement blessee, mourante ou morte.

## Fin de partie

La partie se termine quand :

- le mystere est resolu ;
- toute l'energie du System representee par les Rewind Dice est depensee ;
- des Major Conflicts non resolus font s'effondrer le Now ;
- le Game Master appelle la resolution finale.

Fins possibles :

- **Convergence complete :** le mystere est resolu et le Now est coherent.
- **Convergence incomplete :** le Now est coherent, mais certaines verites restent inconnues.
- **Divergence psychologique :** la realite est stable, mais les Investigators se souviennent de trop de Branched Timelines impossibles.
- **Rupture causale :** la Main Timeline finale n'est plus coherente avec le Now originel ; la realite diverge de l'origine et la realite des Investigators est perdue.
