# knightrider.com

Static site for Knight Rider Consulting, ready for Netlify.

## Files

- `index.html` — primary landing page with inline CSS and Netlify contact form
- `services.html` — services page, served at `/services`
- `about.html` — about page, served at `/about`
- `thanks.html` — post-submit confirmation page
- `404.html` — not-found page, served by Netlify for unknown URLs
- `sitemap.xml`, `robots.txt` — crawl files; add new pages to the sitemap
- `llms.txt` — hand-written summary for AI assistants; edit it when the offer or contact details
  change
- `scripts/build-llms.py` — generates `llms-full.txt` (the full text of every page in the sitemap)
- `netlify.toml` — publish directory and basic security headers

## AI-readable files

`llms-full.txt` is generated, not edited. Netlify runs `python3 scripts/build-llms.py` on every
deploy, so the file always matches the published pages. It is in `.gitignore`.

- Page text comes from the `<main>` element of each page listed in `sitemap.xml`. A new page is
  included once it is in the sitemap.
- The title and summary at the top come from the first lines of `llms.txt`.
- To preview the output locally, run `python3 scripts/build-llms.py`.

## Netlify notes

The contact form is configured with:

```html
<form
  name="contact"
  method="POST"
  data-netlify="true"
  netlify-honeypot="bot-field"
  action="/thanks.html"
></form>
```

Deploy the repository/folder to Netlify with publish directory `.`. Netlify will detect the form
during deploy and capture submissions under **Forms → contact**.
