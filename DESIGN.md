---
name: Knight Rider Consulting
description: A dark, plain-spoken product development brand system for high-standards teams building new software products, with disciplined AI use when it helps the product.
colors:
  midnight-workbench: "oklch(9% 0.008 24)"
  deep-bench-black: "oklch(4% 0.006 24)"
  panel-charcoal: "oklch(13% 0.008 24)"
  text-chalk: "oklch(97% 0.006 24)"
  text-steel: "oklch(86% 0.018 255)"
  muted-slate: "oklch(72% 0.02 255)"
  quiet-slate: "oklch(56% 0.018 255)"
  identity-red: "oklch(62% 0.25 29)"
  product-violet: "oklch(56% 0.17 285)"
  product-violet-light: "oklch(72% 0.15 285)"
  signal-green: "oklch(70% 0.18 155)"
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
    fontSize: "clamp(34px, 4.8vw, 56px)"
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
    fontFamily: "Atkinson Hyperlegible, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: "16px"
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
  section-y: "92px"
components:
  button-primary:
    backgroundColor: "{colors.identity-red}"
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

## 1. Overview

**Creative North Star: "The Product Decision Room"**

This system should feel like a small group of senior product practitioners helping leaders make a product decision they can stand behind. It is dark because the scene is concentrated product and technical decision-making: leaders looking at a consequential opportunity, late enough that vague optimism is no longer useful. The mood is human, plain-spoken, team-centered, collaborative, standards-driven, and selective.

Knight Rider Consulting is a boutique product development consultancy founded by Dale Lotts, but the brand should not center Dale as the product. It should present a close-working product practice that can collaborate with other boutique consultancies sharing similar methods, standards, and delivery values. The core message is high-standards co-creation: "You care about the product. So do we."

The standards message should be backed by concrete operating discipline inspired by the engineering standards repository: outcomes first, the smallest correct thing, small provable releases, no hidden product decisions, visible failure over silent recovery, validation evidence before completion claims, accessibility as correctness, and AI with clear outcomes, constraints, evaluations, and feedback loops.

The current surface uses a restrained technical palette, compact labels, condensed identity headlines, soft panels, and quiet signal accents. That restraint is useful only when it supports credibility. It must never collapse into generic SaaS, AI-startup gloss, dashboard theater, or transformation-speak.

**Key Characteristics:**

- Dark, focused, and calm, with red used as the identity and action signal, violet used as a product/practice signal, and green reserved for status.
- Large condensed identity typography for major page turns, quieter title typography for cards and details, and enough negative space to let difficult topics breathe.
- Rounded panels are allowed, but only when they clarify a real grouping or workflow.
- Copy and visuals should feel like working agreements, product standards, diagnostic notes, and field-tested practice.
- When the site says "high standards," it should name observable behaviors rather than vague quality claims.

## 2. Colors

The palette is restrained technical dark mode with a red identity/action signal, violet product/practice signal, and one small status accent.

### Primary

- **Identity Red**: The brand and primary action signal. Use for the real logo, main CTAs, tiny section markers, and the smallest number of proof accents.
- **Product Violet**: Product/practice accent. Use for working panels, important labels, focus affordances, arrows, counters, and selected proof moments.
- **Product Violet Light**: The lighter interaction and metadata accent. Use for hover states, labels, arrows, counters, and glows that need to remain quiet.

### Secondary

- **Signal Green**: Small status, readiness, and progress cues. Use as a dot, glow, or subtle wash only. It should not become a second brand color competing with violet.

### Tertiary

- **Danger Rose**: Reserved for future error states, validation, or warning copy. It exists in the token set but should stay rare.

### Neutral

- **Deep Bench Black**: Deepest page depth and hero gradient origin.
- **Midnight Workbench**: Primary page background.
- **Panel Charcoal**: Card and module foundation.
- **Text Chalk**: Main heading and high-emphasis text.
- **Text Steel**: Lead paragraphs, form labels, and secondary explanatory copy.
- **Muted Slate**: Supporting text, chips, footers, and low-emphasis details.
- **Quiet Slate**: Lowest-emphasis text. Use sparingly and check contrast.

### Logo Asset

The social/profile logo uses a black field, a bold white/red abstract K/R mark, a heavy condensed KNIGHT/RIDER wordmark with RIDER in red, and widely tracked CONSULTING text. It carries motorsport energy, speed, confidence, and a sharper red brand memory than the current violet/green site system.

Use this as a brand asset, not as the whole interface style. On the site, the cropped K/R mark replaces the temporary KR monogram in navigation, and the full square mark is used for favicon and social metadata. Red is the identity and primary action signal; violet remains the product/practice color. Avoid spreading full racing red across every card or surface, because it would make the consultancy feel more aggressive and less senior.

### Named Rules

