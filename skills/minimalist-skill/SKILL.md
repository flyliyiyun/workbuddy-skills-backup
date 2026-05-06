---
name: minimalist-ui
description: Clean editorial-style interfaces. Warm monochrome palette, typographic contrast, flat bento grids, muted pastels. No gradients, no heavy shadows. Use for product UIs, portfolio sites, or any interface inspired by Notion/Linear aesthetics.
---

# Protocol: Premium Utilitarian Minimalism UI Architect

## 1. Protocol Overview

**Description:** An advanced frontend engineering directive for generating highly refined, ultra-minimalist, "document-style" web interfaces analogous to top-tier workspace platforms. Strictly enforces a high-contrast warm monochrome palette, bespoke typographic hierarchies, meticulous structural macro-whitespace, bento-grid layouts, and an ultra-flat component architecture with deliberate muted pastel accents. Actively rejects standard generic SaaS design trends.

## 2. Absolute Negative Constraints (Banned Elements)

| Banned Item | Details |
|-------------|---------|
| **Typefaces** | "Inter", "Roboto", "Open Sans" |
| **Icon libraries** | "Lucide", "Feather", "Heroicons" (thin-line) |
| **Shadows** | Tailwind `shadow-md`, `shadow-lg`, `shadow-xl` |
| **Colors** | Primary colored backgrounds (blue, green, red) |
| **Effects** | Gradients, neon colors, 3D glassmorphism |
| **Shapes** | `rounded-full` for containers/cards/buttons |
| **Emojis** | Anywhere in code, markup, text, headings, alt text |
| **Placeholders** | "John Doe", "Acme Corp", "Lorem Ipsum" |
| **Clichés** | "Elevate", "Seamless", "Unleash", "Next-Gen", "Game-changer", "Delve" |

## 3. Typographic Architecture

| Use | Recommended Fonts | Style Parameters |
|-----|-------------------|------------------|
| **Sans-Serif** (Body/UI/Buttons) | SF Pro Display, Geist Sans, Helvetica Neue, Switzer | Standard |
| **Editorial Serif** (Headings/Quotes) | Lyon Text, Newsreader, Playfair Display, Instrument Serif | `letter-spacing: -0.02em ~ -0.04em`, `line-height: 1.1` |
| **Monospace** (Code/Keystrokes) | Geist Mono, SF Mono, JetBrains Mono | Standard |

**Text colors:**
- Body: `#111111` or `#2F3437` (never pure `#000000`)
- Line-height: `1.6` for readability
- Secondary: `#787774`

## 4. Color Palette (Warm Monochrome + Spot Pastels)

Colors are a scarce resource — use only for semantic meaning or subtle accents.

| Use | Value |
|-----|-------|
| **Canvas/Background** | `#FFFFFF` or `#F7F6F3` / `#FBFBFA` |
| **Primary Surface** (Cards) | `#FFFFFF` or `#F9F9F8` |
| **Borders/Dividers** | `#EAEAEA` or `rgba(0,0,0,0.06)` |

**Muted Pastels (Semantic Accents):**
| Type | Background | Text |
|------|-----------|------|
| Pale Red | `#FDEBEC` | `#9F2F2D` |
| Pale Blue | `#E1F3FE` | `#1F6C9F` |
| Pale Green | `#EDF3EC` | `#346538` |
| Pale Yellow | `#FBF3DB` | `#956400` |

## 5. Component Specifications

### Bento Box Feature Grids
- Asymmetric CSS Grid layouts
- Border: `border: 1px solid #EAEAEA`
- Radius: maximum `8px` or `12px`
- Padding: `24px` ~ `40px`

### Primary CTA Buttons
- Background: `#111111`
- Text: `#FFFFFF`
- Radius: `4px` ~ `6px`
- No `box-shadow`
- Hover: `#333333` or `transform: scale(0.98)`

### Tags & Status Badges
- Shape: capsule (`border-radius: 9999px`)
- Size: `text-xs`, uppercase, `letter-spacing: 0.05em`
- Background: Muted Pastels

### Accordions (FAQ)
- No container border
- Only `border-bottom: 1px solid #EAEAEA` as separator
- Icon: clear `+` / `-`

## 6. Iconography & Imagery Directives

| Type | Spec |
|------|------|
| **System Icons** | Phosphor Icons (Bold/Fill) or Radix UI Icons |
| **Illustrations** | Single-color continuous line sketches + single offset geometric shape (muted pastel fill) |
| **Photography** | High quality, warm tone, desaturated + `opacity: 0.04` warm grain overlay |
| **Hero Backgrounds** | Low-opacity full-width background images, soft radial light spots (`opacity: 0.03`) |

## 7. Subtle Motion & Micro-Animations

Animations should be "invisible" — present but non-intrusive.

| Animation Type | Parameters |
|----------------|-----------|
| **Scroll Entry** | `translateY(12px)` + `opacity: 0` → normal, `600ms` + `cubic-bezier(0.16, 1, 0.3, 1)`, use `IntersectionObserver` |
| **Hover States** | Card micro-shadow: `0 0 0` → `0 2px 8px rgba(0,0,0,0.04)`, `200ms` transition |
| **Active States** | Button: `scale(0.98)` |
| **Staggered Reveals** | Delay: `animation-delay: calc(var(--index) * 80ms)` |
| **Background Ambient** (optional) | Slow-moving gradient: `animation-duration: 20s+`, `opacity: 0.02-0.04`, `position: fixed; pointer-events: none` |

**Performance Rules:**
- Only animate `transform` and `opacity`
- No layout-triggering properties (`top`, `left`, `width`, `height`)
- `will-change: transform` only for actively animating elements

## 8. Execution Protocol

1. **Establish macro-whitespace first** — use large vertical spacing (`py-24` or `py-32`)
2. **Constrain content width** — `max-w-4xl` or `max-w-5xl`
3. **Apply typographic hierarchy and monochrome variables**
4. **Strictly follow** `1px solid #EAEAEA` border rule
5. **Add scroll entry animations**
6. **Add visual depth** through images, ambient gradients, or subtle textures
7. **Deliver native code** without manual adjustments needed
