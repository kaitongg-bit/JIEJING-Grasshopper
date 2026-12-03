# JIEJING | 借景

**A beginner-friendly Grasshopper toolkit for designing fabrication-ready Chinese lattice windows.**

English and Simplified Chinese are shown together in the Starter files, selectors, and plugin tooltips. [中文安装与入门](docs/INSTALL.md#中文安装与入门)

JIEJING combines curated lattice recipes, parametric controls, borrowed-view openings,
and optional image-driven fields. A user can begin with a window size and a photograph,
then export 1:1 DXF, SVG, and PDF geometry for laser-cutting workflows—without AI image
generation or a local machine-learning model.

## One photo, three image strengths

| Input image | 0.00 · No image effect | 0.55 · Soft reveal | 1.00 · Strong reveal |
|---|---|---|---|
| <img src="docs/images/cat3-input.png" width="185" alt="Original cat photo"> | <img src="docs/images/cat3-strength-off.png" width="260" alt="Round Cell Morph panel at strength 0.00"> | <img src="docs/images/cat3-strength-subtle.png" width="260" alt="Round Cell Morph panel at strength 0.55"> | <img src="docs/images/cat3-strength-strong.png" width="260" alt="Round Cell Morph panel at strength 1.00"> |

All three JIEJING previews use the same window, Round Cell Morph recipe, density, Portrait mode, and Material polarity. Only **Image Strength** changes. Dark areas are material; white areas are openings.

## What it does

- The starter recipe selector offers built-in parametric lattice recipes. Image Field can be used independently.
- Validates a closed planar Rhino window boundary.
- Adjusts density, lattice weight, and frame weight.
- Adds optional borrowed-view openings using ellipse, circle, hexagon, octagon,
  clipped rectangle, begonia, plum, ruyi, fan, or gourd profiles.
- Converts a JPG or PNG into a non-AI image field with silhouette, portrait-detail,
  and hybrid modes.
- Produces a black-and-white material preview.
- Exports fabrication curves as 1:1 DXF, SVG, and PDF.

## Install with an AI agent

Copy this prompt into an AI agent that can access your computer:

```text
Install JIEJING for Rhino 8 and Grasshopper on this computer.
Use the official release from https://github.com/kaitongg-bit/JIEJING-Grasshopper/releases/latest
and follow docs/AGENT_INSTALL.md in that repository.
Open JIEJING_Baby_Starter.gh and verify that the default window preview runs.
```

[Agent installation guide](docs/AGENT_INSTALL.md) · [Manual installation](docs/INSTALL.md) · [GitHub releases](https://github.com/kaitongg-bit/JIEJING-Grasshopper/releases)

## Components

The **JIEJING** Grasshopper tab contains:

- **Design:** Quick Generate, Window, Pattern, Borrowed View, Image Field
- **Make:** Compose, Material Preview, Export
- **Selectors:** Recipe, View Shape, Image Mode, Polarity

The Baby Starter is prewired for beginners. The Modular Starter exposes the reusable
workflow:

```text
Window + Pattern + Borrowed View + Image Field
                         ↓
                      Compose
                     ↙       ↘
          Material Preview   Export
```

## Image workflow

The image route is deterministic computer vision rather than generative AI. The plugin
reads tonal contrast and edges from the supplied image, maps them to a field, and changes
the scale/opening behavior of repeated lattice cells. Results depend on source contrast,
crop, recipe, density, polarity, and image strength.

The cat image in this repository is the common sample used throughout the documentation.

## Demonstration video

**[Open the 60-second final showcase (MP4)](https://github.com/kaitongg-bit/JIEJING-Grasshopper/releases/download/v0.2.7/JIEJING_Showcase_60s.mp4)**

[![JIEJING final showcase cover. Click to open the MP4.](docs/video/JIEJING_Showcase_Cover.jpg)](https://github.com/kaitongg-bit/JIEJING-Grasshopper/releases/download/v0.2.7/JIEJING_Showcase_60s.mp4)

Recorded narration and English captions. [Download the English subtitle file](https://github.com/kaitongg-bit/JIEJING-Grasshopper/releases/download/v0.2.7/JIEJING_Showcase_60s.en.srt).

## Requirements

- Rhino 8
- Grasshopper included with Rhino 8
- Internet access on first use if Rhino needs to install declared Python packages

## Project status

Version `0.2.7` includes English-first bilingual controls, instructions, choices,
and tooltips for Rhino 8 and Grasshopper.
