# Causality — direction artistique

**Version de référence française — 28 décembre 2026.** Les deux concepts de couverture ont été validés par Alexandre Cabrol-Perales. La charte distingue l'identité du système de jeu et celle de Fièvre de Verre, tout en conservant une famille visuelle commune.

## Principes communs

Causality doit être immédiatement identifié à l'enchaînement **cause → effet → conséquence**, à la mesure scientifique et aux paradoxes temporels. La Main Timeline, les Branches, les flèches causales, les repères chronologiques et les diagrammes techniques forment le vocabulaire graphique commun. L'identité de chaque univers doit être reconnaissable sans dépendre uniquement de la couleur.

- Typographie géométrique sans sérif pour les titres, texte sans sérif lisible pour la lecture, monospace pour les formules et mesures. Les PDF utilisent DejaVu Sans et DejaVu Sans Mono pour leur disponibilité et leur lisibilité.
- Grille éditoriale régulière, titres hiérarchisés, tableaux à en-têtes contrastés, diagrammes vectoriels et sommaire cliquable. Les symboles, intitulés et couleurs utilisés dans les diagrammes conservent leur sens d'une partie à l'autre.
- Les couvertures et pages de séparation portent l'illustration immersive ; les pages devant être utilisées en jeu privilégient des fonds clairs, un contraste élevé, des marges et des espaces d'écriture. Les aides restent imprimables en niveaux de gris.
- Les équations et instruments représentent la science fictionnelle du jeu : ils évoquent mesure et calcul sans prétendre certifier une technologie réelle.

## 1. Causality — identité scientifique

![Concept validé Causality](../../assets/visual/causality-cover.jpg)

**Intention :** une science de la causalité précise, froide, technologique et expérimentale. Le visuel fondateur représente des **horloges disposées comme des dominos** : chaque chute déclenche la suivante. Une machine de laboratoire futuriste associe le calcul quantique, des anneaux de calibration, une enceinte expérimentale et une singularité contenue. Les schémas A → B → C, graduations, mesures, équations, signaux et réseaux causaux accompagnent l'ensemble.

### Palette

| Rôle | Couleur | Valeur |
|---|---|---|
| Fond profond | Bleu nuit | `#081C2D` |
| Titres et en-têtes de tableaux | Bleu graphite | `#11273C` |
| Accents et repères | Bleu scientifique | `#156B73` |
| Lumière et signaux | Cyan glace | `#83D7E2` |
| Fond de tableaux | Blanc froid | `#EEF5F5` |
| Détails | Argent / titane | `#C9D8E0` |

**Motifs :** horloges-dominos, flèches de causalité, graphiques, oscilloscopes, géométrie des instruments, grilles et échelles de mesure. Le ton est celui d'un laboratoire de physique de pointe, non steampunk, non magique.

**Application documentaire :** couverture principale Causality, pages de règles et aides génériques (abaques, fiches, mémos) avec leur identité bleu scientifique.

## 2. Causality: Contamination — identité biologique humaine

![Concept validé Causality Contamination](../../assets/visual/causality-contamination-cover.jpg)

**Intention :** le corps humain, la contagion et l'évolution biologique incontrôlable. Le visuel fondateur est une **chaîne de silhouettes humaines propageant un virus comme un effet domino**. De silhouette en silhouette, la transformation s'accentue jusqu'à une aberration biologique monumentale : tissus qui se surdéveloppent, formes organiques et réseaux vasculaires. Le rouge sanguin et le rose chair dominent ; pas de vert toxique dominant. Pour Fièvre de Verre, la matière organique contraste avec les cristaux translucides qui colonisent les poumons et les tissus.

La contamination reste une déclinaison de Causality : les graduations temporelles, flèches de cause à effet, graphes de propagation, paradoxes, mesures et instruments de laboratoire sont conservés. Le motif d'horloges ou de courbes temporelles fait le lien entre la chaîne de transmission et les conséquences de la transformation. Les couleurs froides ne sont que des accents scientifiques secondaires.

### Palette

| Rôle | Couleur | Valeur |
|---|---|---|
| Fond profond | Bordeaux noir | `#2D0A0E` |
| Titres et en-têtes de tableaux | Rouge sang profond | `#5D111C` |
| Accents | Rouge sanguin | `#A51D2D` |
| Lumière organique | Rouge corail | `#D84B4A` |
| Traits organiques | Rose chair | `#F1D2CF` |
| Fond de lecture et tableaux | Blanc rosé | `#FFF7F5` |
| Lien scientifique | Cyan froid, secondaire | `#83D7E2` |

**Motifs :** silhouettes en mutation, transmission virale stylisée, réseaux vasculaires, tissus humains, microscope, dossiers et imagerie médicale, cristallisation et chaînes de propagation. L'horreur biologique suggère la prolifération et l'aberration plutôt que de rechercher le gore explicite.

**Application documentaire :** couverture intérieure Causality: Contamination, dossier MJ Fièvre de Verre, tableaux du scénario, briefing et cartes d'indices. L'iconographie scientifique partagée et les GitGraph restent lisibles et leurs couleurs fonctionnelles ne sont pas altérées.

## Mise en œuvre

Les fichiers JPEG sont les visuels conceptuels validés, encodés pour une publication PDF légère. Les sources Markdown restent la référence de contenu ; `scripts/build_quickstart.py` applique les deux identités au moment de la génération. Les deux parties et les avertissements de spoilers sont conservés. Toute nouvelle illustration doit rester cohérente avec l'identité concernée et ne pas gêner la lecture des règles.
