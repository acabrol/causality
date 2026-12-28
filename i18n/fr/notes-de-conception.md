# Notes de conception

Ce fichier conserve les decisions et pistes de conception en francais. La version officielle publique doit ensuite etre traduite ou adaptee en anglais dans les documents principaux.

## Concepts clefs

Causality est un jeu de rôle coopératif d’enquête causale pour **2 à 5 joueurs et un maître de jeu**.

Dans la fiction, **le temps n’existe pas** : nous percevons la succession cohérente des causalités. Chaque événement découle des précédents ; le System permet de dérouler cet enchaînement à l’inverse puis de le réexécuter. L’analogie visuelle retenue est celle d’un écoulement réversible dans un fluide visqueux.

Dans la cosmologie fictionnelle, l’information ondulatoire a engendré la causalité : sa propagation d’un état au suivant crée une relation d’implication entre une cause et l’état qui en résulte. La singularité originelle a donné naissance à plusieurs univers. Le vide en expansion continue et grandissante qui les sépare empêche tout échange d’information connu, jusqu’à preuve du contraire. Voir [Univers et System](./univers-et-system.md#la-singularité-originelle-et-la-naissance-de-la-causalité).

Le **System** associe les capacités d’un ordinateur quantique aux propriétés de masse et d’énergie d’un micro-trou noir. Il résulte de l’application fictionnelle du **théorème de causalité générale**, qui remplace la composante temporelle dans l’unification de la mécanique quantique et de l’espace-temps.

Il ouvre la **Causality Gate**, centrée sur la **Main Timeline**. La Gate est l’ouverture ; le **Time Flow** est la structure causale accessible. **Branch** est le nom court de **Branched Timeline**. Les Investigators modifient les chaînes causales dans une Branch, puis tentent un **Merge** sur la Main Timeline pour revenir dans le **Now**.

Les **Rewind Dice** représentent six **capsules d’énergie noire**, dépensées à l’ouverture des Branch. Le d10 percentile et les jets de dégâts ne consomment pas de capsule. L’introduction de ces éléments d’univers ne change ni les formules ni les coûts de jeu établis.

Les Branch vécues mais non intégrées accroissent la charge cognitive de l’Investigator, mesurée par la **Charge mentale**. Modifier une cause peut détruire une preuve ou effacer les conditions d’existence des enquêteurs ; accumuler des réalités incompatibles peut les faire sombrer dans la folie.

Référence développée et vidéo de la cellule de Couette : [Univers et System](./univers-et-system.md).

La **Main Timeline** et l'ensemble des **Branched Timelines** forment le **Time Flow** jusqu'au **Now**.

Le **Time Flow** possede toujours exactement **20 Time Units**. Chaque **Time Unit** est **Atomic** : les **Investigators** ne peuvent pas **rewind** vers une sous-periode d'une **Time Unit**, ni choisir un point entre deux **Time Units**.

Le **Now** est l'instant present : l'etat present de l'univers observable, produit par la **causality** dans le passe.

Le **System** utilise son énergie limitée pour ouvrir la **Causality Gate** et rendre le **Time Flow** accessible. Il permet aux **Investigators** de **rewind** la **causality** afin d’atteindre une **Time Unit** précise du **Time Flow**.

Une **Branched Timeline** est **Branched** sur une **Time Unit** du **Time Flow**. Elle utilise un etat possible de l'univers sur cette **Time Unit**, puis l'**Investigator** modifie l'evolution de la **causality** depuis cet etat. La **Branched Timeline** tente ensuite d'etre **Merged** sur le **Now**.

Au sein du **Time Flow** maintenu par l'energie totale du **System**, tous les etats possibles de l'univers sur une **Time Unit** sont superposes.

Lorsque toute l'energie du **System** est consommee par le **Time Flow**, les etats non observables ne sont plus accessibles. Seule la **Main Timeline** persiste.

Si l'etat final de la **Main Timeline** n'est plus coherent avec l'etat de la **Main Timeline** au debut de la partie, selon les events definis par le maitre de jeu, alors l'etat observe n'est plus le **Now** originel. La realite diverge de l'origine et la realite des **Investigators** est perdue.

Un **Time Offender** est un PNJ controle par le **MJ** et utilise comme adversaire des **Investigators**. Il possede un ou plusieurs objectifs opposes aux joueurs : preserver une **Main Timeline** brisee, produire un **Now** divergent, cacher un **Fact**, detruire une **Evidence**, imposer des conflits non resolus ou pousser les **Investigators** a epuiser l'energie du **System**.

Un **Time Offender** utilise un **System** qui fonctionne exactement comme le **System** des **Investigators**. A la table, ce **System** adversaire est souvent appele **Counter-System** pour differencier l'activite du **Time Offender** de celle des **Investigators**. Sauf regle speciale de scenario, un **Counter-System** suit les memes limites que le **System** des **Investigators**.

Un scenario peut contenir aucun **Time Offender**, un seul **Time Offender**, plusieurs **Time Offenders** qui collaborent, ou plusieurs **Time Offenders** qui se concurrencent, se trahissent ou poursuivent des versions incompatibles du **Now**. Ils ne sont pas automatiquement omniscients : le **MJ** suit ce que chacun sait, ce qu'il veut, ses ressources, ses limites et les **Investigators** qu'il a identifies.

Un **Time Offender** agit a travers les structures normales du jeu : **Facts**, **Conditions**, **Evidence**, **Branched Timelines**, conflits, pression de **Charge mentale** et regles de scenario. Il ne contourne pas les **Rewind Dice**, les tests de **merge**, les degats, la **Charge mentale** ou les limites du **Time Flow**, sauf si le scenario definit explicitement une regle speciale.

## Charge mentale

- Les personnages commencent avec une **Charge mentale de 0**.
- Les jets de tentative d'action au de de pourcentage utilisent un seul **d10 percentile**.
- La face `00` du d10 percentile vaut `0`, pas `100`.
- La Charge mentale est calculee a la fin du tour du joueur.
- `Charge mentale = modificateur du tour`.
- Une Branched Timeline non Merged pese `+30`.
- Un conflit majeur non resolu pese `+40`.
- Un conflit mineur non resolu pese `+20`.
- Le joueur doit toujours avoir une Charge mentale strictement inferieure a `100` a la fin de son tour.
- Si le calcul donne une Charge mentale superieure ou egale a `100`, le personnage sombre dans la folie.
- Pour tout jet de tentative d'action au de de pourcentage, soustrais la Charge mentale au resultat brut.
- Le test reussit si le resultat final est superieur ou egal au seuil.

Exemple :

```text
Charge mentale : 30
Resultat brut : 80
Resultat final = 80 - 30 = 50
Seuil : 50
Resultat final 50 : reussite
```

### Difficulte

Pour un jet de tentative d'action sans seuil propre, utilise ces seuils.

| Difficulte | Seuil |
|---|---:|
| Tres facile | 0 |
| Facile | 20 |
| Moyenne | 50 |
| Difficile | 70 |
| Tres difficile | 90 |
| Impossible | 100 |

La Charge mentale est toujours soustraite au resultat brut avant de comparer le resultat final au seuil.

## Echelle humaine

Tous les personnages joueurs ont des caracteristiques humaines par defaut.

Pour une premiere version, un personnage humain possede :

- **10 points de vie** ;
- des capacites physiques ordinaires, sauf exception prevue par le scenario.

## Rewind Dice

Le **Time Flow** possede toujours **20 Atomic Time Units**.

Chaque joueur recoit un set de des D&D classique : d4, d6, d8, d10, d10 percentile, d12 et d20.

Les d4, d6, d8, d10, d12 et d20 servent de **Rewind Dice**. Le d10 percentile sert aux jets de tentative d'action au de de pourcentage. Les d4, d6, d8 et d10 servent aux degats.

N'importe quel **Rewind Die** peut etre utilise pour n'importe quelle distance de rewind de `1` a `20` **Time Units**. La taille du de ne donne pas l'autorisation d'essayer le rewind ; elle change les chances de reussite avec la formule de **Rewind Percentage**.

| Rewind Die | Valeurs possibles |
|---|---|
| d4 | 1-4 |
| d6 | 1-6 |
| d8 | 1-8 |
| d10 | 1-10 |
| d12 | 1-12 |
| d20 | 1-20 |

Pour creer une Branched Timeline, le joueur choisit une Time Unit cible, calcule la distance de rewind depuis le Now, puis depense n'importe quel Rewind Die disponible. Comme le Now est la Time Unit 0, la distance de rewind est la valeur de la Time Unit cible.

Le de est ensuite lance. Le resultat est compare a la distance reelle du rewind.

```text
Rewind Percentage = (resultat du Rewind Die / distance de rewind) x 100
```

Les hauts resultats sont meilleurs, car le de doit couvrir la distance depuis le Now. Le resultat peut depasser `100%` ; toute valeur de `80%` ou plus reste une reussite critique.

| Rewind Percentage | Effet |
|---:|---|
| 80% ou plus | Reussite critique |
| 50% ≤ Rewind Percentage < 80% | Reussite partielle avec consequence |
| 20% < Rewind Percentage < 50% | Echec partiel |
| 20% ou moins | Echec critique |

Exemple : depuis le Now en Time Unit 0 vers la Time Unit 2, la distance de rewind est `2`. Avec un d4, un resultat de `1` donne `50%`, donc une reussite partielle. Un resultat de `2`, `3` ou `4` donne au moins `100%`, donc une reussite critique.

Exemple : depuis le Now en Time Unit 0 vers la Time Unit 19, la distance de rewind est `19`. Avec un d20, un resultat de `16` a `20` donne au moins `80%`, donc une reussite critique. Un resultat de `10` a `15` donne une reussite partielle. Un resultat de `4` a `9` donne un echec partiel. Un resultat de `1` a `3` donne un echec critique.

Un d20 peut donc etre depense pour un rewind de `2` Time Units si c'est le seul Rewind Die restant. A l'inverse, un d4 peut etre depense pour un rewind de `19` Time Units, mais le calcul ne peut pas atteindre `50%` ; il ne peut donc pas ouvrir une Branched Timeline stable a cette distance.

## Consequences negatives d'une reussite partielle

Quand le jet d'ouverture de Branched Timeline donne une reussite partielle, la Branched Timeline s'ouvre, mais le joueur lance un d10 sur cette table.

| d10 | Consequence negative |
|---|---|
| 1 | **Personnes effrayees** : les personnes proches paniquent, fuient, crient, appellent a l'aide ou refusent de cooperer. |
| 2 | **Attention attiree** : les autorites, gardes, temoins ou systemes de securite locaux commencent a reagir. |
| 3 | **Poursuite** : l'enqueteur est poursuivi par les autorites, la securite ou une force locale des le debut de la Branched Timeline. |
| 4 | **Mauvais point d'entree** : l'Investigator arrive dans la bonne Time Unit, mais au mauvais endroit. Il doit rejoindre la scene importante. |
| 5 | **Separe ou mal prepare** : l'enqueteur arrive separe de ses allies ou sans acces immediat a un outil, objet ou contact attendu. |
| 6 | **Plus proche du Now** : la Branched Timeline s'ouvre plus proche du Now que prevu. Diminuer la Time Unit de depart de la valeur du Rewind Die, sans depasser la Time Unit 0. |
| 7 | **Trace visible** : la premiere action de l'enqueteur laisse une preuve de son intervention. Cela peut compliquer le merge. |
| 8 | **Conflit mineur** : la premiere action de l'enqueteur cree un conflit mineur avec la Main Timeline connue. |
| 9 | **Temoin modifie** : un temoin important voit l'enqueteur agir et change son comportement dans cette Branched Timeline. |
| 10 | **Conflit majeur** : la premiere action de l'enqueteur cree un conflit majeur avec la Main Timeline connue. Le merge est bloque tant qu'une cause corrective n'est pas creee. |

## Gains mineurs d'un echec partiel

Quand le jet d'ouverture de **Branched Timeline** donne un echec partiel, l'action echoue et aucune **Branched Timeline** stable ne s'ouvre. Le **Rewind Die** est quand meme depense, mais le joueur lance un d10 sur cette table pour obtenir une petite reussite.

| d10 | Petite reussite |
|---|---|
| 1 | **Detail sensoriel d'Evidence** : revele un detail sensoriel tire d'une Evidence pertinente, sans nommer l'Evidence. |
| 2 | **Participant de Fact confirme** : confirme qu'une personne, un lieu, un objet ou un groupe nomme apparait dans un Fact pertinent. |
| 3 | **Statut d'Evidence marque** : marque une Evidence comme fausse, trompeuse, plantee ou incomplete. |
| 4 | **Time Unit du Fact localisee** : revele la Time Unit qui heberge un Fact pertinent, sans reveler le Fact. |
| 5 | **Condition exposee** : revele une Condition requise par le Fact cible, sans dire si elle est deja satisfaite. |
| 6 | **Type d'Evidence manquant** : revele le type d'Evidence manquant pour prouver ou merge le Fact cible. |
| 7 | **Trace de Time Offender** : si un Time Offender est implique, revele une trace de sa methode, de son outil, d'un changement de route ou de son etat de conscience. |
| 8 | **Indice de Dependency** : revele l'evenement anterieur requis en termes de fiction : qui doit agir, ce qui doit arriver, ou quel objet/lieu doit exister avant que le Fact cible puisse devenir vrai. Ne revele pas les ID internes des Facts. |
| 9 | **Conflit annonce** : revele un conflit qui serait cree si l'Investigator forcait l'ouverture de cette branche ratee. |
| 10 | **Piste immediate** : revele une personne, un lieu, un objet ou un dossier concret que l'Investigator peut examiner ensuite, lie a une Condition, un Fact, une Evidence ou une trace de Time Offender connue. |

## Combat simplifie

Pour fluidifier le jeu, on part du principe que tout coup porte touche si l'action est acceptee par la fiction.

Il n'y a donc pas de jet pour toucher. Seuls les degats sont lances.

| Categorie d'attaque | De de degats | Exemples |
|---|---|---|
| Main nue | d4 | coup de poing, coup de pied, projection |
| Objet quelconque | d6 | chaise, bouteille, outil, livre lourd |
| Arme blanche ou non letale | d8 | couteau, matraque, taser, outil de neutralisation |
| Arme letale | d10 | arme a feu, explosif proche, danger industriel mortel |

Les degats sont soustraits aux points de vie.

A 0 point de vie, la cible sort de la scene. La consequence exacte depend de l'arme et de la fiction : inconscience, blessure grave, agonie ou mort.

## Évolution du moteur commun — proposition de conception (23 décembre 2026)

Ces notes préparent un module expérimental de règles communes. Elles ne remplacent pas les règles actuelles, ni celles du Quickstart, avant validation par playtest.

### Fiche générique

Quatre caractéristiques communes, une compétence spécifique à l'univers et deux jauges :

| Élément | Définition |
|---|---|
| Perception (Perception) | Recevoir des impressions sensorielles ou intuitives ; projeter une impression, une aura ou une présence. |
| Dextérité (Dexterity) | Agilité, coordination et précision. |
| Constitution (Constitution) | Force et résistance ; produire ou absorber un impact. |
| Intelligence (Intelligence) | Raisonnement, compréhension et connaissances. |
| Compétence d'univers (Universe Skill) | Domaine de capacité propre à l'univers, défini par son module. |
| Health | Vie actuelle et maximale. Valeur initiale commune actuelle : 10. |
| Mental Load | Charge mentale actuelle et seuil de rupture. Valeurs initiales communes actuelles : 0 et 100. |

Les caractéristiques s'utilisent en mode **Capteur (Sensor)**, recevoir ou résister, et **Effecteur (Effector)**, produire un effet. Elles peuvent modifier des jets ; les capacités spécifiques peuvent agir sur Health, Mental Load, les caractéristiques et les états de jeu, sur soi-même ou une cible. Les Rewind Dice demeurent la ressource propre à la causalité.

Les compétences débloquées peuvent augmenter Health maximale, améliorer les caractéristiques/capacités, ou repousser le seuil de rupture mentale. Un effet propre à un univers peut aussi générer de la Mental Load : par exemple, le maintien de plusieurs entités ou systèmes fictionnels représente un coût mental. La rupture mentale est une convention de jeu, non un diagnostic clinique.

### Invariant de contrôle du personnage

**À aucun moment un joueur ne peut contrôler le personnage d'un autre joueur.** Les capacités peuvent appliquer des dégâts, états, bonus, malus ou contraintes définies par les règles, mais le joueur conserve les décisions de son personnage. Cet invariant s'applique à tous les modules, y compris les capacités collectives et les crossovers.

### Intégration et validation

- Conserver les Rewind Dice, le Time Flow et le Merge existants ; ne pas modifier la résolution causale sans justification et tests.
- Harmoniser les tests ordinaires D20 et la résolution actuelle au d10 de pourcentage avec Mental Load. Comparer les probabilités et maintenir la fonction de la charge mentale ; ne pas imposer une conversion non validée.
- Vérifier le combat rapide actuel (attaque acceptée par la fiction, jet de dégâts uniquement) et le rôle de Capteur/Effecteur, en privilégiant la rapidité.
- Prévoir une fiche universelle utilisant les modificateurs permanents pré-calculés à la création ; le module d'univers fournit les capacités particulières. Préserver une expérience Quickstart simple.
- Normaliser les bonus, malus, coûts et seuils après inventaire des modules. Mesurer temps de résolution, décisions utiles, charge des joueurs et du MJ, équilibre et accessibilité par playtest.

## Session 0 — premières observations à la table

Le premier playtest à deux Investigators utilisait une timeline cachée manuscrite du MJ, un plateau partagé séparé de 20 TU avec numérotation dans les deux orientations, et des notes personnelles pour les deux personnages. Le MJ écrivait au graphite ; les joueurs utilisaient le rouge et le bleu/jaune, ce qui montre qu’un même propriétaire peut utiliser plusieurs couleurs si l’identifiant de Branch reste clair. Les feuilles personnelles contenaient profession, santé et inventaire, dont les dépenses et les objets acquis. Une joueuse a aussi tenu une liste d’indices séparée de sa propre initiative : il ne s’agit pas d’un outil du système de jeu. Ces observations ont guidé les plateaux imprimables et le suivi des Investigators du Quickstart.

Les premières feuilles indiquaient également une jauge de Volonté et des annotations de +20 % liées aux professions. Ce sont des observations historiques de playtest, ni un nouveau bonus général ni un remplacement de la formule publiée de Charge mentale. Indiquer explicitement tout modificateur propre au scénario et le valider avec le MJ. Évaluer ces options lors de sessions ultérieures avant de modifier les règles fondamentales.
