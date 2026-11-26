# design.md — "One Verb, a Whole World"
### Design system and build blueprint for an interactive, Nintendo-inspired presentation

> **Status:** v1.0 · 26 Nov 2026 · Ready for implementation
> **Companion files:** `assets/manifest.json` (every asset, with source URL and usage) · `scripts/fetch_assets.py` (downloads and organises the assets) · `src/styles/tokens.css` (all design tokens as CSS custom properties) · `reference-board.html` (live style tile + asset contact sheet)
>
> **Working assumption on content.** The brief fixes the look, the three games and the interaction model. It does not fix the argument. This document commits to one: *Nintendo builds each world around a single, generous verb (Capture, Climb, Rebuild), and the whole world exists to reward that verb.* Every visual and motion decision below supports that thesis. If the talk's argument changes, keep the structure (opening → three chapters → synthesis → close) and the two continuity devices (the **Thread** and the **Window**). Rewrite only the copy in §12.

---

## Contents

1. Project Overview and Creative Direction
2. Design Inspiration and Nintendo Visual Analysis
3. Overall Art Direction
4. Colour Palette and Design Tokens
5. Typography System
6. Layout and Grid System
7. Image and Asset Guidelines
8. Game Asset Research and Source Links
9. Storytelling and Narrative Principles
10. Slide Continuity and Visual Transitions
11. Motion and Animation Guidelines
12. Slide-by-Slide Animation Principles
13. Keyboard Navigation and Interaction
14. Technical Architecture and Recommended Technology
15. Accessibility and Performance Guidelines
16. Do's and Don'ts
17. Implementation Checklist

---

## 1. Project Overview and Creative Direction

### 1.1 What we are building
A 16-slide, browser-based presentation (about 12–15 minutes spoken). It runs full-screen at 16:9, is driven entirely by the keyboard, and plays like one continuous, directed piece rather than a stack of pages. It works offline once the assets have been downloaded.

### 1.2 The idea in one line
**"One verb, a whole world."** Super Mario Odyssey is built around *Capture*. Breath of the Wild is built around *Climb*. Pokémon Legends: Z-A is built around *Rebuild*. Each verb is small, and each world is huge because it keeps saying yes to that verb.

### 1.3 Creative direction: "The Red Thread"
The audience follows one red line through the whole talk.

- **The Thread** is a single continuous red stroke that lives above every slide. It never disappears; it changes shape. It is a route on a map, Cappy's throw arc, a climbing line up a cliff, the spire of a tower and, finally, the outline of a window closing.
- **The Window** is a single rounded-rectangle viewport, a nod to a handheld screen, that persists across slides. It grows, shrinks, moves and changes what it shows. Through it, the audience *looks into* each world.

Red is the narrator. The worlds supply their own colour. Nintendo's red therefore holds the frame (Thread, progress rail, section beam, opening and closing fields), and each game's palette lives only inside the Window and its imagery.

### 1.4 Personality (the three words every slide is checked against)
| Word | Means | Does not mean |
|---|---|---|
| **Friendly** | Rounded geometry, warm type, generous space, plain language | Childish, cartoon UI, bubbly fonts |
| **Confident** | Big type, one idea per slide, decisive cuts | Loud, busy, neon, "gamer" styling |
| **Curious** | Motion that reveals, the next idea foreshadowed | Spectacle for its own sake |

### 1.5 Audience and context
An informed audience (business school, product or design professionals) that knows the games loosely. Tone: premium keynote with a playful wink. Content density: **no more than 25 words on a slide** (excluding captions and labels).

---

## 2. Design Inspiration and Nintendo Visual Analysis

All observations below come from the live page at `https://www.nintendo.com/en-gb/`, measured in the browser (computed styles at a 1024 px viewport, 26 Nov 2026).

### 2.1 Measured facts
| Property | Observed value | Notes |
|---|---|---|
| Brand red (header, left rail) | `#E60012` (rgb 230,0,18) | Fills the whole header bar and the vertical icon rail. Used as a *frame*, not as a fill for content. |
| Action red (buttons, section beam) | `#FA3931` (rgb 250,57,49) | A slightly lighter, warmer red for interactive elements and the section-header "beam". |
| Deep red | `#BF0010` | Pressed/shadow red in the nav. |
| Page background | `#F5F6F7` | Cool off-white behind content. |
| Divider grey | `#E5E7EB` | The single most common colour on the page (borders). |
| Text greys | `#000000`, `#212427`, `#494C4F`, `#676A6D`, `#D4D7D9` | Black titles, graded greys for meta text. |
| Link/info blue | `#3860BE` | Rare and functional. |
| Typeface | **Fira Sans** 100–900, plus **Fira Mono** 400/500/700 | Applied to almost every element. Fira Sans is open-source (SIL OFL). |
| Section title | 24 px / 32 px, weight 700, black | Preceded by a **4 × 28 px red "beam"** (`#FA3931`, 2 px radius). This is the site's most distinctive typographic device. |
| Card title | 14–16 px, 600–700 | Short, sentence case. |
| Meta text | 11–12 px, 400 | Date and platform lines ("Nintendo Switch 2 \| 19/11/2026"). |
| Radii | 4 px (dominant, ~230 uses), 8 px, 20 px (pill buttons), 50% (avatars) | Soft corners everywhere; true pills only for buttons. |
| Shadows | `0 1px 10px rgba(0,0,0,.16)` (most common); `0 4px 20px rgba(10,10,10,.25)` (elevated) | Soft, diffuse and low. |
| Transitions | opacity 0.5 s ease (most common); box-shadow 0.3 s ease-out; `all 0.2s cubic-bezier(0.165,0.84,0.44,1)` | Short, quiet hover responses. The 0.165/0.84/0.44/1 curve (easeOutQuart) is the house feel. |
| Buttons | Pill (20 px radius), 14 px / 600, white on red or ink on grey | Sentence case ("Out now!"). |

### 2.2 Qualitative reading
1. **Red frame, calm interior.** The red header and left rail act like the bezel of a device. Inside, everything is white or near-white, and the product art supplies all the colour. *Lesson: red frames; art colours.*
2. **The art is the hero.** Key art is big, cropped boldly and usually bleeds to the edge of its container. Characters break out of their frames (Mario overlaps panels; cut-out renders sit over backgrounds).
3. **Rounded, but not bubbly.** Corners are soft (4–8 px) and type is upright and sturdy. There is no italic, no script and no novelty display face.
4. **Rhythm through rows.** Content sits in horizontal carousels with arrow affordances, so the site reads left to right like a shelf.
5. **Labels before titles.** Small meta labels (platform, date) give a quiet structure that lets titles stay short.
6. **Sparse motion.** Motion is opacity fades and gentle hover lifts. Delight comes from the art, not from the UI moving.
7. **Game pages change palette per game.** The Zelda page uses parchment and pattern textures and the Mario page uses postcard and sticker collage, while the frame and type system stay constant. *This is exactly the model for our chapters.*

### 2.3 Translation into presentation language
| Nintendo website principle | Our presentation equivalent |
|---|---|
| Red header and rail as a frame | Red **opening and closing fields** plus a persistent 4 px red **progress rail** |
| 4 × 28 px red section beam | The **Beam** marker before every chapter label, and the Thread's origin point |
| White sheet, art supplies colour | `--paper` canvas; chapter colour appears only inside the Window and imagery |
| Cut-out characters breaking frames | Character renders overlapping the Window edge (Odyssey and Z-A chapters) |
| Shelf carousels | **Specimen strips**: horizontal rows of cut-outs or kingdoms that pan, never boxed cards |
| Fira Sans hierarchy | Same family, pushed to keynote scale (up to 168 px) |
| easeOutQuart micro-motions | Our default `--ease-standard` curve |
| Per-game palettes inside one system | Chapter palettes (§4.3) inside one token system |

**What we deliberately do not take:** the header, nav icons, the Nintendo wordmark, the store/price UI, dense multi-card grids, the carousel arrow chrome, and any official logo used as decoration. This deck is *about* Nintendo; it must never look as if it is *by* Nintendo.

---

## 3. Overall Art Direction

### 3.1 The look in a paragraph
A bright, cool off-white stage. One red thread draws across it. A rounded window opens to show a game world in full colour, then travels, grows, splits into three and finally closes. Type is large, black and friendly (Fira Sans Heavy). Small mono labels give structure. Imagery is either a single confident full-bleed or a precisely cut-out character sitting on the stage. There is never a collage of thumbnails.

### 3.2 Visual vocabulary (the only seven things allowed on a slide)
1. **Paper**: the stage background (`--paper`, or `--night` in the Lumiose chapter).
2. **Thread**: one 6 px red stroke with round caps and a 14 px head dot.
3. **Window**: a rounded viewport (32 px radius at 1920 px) holding imagery.
4. **Cut-out**: a transparent PNG character or object, always grounded (sits on a baseline or overlaps the Window edge).
5. **Type**: headline, body or label. Nothing else.
6. **Beam**: the 6 × 40 px red marker (the scaled-up Nintendo section beam).
7. **Annotation**: a mono label plus a 1.5 px leader line, used to point at things inside imagery.

If a design needs an eighth element (an icon, a box, a badge or a decorative shape), it needs a written reason in a code comment.

### 3.3 Chapter moods
| Chapter | Game | Verb | Stage | Window contents | Mood |
|---|---|---|---|---|---|
| Opening | — | — | Red field → Paper | Empty, then a glimpse of all three | Anticipation |
| I | Super Mario Odyssey | **Capture** | Paper (`#F5F6F7`) | Bright, saturated kingdoms; cut-out Mario and Cappy | Playful, buoyant |
| II | Breath of the Wild | **Climb** | Parchment (`#EFE9DC`) | Painterly landscapes; concept sketches | Quiet, vast, contemplative |
| III | Pokémon Legends: Z-A | **Rebuild** | Shifts Paper → Night (`#12152A`) | City panoramas, day → night; trainer and Pokémon cut-outs | Urban, energetic, luminous |
| Synthesis | All three | — | Paper | Three windows → one | Clarity |
| Close | — | — | Paper → Red field | Window closes to a dot | Resolution |

### 3.4 Image treatment
- **No filters** (no duotone, blur or grain) on official art. The art keeps its own colour.
- **One scrim style** when type must sit on imagery: a linear gradient from `rgba(18,21,42,0.72)` to transparent, covering at most 45% of the image, always from the edge the text sits on.
- **Crops are bold.** Crop to a subject or horizon, never centre-crop by default. Every image in the manifest has a `focal` point (x%, y%) for `object-position`.
- **Logos are cropped out** of wallpapers and key art, or the asset is used only where the logo falls outside the Window.

---

## 4. Colour Palette and Design Tokens

### 4.1 Core palette (constant across the whole deck)
| Token | Hex | Role | Contrast notes |
|---|---|---|---|
| `--red-brand` | `#E60012` | Thread, opening/closing fields, progress fill | White on it: 4.8:1 (AA for body text) |
| `--red-action` | `#FA3931` | Beam marker, focus ring, Thread head glow | 3.7:1 on white: **large text and graphics only** |
| `--red-deep` | `#BF0010` | Pressed states, Thread shadow on red fields | — |
| `--ink` | `#111315` | Headlines and body on light stages | 18.5:1 on Paper |
| `--ink-2` | `#494C4F` | Secondary body text | 8.2:1 on Paper |
| `--ink-3` | `#676A6D` | Labels and captions | 5.4:1 on Paper (AA) |
| `--line` | `#E5E7EB` | Dividers, progress rail track | Non-text |
| `--line-strong` | `#D4D7D9` | Annotation leader lines on Paper | Non-text |
| `--paper` | `#F5F6F7` | Default stage | — |
| `--white` | `#FFFFFF` | Window frame ring, text on dark | — |
| `--night` | `#12152A` | Lumiose chapter stage | White on it: 17.6:1 |

