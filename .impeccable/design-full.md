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

## 1. Overview

**Creative North Star: "The Product Decision Room"**

This system should feel like a small group of senior product practitioners helping leaders make a
product decision they can stand behind. It is dark because the scene is concentrated product and
technical decision-making: leaders looking at a consequential opportunity, late enough that vague
optimism is no longer useful. The mood is human, plain-spoken, team-centered, collaborative,
standards-driven, and selective.

Knight Rider Consulting is a boutique product development consultancy founded by Dale Lotts, but the
brand should not center Dale as the product. It should present a close-working product practice that
can collaborate with other boutique consultancies sharing similar methods, standards, and delivery
values. The core message is high-standards co-creation: "You care about the product. So do we."

The standards message should be backed by concrete operating discipline inspired by the engineering
standards repository: outcomes first, the smallest correct thing, small provable releases, no hidden
product decisions, visible failure over silent recovery, validation evidence before completion
claims, accessibility as correctness, and AI with clear outcomes, constraints, evaluations, and
feedback loops.

The current surface uses a restrained technical palette, compact labels, condensed identity
headlines, soft panels, and quiet signal accents. That restraint is useful only when it supports
credibility. It must never collapse into generic SaaS, AI-startup gloss, dashboard theater, or
transformation-speak.

**Key Characteristics:**

- Dark, focused, and calm, with red used as the identity and action signal and violet used as a
  product/practice signal.
- Large condensed identity typography for major page turns, quieter title typography for cards and
  details, and enough negative space to let difficult topics breathe.
- Rounded panels are allowed, but only when they clarify a real grouping or workflow.
- Copy and visuals should feel like working agreements, product standards, diagnostic notes, and
  field-tested practice.
- When the site says "high standards," it should name observable behaviors rather than vague quality
  claims.

## 2. Colors

The palette is restrained technical dark mode with a red identity/action signal, violet
product/practice signal, and one small status accent.

### Primary

- **Identity Red**: The brand signal. Use for the real logo, tiny section markers, and the smallest
  number of proof accents. It fails AA contrast under Text Chalk (3.8:1), so it never sits behind
  text.
- **Identity Red Dark**: The primary action fill. Use behind Text Chalk on main CTAs and the skip
  link.
- **Identity Red Hover**: The hover fill for primary actions. Brighter than Identity Red Dark and
  still AA under Text Chalk.
- **Product Violet**: Product/practice accent. Use for working panels, important labels, focus
  affordances, arrows, counters, and selected proof moments.
- **Product Violet Light**: The lighter interaction and metadata accent. Use for hover states,
  labels, arrows, counters, and glows that need to remain quiet.

### Tertiary

- **Danger Rose**: Reserved for future error states, validation, or warning copy. It exists in the
  token set but should stay rare.

### Neutral

- **Deep Bench Black**: Deepest page depth and hero gradient origin.
- **Midnight Workbench**: Primary page background.
- **Panel Charcoal**: Card and module foundation.
- **Text Chalk**: Main heading and high-emphasis text.
- **Text Steel**: Lead paragraphs, form labels, and secondary explanatory copy.
- **Muted Slate**: Supporting text, card copy, footers, and low-emphasis details.

### Logo Asset

The social/profile logo uses a black field, a bold white/red abstract K/R mark, a heavy condensed
KNIGHT/RIDER wordmark with RIDER in red, and widely tracked CONSULTING text. It carries motorsport
energy, speed, confidence, and a sharper red brand memory than the current violet site system.

Use this as a brand asset, not as the whole interface style. On the site, the cropped K/R mark is
the navigation mark, the favicon, and the touch icon. The full square mark is the organization logo
in structured data. The social share image is a separate 1200 by 630 card with the mark beside the
hero headline. Red is the identity and primary action signal; violet remains the product/practice
color. Avoid spreading full racing red across every card or surface, because it would make the
consultancy feel more aggressive and less senior.

### Named Rules

