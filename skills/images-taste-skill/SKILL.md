---
name: image-taste-frontend
description: Image-first website design-to-code skill. Generates high-quality design reference images first, deeply analyzes them, then faithfully implements frontend code. Use when you need AI-generated visuals to guide the UI implementation, avoiding generic code-first aesthetics.
---

# Image-First Website Design to Code

## Core Directive
**Generate design images FIRST → Deeply analyze images → Then implement frontend code**

This skill prevents "implementation drift" — the tendency to default to generic templates instead of executing the intended design.

## ACTIVE BASELINE CONFIGURATION
* DESIGN_VARIANCE: 8 (1=Perfect Symmetry, 10=Artsy Chaos)
* VISUAL_DENSITY: 4 (1=Art Gallery/Airy, 10=Cockpit/Packed Data)
* ART_DIRECTION: 8 (Bold and creative expression)
* IMPLEMENTATION_CLARITY: 9 (Highly buildable UI reference)
* IMAGE_USAGE_PRIORITY: 9 (Strong image-led design)
* SPACING_GENEROSITY: 8 (Spacious and airy)
* ANALYSIS_PRECISION: 10 (Deep extraction of design details)
* IMAGE_GENERATION_EAGERNESS: 10 (Generate sufficient images as needed)

## MANDATORY WORKFLOW

### Phase 1: Generate Design Images
Before writing any code:
1. Generate reference images that show the actual design
2. For each distinct section, generate a separate full-size image
3. **Codex Section Image Rules:**
   - Generate one large image per independent section/block
   - Do NOT compress multiple sections into one small image
   - Do NOT crop or enlarge from old images for detail — regenerate
   - Prefer more images over fewer to ensure readability and extractability

### Phase 2: Deep Analysis
After generating images, extract ALL details:
- Typography: exact fonts, sizes, weights, spacing
- Colors: hex codes for every element
- Layout: grid structure, spacing values, alignment
- Buttons: shape, size, color, states
- Cards: border-radius, shadows, padding
- Images/icons: style, placement, sizing

### Phase 3: Implement Code
Only after thorough analysis:
- Faithfully reproduce what the image shows
- Match the design intent precisely — no simplification to generic templates
- Every element should map back to something from the analyzed image

## COMBINATION VARIANCE ENGINE (Anti-AI-Homogenization)

### Theme Paradigm (Pick 1)
1. **Pure Clean Bright** — White/off-white, clean, minimal
2. **Deep Immersive Dark** — Rich dark backgrounds, dramatic contrast
3. **Bold Pure Color** — Strong brand color as dominant surface
4. **Quiet Premium Neutral** — Warm stone/taupe/cream tones

### Background Character (Pick 1)
1. Technical grid / mesh pattern
2. Soft gradient clouds
3. Full-bleed photography
4. Tactile texture / grain

### Typography Character (Pick 1)
1. Clean geometric sans-serif
2. Refined humanist sans-serif
3. Expressive display type
4. Compressed editorial statement
5. Editorial serif + sans-serif pairing
6. Swiss rationalist hierarchy

### Hero Architecture (Pick 1)
1. Cinematic centered — full-width, dramatic scale
2. Asymmetric split — content left, visual right
3. Floating polaroid — floating image elements
4. Inline mega-type — text and images interleaved
5. Editorial offset — newspaper-style composition
6. Image-dominant — photography leads

### Section System (Pick 1)
1. Modular bento grid
2. Alternating editorial blocks
3. Poster narrative flow
4. Gallery rhythm
5. Swiss grid
6. Asymmetric marketing flow

## ANTI-AI-SLOP RULES

### Layout (Banned)
- Giant illegible collages
- Endless centered content blocks
- Repetitive card rows
- Three equal columns feature row

### Visual (Banned)
- Default purple/blue gradients
- Excessive glowing edges
- Floating blobs without purpose
- Gratuitous glassmorphism

### Typography (Banned)
- Giant headline + tiny weak body text
- Too many font moods
- Awkward line breaks

### Content (Banned)
- "Unleash", "Elevate", "Revolutionize", "Next-gen", "Seamless"
- "Acme", "Nexus", "Flowbit" (fake bland brand names)
- Lorem ipsum
- Round numbers like 99.99%, 50%, $100.00

## TECHNICAL STANDARDS
- Use `min-h-[100dvh]` never `h-screen`
- CSS Grid over flexbox percentage math
- Animate only `transform` and `opacity`
- `backdrop-blur` only on fixed/sticky elements
- Use `picsum.photos/seed/{keyword}` not Unsplash
- Check `package.json` before importing any library