`--ink` is deliberately a touch deeper than Nintendo's `#212427` because projected text needs extra weight.

### 4.2 Gradients
Only **one** gradient exists in the system, and it belongs to the narrative:

```css
--grad-mega: conic-gradient(from 210deg at 50% 50%,
  #5B4BDB 0deg, #D946EF 90deg, #22D3EE 200deg, #F6C343 290deg, #5B4BDB 360deg);
```

It is used only on slide 12 (the Mega Evolution / "transformation" beat), as a 2 px ring around the Window that rotates once. It is never used as a background. The scrim (§3.4) is functional, not decorative.

### 4.3 Chapter palettes (inside the Window, labels and data only)
These are original values chosen to sit alongside each game's art. They are not sampled brand colours.

| Chapter | Token | Hex | Use |
|---|---|---|---|
| I · Capture | `--cap-sky` | `#3D9BE9` | Chapter label, data highlight |
| | `--cap-moon` | `#F6C343` | Small accents (≤ 2% of the slide area) |
| | `--cap-stage` | `#F5F6F7` | Stage (= Paper) |
| II · Climb | `--wild-teal` | `#2E9AA8` | Chapter label, route nodes, highlight |
| | `--wild-grass` | `#6E8B3D` | Secondary data colour |
| | `--wild-parchment` | `#EFE9DC` | Stage |
| | `--wild-ink` | `#1E2A2C` | Text on parchment (15.6:1) |
| III · Rebuild | `--prism-violet` | `#5B4BDB` | Chapter label, highlight (6.0:1 on white) |
| | `--prism-lamp` | `#FFB547` | Lamp glows, night accents |
| | `--prism-night` | `#12152A` | Stage after the day→night turn |
| | `--prism-day` | `#EAF2FB` | Stage before the turn |

### 4.4 Combination rules
1. **The red rule:** at most **one** red element plus the Thread on any slide (for example the Beam, or a highlighted word). Never set red body text.
2. **The chapter colour lives in one place per slide:** either the chapter label or one data highlight, never both.
3. **Never place `--red-action` text on chapter imagery.** Use white on the scrim.
4. **On Night,** the Thread switches to `--red-action` (more luminous) with `filter: drop-shadow(0 0 8px rgba(250,57,49,.55))`.
5. **Minimum contrast:** body ≥ 4.5:1 and large type (≥ 40 px at 1920) ≥ 3:1, checked against the actual pixel area behind the text.

### 4.5 Full token file (`src/styles/tokens.css`)
The complete file ships alongside this document. Key excerpt:

```css
:root {
  /* colour — core */
  --red-brand:#E60012; --red-action:#FA3931; --red-deep:#BF0010;
  --ink:#111315; --ink-2:#494C4F; --ink-3:#676A6D;
  --line:#E5E7EB; --line-strong:#D4D7D9;
  --paper:#F5F6F7; --white:#FFFFFF; --night:#12152A;
  /* chapter colours */
  --cap-sky:#3D9BE9; --cap-moon:#F6C343;
  --wild-teal:#2E9AA8; --wild-grass:#6E8B3D; --wild-parchment:#EFE9DC; --wild-ink:#1E2A2C;
  --prism-violet:#5B4BDB; --prism-lamp:#FFB547; --prism-night:#12152A; --prism-day:#EAF2FB;
  /* semantic (swapped per chapter via [data-chapter]) */
  --stage:var(--paper); --text:var(--ink); --text-2:var(--ink-2); --accent:var(--red-action);
  /* geometry — the stage is a fixed 1920×1080 box scaled with transform (§6.1), so 1 design px = 1px */
  --u: 1px;
  --r-xs:calc(4*var(--u)); --r-sm:calc(8*var(--u)); --r-pill:calc(20*var(--u));
  --r-window:calc(32*var(--u)); --r-full:9999px;
  --shadow-1:0 calc(1*var(--u)) calc(10*var(--u)) rgba(0,0,0,.16);
  --shadow-2:0 calc(4*var(--u)) calc(20*var(--u)) rgba(10,10,10,.25);
  /* motion */
  --ease-standard:cubic-bezier(.165,.84,.44,1);   /* Nintendo UK's easeOutQuart */
  --ease-emphasis:cubic-bezier(.2,0,0,1);         /* big moves, Window FLIP */
  --ease-exit:cubic-bezier(.4,0,1,1);
  --ease-inout:cubic-bezier(.65,0,.35,1);         /* Thread morphs */
  --d-instant:120ms; --d-quick:200ms; --d-base:320ms; --d-slow:560ms; --d-scene:900ms;
}
[data-chapter="wild"]  { --stage:var(--wild-parchment); --text:var(--wild-ink); --accent:var(--wild-teal); }
[data-chapter="prism"] { --accent:var(--prism-violet); }
[data-chapter="prism"][data-phase="night"] { --stage:var(--night); --text:#fff; --text-2:#C9CCE0; }
```

---

## 5. Typography System

### 5.1 Typefaces
| Role | Family | Weights | Source | Why |
|---|---|---|---|---|
| Primary (display + text) | **Fira Sans** | 400, 600, 800, 900 | Self-hosted woff2 (SIL OFL) via `@fontsource/fira-sans` | The face Nintendo UK actually uses. It is friendly, sturdy and legible when projected, and it ties the deck to the reference honestly without copying any logo or lettering. |
| Labels / data | **Fira Mono** | 500 | `@fontsource/fira-mono` | Also loaded by Nintendo UK. Gives labels a precise "game HUD" crispness without gaming clichés. |

Do not use Nintendo's own logotype fonts, the Pokémon or Zelda title lettering, or any "pixel" font.

### 5.2 Type scale (at the 1920 × 1080 design size; multiply by `--u`)
| Token | Size / line height | Weight | Tracking | Use |
|---|---|---|---|---|
| `display` | 168 / 0.92 | 900 | −0.035em | Title slide and chapter verbs ("Capture.") |
| `h1` | 104 / 1.00 | 800 | −0.025em | One-idea statements |
| `h2` | 68 / 1.06 | 800 | −0.02em | Slide headlines |
| `h3` | 44 / 1.15 | 700 | −0.01em | Sub-points, triptych titles |
| `body-l` | 34 / 1.38 | 400 | 0 | Lead sentence (max 2 lines) |
| `body` | 28 / 1.45 | 400 | 0 | Supporting text (max 3 lines) |
| `label` | 20 / 1.2 | Mono 500 | +0.06em, UPPERCASE | Chapter labels, annotations, slide counter |
| `caption` | 18 / 1.35 | 400 | +0.005em | Image credits, sources |
| `data-xl` | 220 / 0.9 | 900 | −0.04em, tabular | One big number |

Floor rule: nothing below **18 px at 1920** (≈ 14 px at 1440 wide). Captions are the only 18 px text.

### 5.3 Rules
- **Sentence case** everywhere except mono labels (as on Nintendo UK: "Out now!", not "OUT NOW!").
- **Left-aligned** by default. Centre only on the title, the chapter-verb slides and the closing slide.
- **Measure:** body text 28–52 characters per line; headlines no more than 3 lines.
- **Headline punctuation:** chapter verbs end with a full stop ("Climb.") and give the deck its rhythm. Other headlines have no terminal punctuation.
- **Emphasis:** colour, not italics. One emphasised word per slide maximum, set in `--accent` (only when it is ≥ 44 px).
- **Numerals:** `font-variant-numeric: tabular-nums` on data and the counter.
- **Line breaks are designed:** use `text-wrap: balance` on headlines and `<br>` only where the copy deck specifies.

### 5.4 The Label + Beam lockup (signature component)
```
▌ CHAPTER II · CLIMB          ← 6×40 Beam (--red-action, r=3) + 16px gap + label (Fira Mono 500, 20/24, +0.06em)
```
This scales up Nintendo UK's section header (4 × 28 beam + 24 px bold title). It appears at the top-left safe-area corner of every content slide and is the anchor point where the Thread can start. **The Beam is always `--red-action`** (red frames). The label text takes the chapter colour (`--accent`), which counts as that slide's one use of chapter colour (§4.4). Exceptions: in Chapter I the label is `--ink-3`, so red isn't doubled, and on full-bleed imagery it is white.

---

## 6. Layout and Grid System

### 6.1 Canvas
- **Aspect ratio:** 16:9, fixed. Design size **1920 × 1080**.
- **Scaling:** the stage is a 1920 × 1080 box scaled by `transform: scale()` to fit the viewport (letterboxed in `--stage` colour). Lay out internally in design pixels so that compositions never reflow.
- **Safe area:** 120 px left/right and 96 px top/bottom. The progress rail sits in the bottom 24 px outside the safe area.

### 6.2 Grid
- 12 columns · gutter 24 px · column width 118 px · content width 1680 px.
- Baseline: 8 px. Every vertical position snaps to multiples of 8.
- Named lines (CSS Grid): `full-start | safe-start | col-1 … col-12 | safe-end | full-end`. Full-bleed imagery uses `full-*`; everything else uses `col-*`.

### 6.3 Spacing scale
`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128 · 192` (tokens `--s-1` … `--s-11`).
- Label → headline: 32
- Headline → body: 32
- Body → body: 24
- Text block → image edge: at least 64
- Annotation label → leader line: 8

### 6.4 Maximum widths
- Headline: 10 columns (1468 px), statement slides only. Default is 7 columns (1020 px).
- Body: 5 columns (710 px).
- Window: at most full bleed; never smaller than 3 columns × 300 px tall (below that it becomes a "thumbnail", which is banned).

### 6.5 Layout archetypes (choose one per slide; no archetype on more than 4 slides)
| Code | Name | Composition | Image : text area |
|---|---|---|---|
| **A** | Window right | Text cols 1–5, Window cols 6–12, vertically centred | 65 : 35 |
| **B** | Full bleed | Window fills 1920 × 1080 (radius animates to 0); text on scrim, bottom-left | 100 : overlay |
| **C** | Statement | Type only, cols 1–10; the Thread does the visual work | 0 : 100 |
| **D** | Specimen strip | A row of 4–10 cut-outs on a shared baseline at y = 760; headline above | 70 : 30 |
| **E** | Annotated world | Full or near-full Window with 2–4 annotations (mono label plus leader) | 90 : 10 |
| **F** | Triptych | Three equal Windows (cols 1–4, 5–8, 9–12), titles beneath | 75 : 25 |
| **G** | Character break | Window cols 5–12, cut-out character overlapping the Window's left edge by 15–25% of its width | 70 : 30 |

### 6.6 Balance rules
- One focal point per slide. If there are two, one must be at least 3× larger.
- Text never overlaps a character's face.
- The Thread never crosses a text block's bounding box. It can pass behind cut-outs (z-order: stage < Window < Thread < cut-outs < text).

---

## 7. Image and Asset Guidelines