**The Logo Is the Punch Rule.** Let the red/white mark carry the aggressive energy. Surround it with
calm copy, disciplined spacing, and restrained surfaces.

**The Two-Signal Rule.** Red means Knight Rider identity and primary action. Violet means
product/practice structure. If a color does not fit one of those meanings, it probably does not
belong.

**The Tinted Dark Rule.** Neutrals should stay slightly tinted and layered. Avoid pure black and
pure white in new interface work, while preserving the logo asset as supplied.

### CSS Semantic Tokens

The implementation keeps repeated tonal values in `:root` so components read by intent rather than
raw opacity. Use these token families before adding one-off color values:

- **Surface tokens:** `--surface-soft`, `--surface-hover`, `--surface-hairline`,
  `--surface-hairline-strong`.
- **Scrim tokens:** `--header-scrim`, `--panel-strong`, `--input-bg`.
- **Border tokens:** `--border`, `--border-soft`, `--border-medium`, `--border-hover`,
  `--field-border` (form field edges, 3:1 against the form surface).
- **Interaction tokens:** `--focus-border`, `--focus-ring`, `--red-label`, `--red-ring`.
- **Signal tokens:** `--violet-glow`, `--hero-red-glow`, `--hero-violet-glow`.
- **Validation tokens:** `--danger-border`, `--danger-field`, `--danger-field-strong`,
  `--danger-text`, `--danger-wash`, `--danger-halo`.
- **Depth tokens:** `--deep-shadow`, `--soft-shadow`, and the composed `--shadow` token.

New CSS should not introduce raw `rgba()` values for surfaces, borders, shadows, focus rings, or
validation states. If a new value is repeated or expresses a reusable role, name it here and add it
to `:root`.

## 3. Typography

**Display Font:** Saira Condensed with system sans fallbacks. **Body Font:** Atkinson Hyperlegible
with system sans fallbacks. **Label/Mono Font:** JetBrains Mono for compact operational labels only.

**Character:** The current type pairs a condensed motorsport-adjacent display face with a highly
readable body face. Major headings can be loud and direct. Cards, proof, form copy, and process
details should stay quieter so the site feels senior rather than shouty.

### Hierarchy

- **Display** (700, `clamp(48px, 8vw, 86px)`, 0.95): Hero headlines only. Uppercase is allowed here
  because it echoes the logo.
- **Headline** (700, `clamp(30px, 3.6vw, 44px)`, 1): Section declarations and major narrative turns.
  Use uppercase sparingly but deliberately.
- **Title** (700, `22px`, 1.15): Card titles, proof titles, and process steps. Use title case, not
  all caps, to keep the long page from becoming aggressive.
- **Body** (400, `16px`, 1.5): General text. Keep readable line length near 65 to 75 characters
  where possible.
- **Lead Body** (400, `clamp(18px, 2vw, 22px)`, 1.55): Hero and section-level explanation.
- **Metric** (700, `28px`, 1): Proof figures on cards.
- **Small** (400, `14px`, 1.5): Navigation links, footers, form notes, and supporting detail.
- **Label** (500, `12px`, 1.5): Short operational labels, counters, and metadata. Use mono labels
  only when the label feels like a system note.

### Named Rules

**The Loud Headline, Quiet Detail Rule.** Let the hero and section headings carry the logo’s racing
energy. Let cards, proof, and form details speak in a quieter title case.

**The Mono Is Evidence Rule.** Mono belongs on IDs, counters, compact labels, and operating notes.
It is forbidden as generic developer costume.

### Loading Strategy

The five font files are self-hosted as woff2 in `assets/fonts` and declared with `@font-face` and
`font-display: swap` in each page's style block. The heading face (Saira Condensed 700) and the body
face (Atkinson Hyperlegible 400) are preloaded. No page loads anything from Google Fonts. Atkinson
ships 400 and 700 only, so those are the only body weights in use.

## Layout

