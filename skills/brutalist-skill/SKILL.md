---
name: industrial-brutalist-ui
description: Raw mechanical interfaces fusing Swiss typographic print with military terminal aesthetics. Rigid grids, extreme type scale contrast, utilitarian color, analog degradation effects. Use for data-heavy dashboards, portfolios, or editorial sites that need to feel like declassified blueprints.
---

# SKILL: Industrial Brutalism & Tactical Telemetry UI

## 1. Skill Meta
**Description:** Advanced proficiency in architecting web interfaces that synthesize mid-century Swiss Typographic design, industrial manufacturing manuals, and retro-futuristic aerospace/military terminal interfaces. Absolute mastery over rigid modular grids, extreme typographic scale contrast, purely utilitarian color palettes, and the programmatic simulation of analog degradation (halftones, CRT scanlines, bitmap dithering).

## 2. Visual Archetypes
**Pick ONE per project and commit. Do not alternate or mix.**

### 2.1 Swiss Industrial Print
Derived from 1960s corporate identity systems and heavy machinery blueprints.
- High-contrast light modes (newsprint/off-white substrates)
- Monolithic, heavy sans-serif typography
- Unforgiving structural grids outlined by visible dividing lines
- Aggressive, asymmetric negative space punctuated by oversized viewport-bleeding numerals
- Heavy use of primary red as alert/accent color

### 2.2 Tactical Telemetry & CRT Terminal
Derived from classified military databases, legacy mainframes, and aerospace HUDs.
- Dark mode exclusivity
- High-density tabular data presentation
- Absolute dominance of monospaced typography
- Integration of technical framing devices (ASCII brackets, crosshairs)
- Simulated hardware limitations (phosphor glow, scanlines, low bit-depth rendering)

## 3. Typographic Architecture

### 3.1 Macro-Typography (Structural Headers)
- **Fonts:** Neue Haas Grotesk (Black), Archivo Black, Monument Extended
- **Scale:** Fluid typography `clamp(4rem, 10vw, 15rem)`
- **Tracking:** Extremely tight, negative (`-0.03em` to `-0.06em`)
- **Leading:** Highly compressed (`0.85` to `0.95`)
- **Casing:** Exclusively uppercase

### 3.2 Micro-Typography (Data & Telemetry)
- **Fonts:** JetBrains Mono, IBM Plex Mono, Space Mono, VT323
- **Scale:** Fixed and small (`10px` to `14px`)
- **Tracking:** Generous (`0.05em` to `0.1em`)
- **Casing:** Exclusively uppercase for all metadata, navigation, unit IDs

### 3.3 Textural Contrast (Artistic Disruption)
- **Fonts:** Playfair Display, EB Garamond, Times New Roman
- Used exceedingly sparingly with heavy post-processing (halftone filters, 1-bit dithering)

## 4. Color System
**CRITICAL: Choose ONE substrate palette per project. Never mix.**

### Swiss Industrial Print (Light):
- **Background:** `#F4F4F0` or `#EAE8E3` (Matte unbleached documentation paper)
- **Foreground:** `#050505` to `#111111` (Carbon Ink)
- **Accent:** `#E61919` or `#FF2A2A` (Aviation/Hazard Red) — the ONLY accent color

### Tactical Telemetry (Dark):
- **Background:** `#0A0A0A` or `#121212` (Deactivated CRT)
- **Foreground:** `#EAEAEA` (White phosphor)
- **Accent:** `#E61919` or `#FF2A2A` (Aviation/Hazard Red)
- **Terminal Green (`#4AF626`):** Optional, ONLY for single specific UI element

## 5. Layout and Spatial Engineering
- **The Blueprint Grid:** Strict CSS Grid. Elements anchored precisely to grid tracks and intersections.
- **Visible Compartmentalization:** Extensive solid borders (`1px` or `2px solid`) to delineate zones.
- **Bimodal Density:** Oscillates between extreme data density and vast negative space framing macro-typography.
- **Geometry:** Absolute rejection of `border-radius`. All corners exactly 90 degrees.

## 6. UI Components and Symbology
- **Syntax Decoration:** ASCII framing `[ DELIVERY SYSTEMS ]`, directional `>>>`, `///`
- **Industrial Markers:** Registration `®`, copyright `©`, trademark `™` as structural geometric elements
- **Technical Assets:** Crosshairs `+`, repeating vertical lines (barcodes), thick warning stripes

## 7. Textural and Post-Processing Effects
- **CRT Scanlines:** `repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.1) 2px, rgba(0,0,0,0.1) 4px)`
- **Mechanical Noise:** Global low-opacity SVG static/noise filter applied to DOM root
- **Halftone:** `mix-blend-mode: multiply` overlays combined with SVG radial dot patterns

## 8. Web Engineering Directives
1. **Grid Determinism:** `display: grid; gap: 1px;` with contrasting parent/child backgrounds for razor-thin dividing lines.
2. **Semantic Rigidity:** Use `<data>`, `<samp>`, `<kbd>`, `<output>`, `<dl>` to reflect technical nature.
3. **Typography Clamping:** CSS `clamp()` exclusively for macro-typography.