### 7.1 Asset roles
| Role | Min source size | Format in build | Where |
|---|---|---|---|
| **Hero / full bleed** | 1920 px wide (1280 px accepted for Odyssey screenshots, never scaled above 1.5×) | AVIF + WebP fallback, 1920 and 960 widths | Archetypes B and E |
| **Window image** | 1280 px wide | AVIF/WebP, 1440 and 720 | Archetypes A, F and G |
| **Cut-out** | 400 px tall | WebP with alpha (AVIF alpha where supported) | Archetypes D and G |
| **Supporting** | 600 px wide | WebP | Small windows on slides 6, 9 and 12 only |
| **Reference only** | any | not shipped | Mood and colour, never on a slide |

### 7.2 Processing pipeline (run once, after `fetch_assets.py`)
1. Download originals to `assets/_originals/<game>/…` (never edit these).
2. Generate derivatives with `sharp` (Node) into `public/img/<game>/<id>-<w>.<avif|webp>`.
3. Record `focal`, `alt` and `credit` in `manifest.json`. The build reads these into `<img>` attributes.
4. Crop logos out of wallpapers and key art during this step (crop boxes are defined in the manifest `crop` field where needed).

### 7.3 Folder structure
```
nintendo-deck/
├─ design.md
├─ reference-board.html
├─ assets/
│  ├─ manifest.json
│  └─ _originals/
│     ├─ odyssey/   key-art/  characters/  captures/  kingdoms/  screenshots/
│     ├─ botw/      key-art/  wallpapers/  screenshots/  concept-art/
│     └─ za/        key-art/  illustrations/  characters/  pokemon/  screenshots/  city/
├─ public/img/…            (generated derivatives)
├─ scripts/
│  ├─ fetch_assets.py
│  └─ build_images.mjs
└─ src/ (see §14)
```
Filenames are `<game>-<role>-<subject>[-nn].<ext>`, for example `botw-screenshot-lake-cliffs-09.png` or `za-pokemon-mega-gyarados.png`.

### 7.4 Credit line
Every slide that shows game imagery carries a caption in the bottom-right safe-area corner:
`Images: © Nintendo` · `© Nintendo` · `© Pokémon / Nintendo / Creatures / GAME FREAK`
Caption style: 18 px, `--ink-3` (or 70% white on Night), right-aligned.

### 7.5 Usage and licensing (read before sharing the deck)
- Every asset here is **copyright of its owner** (Nintendo; for Pokémon: The Pokémon Company / Nintendo / Creatures Inc. / GAME FREAK inc.). The URLs are public pages on official sites. **That does not grant a licence to reuse.**
- These are **promotional web assets, not a press kit.** No reuse licence is attached to them. Treat the deck as a **private or educational presentation** (for example a classroom or internal talk) with clear credits. Do not publish it on the open web, sell it, or use it in marketing without permission.
- Nintendo's *Game Content Guidelines for Online Video & Image Sharing Platforms* (updated Sept 2024) are the closest published policy. They cover gameplay footage and screenshots shared on video/image platforms with your own creative input, and they say that mere copies of promotional videos or art collections fall outside the guidelines. They are not a licence for decks. Source: https://www.nintendo.co.jp/networkservice_guideline/en/index.html
- **Higher-resolution official art** (for example print-quality Z-A key art) sits behind media accounts: Nintendo UK press (accredited media) and **press.pokemon.com** (The Pokémon Company International press site, registration required). Request access there if you need more than the web sizes below.
- **Never** use official game logos, the Nintendo wordmark or the Switch logo as decoration. Set titles in Fira Sans.
- *I'm not a lawyer.* If the deck will be shown publicly or recorded and posted, check with your institution's copyright office or ask the rights holders.

### 7.6 Banned imagery
Fan art, watermarked images, wiki or fan-site re-uploads, AI-generated "Nintendo-style" art, stock photos of controllers or consoles, screenshots with UI overlays you didn't choose, and any image under the minimum size for its role.

---

## 8. Game Asset Research and Source Links

All URLs below were opened and measured in a browser on **26 Nov 2026**. The dimensions are the files' natural pixel sizes. `manifest.json` holds the machine-readable version with focal points, alt text and target paths. Base paths are abbreviated as follows:

- **`NUK-SMO`** = `https://www.nintendo.com/eu/media/images/08_content_images/games_6/nintendo_switch_7/nswitch_supermarioodyssey_1/`
- **`NUK-SMO-SS`** = `https://www.nintendo.com/eu/media/images/06_screenshots/games_5/nintendo_switch_6/nswitch_supermarioodyssey/`
- **`NUK-BOTW`** = `https://www.nintendo.com/eu/media/images/08_content_images/games_6/nintendo_switch_7/nswitch_thelegendofzeldabreathofthewild/NSwitch_TheLegendOfZeldaBreathOfTheWild_`
- **`NUK-BOTW-SS`** = `https://www.nintendo.com/eu/media/images/06_screenshots/games_5/nintendo_switch_6/nswitch_thelegendofzeldabreathofthewild/NSwitch_TheLegendOfZeldaBreathOfTheWild_`
- **`NUK-ZA`** = `https://www.nintendo.com/eu/media/images/08_content_images/games_6/nintendo_switch_21/pokemonlegendszanintendoswitch2edition_1/CI_NSwitch_Pokemon_Legends_ZA_NS2_`
- **`NUK-ZA-A`** = `https://www.nintendo.com/eu/media/images/assets/nintendo_switch_2_games/pokemonlegendszanintendoswitch2edition/`
- **`PLZA`** = `https://legends.pokemon.com`
- **`NUK-SHARE`** = `https://www.nintendo.com/eu/media/images/10_share_images/games_15/`

**Source pages (open these to see each asset in context):**
- Super Mario Odyssey, Nintendo UK: https://www.nintendo.com/en-gb/Games/Nintendo-Switch-games/Super-Mario-Odyssey-1173332.html
- The Legend of Zelda: Breath of the Wild, Nintendo UK: https://www.nintendo.com/en-gb/Games/Nintendo-Switch-games/The-Legend-of-Zelda-Breath-of-the-Wild-1173609.html
- Pokémon Legends: Z-A (Switch 2 Edition), Nintendo UK: https://www.nintendo.com/en-gb/Games/Nintendo-Switch-2-Edition/Pokemon-Legends-Z-A-Nintendo-Switch-2-Edition-2827849.html
- Pokémon Legends: Z-A official site (The Pokémon Company): https://legends.pokemon.com/en-gb (subpages `/story-world/lumiose-city` and `/story-world/characters`)

**URL pattern note (Nintendo UK screenshots):** gallery thumbnails end in `_TM_Standard.jpg/png` (225 px). Removing `_TM_Standard` gives the full-resolution file. This was verified for the files marked ✓.

### 8.1 Super Mario Odyssey
| ID | Asset | URL | Size | Recommended use | Suitability |
|---|---|---|---|---|---|
| `smo-mario-cappy` | Mario mid-throw with Cappy, transparent cut-out | `NUK-SMO` `overview_mario_cappy.png` | 919×800 | **Chapter I opener (slide 4)**: the Thread becomes Cappy's arc | Cut-out / hero |
| `smo-meetcappy-keyvis` | Mario and Cappy key visual, cut-out | `NUK-SMO` `meetcappy_keyvis.png` | 817×846 | Backup for slide 4; synthesis triptych | Cut-out |
| `smo-mario-standing` | Mario full-body render, cut-out | `NUK-SMO` `meetcappy_super_mario.png` | 651×725 | Slide 5 "before capture" state | Cut-out |
| `smo-cappy-badge` | Cappy round badge illustration | `NUK-SMO` `meetcappy_badge_cappy.png` | 430×431 | Thread head substitute on slide 4 (optional, ≤ 64 px) | Decorative (small) |
| `smo-capture-goomba` … `-cheep-cheep` | 10 capture-form cut-outs: Goomba, Bullet Bill, Sherm, Hammer Bro, Moe-Eye, Chain Chomp, Uproot, T-Rex, Lava Bubble, Cheep Cheep | `NUK-SMO` `capture_character_<name>.png` (`goomba`, `bullet_bill`, `sherm`, `hammer_bro`, `moe_eye`, `chain_chomp`, `uproot`, `t_rex`, `lava_bubble`, `cheep_cheep`) | 739 wide × 340–736 | **Slide 5 specimen strip** (use 6) | Cut-out |
| `smo-capture-screen-*` | Matching in-game capture screenshots | `NUK-SMO` `screen_capture_<name>.jpg` | 740×416 | Slide 5 step-through: the Window shows the captured form in play | Supporting |
| `smo-kingdom-*` | 8 kingdom postcards: Cap, Cascade, Sand, Wooded, Metro, Snow, Seaside, Luncheon | `NUK-SMO` `<cap\|cascade\|sand\|wooded\|metro\|snow\|seaside\|luncheon>_header.jpg` | 705×485 | **Slide 6 "toybox" strip** | Supporting (do not go full bleed) |
| `smo-ss-01` ✓ | New Donk City street scene with taxis | `NUK-SMO-SS` `NSwitch_SuperMarioOdyssey_01.jpg` | 1280×720 | Slide 6 Window; synthesis triptych | Window image |
| `smo-ss-02` | The Odyssey airship over a sunlit landscape | `NUK-SMO-SS` `NSwitch_SuperMarioOdyssey_02.jpg` | 1280×720 (pattern) | Slide 3 glimpse; slide 13 | Window image |
| `smo-ss-08` | Aerial view of New Donk City | `NUK-SMO-SS` `NSwitch_SuperMarioOdyssey_08.jpg` | 1280×720 (pattern) | Slide 6 alternative | Window image |
| `smo-ss-10` | Luncheon Kingdom, candy-coloured food landscape | `NUK-SMO-SS` `NSwitch_SuperMarioOdyssey_10.jpg` | 1280×720 (pattern) | Slide 6 strip end-card | Window image |
| `smo-ss-01…26` | Full official gallery (26 screenshots) | `NUK-SMO-SS` `NSwitch_SuperMarioOdyssey_NN.jpg` (01 and 14 verified ✓) | 1280×720 | Curate on the reference board | Window image |
| `smo-share-2x1` ✓ | Wide key art banner (includes game logo) | `NUK-SHARE` `nintendo_switch_4/H2x1_NSwitch_SuperMarioOdyssey.jpg` | 2000×1000 | **Reference only** (logo); mood and colour | Reference |
| `smo-team-up-city` | Mario in the city (overview art) | `NUK-SMO` `overview_team_up_city.jpg` | 900×506 | Spare | Supporting |

*Resolution caveat:* Nintendo UK's Odyssey gallery tops out at 1280×720. For full-bleed use, keep Odyssey imagery inside a Window (≤ 1440 px displayed). That matches the chapter's "toybox" framing anyway.