Pages sit in one centered column (`1160px` maximum) with `22px` side padding, dropping to `16px`
below `620px`. Sections are spaced by `clamp(56px, 7vw, 76px)` top and bottom.

- **Home page:** The hero is a two-column grid (copy beside the example decision brief, `38px` gap).
  Section headers are one column (`760px` maximum): heading, then supporting copy. No label sits
  above a heading. The
  situation cards use named grid areas so one card can lead.
- **Services and About:** Content blocks fill the same `1160px` container as the home page in two
  columns. On About the colleague quotes span both columns and sit three across. The header is
  identical on all three pages: same link weight, size, spacing, and CTA.
- **Breakpoints:** `900px` collapses every multi-column grid to one column and hides the Experience
  link in the navigation. `620px` hides the brand wordmark, shortens the navigation CTA to "Start",
  and stacks the form. `480px` and `360px` only tighten the navigation CTA. The thanks and 404 pages
  have one breakpoint at `560px`.

## 4. Elevation

Depth comes from tonal layering, hairline borders, and one ambient shadow vocabulary. Most surfaces
are nearly flat at rest. Elevated panels appear when a block needs to feel like a working artifact,
such as the example decision brief or the contact form.

### Shadow Vocabulary

- **Ambient Panel** (`var(--shadow)`): Use for the contact form and the skip link.
- **Sheet Lift** (`inset 0 1px 0 var(--surface-hairline-strong), 0 18px 44px var(--soft-shadow)`):
  Use for the example decision brief, which needs to read as a document lying on the page.
- **Inset Hairline** (`inset 0 1px 0 var(--surface-hairline)`): Use for normal cards to separate
  them from the background without floating.

### Named Rules

**The Weight Belongs to Meaning Rule.** Heavy shadow is reserved for containers that change the
visitor's understanding of the offer. Ordinary service cards stay quiet.

## Shapes

Corners follow one scale: `10px` for the navigation mark, `12px` for inputs, `14px` for proof cells
and alerts, `18px` for cards and content blocks, `24px` for the form, and a full pill for
buttons. Borders are one pixel in a translucent white hairline.

## Motion

Motion is a quiet working-room reveal, not a showpiece. The homepage uses one restrained motion
layer: hero, section header, and major panel entrances fade and translate upward as they enter the
viewport. Individual service cards remain visible in normal flow so scroll-triggered motion never
creates blank grids or withheld content.

- Use `--ease-out-quart`, `--ease-out-quint`, and `--ease-out-expo` for all new motion.
- Keep feedback short: button press around `180ms`, reveal around `550ms`.
- Animate only `opacity` and `transform` unless there is a measured reason to do otherwise.
- Respect `prefers-reduced-motion`; reduced-motion users must get immediate visible content and
  normal scrolling.
- Validation feedback may use a brief horizontal nudge when a field becomes invalid, but do not loop
  or bounce.

**The Content Is Never Withheld Rule.** Motion can pace attention, but it must not make visitors
scroll through blank space. If a reveal target occupies a large area, animate the containing section
or panel, not every child card.

## 5. Components

### Buttons

- **Shape:** Fully rounded pill (`999px`) with compact horizontal padding (`0 16px`) and a minimum
  height of `44px`.
- **Primary:** Identity Red Dark background with Text Chalk foreground. Use for the single
  highest-intent action on a surface.
- **Hover / Focus:** Hover lifts `translateY(-1px)` and brightens the fill to Identity Red Hover.
  Focus uses a violet or red ring with WCAG-visible contrast.
- **Secondary:** Transparent dark surface with a soft white border. Use for intra-page navigation
  and lower-commitment exploration.

### Proof Cells

- **Style:** `14px` radius, soft border, `15px` padding, an `18px` figure over a `12px` muted
  caption.
- **Purpose:** The three experience facts under the hero, written out in words, never as shorthand.
  Below `620px` they drop the box and read as three plain lines. They must stay factual.

### Cards / Containers

