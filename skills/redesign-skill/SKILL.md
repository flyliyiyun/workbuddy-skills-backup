---
name: redesign-existing-projects
description: Upgrades existing websites and apps to premium quality. Audits current design, identifies generic AI patterns, and applies high-end design standards without breaking functionality. Use when asked to improve, redesign, or audit an existing UI project.
---

# Redesign Skill

## How This Works

When applied to an existing project, follow this sequence:

1. **Scan** — Read the codebase. Identify the framework, styling method (Tailwind, vanilla CSS, styled-components, etc.), and current design patterns.
2. **Diagnose** — Run through the audit below. List every generic pattern, weak point, and missing state you find.
3. **Fix** — Apply targeted upgrades working with the existing stack. Do not rewrite from scratch. Improve what's there.

## Design Audit

### Typography
- **Browser default fonts or Inter everywhere.** Replace with a font that has character: `Geist`, `Outfit`, `Cabinet Grotesk`, `Satoshi`.
- **Headlines lack presence.** Increase size, tighten letter-spacing, reduce line-height.
- **Body text too wide.** Limit paragraph width to ~65 characters. Increase line-height.
- **Only Regular (400) and Bold (700) weights.** Introduce Medium (500) and SemiBold (600).
- **Numbers in proportional font.** Use monospace or `font-variant-numeric: tabular-nums` for data.
- **Missing letter-spacing adjustments.** Negative tracking for large headers, positive for labels.
- **Orphaned words.** Fix with `text-wrap: balance` or `text-wrap: pretty`.

### Color and Surfaces
- **Pure `#000000` background.** Replace with `#0a0a0a`, `#121212`, or tinted dark.
- **Oversaturated accent colors.** Keep saturation below 80%.
- **More than one accent color.** Pick one. Remove the rest.
- **Mixing warm and cool grays.** Stick to one gray family.
- **Purple/blue "AI gradient" aesthetic.** Replace with neutral bases and a single considered accent.
- **Generic `box-shadow`.** Tint shadows to match the background hue.
- **Flat design with zero texture.** Add subtle noise or grain to backgrounds.
- **Perfectly even gradients.** Use radial gradients, noise overlays, or mesh gradients instead.
- **Random dark sections in a light mode page.** Either commit to full dark mode or keep consistent tone throughout.
- **Empty, flat sections with no visual depth.** Add background imagery, subtle patterns, or ambient gradients. Use `https://picsum.photos/seed/{name}/1920/1080` when real assets unavailable.

### Layout
- **Everything centered and symmetrical.** Break symmetry with offset margins or mixed aspect ratios.
- **Three equal card columns as feature row.** Replace with 2-column zig-zag, asymmetric grid, or masonry.
- **Using `height: 100vh`.** Replace with `min-height: 100dvh`.
- **Complex flexbox percentage math.** Replace with CSS Grid.
- **No max-width container.** Add ~1200-1440px constraint with auto margins.
- **No overlap or depth.** Use negative margins to create layering and visual depth.
- **Missing whitespace.** Double the spacing. Let the design breathe.
- **Buttons not bottom-aligned in card groups.** Pin buttons to bottom of each card.

### Interactivity and States
- **No hover states on buttons.** Add background shift, slight scale, or translate.
- **No active/pressed feedback.** Add `scale(0.98)` or `translateY(1px)` on press.
- **Instant transitions.** Add smooth transitions (200-300ms) to all interactive elements.
- **Missing focus ring.** Ensure visible focus indicators for keyboard navigation.
- **No loading states.** Replace generic spinners with skeleton loaders matching layout shape.
- **No empty states.** Design a composed "getting started" view.
- **No error states.** Add clear, inline error messages for forms.
- **No indication of current page in navigation.** Style the active nav link differently.
- **Animations using `top`, `left`, `width`, `height`.** Switch to `transform` and `opacity`.

### Content
- **Generic names like "John Doe".** Use diverse, realistic-sounding names.
- **Fake round numbers like `99.99%`.** Use organic data: `47.2%`, `$99.00`.
- **Placeholder company names like "Acme Corp".** Invent contextual brand names.
- **AI copywriting cliches.** Never use "Elevate", "Seamless", "Unleash", "Next-Gen", "Delve".
- **Lorem Ipsum.** Never use placeholder latin text. Write real draft copy.

### Component Patterns
- **Generic card look.** Remove border, or use only background color, or only spacing.
- **Lucide or Feather icons exclusively.** Use Phosphor or Heroicons for differentiation.
- **Missing favicon.** Always include a branded favicon.

### Strategic Omissions
- **No legal links.** Add privacy policy and terms in footer.
- **No form validation.** Add client-side validation for emails and required fields.

## Upgrade Techniques

### Typography Upgrades
- **Variable font animation.** Interpolate weight or width on scroll or hover.
- **Text mask reveals.** Large typography acting as a window to video or animation.

### Layout Upgrades
- **Broken grid / asymmetry.** Elements deliberately ignore column structure.
- **Parallax card stacks.** Sections that stick and stack during scroll.

### Motion Upgrades
- **Staggered entry.** Elements cascade in with slight delays.
- **Spring physics.** Replace linear easing with spring-based motion.
- **Scroll-driven reveals.** Content entering through expanding masks tied to scroll progress.

### Surface Upgrades
- **True glassmorphism.** `backdrop-filter: blur` + 1px inner border + subtle inner shadow.
- **Spotlight borders.** Card borders that illuminate under the cursor.
- **Grain and noise overlays.** Fixed, pointer-events-none overlay with subtle noise.

## Fix Priority

1. **Font swap** — biggest instant improvement, lowest risk
2. **Color palette cleanup** — remove clashing or oversaturated colors
3. **Hover and active states** — makes the interface feel alive
4. **Layout and spacing** — proper grid, max-width, consistent padding
5. **Replace generic components** — swap cliche patterns for modern alternatives
6. **Add loading, empty, and error states** — makes it feel finished
7. **Polish typography scale and spacing** — the premium final touch

## Rules
- Work with the existing tech stack. Do not migrate frameworks.
- Do not break existing functionality. Test after every change.
- Before importing any new library, check the project's dependency file first.
- If the project uses Tailwind, check the version (v3 vs v4) before modifying config.