### 8.2 The Legend of Zelda: Breath of the Wild
| ID | Asset | URL | Size | Recommended use | Suitability |
|---|---|---|---|---|---|
| `botw-wp-01` ✓ | Link on a cliff overlooking Hyrule at sunrise; game logo upper right | `NUK-BOTW` `wp_desktop_01.jpg` | 2560×1440 | **Slide 7 chapter opener**, cropped to exclude the logo (crop box in manifest) | Hero / full bleed |
| `botw-wp-06` ✓ | Link with his horse at dusk; logo left | `NUK-BOTW` `wp_desktop_06.jpg` | 2560×1440 | Slide 13 triptych (crop right half) | Hero |
| `botw-wp-02…05` ✓ | Wallpapers: dark battle scene; Zelda portrait; the Champions group; Zelda and Link on white | `NUK-BOTW` `wp_desktop_0N.jpg` | 2560×1440 | Spare / reference (logos present) | Hero (crop) |
| `botw-ss-09` ✓ | Lake and cliffs under a bright sky, no characters | `NUK-BOTW-SS` `09.png` | 1920×1080 | **Slide 8 annotated world** (the route is drawn across it) | Hero / full bleed |
| `botw-ss-10` ✓ | Elevated view over a village and valley | `NUK-BOTW-SS` `10.png` | 1920×1080 | Slide 8 alternative | Hero |
| `botw-ss-07` | Link on horseback through tall grass | `NUK-BOTW-SS` `07.png` | 1920×1080 (pattern) | Slide 9 Window | Window image |
| `botw-ss-01` ✓ | Zelda close-up in a forest | `NUK-BOTW-SS` `01.png` | 1920×1080 | Spare | Window image |
| `botw-ss-05` ✓ | Link and Zelda in a forest | `NUK-BOTW-SS` `05.png` | 1920×1080 | Spare | Window image |
| `botw-ss-08` | Fiery combat scene | `NUK-BOTW-SS` `08.png` | 1920×1080 (pattern) | **Slide 9** "fire" node | Supporting |
| `botw-concept-01…08` | 8 official concept-art sheets: weapons, pack horses, Link outfit studies, Guardian, Hylian costume sheet, deer studies, creature/structure study, shrine | `NUK-BOTW` `Extras_ConceptArt_img_0N.png` | 869×512 | **Slide 9 "sketchbook"** (use 03, 04, 06, 08) | Supporting |
| `botw-share-2x1` ✓ | Wide key art (includes logo) | `NUK-SHARE` `nintendo_switch_4/H2x1_NSwitch_TheLegendOfZeldaBreathOfTheWild.jpg` | 2000×1000 | Reference only | Reference |
| `botw-pattern-white` | Pattern tile used on the official page | `NUK-BOTW` `bg_pattern_white.png` | 590×590 | **Reference only.** Do not reuse; design textures are not part of our system | Reference |

### 8.3 Pokémon Legends: Z-A
| ID | Asset | URL | Size | Recommended use | Suitability |
|---|---|---|---|---|---|
| `za-ss-01` ✓ | Prism Tower at sunset above green hills | `NUK-ZA-A` `nswitch2_pokemonlegendszanintendoswitch2edition/NSwitch2_PokemonLegendsZANintendoSwitch2Edition_01.jpg` | 1920×1080 | **Slide 10 chapter opener**: the Thread becomes the tower's spire | Hero / full bleed |
| `za-ss-02…05` ✓ | Trainer running through a park; rooftop traversal; trainer Mega Evolution pose; glowing Mega Evolved Pokémon | same path, `_02` to `_05` | 1920×1080 | Slides 12 and 13 | Hero / Window |
| `za-kv` ✓ | Key visual: trainers and partner Pokémon at night in Lumiose (check corners for logo) | `NUK-ZA-A` `16x9_HP_NSwitch2_PokemonLegendsZANS2Ed_KV_GB_en.jpg` | 1920×1080 | Slide 13 triptych; slide 3 glimpse | Hero |
| `za-ill-day` ✓ | Official illustration: Lumiose street by day, trainers and Pokémon | `NUK-ZA` `Illustration_Day.jpg` | 1350×777 | **Slide 11 day state** | Window image |
| `za-ill-night` ✓ | Same composition at night | `NUK-ZA` `Illustration_Night.jpg` | 1350×777 | **Slide 11 night state** (wipe from day) | Window image |
| `za-city-panorama` ✓ | City panorama with Prism Tower | `PLZA` `/images/pages/story-world/characters/bg-your-character-xxl-2x.jpg` | 2881×1460 | Slide 11 alternative; slide 15 backdrop | Hero / full bleed |
| `za-map` ✓ | Illustrated map of Lumiose City | `PLZA` `/images/pages/story-map/lumiose-map-2x.jpg` | 2336×1642 | **Slide 11 step 3**: the Thread traces a route across the map | Hero / annotated |
| `za-story-header` ✓ | Wide city header image | `PLZA` `/images/pages/story-map/map-story-header-xxl-2x.jpg` | 2884×1294 | Spare full bleed | Hero |
| `za-story-1`, `za-story-4` ✓ | Large city scenes | `PLZA` `/images/pages/story-map/map-story-img-1-2x.jpg`, `…-img-4-2x.jpg` | 2880×1672 | Spare full bleed | Hero |
| `za-trainers` ✓ | Player characters, cut-out | `PLZA` `/images/pages/story-world/characters/character-your-character-xxl-2x.png` | 1370×1356 | **Slide 12** character break | Cut-out |
| `za-starters` ✓ | Chikorita, Tepig and Totodile individual cut-outs | `NUK-ZA` `Starter_Chikorita.png`, `Starter_Tepig.png`, `Starter_Totodile.png` | 440×411 each | Slide 11 (small, grounded on the street baseline) | Cut-out |
| `za-mega-sequence` ✓ | Magikarp → Gyarados → Mega Gyarados cut-outs | `NUK-ZA` `Mega_Anim_Magikarp.png` (297×298), `Mega_Anim_Gyarados.png` (450×451), `Mega_Anim_Mega_Gyarados.png` (525×525) | — | **Slide 12** transformation beat (the only Mega-gradient moment) | Cut-out |
| `za-characters-bg` ✓ | Café street background | `NUK-ZA` `Characters_bg.jpg` | 1500×844 | Spare | Window image |
| `za-mega-dimension-bg` ✓ | Swirling portal (Mega Dimension DLC) | `NUK-ZA` `MD_Background.jpg` | 1920×1359 | **Reference only** (too dramatic for our restraint rules) | Reference |
| `za-cast-*` ✓ | Character portraits: AZ, Lida, Naveen, Jacinthe and others (pentagon frame baked in) | `PLZA` `/static-assets/content/character-images/<name>-2x.png` | 722×722 | Not used (baked-in frame clashes with our Window); reference | Reference |
| `za-keyart-press` | Official high-resolution key art (print size) | **press.pokemon.com** (media registration required) | up to print size | Use if available instead of `za-kv` | Hero |

### 8.4 Curation shortlist (what the deck actually uses)
These are the asset IDs the slide specs in §12 call for; everything else in the tables is a spare or reference. (Group IDs expand in `manifest.json`: `za-starters` → `za-starter-chikorita/-tepig/-totodile`; `za-mega-sequence` → `za-mega-magikarp/-gyarados/-mega-gyarados`. `za-keyart-press` is press-site only and not in the manifest.) `smo-mario-cappy`, `smo-mario-standing`, six `smo-capture-*` cut-outs, `smo-capture-screen-*` (6), `smo-kingdom-*` (8), `smo-ss-01`, `smo-ss-02`, `botw-wp-01`, `botw-wp-06`, `botw-ss-09`, `botw-ss-07`, `botw-concept-03/04/06/08`, `za-ss-01`, `za-ss-04`, `za-kv`, `za-ill-day`, `za-ill-night`, `za-map`, `za-trainers`, `za-starters`, `za-mega-sequence`, `za-city-panorama`.

---

## 9. Storytelling and Narrative Principles

### 9.1 Structure (5 movements, 16 slides)
| Movement | Slides | Job | Emotional beat |
|---|---|---|---|
| **Opening** | 1–3 | Set the question: why do some worlds pull us in? Introduce the Thread and the Window | Curiosity |
| **I · Capture** (Odyssey) | 4–6 | One verb turns everything into a toy | Delight |
| **II · Climb** (BotW) | 7–9 | One verb turns everything into a destination | Awe |
| **III · Rebuild** (Z-A) | 10–12 | One verb turns a city into a shared home | Energy |
| **Synthesis + Close** | 13–16 | The pattern, the takeaway, the closing image | Clarity → resolution |

### 9.2 Copy deck (final on-screen text)
| # | Label | Headline | Support (≤ 20 words) |
|---|---|---|---|
| 1 | — | **One verb, a whole world.** | How Nintendo designs for curiosity |
| 2 | THE QUESTION | Why do some worlds make you *want* to look around the corner? | — |
| 3 | THE IDEA | Great worlds are built around one generous verb. | Three games. Three verbs. One pattern. |
| 4 | CHAPTER I · ODYSSEY | **Capture.** | Throw your cap; become what it lands on. |
| 5 | CAPTURE | Every creature is a new pair of hands. | Each capture brings its own moves, and its own way to see the world. |
| 6 | CAPTURE | The world is a toybox, not a level. | Kingdoms built to be played with in any order you like. |
| 7 | CHAPTER II · BREATH OF THE WILD | **Climb.** | If you can see it, you can reach it. |
| 8 | CLIMB | The horizon is the menu. | Every peak you see is a choice you can make. |
| 9 | CLIMB | Systems, not scripts. | Fire, wind and metal follow rules, so players invent their own solutions. |
| 10 | CHAPTER III · Z-A | **Rebuild.** | A city redesigned for people and Pokémon. |
| 11 | REBUILD | One city, two shifts. | Day is for exploring. Night is for battling. |
| 12 | REBUILD | Transformation, in real time. | Battles happen in the street, as they unfold, with no menus. |
| 13 | THE PATTERN | Capture. Climb. Rebuild. | Each world says "yes" to one verb, again and again. |
| 14 | WHY IT WORKS | Small verb · Big permission · Constant reward | — |
| 15 | THE TAKEAWAY | Design the verb first. The world will follow. | — |
| 16 | — | **Go explore.** | Thank you |

*Copy rules:* the deck deliberately contains no statistics. If you add any (sales, review scores, number of captures or shrines), source each one from Nintendo or The Pokémon Company (for example Nintendo IR materials) and put the source in the slide caption.

### 9.3 Narrative devices
1. **Rule of three, visible:** the three verbs appear as one line of type on slide 3. They become chapter openers 4, 7 and 10, then reassemble on slide 13. The audience sees the structure being built.
2. **Setup → payoff:** slide 3 shows three tiny glimpses in the Window; each chapter opener "zooms into" one of them. Slide 13 zooms back out to all three.
3. **One question, answered last:** slide 2 asks "why look around the corner?" and slide 15 answers it with "Design the verb first."
4. **The verb is the headline:** chapter openers are a single word, at display size, ending with a full stop.

---

## 10. Slide Continuity and Visual Transitions

### 10.1 The two persistent actors
Both live in a **persistent layer** above the slide stack (see §14.3). Slides never own them; slides only *direct* them.

**THE THREAD**
- One SVG `<path id="thread">` in a 1920 × 1080 viewBox. Stroke `--red-brand`, 6 px, `stroke-linecap: round`, no fill.
- A **head** (`<circle r=7>`) rides at the leading end, via MotionPath or by reading `getPointAtLength`.
- Each slide declares a `thread` object: `{ d: "<svg path>", draw: [from%, to%], mode: "morph" | "redraw" | "hold" }`.
- **morph** (within a chapter): MorphSVG from the previous `d` to the new one, 900 ms, `--ease-inout`.
- **redraw** (between chapters): erase from the tail (the previous path draws to 100% → 100%, 400 ms `--ease-exit`), then draw the new path from 0 (700 ms `--ease-emphasis`). The head leads.
- **hold**: no change.