- **Corner Style:** Standard cards use a generous curve (`18px`). Major artifacts use `24px`.
- **Background:** Subtle translucent surface over the dark workbench. Featured cards may use a
  violet wash.
- **Shadow Strategy:** Normal cards use inset hairline only. The form uses Ambient Panel. The
  example decision brief uses Sheet Lift.
- **Border:** One pixel soft white border. No side-stripe accents.
- **Internal Padding:** Standard card padding is `22px`. Plain lists use one marker: a short violet
  dash.
- **Nesting:** Cards never sit inside other cards or bordered panels.
- **Content Blocks:** Services and About use the same `18px` bordered surface with
  `clamp(20px, 3vw, 30px)` padding, one block per H2.

### Inputs / Fields

- **Style:** Dark field background, Field Edge border (3:1 against the form), `12px` radius,
  `13px 14px` padding.
- **Focus:** Violet border, violet keyboard outline, and a soft four-pixel focus halo. Red focus
  outlines are for links and buttons only, so focus never reads as an error.
- **Error / Disabled:** Danger Rose marks validation problems through a soft border, a low-chroma
  red field halo, inline recovery copy, and a compact form-level alert. Error copy should say
  exactly what to fix and preserve the visitor's input.

### Navigation

- **Style:** Sticky dark header with backdrop blur, cropped K/R mark, condensed uppercase brand
  wordmark, muted text links, and a red primary pill CTA.
- **Hover:** Text brightens to Text Chalk.
- **Links:** Experience (home page only), Services, About, then the CTA. Every link to the contact
  form on every page reads "Start a conversation". Links are at least `44px` tall.
- **Mobile:** Below `900px` the Experience link hides; Services, About, and the CTA stay. Below
  `620px` the wordmark hides and the CTA reads "Start". A contact path is always visible.

### Example Decision Brief

- **Style:** `18px` rounded sheet with Sheet Lift, a small meta row, a title, and five labelled rows
  (Customer, Problem, Evidence, Decision, Next check) separated by hairlines.
- **Purpose:** The signature hero artifact. It sits beside the headline and shows how the firm
  decides, in place of a process diagram.
- **Rule:** It is always labelled as an illustrative example, not a client. Do not add charts,
  status lights, record IDs, or a second artifact beside it.
- **Confirmation variant:** The thanks page answers a sent note in the same row format, without the
  sheet: Received (send time and sender name when the form passed them, a plain line otherwise), We
  read for, Next check. It states only what the page already promised.

## 6. Do's and Don'ts

### Do:

- **Do** keep the system direct, practical, and trusted. Every visual move should support a senior
  boutique product development consultancy’s credibility.
- **Do** make high standards tangible through product judgment, engineering care, clear process,
  co-creation, explicit decisions, accessibility, and verification evidence.
- **Do** imply close collaboration and trusted partner relationships without making the company feel
  large, generic, or outsourced.
- **Do** use Identity Red as the primary action color and Product Violet as the product/practice
  accent.
- **Do** make the offer feel selective and consequential through spacing, clear CTAs, and specific
  proof.
- **Do** replace repeated card grids with working artifacts when a section needs more personality.
- **Do** maintain WCAG AA contrast, visible keyboard focus, semantic labels, and mobile-friendly
  targets.

### Don't:

- **Don't** use generic SaaS and AI-startup landing page patterns.
- **Don't** use vague productivity promises, glossy AI magic, gradient-heavy hero clichés,
  interchangeable card grids, dashboard theater, or corporate transformation-speak.
- **Don't** make the consulting offer feel like staff augmentation, a course catalog, or a trendy AI
  agency.
- **Don't** make the company feel like a personal brand centered on Dale, even though Dale is the
  founder.
- **Don't** use gradient text.
- **Don't** use side-stripe borders greater than 1px as accents.
- **Don't** use glassmorphism as a default decoration.
- **Don't** repeat tiny uppercase tracked labels above every section unless the pattern earns its
  place.
- **Don't** let mono type become shorthand for technical sophistication.
