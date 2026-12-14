# FIXYOUREYES // YouTube Thumbnail Reference System & Editorial Direction

<p align="center">
  <img src="assets/social-preview.jpg" alt="FIXYOUREYES Cover Artwork" width="100%">
</p>

> **"Why can a cover of *The New Yorker*, *Monocle*, or a 1968 Swiss exhibition poster capture your gaze instantly without shouting, while on YouTube it seems mandatory to look desperate?"**  
> An editorial research laboratory, design manifesto, and curated visual vault of 72 curated thumbnail reference systems engineered for thoughtful YouTube creators, educators, and essayists. Replaces clickbait visual noise with architectural rigor, disciplined typographic tension, and calibrated prompt DNA.

[![Live Web App](https://img.shields.io/badge/Live_App-Cloudflare_Workers-dfff00?style=for-the-badge&logo=googlechrome&logoColor=000000)](https://fixyoureyes-youtube-thumbnail-reference-system.emagumroad.workers.dev)
[![GitHub Repo](https://img.shields.io/badge/GitHub-emanuelebdc%2FFIXYOUREYES--YouTube--Thumbnail--Reference--System-black?style=for-the-badge&logo=github&logoColor=white)](https://github.com/emanuelebdc/FIXYOUREYES-YouTube-Thumbnail-Reference-System)
[![Vault](https://img.shields.io/badge/Vault-72_Swiss_Thumbnail_Systems-0284c7?style=for-the-badge)](https://fixyoureyes-youtube-thumbnail-reference-system.emagumroad.workers.dev)
[![Download ZIP](https://img.shields.io/badge/Download-ZIP-black?style=for-the-badge)](https://github.com/emanuelebdc/FIXYOUREYES-YouTube-Thumbnail-Reference-System/archive/refs/heads/main.zip)
[![License: MIT](https://img.shields.io/badge/License-MIT-black?style=for-the-badge)](LICENSE)

---

## ✦ The Genesis: A Declaration Against Visual Hysteria

Open the YouTube homepage on any given day. You are confronted by a grotesque visual carnival: bulging eyeballs, agape mouths frozen in synthetic shock, fluorescent red arrows pointing to empty spaces, thick white sticker cutouts, and hyper-saturated yellow-blue gradients screaming for dopamine.

Does it work for cheap clickbait? Perhaps, if your business model is monetizing emptiness. But if you produce thoughtful, substantial content—video essays, architectural breakdowns, tech policy analysis, longform podcasts, or educational masterclasses—that aesthetic sabotages your authority before the viewer even presses play. It broadcasts insecurity and desperation.

Editorial graphic design does not rely on hysteria:
- **Visual tension** over sensory overload.
- **Disciplined geometric grids** over chaotic element stacking.
- **Controlled, noble color palettes** over neon noise.
- **The psychological weight of a sharp conceptual metaphor**.

When generative AI tools arrived (ChatGPT, Midjourney, Flux, Stable Diffusion), most creators simply used them to generate even uglier thumbnails: plastic skin, hyper-glossy fake robots, generic cyberpunk skyscrapers, and fictional financial charts. The problem was never the AI. The problem was the **complete absence of art direction**.

I built **FIXYOUREYES** in Milan to establish an authoritative alternative: **an art-directed research archive and interactive visual engine housing 72 curated thumbnail systems with calibrated prompt DNA.**

---

## ✦ Live Interface & Feed Architecture

<p align="center">
  <img src="assets/fixyoureyes-home-preview.png" alt="FIXYOUREYES Feed — 16:9 Single Column Swiss Stream" width="100%">
</p>

<p align="center">
  <img src="assets/fixyoureyes-modal-preview.png" alt="Inspection Modal & Prompt DNA" width="49%">
  <img src="assets/fixyoureyes-menu-preview.png" alt="Category Filtering Drawer" width="49%">
</p>

---

## ✦ The 3 Swiss Design Archetypes

Every visual reference is designed strictly for the **16:9 widescreen canvas** and categorized under three primary design languages:

1. **Archetype 01: Swiss Grid & Optical Balance**: Strict modular columns, asymmetric whitespace, noble typography, and single-point focal weight.
2. **Archetype 02: Editorial Broadsheet & Asymmetric Tension**: High-contrast editorial broadsheet layouts inspired by avant-garde cultural journals and European monographs.
3. **Archetype 03: Minimal Stripe & High-Contrast Telemetry**: Sharp boundary markers, quantized color palettes (graphite, warm paper `#fbf8f3`, acid lime `#dfff00`, Klein blue, carmine), and technical typography.

<p align="center">
  <img src="assets/proposta-01-swiss-grid.jpg" alt="Proposal 01: Swiss Grid" width="32%">
  <img src="assets/proposta-02-broadsheet.jpg" alt="Proposal 02: Broadsheet" width="32%">
  <img src="assets/proposta-03-red-stripe.jpg" alt="Proposal 03: Red Stripe" width="32%">
</p>

---

## ✦ Scheda Tecnica // Technical Specifications

| Parametro | Specifica Tecnica |
|:---|:---|
| **Piattaforma di Esecuzione** | 100% Client-Side Web Application & Research Feed (Cloudflare Workers Hosted) |
| **Tecnologie Frontend** | HTML5 Semantico, CSS3 Modern Custom Properties, Vanilla ES6+ JavaScript |
| **Dipendenze Esterne** | Zero framework, zero librerie npm, zero build step; Google Fonts opzionali da rete |
| **Catalogo Referenze** | **72 Sistemi di Copertina 16:9** con metadati e formule prompt complete |
| **Rapporto d'Aspetto** | Catalogo di referenze 16:9; comportamento responsive da collaudare |
| **Palette Quantizzate** | Valori esadecimali calibrati (Paper `#fbf8f3`, Graphite `#111111`, Acid `#dfff00`, Cobalt `#0022ee`) |
| **Performance Audit** | Da verificare sulla versione ripristinata |
| **Interazioni da Tastiera** | <kbd>Esc</kbd> per chiudere l'ispezione, <kbd>C</kbd> per copiare il prompt, frecce per scorrere |
| **Privacy e Sicurezza** | Applicazione client-side; font esterni opzionali. Nessun audit GDPR effettuato sulla versione ripristinata. |

---

## ✦ Struttura del Repository

```text
FIXYOUREYES/
├── index.html
├── css/style.css
├── js/app.js
├── js/data.js                  # 72 references and prompt data
├── images/                     # Original reference images and thumbnails
├── icons/                      # PWA icons
├── manifest.webmanifest
├── sw.js                       # Service worker
├── assets/                     # Cover and documentation previews
├── VERSION.txt
├── RECOVERY.md
├── LICENSE
└── README.md
```

---

## Pack 09 — Editorial Typography & Visual Storytelling

Eight independent 1280 × 720 WebP reference files, with individual palettes, typographic and compositional notes, and prompt recipes. Five individually generated works, two cropped from generated reference atlases, and one typographic adaptation of supplied artwork. [View the final reference atlas](images/references/atlases/ATLAS_PACK_09_EDITORIAL_TYPOGRAPHY.webp). The atlas is a summary, not an additional catalog entry.

## Collection browsing

Use the five style tags (All, Editorial, Graphic, Digital, Typography), combine them with keyword search and nine palette color filters (multiple selected colors must all occur in the reference palette; click again to remove or use the reset button), and toggle Favorites for immediate access. Click any gallery image to copy the original to the clipboard; use the information icon for prompts and details. Stars are saved locally on the current browser. Copying an image requires a compatible browser; a link fallback is clearly announced. Reference detail cards display collection and typography/composition notes when available. The archive contains 72 references across 9 collections. Pack 09 is shown first.

## ✦ Quickstart & Live Exploration

### Esplorazione Live Online:
Accedi immediatamente al visual vault deployed:  
👉 **[https://fixyoureyes-youtube-thumbnail-reference-system.emagumroad.workers.dev/](https://fixyoureyes-youtube-thumbnail-reference-system.emagumroad.workers.dev/)**

### Download ZIP / Esecuzione Locale

**[Download the complete application ZIP](https://github.com/emanuelebdc/FIXYOUREYES-YouTube-Thumbnail-Reference-System/archive/refs/heads/main.zip)**. Extract the archive and run `python3 -m http.server 8080` from the extracted folder, or clone the repository as shown below. No npm installation is required. PWA features require localhost or HTTPS. Full offline image caching and browser behavior are not yet independently validated. See [RECOVERY.md](RECOVERY.md).

### Clone from GitHub:
```bash
git clone https://github.com/emanuelebdc/FIXYOUREYES-YouTube-Thumbnail-Reference-System.git
cd FIXYOUREYES-YouTube-Thumbnail-Reference-System

# Avvia un server statico qualsiasi
python3 -m http.server 8080
```
Apri [http://localhost:8080](http://localhost:8080) nel browser.

---

## ✦ Autore & Filosofia del Progetto

Ideato, progettato e curato da **[Emanuele BDC](https://emaf205.com)** a Milano.  
Una dichiarazione intenzionale contro il rumore visivo effimero e l'omologazione plastica dell'AI.

Rilasciato sotto licenza open-source **[MIT License](LICENSE)**. Libero per educatori, saggisti, ricercatori e creator indipendenti.