**THE WINDOW**
- A single `<div id="window">` with `border-radius: var(--r-window)`, `overflow: hidden`, `box-shadow: var(--shadow-1)` and a 2 px inner white ring (`outline: 2px solid #fff; outline-offset: -2px`).
- Each slide places an invisible **anchor** element (`<div data-window-anchor>`) in its layout. On each slide change, GSAP **Flip** moves and resizes `#window` from its current rect to the new anchor's rect (700 ms, `--ease-emphasis`). Border-radius goes to 0 when the anchor has `data-bleed`.
- Contents: `#window` holds up to two `<img>` layers (`.win-a`, `.win-b`). A new image loads into the hidden layer and crossfades in (400 ms) *during* the Flip, so the frame moves while its view changes. This is what makes the transitions feel like travel rather than cuts.
- `data-window="hidden"` collapses it to the Thread's head point (scale → 0 at that point, 500 ms).

### 10.2 Transition map
| From → To | What carries over | Transition |
|---|---|---|
| 1 → 2 | Red field shrinks into the bottom **progress rail**; the Thread was drawn on red and remains on Paper | Field collapse (900 ms) |
| 2 → 3 | The Thread's end opens into the Window (the Window grows from the head dot) | Window birth |
| 3 → 4 | The Window holds three glimpses; the Odyssey glimpse expands, the others fall away | Flip expand |
| 4 → 5 | The Thread's Cappy-arc morphs into a baseline under the capture strip | Morph |
| 5 → 6 | Baseline → horizontal "track" under the kingdom postcards | Morph + strip pan |
| 6 → 7 | Chapter change: the Thread redraws as a horizon line; the Window grows to full bleed (Hyrule) | Redraw + Flip to bleed |
| 7 → 8 | Horizon line rises into a climbing route across the same landscape (the image stays; only the Thread changes) | Morph |
| 8 → 9 | Route compresses into a triangle (fire / wind / metal); the Window shrinks to the right | Morph + Flip |
| 9 → 10 | Chapter change: the Thread redraws vertically as the Prism Tower's spire; the Window goes full bleed (sunset) | Redraw + Flip |
| 10 → 11 | Spire bends into a street-level route; the stage turns from Paper to Night midway through slide 11 | Morph + stage colour |
| 11 → 12 | Route coils into a ring around the Mega sequence | Morph |
| 12 → 13 | The Window splits into three (the Flip of one element into three anchors uses clones; see §14.5) | Split |
| 13 → 14 | The three Thread branches merge into a single line under three words | Morph |
| 14 → 15 | Line straightens and moves to underline "the verb" | Morph |
| 15 → 16 | The Window traces the Thread back into a dot; the progress rail expands to a full red field | Collapse (bookend of 1 → 2) |

### 10.3 Continuity rules
1. Every transition must move at least one persistent element (Thread or Window). Pure cross-fades between slides are banned except in reduced-motion mode.
2. Imagery within a chapter changes **inside** the Window; the stage stays put.
3. The stage colour changes only at chapter boundaries (Paper → Parchment at 6→7; Parchment → Prism-day at 9→10; Prism-day → Night inside 11; Night → Paper at 12→13).
4. **Backwards navigation** plays the inverse timeline (`tl.reverse()` with exits at 0.8× duration), so the story rewinds rather than jumps.

---

## 11. Motion and Animation Guidelines

### 11.1 Motion principles
1. **Motion explains.** Each animation answers "what changed, and why does it matter?"
2. **One lead, one support.** On any beat, one element moves prominently and at most one other supports it.
3. **Travel over teleport.** Persistent elements move between states; they do not disappear and reappear.
4. **Settle quickly.** Everything is in place within **1.2 s** of a keypress. Loops are slow and small.
5. **Nintendo restraint.** Opacity and position first (as on Nintendo UK). Scale is used sparingly; rotation is reserved for Cappy and the Mega ring.

### 11.2 Duration and easing tokens
| Token | ms | Easing | For |
|---|---|---|---|
| `instant` | 120 | `--ease-standard` | Focus rings, counter tick |
| `quick` | 200 | `--ease-standard` | Label fades, annotation dots |
| `base` | 320 | `--ease-standard` | Text reveals (per line) |
| `slow` | 560 | `--ease-emphasis` | Cut-out entrances |
| `scene` | 900 | `--ease-inout` (Thread) / `--ease-emphasis` (Window) | Persistent-element moves |
| `ambient` | 6–20 s | `sine.inOut` (GSAP) | Loops |

**Stagger:** 60 ms for text lines, 80 ms for strips (≤ 10 items, so ≤ 720 ms total).
**Springiness:** only Chapter I may use `back.out(1.4)`, and only on cut-outs. That is the "Mario bounce", used once per slide.

### 11.3 Standard text reveal (`revealLines`)
Headlines split by line (GSAP SplitText with `mask: "lines"`). Each line rises 40 px from inside its mask while opacity goes 0 → 1, over 320 ms with a 60 ms stagger and `--ease-standard`. Labels fade in only (200 ms). Body text fades with an 8 px rise (320 ms) after the headline. All text reveals start **200 ms after** the persistent-element move begins, so the eye goes to the moving actor first, then reads.

### 11.4 Loops (ambient life)
- Start only after the slide's entrance completes. Kill on `exit()` start (`loop.pause(); loop.kill()`).
- Amplitude: translate ≤ 12 px, scale ≤ 1.03, rotate ≤ 4°.
- Never loop text. At most one loop per slide.
- Loops pause while `document.hidden` and in reduced-motion mode.

### 11.5 Reduced motion
When `prefers-reduced-motion: reduce` is set, or the presenter presses **M**:
- Persistent elements **jump** to their end state with a 200 ms opacity cross-fade.
- The Thread appears fully drawn (no draw-on); morphs become a 200 ms cross-fade between two paths.
- Text appears instantly (opacity 200 ms, no movement).
- No loops. No parallax. The Mega ring is static.
- Step-based reveals (Down arrow) still work, which keeps the narrative intact.

### 11.6 Banned motion
Bounce on anything but Chapter I cut-outs; spins; zoom-in "Ken Burns" on every image; 3D flips; shake; flash; confetti; particles; slide-in-from-side page transitions; motion longer than 1.2 s on any keypress.

---

## 12. Slide-by-Slide Animation Principles

Format for each slide: **Layout · Assets · Steps** (Down-arrow reveals within the slide) · **Animation spec** (What / Purpose / Begins / Progresses / Once or loop / Stops / Connects to next / Timing) · **Reduced motion**.

---

### Slide 1 — Title · "One verb, a whole world."
- **Layout:** C (statement), centred. Stage = `--red-brand` field covering 1920 × 1080. White display type.
- **Assets:** none.
- **Steps:** 0.
- **Animation**
  - *What:* the Thread (white on red here) draws from the left edge in a gentle wave and ends under the word "world." Then the headline lines rise in.
  - *Purpose:* introduces the narrator (the Thread) before any words.
  - *Begins:* on load, after fonts are ready (`document.fonts.ready`) plus 400 ms.
  - *Progresses:* Thread draws 0 → 100% over 1400 ms (`--ease-emphasis`; first load only, the single exception to the 1.2 s rule). Headline reveal starts at 600 ms. Subtitle fades in at 1100 ms.
  - *Once or loop:* once. The head dot then breathes (loop: scale 1 → 1.25 → 1, 2.4 s, `sine.inOut`).
  - *Stops:* on → or Space.
  - *Connects to next:* the red field collapses downwards into the 4 px progress rail (900 ms, `--ease-emphasis`); the Thread recolours white → red as the Paper is revealed beneath it.
- **Reduced motion:** field, Thread and type are static; → cross-fades to slide 2 and the rail appears.

### Slide 2 — The question
- **Layout:** C, left-aligned, headline cols 1–9 at y 380. Label + Beam top-left.
- **Assets:** none.
- **Steps:** 1 (the word "want" turns `--red-action` with a hand-drawn-feel underline made from the Thread).
- **Animation**
  - *What:* the Thread morphs from the title wave into a path that "peeks" around an implied corner: a line from the bottom left that turns 90° at x 1500 and disappears off the right edge, with the head waiting at the corner.
  - *Purpose:* visualises "around the corner".
  - *Begins:* on entry (Thread morph 900 ms), headline at +200 ms.
  - *Step 1:* the Thread's tail detaches and draws a 6 px underline under "want" (400 ms); the word's colour shifts (200 ms).
  - *Once or loop:* once; the head nudges 8 px left and right (3 s loop) to suggest it is about to go round the corner.
  - *Stops:* on →.
  - *Connects to next:* the head dot at the corner becomes the Window's birth point.
- **Reduced motion:** static Thread; step 1 shows the underline instantly.

### Slide 3 — The idea (three verbs)
- **Layout:** A variant. Headline cols 1–6. The Window (cols 7–12, 760 × 520) is divided internally into three vertical "glimpse" slices, each a different game image.
- **Assets:** `smo-ss-02`, `botw-wp-01` (cropped), `za-kv`.
- **Steps:** 2. Step 1 reveals the verb row "Capture · Climb · Rebuild" below the headline (h3). Step 2 highlights each verb in turn as its glimpse slice widens (an accordion inside the Window).
- **Animation**
  - *What:* the Window grows out of the Thread's head dot (scale 0 → 1 from that origin with border-radius held, 700 ms), and the three slices slide up into place with an 80 ms stagger.
  - *Purpose:* establishes the Window as "our view into worlds" and previews the structure.
  - *Begins:* on entry.
  - *Step 2 progresses:* each → or ↓ widens one slice to 60% (others 20%, 400 ms `--ease-standard`) and turns its verb `--ink` while the others go `--ink-3`. Three presses cycle Capture → Climb → Rebuild, with Capture left highlighted.
  - *Once or loop:* once.
  - *Stops:* after the final step.
  - *Connects to next:* the Capture slice expands to fill the Window, then the Window Flips to slide 4's anchor while the other slices fall 24 px and fade (300 ms).
- **Reduced motion:** the slices appear static; steps toggle widths instantly.

### Slide 4 — Chapter I opener · "Capture."
- **Layout:** G (character break). Window cols 6–12 (a sky-blue crop of `smo-ss-02`); `smo-mario-cappy` cut-out (height 760) overlaps the Window's left edge by 22%. Display word "Capture." at cols 1–5, y 420. Chapter label + Beam.
- **Assets:** `smo-mario-cappy`, `smo-ss-02`.
- **Steps:** 0.
- **Animation**
  - *What:* the Thread redraws as a **throw arc** from Mario's hand to the far right of the Window, and the head dot becomes Cappy's position. Mario slides in from 60 px below with `back.out(1.4)`.
  - *Purpose:* the verb is literally drawn as the action.
  - *Begins:* when the Window Flip completes (600 ms after entry).
  - *Progresses:* Mario enters (560 ms), the arc draws (600 ms) with the head travelling the arc, then the display word reveals (320 ms). The arc's end gets a 12 px "spin" tick (the head rotates 360° once, 500 ms; the only rotation in Chapter I).
  - *Once or loop:* the head "hovers" (translateY ±6 px, 2.2 s loop), as Cappy does at the end of a throw.
  - *Stops:* on →.
  - *Connects to next:* the arc flattens into slide 5's baseline; Mario slides left and out (400 ms, `--ease-exit`); the Window shrinks to slide 5's anchor.
- **Reduced motion:** all static; the arc is pre-drawn.

