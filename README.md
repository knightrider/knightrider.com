# knightrider.com

Static site for Knight Rider Consulting, ready for Netlify.

## Files

- `index.html` — primary landing page with inline CSS and Netlify contact form
- `services.html` — services page, served at `/services`
- `about.html` — about page, served at `/about`
- `thanks.html` — post-submit confirmation page
- `404.html` — not-found page, served by Netlify for unknown URLs
- `sitemap.xml`, `robots.txt` — crawl files; add new pages to the sitemap
- `netlify.toml` — publish directory and basic security headers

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
