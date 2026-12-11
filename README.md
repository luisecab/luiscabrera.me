# luiscabrera.me

Personal portfolio site for Luis Cabrera ([www.luiscabrera.me](https://www.luiscabrera.me/)). Static HTML, CSS, and vanilla JavaScript with no build step or framework dependencies.

## File Layout

- `index.html` — Single-page markup, metadata, JSON-LD, and inline boot/analytics scripts
- `styles.css` — Deep-space theme, layout, responsive rules, and `@font-face` declarations
- `main.js` — Canvas starfield & galaxy, intro animation, scroll reveals, and CV request form (`fetch` to Supabase Edge Function)
- `vercel.json` — Vercel static config, `cleanUrls`, security headers (including CSP), and font cache headers
- `fonts/` — Self-hosted Inter variable WOFF2 subsets (`inter-latin-var.woff2`, `inter-latin-ext-pl-var.woff2`) and `OFL.txt`
- `scripts/csp-hashes.py` — Computes SHA-256 CSP hashes for the inline executable `<script>` blocks in `index.html`
- `robots.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt` — Crawl and AI discovery metadata
- `favicon.ico`, `favicon.svg`, `apple-touch-icon.png`, `logo-*.{webp,png,svg}` — Icons and company/university logos

## Running Locally

Serve the repository root with Python's built-in HTTP server:

```bash
python3 -m http.server
```

Then open `http://localhost:8000` in your browser.

## Deployment

Deployed automatically by Vercel from the `master` branch (`outputDirectory: "."`, no build command).

## Content Security Policy (CSP) Hashes

`vercel.json` enforces a strict `Content-Security-Policy` that allows only the two inline executable `<script>` blocks in `index.html` (the pre-paint intro boot script and the Vercel Web Analytics `window.va` stub) via SHA-256 hashes.

Whenever you edit either inline `<script>` in `index.html` (including whitespace or newlines), recompute the hashes and update `script-src` in `vercel.json`:

```bash
python3 scripts/csp-hashes.py
```

## Fonts & License

The Inter variable font files in `fonts/` are self-hosted and licensed under the SIL Open Font License 1.1 (see `fonts/OFL.txt`).
