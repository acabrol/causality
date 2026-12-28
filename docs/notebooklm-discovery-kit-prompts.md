# Causality — NotebookLM prompts for the discovery kit

Copy-ready prompts for creating an introductory slide deck, an immersive teaser video, and a retail display infographic for **Glass Fever Protocol**.

## Sources to load into NotebookLM

Create a notebook dedicated to public-facing material and import these sources first:

1. [English NotebookLM source — Causality and Glass Fever Protocol](./notebooklm-presentation-source.md): the main content source, written for a spoiler-free presentation.
2. [Universe and System](./universe-and-system.md): additional context on the fictional operation of the System and the visual analogy of reversible fluid flow.
3. The [approved visual style guide](./visual-style.md) and its two cover assets as separate sources.
4. Use only spoiler-free extracts of the Quickstart; its second part contains GM-only material.

**Do not import** [the confidential appendix](./notebooklm-confidential-appendix.md) or GM preparation documents into a public presentation: they contain spoilers. The main NotebookLM source already introduces the scenario without revealing its solution.

### Visual direction in the repository

The [approved art direction](./visual-style.md) supersedes the older creative proposal. Causality uses scientific midnight blue, cyan, titanium, clock dominoes, equations and a futuristic laboratory. Causality: Contamination uses blood red, burgundy, flesh pink and ivory, with an escalating chain of human silhouettes spreading a virus and developing organic aberrations; Glass Fever adds translucent crystals. Both retain causal diagrams and temporal measurements. Attach both approved cover assets and apply the relevant identity.

## Settings and prompt length

The Google NotebookLM documentation consulted for the original French version distinguishes the options for each creation. Those help pages do not specify an official character limit for the customization field. The prompts below are therefore deliberately compact, intended for a single field without assuming a fixed technical limit. If the interface displays a limit, keep the first paragraph of each prompt and shorten the visual details.

| Creation | Settings to choose | Notes |
|---|---|---|
| Discovery slide deck | English; **Detailed Deck** for a self-contained PDF, or **Presenter Slides** for an oral presentation; **Long**; request portrait page layout in the prompt. | The documented controls are type, language, and length. A4 portrait slides are not guaranteed: check the exported PDF and adjust the layout if needed. |
| Teaser video | **Cinematic** for an immersive experience if available; otherwise **Short** for a video of around 60 seconds. English. Enable producer-note review if offered. | The documentation consulted for the original states that Cinematic supports English only. Customizable visual styles may not be available in Cinematic or Short. |
| Retail infographic | English; **Portrait** orientation; **Concise** or **Standard** detail; an appropriate visual style (e.g. Professional or Custom). | NotebookLM exports the infographic as PNG. Portrait orientation alone does not guarantee printable A4 dimensions: check framing and resolution before printing. |

These options and limitations may evolve. A prompt cannot guarantee the duration of a Cinematic video; around 60 seconds corresponds to the Short option described in the help documentation. Generated content may contain errors: review proper names, facts, spelling, imagery, and narration before sharing.

## 1. A4 portrait slide deck — discovery kit

**Recommended settings:** Detailed Deck, English, Long. Request A4 portrait layout in the prompt and check the exported PDF before printing. For an oral presentation, choose Presenter Slides and retain the speaking notes in the prompt.

```text
Create an eight-page English discovery kit for Causality, aimed at publishers, potential partners, and future players. Use an A4 portrait visual layout: one strong idea per page, short titles, legible print text, generous margins and clear hierarchy. Open with Toulouse in 2142 and Glass Fever Protocol: a disease crystallizes lungs, archives contradict each other, and the team must investigate without destroying the present that makes its mission possible. Then explain cooperative play (2 to 5 players and one Game Master), the System, Branches, the Merge, dice as dark-energy capsules, and the cognitive burden of unintegrated Branches. End with what exists, the design status, and an invitation to discover or playtest the game. Do not invent prices, commercial availability, release dates, a team, market figures, or funding. No spoilers or scenario solution. Art direction: follow the two approved identities — Causality in scientific midnight blue/cyan, domino clocks and laboratory measurement; Contamination in blood red, burgundy and flesh pink, human silhouettes passing the virus in a causal chain, increasing organic aberration and crystalline lungs. Keep Toulouse explicit and use functional diagram colors consistently. Treat conceptual imagery clearly as illustrations, never as photographs of actual products. Use the main source and attached graphic references; omit claims unsupported by the sources.
```