### Slide 5 — Every creature is a new pair of hands
- **Layout:** D (specimen strip). Headline cols 1–8 at y 160. Six capture cut-outs (Goomba, Bullet Bill, Hammer Bro, Chain Chomp, T-Rex, Cheep Cheep) sit on a baseline at y 760, each scaled to a common visual height of 220 px (T-Rex 320 px). The Window is small (cols 9–12, 520 × 292) at the top right, showing a capture screenshot.
- **Assets:** six `smo-capture-*` cut-outs; six `smo-capture-screen-*`; `smo-mario-standing` (optional left anchor).
- **Steps:** 6. Each ↓ (or →, until steps are exhausted) "captures" the next creature.
- **Animation**
  - *What:* the strip pops in left to right (80 ms stagger, `back.out(1.4)`, rising 24 px). On each step the Thread's head **hops along the baseline** to the next creature (300 ms arc), that creature scales to 1.08 and its colour saturates (others drop to 40% opacity), and the Window cross-fades to that creature's in-game screenshot.
  - *Purpose:* shows that each capture is a new ability. The Window proves it with real gameplay.
  - *Begins:* the strip on entry; steps on keypress.
  - *Once or loop:* the active creature idles (±4 px bob, 1.8 s).
  - *Stops:* on the last step, or on ←/→ out of the slide.
  - *Connects to next:* the baseline extends into a long track; the creatures fall below the baseline (300 ms) as the kingdom postcards rise onto it.
- **Reduced motion:** the strip is static; steps change the highlight and Window image with a 200 ms fade.

### Slide 6 — The world is a toybox, not a level
- **Layout:** D/A hybrid. Headline cols 1–6 top. Eight kingdom postcards (each 420 × 289, 8 px radius, `--shadow-1`) on the track at y 640, in a horizontal row wider than the screen (≈ 3500 px), slightly overlapping like scattered postcards (rotations of −2°/+1.5°/−1° alternating; the only rotation allowed outside motion). The Window (cols 7–12) shows `smo-ss-01`.
- **Assets:** `smo-kingdom-*` (8), `smo-ss-01`, `smo-ss-10`.
- **Steps:** 1 (the Window swaps to `smo-ss-10`, Luncheon Kingdom, to show the range).
- **Animation**
  - *What:* the postcard row pans slowly right to left as an ambient loop (translateX −1800 px over 18 s, `none` easing, yoyo), like browsing a shelf, in the spirit of Nintendo UK's carousels but without the chrome.
  - *Purpose:* communicates breadth and "choose any order" without listing.
  - *Begins:* the postcards drop onto the track with an 80 ms stagger (`back.out(1.2)`, 480 ms), then the pan loop starts.
  - *Once or loop:* the pan loops (yoyo).
  - *Stops:* on exit (the pan tweens to the nearest postcard within 300 ms, then the slide exits).
  - *Connects to next:* **chapter change.** The postcards slide down off-stage (400 ms); the stage tints to Parchment (600 ms); the Thread redraws as a flat horizon; the Window Flips to full bleed (900 ms).
- **Reduced motion:** a static row (first five postcards visible); no pan.

### Slide 7 — Chapter II opener · "Climb."
- **Layout:** B (full bleed). `botw-wp-01` cropped (logo excluded) at full bleed; scrim from the left; display word "Climb." white, cols 1–5, y 480. The chapter label is white here (it sits on the scrim) beside the red Beam.
- **Assets:** `botw-wp-01`.
- **Steps:** 0.
- **Animation**
  - *What:* the Window reaches full bleed and its radius goes 32 → 0. The Thread draws along the real horizon line of the image (the path is traced to the image; stored in the slide config), then the head dot travels to where Link stands.
  - *Purpose:* the Thread becomes the landscape, which sets up "if you can see it, you can reach it".
  - *Begins:* after the Window Flip (900 ms).
  - *Progresses:* horizon draw 800 ms (`--ease-emphasis`); a very slow image push (scale 1.0 → 1.04 over 12 s), the only Ken Burns move in the deck and the chapter's breath.
  - *Once or loop:* the push runs once (12 s) and then holds.
  - *Stops:* on →.
  - *Connects to next:* the image cross-fades to `botw-ss-09` *inside the same full-bleed Window* while the horizon Thread rises into a route.
- **Reduced motion:** no push; the Thread is pre-drawn.

### Slide 8 — The horizon is the menu
- **Layout:** E (annotated world). `botw-ss-09` full bleed. Headline bottom-left on a scrim (h2). Three annotation nodes at real landmarks in the image (a cliff top, the far shore and a distant peak), each a 14 px teal-ringed dot with a mono label ("CLIFF", "FAR SHORE", "PEAK"). Pick the three points by eye on the final crop and record them in `paths.ts`.
- **Assets:** `botw-ss-09`.
- **Steps:** 3 (one per node).
- **Animation**
  - *What:* on each step the Thread extends from its current end to the next node, following the terrain (a hand-authored path), and the node's ring pulses once (scale 1 → 1.6, opacity 1 → 0, 600 ms). Its label slides 8 px from the left.
  - *Purpose:* demonstrates that every visible point is a choice of route.
  - *Begins:* headline on entry; nodes on steps.
  - *Once or loop:* the newest node's ring pulses every 2.4 s until the next step.
  - *Stops:* last step complete, or exit.
  - *Connects to next:* the three nodes become the three vertices of slide 9's triangle (morph), and the full-bleed Window Flips down to cols 8–12.
- **Reduced motion:** nodes appear; no pulses.

### Slide 9 — Systems, not scripts
- **Layout:** A + diagram. Stage = Parchment. Headline cols 1–6 top. A **triangle diagram** (the Thread itself, 6 px red) occupies cols 1–6 below the headline, with vertices labelled FIRE / WIND / METAL (mono). The Window (cols 8–12, 640 × 760, portrait) shows `botw-ss-07`. Under the triangle, four concept-art sheets (`botw-concept-03/04/06/08`) are scattered like a sketchbook, 280 px wide, behind the diagram.
- **Assets:** `botw-ss-07`, `botw-ss-08`, concept art ×4.
- **Steps:** 3 (each edge of the triangle lights up with a one-line example: "Fire → updraft → glide", "Metal → lightning → danger", "Wind → sail → raft").
- **Animation**
  - *What:* on each step one edge thickens (6 → 10 px) and a small mono caption types in along the edge (character reveal, 20 ms per character, max 600 ms). The Window cross-fades to a relevant screenshot (`botw-ss-08` for fire).
  - *Purpose:* shows interacting systems as connections, not as a list.
  - *Begins:* the triangle morph on entry (900 ms); the sketches fade in behind it at 40% opacity (400 ms, 80 ms stagger).
  - *Once or loop:* none.
  - *Stops:* last step.
  - *Connects to next:* **chapter change.** The triangle collapses to a vertical line at x 1500 (the future tower spire); the stage goes Parchment → Prism-day (600 ms); the Window goes full bleed.
- **Reduced motion:** all edges are visible; steps highlight them instantly.

### Slide 10 — Chapter III opener · "Rebuild."
- **Layout:** B. `za-ss-01` (Prism Tower at sunset) full bleed, focal point on the tower. Display word "Rebuild." white, cols 1–5, y 460; red Beam with a white label (on the scrim).
- **Assets:** `za-ss-01`.
- **Steps:** 0.
- **Animation**
  - *What:* the Thread draws **upwards**, exactly over the tower's spire (path traced to the image), and the head dot settles at the tip like a beacon.
  - *Purpose:* the verb is constructing: a line built upwards.
  - *Begins:* after the Flip to full bleed.
  - *Progresses:* the vertical draw takes 700 ms (`--ease-emphasis`); then the beacon glow starts (drop-shadow 0 → 12 px, 800 ms).
  - *Once or loop:* the beacon pulses (glow 8 ↔ 16 px, 3 s).
  - *Stops:* on →.
  - *Connects to next:* the spire line bends down to street level and runs right (morph), while the Window Flips to slide 11's anchor and cross-fades to the day illustration.
- **Reduced motion:** static beacon.

### Slide 11 — One city, two shifts
- **Layout:** A. Window cols 5–12 (1140 × 656) showing `za-ill-day`. Headline cols 1–4. The three starter cut-outs (160 px tall) stand on a street baseline under the Window, in front of the Thread.
- **Assets:** `za-ill-day`, `za-ill-night`, `za-starters`, `za-map`.
- **Steps:** 2.
  - Step 1, **"Night falls":** a vertical **wipe** reveals `za-ill-night` over `za-ill-day` from right to left (the wipe edge is a 2 px `--prism-lamp` line, 1200 ms, `--ease-inout`). Simultaneously the stage colour goes Prism-day → Night (`data-phase="night"`), the text inverts to white, and the Thread turns `--red-action` with a glow.
  - Step 2, **"The route":** the Window cross-fades to `za-map`, and the Thread draws a looping route through the illustrated streets, ending at the tower.
- **Purpose:** day/night is the game's core rhythm, so the slide *performs* it rather than describing it.
- **Once or loop:** after step 1, lamp-coloured light dots (3–5, 6 px, `--prism-lamp`, opacity 0.4–0.9) twinkle at fixed positions over lit windows in the night image (staggered 2–4 s loops). This is the only "particle-like" effect, and it is tied to real lights in the image.
- **Stops:** on exit.
- **Connects to next:** the route coils into a circle around the centre of the stage; the Window shrinks into that circle.
- **Reduced motion:** the wipe becomes a 200 ms fade; no twinkle.

### Slide 12 — Transformation, in real time
- **Layout:** G variant on Night. Window cols 6–12 showing `za-ss-04` (trainer Mega Evolution pose). `za-trainers` cut-out overlaps the Window's left edge. In cols 1–5 the **Mega sequence** sits on a short baseline: Magikarp → Gyarados → Mega Gyarados (heights 120 / 200 / 280).
- **Assets:** `za-ss-04`, `za-ss-05`, `za-trainers`, `za-mega-sequence`.
- **Steps:** 2 (step 1 = Gyarados appears; step 2 = Mega Gyarados plus the Mega ring).
- **Animation**
  - *What:* each step: the previous form fades to 30% and shifts left 24 px; the next form rises in (560 ms, `--ease-emphasis`). On step 2 the Window gets the **Mega ring**, a 2 px `--grad-mega` border that rotates once (1600 ms, then stops), and the Window cross-fades to `za-ss-05`.
  - *Purpose:* "transformation, in real time" is shown as a sequence that happens on the beat of the presenter's keypress.
  - *Begins:* the cut-outs on entry (trainers slide in from the left, 560 ms).
  - *Once or loop:* the ring rotates once only. The trainers' scarf/hair cut-out stays static (no fake cloth motion).
  - *Stops:* on step 2's end.
  - *Connects to next:* the ring splits into three; the Window **splits** into three (see §14.5); the stage goes Night → Paper (600 ms).
- **Reduced motion:** the ring is static; forms appear with fades.

### Slide 13 — The pattern
- **Layout:** F (triptych). Three Windows (cols 1–4, 5–8, 9–12; 520 × 620 each), showing `smo-ss-02`, `botw-wp-06` (crop), `za-kv`. Beneath each: the verb in h3 and one line of body text. Headline at the top.
- **Assets:** as listed.
- **Steps:** 0.
- **Animation**
  - *What:* the three Window clones Flip from slide 12's single rect into the three anchors (700 ms, 60 ms stagger). The Thread draws three short branches, one from under each verb, converging at a point below the centre Window.
  - *Purpose:* the structure from slide 3 returns, complete.
  - *Begins:* on entry. Verbs reveal at +300 ms.
  - *Once or loop:* the Windows "breathe" in sequence (scale 1 → 1.015, 4 s, offset 1.3 s each); this is the deck's calmest loop.
  - *Stops:* on exit.
  - *Connects to next:* the Windows scale down and fade (400 ms); the three branches merge into one horizontal line under slide 14's three phrases.
