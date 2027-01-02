---
name: Knight Rider Consulting
description:
  A dark, plain-spoken product development brand system for high-standards teams building new
  software products, with disciplined AI use when it helps the product.
colors:
  midnight-workbench: "oklch(9% 0.008 24)"
  deep-bench-black: "oklch(4% 0.006 24)"
  panel-charcoal: "oklch(13% 0.008 24)"
  text-chalk: "oklch(97% 0.006 24)"
  text-steel: "oklch(86% 0.018 255)"
  muted-slate: "oklch(72% 0.02 255)"
  identity-red: "oklch(62% 0.25 29)"
  identity-red-dark: "oklch(45% 0.21 29)"
  identity-red-hover: "oklch(55% 0.23 29)"
  hairline: "oklch(100% 0.006 24 / 0.09)"
  hairline-soft: "oklch(100% 0.006 24 / 0.055)"
  field-edge: "oklch(52% 0.02 255)"
  product-violet: "oklch(56% 0.17 285)"
  product-violet-light: "oklch(72% 0.15 285)"
  danger-rose: "oklch(70% 0.19 20)"
typography:
  display:
    fontFamily: "Saira Condensed, Atkinson Hyperlegible, system-ui, sans-serif"
    fontSize: "clamp(48px, 8vw, 86px)"
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Saira Condensed, Atkinson Hyperlegible, system-ui, sans-serif"
    fontSize: "clamp(30px, 3.6vw, 44px)"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.018em"
  title:
    fontFamily: "Atkinson Hyperlegible, system-ui, sans-serif"
    fontSize: "22px"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.03em"
  body:
    fontFamily:
      "Atkinson Hyperlegible, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.5
  lead:
    fontFamily: "Atkinson Hyperlegible, system-ui, sans-serif"
    fontSize: "clamp(18px, 2vw, 22px)"
    fontWeight: 400
    lineHeight: 1.55
  metric:
    fontFamily: "Atkinson Hyperlegible, system-ui, sans-serif"
    fontSize: "28px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.045em"
  small:
    fontFamily: "Atkinson Hyperlegible, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "'JetBrains Mono', ui-monospace, monospace"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.5
rounded:
  pill: "999px"
  xs: "10px"
  sm: "12px"
  md: "14px"
  lg: "18px"
  xl: "24px"
spacing:
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "22px"
  xl: "34px"
  section-y: "clamp(56px, 7vw, 76px)"
components:
  button-primary:
    backgroundColor: "{colors.identity-red-dark}"
    textColor: "{colors.text-chalk}"
    rounded: "{rounded.pill}"
    padding: "0 16px"
    height: "44px"
  button-secondary:
    backgroundColor: "{colors.panel-charcoal}"
    textColor: "{colors.text-chalk}"
    rounded: "{rounded.pill}"
    padding: "0 16px"
    height: "44px"
  card:
    backgroundColor: "{colors.panel-charcoal}"
    textColor: "{colors.text-chalk}"
    rounded: "{rounded.lg}"
    padding: "22px"
  input:
    backgroundColor: "{colors.deep-bench-black}"
    textColor: "{colors.text-chalk}"
    rounded: "{rounded.sm}"
    padding: "13px 14px"
---

# Design System: Knight Rider Consulting

<!-- impeccable:design-map -->
Name: Knight Rider Consulting
Colors: primary: identity-red oklch(62% 0.25 29); tertiary: danger-rose oklch(70% 0.19 20); neutral: midnight-workbench oklch(9% 0.008 24); primary: identity-red-dark oklch(45% 0.21 29) (+10 more in the sidecar)
Fonts: Saira Condensed (display, headline); Atkinson Hyperlegible (title, lead, metric, small); JetBrains Mono (label)
Type sizes: display clamp(48px, 8vw, 86px), headline clamp(30px, 3.6vw, 44px), title 22px, body 16px, lead clamp(18px, 2vw, 22px), metric 28px, small 14px, label 12px
Spacing: xs 8px, sm 12px, md 16px, lg 22px, xl 34px, section-y clamp(56px, 7vw, 76px)
Radius: pill 999px, xs 10px, sm 12px, md 14px, lg 18px, xl 24px
North Star: "The Product Decision Room"
Rules:
- The Logo Is the Punch Rule. Let the red/white mark carry the aggressive energy.
- The Two-Signal Rule. Red means Knight Rider identity and primary action.
- The Tinted Dark Rule. Neutrals should stay slightly tinted and layered.
- The Loud Headline, Quiet Detail Rule. Let the hero and section headings carry the logo’s racing
- The Mono Is Evidence Rule. Mono belongs on IDs, counters, compact labels, and operating notes.
- The Weight Belongs to Meaning Rule. Heavy shadow is reserved for containers that change the
- The Content Is Never Withheld Rule. Motion can pace attention, but it must not make visitors
Elevation:
- Ambient Panel: var(--shadow)
- Sheet Lift: inset 0 1px 0 var(--surface-hairline-strong), 0 18px 44px var(--soft-shadow)
- Inset Hairline: inset 0 1px 0 var(--surface-hairline)
Don't:
- Don't use generic SaaS and AI-startup landing page patterns.
- Don't use vague productivity promises, glossy AI magic, gradient-heavy hero clichés,
- Don't make the consulting offer feel like staff augmentation, a course catalog, or a trendy AI
- Don't make the company feel like a personal brand centered on Dale, even though Dale is the
- Don't use gradient text.
- Don't use side-stripe borders greater than 1px as accents.
- Don't use glassmorphism as a default decoration.
- Don't repeat tiny uppercase tracked labels above every section unless the pattern earns its
- Don't let mono type become shorthand for technical sophistication.
Do:
- Do keep the system direct, practical, and trusted.
- Do make high standards tangible through product judgment, engineering care, clear process,
- Do imply close collaboration and trusted partner relationships without making the company feel
- Do use Identity Red as the primary action color and Product Violet as the product/practice
- (+3 more)
Components (10): Buttons, Proof Cells, Navigation, Example Decision Brief, Primary Button, Secondary Button, Proof Cell, Standard Card, Input Field, Sticky Navigation
Map: assets/fonts
Full: .impeccable/design-full.md (read a section when you need its detail)