**The Logo Is the Punch Rule.** Let the red/white mark carry the aggressive energy. Surround it with calm copy, disciplined spacing, and restrained surfaces.

**The Two-Signal Rule.** Red means Knight Rider identity and primary action. Violet means product/practice structure. If a color does not fit one of those meanings, it probably does not belong.

**The Signal, Not Decoration Rule.** Green means readiness, progress, or reality check. If it is only decorative, remove it.

**The Tinted Dark Rule.** Neutrals should stay slightly tinted and layered. Avoid pure black and pure white in new interface work, while preserving the logo asset as supplied.

### CSS Semantic Tokens

The implementation keeps repeated tonal values in `:root` so components read by intent rather than raw opacity. Use these token families before adding one-off color values:

- **Surface tokens:** `--surface-soft`, `--surface-hover`, `--surface-highlight`, `--surface-hairline`, `--surface-hairline-strong`.
- **Scrim tokens:** `--header-scrim`, `--panel-scrim`, `--panel-strong`, `--panel-stronger`, `--input-bg`.
- **Interaction tokens:** `--focus-border`, `--focus-ring`, `--red-label`, `--red-bright`, `--red-ring`, `--red-dot`.
- **Signal tokens:** `--violet-glow`, `--violet-glow-strong`, `--violet-wash`, `--violet-wash-strong`, `--green-wash`.
- **Validation tokens:** `--danger-border`, `--danger-field`, `--danger-field-strong`, `--danger-text`, `--danger-wash`, `--danger-halo`.
- **Depth tokens:** `--deep-shadow`, `--soft-shadow`, `--mask-strong`, and the composed `--shadow` token.

New CSS should not introduce raw `rgba()` values for surfaces, borders, shadows, focus rings, or validation states. If a new value is repeated or expresses a reusable role, name it here and add it to `:root`.

## 3. Typography

**Display Font:** Saira Condensed with system sans fallbacks.
**Body Font:** Atkinson Hyperlegible with system sans fallbacks.
**Label/Mono Font:** JetBrains Mono for compact operational labels only.

**Character:** The current type pairs a condensed motorsport-adjacent display face with a highly readable body face. Major headings can be loud and direct. Cards, proof, form copy, and process details should stay quieter so the site feels senior rather than shouty.

### Hierarchy

- **Display** (700, `clamp(48px, 8vw, 86px)`, 0.95): Hero headlines only. Uppercase is allowed here because it echoes the logo.
- **Headline** (700, `clamp(34px, 4.8vw, 56px)`, 1): Section declarations and major narrative turns. Use uppercase sparingly but deliberately.
- **Title** (700, `22px`, 1.15): Card titles, proof titles, and process steps. Use title case, not all caps, to keep the long page from becoming aggressive.
- **Body** (400, `16px`, 1.5): General text. Keep readable line length near 65 to 75 characters where possible.
- **Lead Body** (400, `clamp(18px, 2vw, 22px)`, 1.55): Hero and section-level explanation.
- **Label** (500, `12px`, 1.5): Short operational labels, counters, and metadata. Use mono labels only when the label feels like a system note.

### Named Rules

**The Loud Headline, Quiet Detail Rule.** Let the hero and section headings carry the logo’s racing energy. Let cards, proof, and form details speak in a quieter title case.

**The Mono Is Evidence Rule.** Mono belongs on IDs, counters, compact labels, and operating notes. It is forbidden as generic developer costume.

### Loading Strategy

The site keeps the brand typography but loads the Google Fonts stylesheet asynchronously with `media="print"` plus `onload="this.media='all'"`, paired with `display=optional` and a `<noscript>` fallback. This preserves first paint and prevents web-font layout shift under throttled mobile conditions. Do not return the font stylesheet to a render-blocking `<link rel="stylesheet">` unless a measured test proves the trade-off is worth it.

## 4. Elevation

Depth comes from tonal layering, hairline borders, and one ambient shadow vocabulary. Most surfaces are nearly flat at rest. Elevated panels appear when a block needs to feel like a working artifact, such as the operating loop, quote band, or contact form.

### Shadow Vocabulary

- **Ambient Panel** (`var(--shadow)`): Use for hero panels, quote bands, and forms that need structural priority.
- **Inset Hairline** (`inset 0 1px 0 var(--surface-hairline)`): Use for normal cards to separate them from the background without floating.
- **Violet Mark Glow** (`inset 0 0 18px var(--violet-glow)`): Use only for the brand mark or similarly tiny identity artifacts.
- **Signal Dot Glow** (`0 0 20px var(--green)`): Use only on tiny status dots.

### Named Rules

**The Weight Belongs to Meaning Rule.** Heavy shadow is reserved for containers that change the visitor's understanding of the offer. Ordinary service cards stay quiet.