- **Reduced motion:** static triptych.

### Slide 14 — Why it works
- **Layout:** C. Three phrases in h1, stacked left (cols 1–9): "Small verb" · "Big permission" · "Constant reward". A mono annotation at the right of each line gives one example per game (sky / teal / violet dot plus text).
- **Assets:** none.
- **Steps:** 3 (one phrase per step).
- **Animation**
  - *What:* on each step the Thread draws under the phrase as an underline from the left (500 ms), then retracts to become a left-margin tick (300 ms), leaving a red tick beside each completed phrase like a checklist.
  - *Purpose:* builds the argument cumulatively.
  - *Begins:* the first phrase on entry.
  - *Once or loop:* none.
  - *Stops:* last step.
  - *Connects to next:* the three ticks merge and stretch into one underline under the word "verb" on slide 15.
- **Reduced motion:** phrases and ticks appear instantly per step.

### Slide 15 — The takeaway
- **Layout:** C, with a quiet image. Headline in `display` size across cols 1–11: "Design the verb first. The world will follow." The second sentence is set in `--ink-3`. Behind it, `za-city-panorama` sits at 8% opacity, desaturated (the single exception to "no filters": a faded backdrop, not a treatment of the art).
- **Assets:** `za-city-panorama` (optional).
- **Steps:** 1 (the second sentence appears).
- **Animation**
  - *What:* the underline under "verb" draws (600 ms). Step 1: the second sentence reveals line by line, and the underline extends to the right edge of the screen, "following" the sentence.
  - *Purpose:* lands the thesis with the Thread literally leading the world.
  - *Begins:* on entry.
  - *Once or loop:* none.
  - *Stops:* on →.
  - *Connects to next:* the underline curls back on itself into a small rounded rectangle (a tiny Window), and the progress rail begins to rise.
- **Reduced motion:** static.

### Slide 16 — Close · "Go explore."
- **Layout:** C, centred. Stage becomes `--red-brand` (the bookend of slide 1). White display type "Go explore." with "Thank you" in body-l beneath.
- **Assets:** none.
- **Steps:** 0.
- **Animation**
  - *What:* the progress rail (4 px, bottom) expands upwards to fill the screen in red (900 ms, `--ease-emphasis`), which is the exact reverse of slide 1's collapse. The tiny Window closes to a dot (400 ms), and the dot becomes the full stop of "explore."
  - *Purpose:* closure. The narrator (red) frames the end as it framed the start, and the Thread literally ends the sentence.
  - *Begins:* on entry.
  - *Once or loop:* the full-stop dot breathes (as on slide 1).
  - *Stops:* on Home (restart) or Escape (leave full screen).
  - *Connects to next:* none. → does nothing on the last slide (a subtle 6 px nudge of the dot signals the end).
- **Reduced motion:** a direct cut to the red field with fades.

---

## 13. Keyboard Navigation and Interaction

