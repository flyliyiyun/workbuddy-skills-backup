---
name: stitch-design-taste
description: Semantic Design System Skill for Google Stitch. Generates agent-friendly DESIGN.md files that enforce premium, anti-generic UI standards — strict typography, calibrated color, asymmetric layouts, perpetual micro-motion, and hardware-accelerated performance.
---

# Stitch Design Taste — Semantic Design System Skill

## Overview
This skill generates `DESIGN.md` files optimized for Google Stitch screen generation. It translates battle-tested anti-slop frontend engineering directives into Stitch's native semantic design language — descriptive, natural-language rules paired with precise values that Stitch's AI agent can interpret to produce premium, non-generic interfaces.

The generated `DESIGN.md` serves as the **single source of truth** for prompting Stitch to generate new screens that align with a curated, high-agency design language.

## Analysis & Synthesis Instructions

### 1. Define the Atmosphere
Evaluate the target project's intent. Use evocative adjectives from the taste spectrum:
- **Density:** "Art Gallery Airy" (1–3) → "Daily App Balanced" (4–7) → "Cockpit Dense" (8–10)
- **Variance:** "Predictable Symmetric" (1–3) → "Offset Asymmetric" (4–7) → "Artsy Chaotic" (8–10)
- **Motion:** "Static Restrained" (1–3) → "Fluid CSS" (4–7) → "Cinematic Choreography" (8–10)

Default baseline: Variance 8, Motion 6, Density 4. Adapt dynamically based on user's vibe description.

### 2. Map the Color Palette
For each color provide: **Descriptive Name** + **Hex Code** + **Functional Role**.

**Mandatory constraints:**
- Maximum 1 accent color. Saturation below 80%
- The "AI Purple/Blue Neon" aesthetic is strictly BANNED
- Use absolute neutral bases (Zinc/Slate) with high-contrast singular accents
- Stick to one palette — no warm/cool gray fluctuation
- Never use pure black (`#000000`) — use Off-Black, Zinc-950, or Charcoal

### 3. Establish Typography Rules
- **Display/Headlines:** Track-tight, controlled scale. Hierarchy through weight and color, not just massive size
- **Body:** Relaxed leading, max 65 characters per line
- **Font Selection:** `Inter` is BANNED. Force: `Geist`, `Outfit`, `Cabinet Grotesk`, or `Satoshi`
- **Serif Ban:** Generic serifs (`Times New Roman`, `Georgia`) are BANNED. If serif needed: `Fraunces`, `Gambarino`, `Editorial New`, or `Instrument Serif` only
- **Dashboard Constraint:** Use Sans-Serif pairings exclusively (`Geist` + `Geist Mono`)

### 4. Define the Hero Section
- **Inline Image Typography:** Embed small, contextual photos directly between words in the headline
- **No Overlapping:** Text must never overlap images
- **No Filler Text:** "Scroll to explore", scroll arrow icons, bouncing chevrons are BANNED
- **Asymmetric Structure:** Centered Hero BANNED when variance exceeds 4
- **CTA Restraint:** Maximum one primary CTA

### 5. Describe Component Stylings
- **Buttons:** Tactile push feedback on active. No neon outer glows
- **Cards:** Use ONLY when elevation communicates hierarchy. For high-density: replace with border-top dividers
- **Loading States:** Skeletal loaders matching layout dimensions — no circular spinners
- **Error States:** Clear, inline error reporting

### 6. Define Layout Principles
- No overlapping elements — every element occupies its own clear spatial zone
- Centered Hero sections BANNED when variance exceeds 4
- Generic "3 equal cards" feature row is BANNED
- CSS Grid over Flexbox math
- Full-height sections: `min-h-[100dvh]` — never `h-screen`

### 7. Define Responsive Rules
- **Mobile-First Collapse (< 768px):** All multi-column layouts collapse to single column
- **Typography Scaling:** Headlines scale via `clamp()`. Body minimum `1rem`/`14px`
- **Touch Targets:** All interactive elements minimum `44px` tap target

### 8. Encode Motion Philosophy
- **Spring Physics:** `stiffness: 100, damping: 20` — no linear easing
- **Perpetual Micro-Interactions:** Every active component should have an infinite loop state
- **Performance:** Animate exclusively via `transform` and `opacity`

### 9. List Anti-Patterns
- No emojis anywhere
- No `Inter` font
- No pure black (`#000000`)
- No neon/outer glow shadows
- No 3-column equal card layouts
- No generic names ("John Doe", "Acme", "Nexus")
- No fake round numbers (`99.99%`, `50%`)
- No AI copywriting clichés ("Elevate", "Seamless", "Unleash")
- No broken Unsplash links — use `picsum.photos` or SVG avatars

## Output Format (DESIGN.md Structure)

```markdown
# Design System: [Project Title]

## 1. Visual Theme & Atmosphere
(Evocative description of mood, density, variance, and motion intensity.)

## 2. Color Palette & Roles
- **Canvas White** (#F9FAFB) — Primary background surface
- **Pure Surface** (#FFFFFF) — Card and container fill
- **Charcoal Ink** (#18181B) — Primary text
- **Muted Steel** (#71717A) — Secondary text, descriptions
- **Whisper Border** (rgba(226,232,240,0.5)) — Card borders
- **[Accent Name]** (#XXXXXX) — Single accent for CTAs

## 3. Typography Rules
- **Display:** [Font Name] — Track-tight, weight-driven hierarchy
- **Body:** [Font Name] — Relaxed leading, 65ch max-width
- **Mono:** [Font Name] — For code, metadata, timestamps
- **Banned:** Inter, generic serifs in dashboards

## 4. Component Stylings
* **Buttons:** Flat, no outer glow. Tactile -1px translate on active.
* **Cards:** Generously rounded (2.5rem). Diffused whisper shadow.
* **Inputs:** Label above, error below. Focus ring in accent color.
* **Loaders:** Skeletal shimmer matching exact layout dimensions.

## 5. Layout Principles
(Grid-first. Asymmetric splits for Hero. Single-column collapse below 768px.)

## 6. Motion & Interaction
(Spring physics. Staggered cascade reveals. Hardware-accelerated transforms only.)

## 7. Anti-Patterns (Banned)
(No emojis, no Inter, no pure black, no neon glows, no 3-column equal grids.)
```