## 2. Immersive teaser video — Glass Fever Protocol

**Recommended settings:** Short in English for around 60 seconds, with immersive narration and imagery. If Cinematic best fits the visual intent, use it when available. Review producer notes before the final render when offered.

```text
Create an immersive English teaser video for the role-playing game Causality, focused on Glass Fever Protocol. Aim for a short format of around 60 seconds if the selected setting permits it. Toulouse, 2142: a pulmonary crystallization disease has sealed the cities; archives contain impossible timestamps. Let us hear filtered breathing, the rustle of a file, dice, then the clink of glass. A team of Investigators opens the System, rewinds a chain of causes, acts inside a Branch and tries to Merge its intervention with the Main Timeline to return to the Now. Every action can save a piece of Evidence or threaten their own reality; leave the audience in suspense without revealing the truth or solution. End with: "Find the cure. Preserve reality." then "Causality — a cooperative causal-investigation role-playing game for 2 to 5 players and one Game Master." Tone: tense, intriguing, human; case files, glass, cold light and readable causal maps. Palette: Causality midnight blue and cyan for the System; Contamination blood red, burgundy, flesh pink and translucent crystal for the disease; shared causal diagrams and timeline markers. No gore, unexplained jargon, invented facts or release promises. The System and its science are fictional. Follow the attached sources and protect all spoilers.
```

## 3. Portrait infographic — retail display

**Recommended settings:** Portrait, English, Concise for reading at a distance or Standard for a more informative sheet. Leave space for a QR code and shop-specific details. Until the game is commercially released, present it as discovery or pre-launch material rather than an availability announcement.

```text
Create an English portrait infographic that is easy to read from several metres away, introducing Causality in a specialist game shop. Lead with the headline: "Find the cure. Preserve reality." Present three very short blocks: 1) Toulouse, 2142, under the Glass Fever; 2) a cooperative causal-investigation role-playing game in which 2 to 5 players and a Game Master explore Branches; 3) every intervention must be merged into a coherent present, at the risk of losing Evidence or losing oneself. Feature Glass Fever Protocol without revealing its mystery. Contamination identity: blood red, burgundy and flesh pink, viral transmission through a chain of silhouettes and crystalline glass; retain Causality’s cyan scientific diagram accents and keep Toulouse as the setting. Large typography, high contrast, little text, vertical composition, no dense paragraphs. Reserve a clearly defined empty area at the bottom for a QR code, price, shop logo, and availability information to be added later; invent no URLs, prices, or sales status. If the sources do not indicate that the product is available, add the neutral wording "Project in development — discover the game" and do not write "on sale" or "available." Conceptual illustrations only, not purported photographs of a game box, dice, or physical components. No spoilers. Follow the attached sources.
```

## Generation and finishing practices

- Generate each artifact separately in Studio, selecting only the necessary sources.
- Attach the brand guide and PDF as **sources**; summarize priority visual choices in the prompt rather than duplicating the full document.
- For the deck, specify audience, objective, number of pages, requested orientation, narrative progression, and detail level. Review coherence after exporting the PDF.
- For the video, explicitly choose the format and language in the available controls; a prompt cannot force a narration option that the interface does not provide.
- For the infographic, choose Portrait in settings and limit the content to three readable messages. Add the QR code, prices, and legal notices after generation using verified shop information.
- Request a consolidated correction pass for spelling, game names, factual accuracy, readability, spoiler protection, and palette consistency.
- Manually check text rendered within images. Before printing or public promotion, correct errors in a layout tool if NotebookLM does not provide precise control.

## NotebookLM references

- [Create a slide deck in Gemini Notebook](https://support.google.com/gemininotebook/answer/16757456?hl=en)
- [Create an infographic in Gemini Notebook](https://support.google.com/gemininotebook/answer/16758265?hl=en)
- [Create video overviews in Gemini Notebook](https://support.google.com/gemininotebook/answer/16454555?hl=en)