### 13.1 Key map
| Key | Action |
|---|---|
| **→** / **Space** / **PageDown** | Next step; if the slide has no remaining steps, next slide |
| **←** / **Shift+Space** / **PageUp** | Previous step; if at step 0, previous slide (lands at that slide's *final* step) |
| **↓** | Next step only (never leaves the slide); for nested content on slides 3, 5, 8, 9, 11, 12, 14, 15 |
| **↑** | Previous step only |
| **Home** | First slide, step 0 (no animation; a 200 ms fade) |
| **End** | Last slide, final state |
| **1–9, 0** then **Enter** | Jump to slide number (digits buffer for 1.2 s; "1","4",Enter → 14) |
| **F** | Toggle full screen (`document.documentElement.requestFullscreen()`) |
| **Escape** | Close any overlay; otherwise exit full screen (the browser handles this natively; don't fight it) |
| **M** | Toggle reduced-motion mode (persists in `localStorage` inside a try/catch) |
| **?** | Toggle the help overlay listing these keys |
| **O** | Toggle overview grid (thumbnails of all 16 slides; arrows to move, Enter to open) |
| **B** / **.** | Blank screen (the stage fades to `--paper`; any key returns) |

### 13.2 Behaviour rules
- **Input buffering, no lockout:** if a key arrives while a transition is running, the current timeline jumps to its end (`tl.progress(1)`) and the new action starts immediately. Keyboard response never feels blocked. Holding → is throttled to one action every 150 ms.
- **Ignore editable targets:** the handler returns early if `e.target` is an `input`, `textarea`, `select` or `[contenteditable]`, or if `e.isComposing`. Ignore keys with Ctrl, Meta or Alt held (so browser shortcuts still work).
- `preventDefault()` only for keys the deck handles (stops Space and arrows from scrolling).
- **Deep links:** the URL hash reflects the state as `#/<slide>/<step>` (e.g. `#/11/1`). On load, go there without animation. Use `history.replaceState` (not push) so Back leaves the deck.
- **Mouse is optional:** a click on the right two-thirds = next, left third = previous; the progress segments are clickable. Nothing requires a mouse.

### 13.3 Progress indicator
- A 4 px rail at the very bottom (y 1076–1080), track `--line` (on Night: `rgba(255,255,255,.18)`).
- Divided into 5 movement segments with a 6 px gap between them. The fill (`--red-brand`) grows continuously by step, not just by slide (width transition 320 ms).
- Bottom-right: the counter `04 / 16` in Fira Mono 500, 18 px, `--ink-3`, fading in on change. Bottom-left: the current movement label ("I · CAPTURE"), 18 px mono.
- The counter and label auto-hide after 2.5 s of no input (opacity → 0, 400 ms) and return on any key, so they stay subtle during a talk.

### 13.4 Focus and accessibility in interaction
- The deck root is a focusable `<main tabindex="-1" aria-roledescription="presentation">`, focused on load.
- Interactive overlays (help, overview) trap focus and return it on close. Overview tiles are `<button>`s with a visible focus ring: 3 px `--red-action` with a 3 px offset and a 6 px radius.
- Slide changes are announced in an `aria-live="polite"` region: "Slide 7 of 16: Climb."

---

## 14. Technical Architecture and Recommended Technology

### 14.1 Stack decision
| Choice | Decision | Why |
|---|---|---|
| Framework | **None: vanilla TypeScript + Vite** | 16 slides with bespoke choreography. A UI framework adds re-render complexity without benefit, and Reveal.js's slide model fights a persistent cross-slide layer and custom transitions. |
| Animation | **GSAP 3.13+** with **Flip**, **MorphSVGPlugin**, **DrawSVGPlugin**, **MotionPathPlugin**, **SplitText** | Timeline control (reverse, progress jump), FLIP for the Window, MorphSVG and DrawSVG for the Thread. GSAP and all its plugins have been free, including for commercial use, since April 2025 (Webflow). |
| Styling | Plain CSS with custom properties (`tokens.css`), one file per slide | Tokens map 1:1 to this document. |
| Fonts | `@fontsource/fira-sans` (400, 600, 800, 900) and `@fontsource/fira-mono` (500), self-hosted woff2 | Offline-safe; no layout shift (`font-display: block` plus a preload of the 900 and 400 weights). |
| Images | `sharp` build script → AVIF and WebP | Small, crisp, alpha-capable. |
| Output | Static `dist/` folder; `vite preview` or open via any static server | Runs offline on the presenting laptop. |

Rejected: Reveal.js (slide-scoped DOM; persistent elements would be hacks), Framer Motion (React dependency), and the CSS View Transitions API (good, but cross-browser support for complex multi-element morphs and timeline reversal is still uneven; GSAP gives deterministic control).

### 14.2 Project structure
```
src/
├─ main.ts                 # boot: fonts.ready → preload slide 1–3 assets → deck.start()
├─ deck/
│  ├─ Deck.ts              # state machine (slide, step), transition queue, hash sync
│  ├─ keyboard.ts          # key map, buffering, editable-target guard
│  ├─ progress.ts          # rail, counter, movement label, auto-hide
│  ├─ motion.ts            # tokens → GSAP eases/durations; reduced-motion switch
│  └─ preload.ts           # image decode() for current+2 slides
├─ actors/
│  ├─ Thread.ts            # path state, morph/redraw/hold, head dot, glow
│  └─ Window.ts            # Flip to anchors, image layers, split/merge, bleed
├─ slides/
│  ├─ index.ts             # ordered registry
│  ├─ s01-title.ts  …  s16-close.ts
│  └─ paths.ts             # all Thread path strings, authored in 1920×1080 space
├─ styles/ tokens.css  base.css  slides/*.css
└─ data/ manifest.json (copied from assets/)
index.html                 # stage, persistent layer, 16 <section> slides
```

### 14.3 DOM skeleton
```html
<main id="deck" tabindex="-1" aria-roledescription="presentation" aria-label="One verb, a whole world">
  <div id="stage" data-chapter="open">           <!-- 1920×1080, scaled to fit -->
    <div id="slides">
      <section class="slide" id="s01" aria-roledescription="slide" aria-label="1 of 16: One verb, a whole world">…</section>
      …
    </div>
    <div id="persistent" aria-hidden="true">      <!-- above slides -->
      <div id="window"><img class="win-a" alt=""><img class="win-b" alt=""></div>
      <svg id="thread-svg" viewBox="0 0 1920 1080"><path id="thread"/><circle id="thread-head" r="7"/></svg>
    </div>
    <div id="cutouts"></div>                     <!-- cut-outs above the Thread (z-order §6.6) -->
    <footer id="progress">…</footer>
  </div>
  <div id="live" class="sr-only" aria-live="polite"></div>
</main>
```
Inactive slides get `inert` and `aria-hidden="true"`. The Window's alt text is supplied via the active slide's `figure > figcaption.sr-only`, because the Window itself is decorative chrome.

### 14.4 Slide module contract
```ts
export interface SlideDef {
  id: string;                       // "s08"
  chapter: 'open'|'cap'|'wild'|'prism'|'synth'|'close';   // sets [data-chapter] on #stage → tokens.css themes
  phase?: 'day'|'night';
  label: string;                    // for aria + progress
  window: { anchor: string|null; src?: string; bleed?: boolean; split?: string[] };
  thread: { d: string; mode: 'morph'|'redraw'|'hold'; draw?: [number, number] };
  steps: number;
  enter(tl: gsap.core.Timeline, ctx: Ctx): void;   // add tweens to the provided timeline
  step(i: number, tl: gsap.core.Timeline, ctx: Ctx): void;
  exit(tl: gsap.core.Timeline, ctx: Ctx): void;
  loop?(ctx: Ctx): gsap.core.Tween | gsap.core.Timeline;  // started after enter completes
}
```

### 14.5 Deck controller (core logic)
```ts
class Deck {
  i = 0; step = 0; tl?: gsap.core.Timeline; loop?: gsap.core.Animation;

  go(nextI: number, nextStep = 0, dir: 1|-1 = 1) {
    this.tl?.progress(1);                          // buffer: finish current instantly
    this.loop?.kill();
    const from = slides[this.i], to = slides[nextI];
    const tl = gsap.timeline({ defaults: { ease: motion.standard } });
    if (nextI !== this.i) {
      from.exit(tl, ctx);
      tl.add(Window.to(to.window, motion), 0);    // Flip, or split into clones for s13
      tl.add(Thread.to(to.thread, motion), 0);    // morph | redraw | hold
      tl.add(() => setStage(to), motion.reduced ? 0 : 0.3);
      to.enter(tl, ctx);
      for (let s = 1; s <= nextStep; s++) to.step(s, tl, ctx);  // landing on a later step (← or deep link)
    } else {
      to.step(nextStep, tl, ctx);
    }
    tl.eventCallback('onComplete', () => { this.loop = to.loop?.(ctx); });
    if (dir === -1 && motion.reversible(from, to)) tl.timeScale(1.25);
    this.tl = tl; this.i = nextI; this.step = nextStep;
    syncHash(); progress.update(nextI, nextStep); announce(to.label);
  }
  next() { const s = slides[this.i];
    this.step < s.steps ? this.go(this.i, this.step + 1) : this.i < slides.length - 1 && this.go(this.i + 1, 0); }
  prev() { this.step > 0 ? this.go(this.i, this.step - 1, -1)
    : this.i > 0 && this.go(this.i - 1, slides[this.i - 1].steps, -1); }
  stepNext() { if (this.step < slides[this.i].steps) this.go(this.i, this.step + 1); }   // ↓ never leaves the slide
  stepPrev() { if (this.step > 0) this.go(this.i, this.step - 1, -1); }                   // ↑
}
```
**Backwards steps:** each `step(i)` must be idempotent for "state i". Implement steps as `gsap.to` towards absolute target states (not relative deltas), so going to step i−1 is just `step(i-1)` with the same function. This avoids storing reverse timelines.

**Window split (12 → 13):** create two clones of `#window` at its current rect, then `Flip.fit` each of the three to its anchor and swap their images. On leaving 13, merge back (fit all three to one rect, then remove the clones).

### 14.6 Keyboard handler
```ts
const EDITABLE = 'input, textarea, select, [contenteditable=""], [contenteditable="true"]';
let last = 0, digits = '', digitTimer: number | undefined;
addEventListener('keydown', (e) => {
  if (e.isComposing || e.ctrlKey || e.metaKey || e.altKey) return;
  if ((e.target as Element).closest?.(EDITABLE)) return;
  const now = performance.now();
  const act = (fn: () => void) => { e.preventDefault(); if (e.repeat && now - last < 150) return; last = now; fn(); };
  switch (e.key) {
    case 'ArrowRight': case 'PageDown': return act(() => deck.next());
    case ' ':           return act(() => (e.shiftKey ? deck.prev() : deck.next()));
    case 'ArrowLeft': case 'PageUp':   return act(() => deck.prev());
    case 'ArrowDown':  return act(() => deck.stepNext());
    case 'ArrowUp':    return act(() => deck.stepPrev());
    case 'Home':       return act(() => deck.go(0, 0));
    case 'End':        return act(() => deck.go(slides.length - 1, slides.at(-1)!.steps));
    case 'f': case 'F': return act(toggleFullscreen);
    case 'm': case 'M': return act(motion.toggleReduced);
    case '?':          return act(overlays.toggle.bind(null, 'help'));
    case 'o': case 'O': return act(overlays.toggle.bind(null, 'overview'));
    case 'b': case 'B': case '.': return act(blank.toggle);
    case 'Escape':     if (overlays.open) return act(overlays.closeAll); return; // let the browser exit full screen
    case 'Enter':      if (digits) return act(() => { deck.go(clamp(+digits - 1)); digits = ''; }); return;
    default:
      if (/^\d$/.test(e.key)) { digits += e.key; clearTimeout(digitTimer); digitTimer = window.setTimeout(() => digits = '', 1200); }
  }
});
```

### 14.7 Thread implementation notes
- Author every slide's path in Figma or Illustrator on a 1920 × 1080 artboard with the slide's background image placed, then export the `d` strings to `paths.ts`. For image-traced paths (slides 7, 8 and 10), the image's `object-position` must match the artboard crop exactly, so lock `focal` values before tracing.
- Keep paths morph-compatible: similar point counts within a chapter (MorphSVG handles mismatches, but similar counts look smoother). Use `shapeIndex: "auto"` once, then hard-code the value it finds.
- The head dot follows the drawn end: on each tick, `const p = path.getPointAtLength(len * drawEnd)`.
- Stroke width is in design pixels; set `vector-effect: non-scaling-stroke` **off** (we want it to scale with the stage).

### 14.8 Responsive behaviour
- This is a 16:9 stage, not a responsive page. It scales uniformly to fit any viewport, letterboxed in `--stage`.
- At under 960 px of viewport width (phones), show a "Best viewed on a larger screen" notice with a button to continue. The deck still works.
- Projector check: test at 1280 × 720 and 1920 × 1080. Every text style must stay ≥ 14 CSS px at 1280 wide (`label` 20 × 0.667 = 13.3 → bump labels to 21 px at design size if presenting at 720p).

### 14.9 Browser support
Latest two versions of Chrome, Edge, Safari and Firefox. Required features: CSS custom properties, `inert` (all current browsers), `Element.requestFullscreen` (Safari on iPad: hide the F key hint), `img.decode()`, AVIF (WebP fallback via `<picture>`). Present from **Chrome or Edge** for the most consistent GPU compositing.

---

## 15. Accessibility and Performance Guidelines

### 15.1 Accessibility
- **Contrast:** meets §4.4 on every slide; checked with the actual image behind the text (screenshot plus a contrast tool), not just the token pair.
- **Motion:** honour `prefers-reduced-motion`, and provide the **M** toggle for presenters whose system setting differs from their audience's needs.
- **No flashing:** nothing flashes more than 3 times per second; the Mega ring rotates once and does not strobe.
- **Semantics:** one `h1` per slide (the headline); labels are `<p class="label">`; images have meaningful `alt` text from the manifest (cut-outs: "Mario throwing Cappy"; decorative strips: `alt=""` with a slide-level description).
- **Screen readers:** live-region announcements; inactive slides are `inert`; the help overlay is a `dialog` with `aria-modal="true"`.
- **Speaker notes:** each slide module exports `notes` (plain text), viewable with **N** in a second window (`window.open` + `BroadcastChannel` sync). This is optional but recommended.
- **Keyboard only:** every function in §13 works without a pointer; focus is always visible on interactive overlays.

### 15.2 Performance budget
| Metric | Budget |
|---|---|
| First slide interactive | < 1.5 s on a cold local load |
| Total image weight shipped | < 18 MB (AVIF) |
| Per-transition frame rate | 60 fps on a 2020-era integrated GPU; no frame > 32 ms |
| JS bundle (gzip) | < 120 KB including GSAP and plugins |
| Simultaneous full-bleed layers | ≤ 2 |

### 15.3 Performance rules
1. **Animate only `transform`, `opacity`, `clip-path` (for wipes) and SVG stroke properties.** Never animate `width`, `height`, `top` or `left`; Flip converts to transforms.
2. **Preload and decode** images for the current slide plus the next two (`await img.decode()`), and evict anything more than four slides behind.
3. `will-change: transform` only on `#window` and the active cut-outs, removed after the transition.
4. Use `content-visibility: hidden` on inactive slides.
5. Kill loops on exit; never more than one ambient loop running.
6. Responsive `srcset`: 1920 and 960 for full-bleed, 1440 and 720 for Windows.
7. Fonts: preload `fira-sans-latin-900-normal.woff2` and `-400-`; subset to Latin.
8. Before presenting: run in the venue's resolution, full screen, with the laptop on mains power and other GPU-heavy apps closed.

---

## 16. Do's and Don'ts

### Do
- Let red frame and the art colour; keep one red element plus the Thread per slide.
- Move the Thread or the Window on every transition.
- Write headlines as one idea, ≤ 12 words, sentence case.
- Ground every cut-out on a baseline or a Window edge.
- Crop boldly with explicit focal points; crop logos out.
- Credit every image slide.
- Use Down-arrow steps for reveals so the presenter controls pace.
- Test backwards navigation as carefully as forwards.

### Don't
- Use official logos, the Nintendo wordmark, or game title lettering as graphics.
- Use cards with drop shadows as the default layout (postcards on slide 6 are the single, deliberate exception).
- Add icons, controllers, stars, coins, power-ups, neon or pixel art "for flavour".
- Use gradients other than the Mega ring and the functional scrim.
- Put more than 25 words on a slide.
- Zoom or Ken Burns every image (one push on slide 7 only).
- Bounce outside Chapter I, spin outside Cappy and the Mega ring, or add particles beyond the lamp twinkles tied to real lights.
- Block input during transitions.
- Use thumbnails smaller than 3 columns × 300 px.
- Download anything from fan sites or wikis, even if they are higher resolution.

---

## 17. Implementation Checklist

### Setup
- [ ] `npm create vite@latest deck -- --template vanilla-ts`; add `gsap`, `@fontsource/fira-sans`, `@fontsource/fira-mono`, `sharp` (dev)
- [ ] Copy `tokens.css` to `src/styles/`; register GSAP plugins (Flip, MorphSVG, DrawSVG, MotionPath, SplitText)
- [ ] Run `python3 scripts/fetch_assets.py` → `assets/_originals/…`; review `reference-board.html`
- [ ] Run `node scripts/build_images.mjs` → AVIF/WebP derivatives; apply crop boxes (logos out)
- [ ] Confirm `focal` points for the traced images (slides 7, 8 and 10) before authoring paths

### Build
- [ ] Stage scaling (1920 × 1080 → viewport) with letterboxing
- [ ] Persistent layer: Window (Flip, two image layers, bleed, split/merge) and Thread (morph, redraw, hold, head, glow)
- [ ] Deck controller: steps, buffering, reverse, hash sync, live region
- [ ] Keyboard map (§13.1) with the editable-target guard; full screen; help, overview and blank overlays
- [ ] Progress rail by step; counter and movement label with auto-hide
- [ ] Slides 1–16 per §12 (layout, assets, steps, enter/step/exit/loop)
- [ ] Reduced-motion paths for every slide (M toggle and media query)
- [ ] Speaker notes window (N), optional

### Verify
- [ ] Every slide has ≥ 1 purposeful animation and every transition moves the Thread or the Window
- [ ] Forwards and backwards through all slides and steps; Home/End; digit jump; deep links `#/n/s`
- [ ] Holding → never queues more than one action per 150 ms; no input lock
- [ ] Contrast checked on real pixels; no text over faces; no logos visible
- [ ] 60 fps on the presenting laptop at the venue resolution; < 1.5 s first slide
- [ ] Credits on every image slide; "verify" figures confirmed or removed
- [ ] The final 16:9 run-through at 1280 × 720 and 1920 × 1080

### Quality-control answers (from the brief, §11)
| Question | Answer in this document |
|---|---|
| Reflects Nintendo's aesthetic? | Measured tokens (red frame, Fira Sans, beam, radii, easeOutQuart) in §2 → §4–6 |
| Distinctive, not generic? | Thread and Window actors (§10); archetype limits (§6.5); banned list (§16) |
| Clear storytelling? | Thesis, 5 movements, copy deck, setup/payoff (§9) |
| Slides feel connected? | Transition map (§10.2); every transition moves a persistent actor |
| Purposeful animation on every slide? | §12: what, purpose, start, progress, loop, stop and handoff for all 16 |
| Keyboard fully documented? | §13 key map, rules and code (§14.6) |
| Credible asset sources? | §8: only nintendo.com/en-gb and legends.pokemon.com, measured 26 Nov 2026 |
| Implementable from this document alone? | Tokens, grid, DOM, contracts, controller, per-slide specs, checklist |
| Minimal and professional? | Seven-element vocabulary (§3.2); one gradient; red rule (§4.4) |
