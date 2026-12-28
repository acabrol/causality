# Causality — Art Direction

**French reference version — December 28, 2026.** Alexandre Cabrol-Perales approved both cover concepts. The style guide distinguishes the game system's identity from Glass Fever Protocol while preserving a shared visual family. [Authoritative French version](../i18n/fr/charte-visuelle.md).

## Shared principles

Causality must immediately evoke **cause → effect → consequence**, scientific measurement, and temporal paradoxes. The Main Timeline, Branches, causal arrows, chronological markers, and technical diagrams form the common graphic vocabulary. Each universe's identity should also be recognizable without relying solely on color.

- Geometric sans-serif display typography, readable sans-serif body type, and monospace for formulas and measurements. The PDFs use DejaVu Sans and DejaVu Sans Mono for availability and legibility.
- Regular editorial grid, hierarchical headings, high-contrast table headings, vector diagrams, and clickable contents. Diagram symbols, labels, and functional colors retain the same meaning across both parts.
- Covers and section dividers carry immersive artwork; working pages prioritize light backgrounds, high contrast, margins, and writing space. Play aids remain printable in grayscale.
- Equations and instruments represent the fictional science of the game: they evoke measurement and calculation without presenting a real-world technology as established.

## 1. Causality — scientific identity

![Approved Causality concept](../assets/visual/causality-cover.jpg)

**Intent:** a precise, cold, technological, experimental science of causality. The key visual shows **clocks arranged like dominoes**, each fall triggering the next. A futuristic laboratory machine combines quantum computing, calibrated rings, an experimental containment chamber, and a contained singularity. A → B → C diagrams, markings, measurements, equations, signals, and causal networks accompany the composition.

### Color palette

| Role | Color | Value |
|---|---|---|
| Deep background | Midnight blue | `#081C2D` |
| Headings and table headers | Graphite blue | `#11273C` |
| Accents and markers | Scientific blue | `#156B73` |
| Light and signals | Ice cyan | `#83D7E2` |
| Table background | Cool white | `#EEF5F5` |
| Details | Silver / titanium | `#C9D8E0` |

**Motifs:** domino clocks, causal arrows, graphs, oscilloscopes, instrument geometry, grids, and measurement scales. The visual tone is a cutting-edge physics laboratory, not steampunk or magic.

**Application:** the main Causality cover, rules pages, and generic play aids (abaci, sheets, references) use the scientific blue identity.

## 2. Causality: Contamination — human biological identity

![Approved Causality Contamination concept](../assets/visual/causality-contamination-cover.jpg)

**Intent:** the human body, contagion, and uncontrolled biological evolution. The key visual features a **chain of human silhouettes spreading a virus like a domino effect**. With each silhouette, the transformation intensifies into a monumental biological aberration: overgrowing tissues, organic forms, and vascular networks. Blood red and flesh pink dominate; toxic green is not a primary color. For Glass Fever Protocol, organic material contrasts with translucent crystals colonizing lungs and tissues.

Contamination remains a Causality identity: temporal markings, cause-and-effect arrows, propagation graphs, paradoxes, measurements, and laboratory instruments are retained. The motif of clocks or temporal curves links transmission to the consequences of the transformation. Cold colors are retained only as secondary scientific accents.

### Color palette

| Role | Color | Value |
|---|---|---|
| Deep background | Black burgundy | `#2D0A0E` |
| Headings and table headers | Deep blood red | `#5D111C` |
| Accents | Blood red | `#A51D2D` |
| Organic light | Coral red | `#D84B4A` |
| Organic details | Flesh pink | `#F1D2CF` |
| Reading and table background | Rose white | `#FFF7F5` |
| Scientific link | Cold cyan, secondary | `#83D7E2` |

**Motifs:** mutating silhouettes, stylized viral transmission, vascular networks, human tissues, microscopy, medical files and imaging, crystallization, and propagation chains. Biological horror suggests overgrowth and aberration rather than explicit gore.

**Application:** the interior Causality: Contamination cover, Glass Fever Protocol GM dossier, scenario tables, briefing, and evidence cards. Shared scientific iconography and GitGraphs remain readable, and functional colors are not changed.

## Implementation

The JPEG files are the approved concept visuals encoded for compact PDF publication. The Markdown documents remain the content reference; `scripts/build_quickstart.py` applies both identities during generation. The two parts and spoiler warnings are retained. Any new illustration should remain consistent with the relevant identity and should not interfere with reading the rules.