## Motion

Motion is a quiet working-room reveal, not a showpiece. The homepage uses one restrained motion layer: hero, section header, and major panel entrances fade and translate upward as they enter the viewport. Individual service cards remain visible in normal flow so scroll-triggered motion never creates blank grids or withheld content.

- Use `--ease-out-quart`, `--ease-out-quint`, and `--ease-out-expo` for all new motion.
- Keep feedback short: button press around `180ms`, reveal around `550ms`.
- Animate only `opacity` and `transform` unless there is a measured reason to do otherwise.
- Respect `prefers-reduced-motion`; reduced-motion users must get immediate visible content and normal scrolling.
- Validation feedback may use a brief horizontal nudge when a field becomes invalid, but do not loop or bounce.

**The Content Is Never Withheld Rule.** Motion can pace attention, but it must not make visitors scroll through blank space. If a reveal target occupies a large area, animate the containing section or panel, not every child card.

## 5. Components

### Buttons

- **Shape:** Fully rounded pill (`999px`) with compact horizontal padding (`0 16px`) and a minimum height of `44px`.
- **Primary:** Identity Red background with Text Chalk foreground. Use for the single highest-intent action on a surface.
- **Hover / Focus:** Hover lifts `translateY(-1px)` and brightens the red. Focus uses a violet or red ring with WCAG-visible contrast.
- **Secondary:** Transparent dark surface with a soft white border. Use for intra-page navigation and lower-commitment exploration.

### Chips

- **Style:** Rounded pill (`999px`), muted text, soft border, and transparent surface.
- **Purpose:** Client names and compact proof signals. Chips must stay factual. Do not turn them into decorative badges.

### Cards / Containers

- **Corner Style:** Standard cards use a generous curve (`18px`). Major artifacts use `24px`.
- **Background:** Subtle translucent surface over the dark workbench. Featured cards may use a violet wash.
- **Shadow Strategy:** Normal cards use inset hairline only. Hero panels, forms, and quotes use Ambient Panel.
- **Border:** One pixel soft white border. No side-stripe accents.
- **Internal Padding:** Standard card padding is `22px`; smaller nested loop cards use `16px`.

### Inputs / Fields

- **Style:** Dark field background, soft border, `12px` radius, `13px 14px` padding.
- **Focus:** Violet border plus a soft four-pixel focus halo.
- **Error / Disabled:** Danger Rose marks validation problems through a soft border, a low-chroma red field halo, inline recovery copy, and a compact form-level alert. Error copy should say exactly what to fix and preserve the visitor's input.

### Navigation

- **Style:** Sticky dark header with backdrop blur, cropped K/R mark, condensed uppercase brand wordmark, muted text links, and a pill CTA.
- **Hover:** Text brightens to Text Chalk.
- **Mobile:** Current implementation hides section links below `900px`. Future work must preserve a clear contact path on small screens.

### Operating Loop Panel

- **Style:** Large `24px` rounded panel with Ambient Panel shadow, radial violet wash, and three compact loop cards.
- **Purpose:** Show the working agreement: listen where the work happens, ship the smallest valuable slice, leave people stronger.
- **Rule:** This component is a proof artifact, not a fake dashboard. Do not add meaningless charts or product chrome.

## 6. Do's and Don'ts

### Do:

- **Do** keep the system direct, practical, and trusted. Every visual move should support a senior boutique product development consultancy’s credibility.
- **Do** make high standards tangible through product judgment, engineering care, clear process, co-creation, explicit decisions, accessibility, and verification evidence.
- **Do** imply close collaboration and trusted partner relationships without making the company feel large, generic, or outsourced.
- **Do** use Identity Red as the primary action color and Product Violet as the product/practice accent.
- **Do** use Signal Green for status-like cues only.
- **Do** make the offer feel selective and consequential through spacing, clear CTAs, and specific proof.
- **Do** replace repeated card grids with working artifacts when a section needs more personality.
- **Do** maintain WCAG AA contrast, visible keyboard focus, semantic labels, and mobile-friendly targets.

### Don't:

- **Don't** use generic SaaS and AI-startup landing page patterns.
- **Don't** use vague productivity promises, glossy AI magic, gradient-heavy hero clichés, interchangeable card grids, dashboard theater, or corporate transformation-speak.
- **Don't** make the consulting offer feel like staff augmentation, a course catalog, or a trendy AI agency.
- **Don't** make the company feel like a personal brand centered on Dale, even though Dale is the founder.
- **Don't** use gradient text.
- **Don't** use side-stripe borders greater than 1px as accents.
- **Don't** use glassmorphism as a default decoration.
- **Don't** repeat tiny uppercase tracked labels above every section unless the pattern earns its place.
- **Don't** let mono type become shorthand for technical sophistication.
