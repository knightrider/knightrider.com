# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Engineering leaders, product leaders, and technology executives evaluating senior help for a new
software product or product expansion. They are often dealing with an unproven opportunity, unclear
first release, AI adoption pressure, modernization risk, or the cost of hiring a full product team
before the direction is proven.

## Product Purpose

Knight Rider Consulting is a boutique product development consultancy founded by Dale Lotts, not a
personal brand centered around Dale. The site should help qualified buyers quickly understand the
offer: senior product development from idea to first release, including validation, product
strategy, design, engineering, testing, AI judgment where useful, launch, and clean handover.
Success means the right prospects feel trust, recognize their standards in the message, and submit a
thoughtful contact request.

The company collaborates closely with other boutique consultancies that share a similar mindset and
approach. The brand should therefore read as a small, senior, trusted product development practice
with a strong partner network, not a solo expert page, agency marketplace, or generic vendor bench.

The message should lean into high standards and co-creation: "You care about the product. So do we."
Borrow the standards-based directness of Lotts Properties and the one-team product development
confidence of Livefront without copying either site visually.

The engineering standards from `/Users/dalelotts/dev/PoliceConductUS/engineering-standards` are
strong proof for the brand promise. Use them as language and operating evidence, not as a tooling
checklist: outcomes first, smallest correct thing, small provable releases, no hidden product
decisions, visible failure over silent recovery, validation evidence before completion claims,
accessibility as correctness, and AI work grounded in clear outcomes, constraints, and feedback
loops.

## Positioning

One senior loop. The same small senior team carries the product from validation through build,
launch, and handover. There is no junior bench and no handoff between strategy and delivery.

## Operating Context

Prospects reach the site two ways:

- **Referral check:** someone recommended Dale or the firm, and the visitor is confirming
  credibility before replying or taking a call.
- **Cold search:** the visitor searched for product development or MVP consulting and knows nothing
  about the firm.

Both end at the same action: a contact request through the form on the home page.

## Capabilities and Constraints

- Static HTML with inline CSS per page, hosted on Netlify. No build step and no framework.
- Pages: home (`/`), Services (`/services`), About (`/about`), a form confirmation page
  (`/thanks.html`), and a 404 page.
- The contact form is a Netlify form that posts to `/thanks.html`.
- Search targets, one per page: home is "software product development consulting", Services is "MVP
  development consulting", About is "boutique product development consultancy".
- The company's legal name is Knight Rider Consulting, Inc.

## Brand Personality

Direct, practical, trusted, standards-driven. The voice should feel experienced and candid, more
like senior product practitioners who can sit with executives, product leaders, designers, and
engineers than a generic transformation vendor. It should project confidence without hype, technical
depth without jargon-for-jargon's-sake, and selectivity without arrogance.

## Anti-references

Avoid generic SaaS and AI-startup landing page patterns: vague productivity promises, glossy AI
magic, gradient-heavy hero clichés, interchangeable card grids, dashboard theater, and corporate
transformation-speak. Avoid anything that makes the consulting offer feel like staff augmentation, a
course catalog, or a trendy AI agency.

## Evidence on Hand

- **Experience contexts named on the site:** Meta, Visa, IBM, Johnson & Johnson, Allstate, American
  Airlines, USAA, Pearson VUE, Galvanize. These are prior roles and consulting contexts. Not all are
  Knight Rider clients, and the site says so.
- **Figures on the site:** 32 years of production software. Meta nightly hardware-simulator test
  runs cut from 8+ hours to under 30 minutes. About 25,000 QA hours reduced in year one on adaptive
  exam and content systems.
- **Testimonials:** 15 received recommendations on Dale's LinkedIn profile
  (`https://www.linkedin.com/in/dalelotts/details/recommendations/`). Three are quoted on `/about`
  (David LaHaye, Sushil Kumar, Roger Grantham) and one on the home page (David LaHaye). Most of the
  rest praise teaching and agile coaching, which does not fit the positioning. They are about Dale,
  not the firm. Quote them exactly; do not invent or paraphrase quotes. Roger Grantham did not
  manage Dale, whatever LinkedIn says.
- **Not on hand:** written case studies, client logos cleared for use, pricing, and press. Do not
  fabricate any of them.
- **Assets:** `assets/krc-mark.png` (cropped K/R mark), `assets/krc-logo-square.png` (full square
  logo), `assets/og-image.png` (share card).

## Product Principles

1. Show practitioner credibility before polish: let concrete experience, operating judgment, and
   field-tested language carry trust.
2. Make the offer selective and consequential: this is limited-capacity senior product development
   from a boutique consultancy and trusted partner network, not a commodity service menu.
3. Ground AI in disciplined engineering practice: AI should read as a delivery capability with clear
   outcomes, constraints, evaluations, and feedback loops, not a novelty.
4. Connect product decisions, technical decisions, and leadership decisions: the site should show
   that a first release needs all three to be explicit.
5. Make standards concrete: high standards mean outside-in outcomes, small provable releases,
   explicit product decisions, tested behavior, accessible interfaces, visible failure modes, and
   validation evidence.
6. Reduce theater: favor plain-spoken specificity over transformation buzzwords.

## Accessibility & Inclusion

Target WCAG AA. Maintain strong color contrast, visible keyboard focus, semantic headings and form
labels, mobile-friendly touch targets, reduced-motion respect, and copy that can be understood by
non-specialist leaders without excluding technical readers.
