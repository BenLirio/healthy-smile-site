# Healthy Smile — static site rebuild

Static rebuild of [onahealthysmile.com](https://www.onahealthysmile.com/) (Healthy Smile,
Dr. Suzzette Lirio Ona, Grand Rapids MI), moved off WordPress after the site was
compromised via an outdated plugin. Zero server-side code, zero maintenance burden.

**This is a STAGING deployment.** Every page carries a `noindex, nofollow` meta tag and
`robots.txt` blocks all crawling. The live site, DNS, and SiteGround are untouched.

## Layout

| Path | What it is |
|---|---|
| `docs/` | The built site — this is what GitHub Pages serves. Plain HTML/CSS, no build artifacts needed at runtime. |
| `site/` | Source: `template.html` (shared header/footer), `style.css`, `fragments/` (the 5 custom pages) |
| `tools/pages_data.py` | Content for the 20 service pages, as data |
| `tools/build.py` | Stamps template + content into `docs/` — run `python3 tools/build.py` after any edit to `site/` or `tools/pages_data.py` |
| `archive/` | Read-only crawl of the live WordPress site (rendered HTML + full-res original images) — the source of truth, kept so nothing is ever lost |
| `tools/archive_crawl.py`, `tools/fetch_images.py`, `tools/extract_content.py` | The scripts that produced `archive/` and `content/` |
| `content/` | Plain-text extraction of every live page's copy (used to build the new pages) |

All 25 live URLs are preserved exactly, including the misspelled
`/family/sleep-apnea-snore-gaurd/` (it's what Google has indexed; only the visible text
is spelled correctly). Internal links are relative, so the site works both at the
staging subpath (`/healthy-smile/`) and at the domain root — no changes needed at go-live.

Images were re-encoded from the full-resolution originals (whole site is ~2.4 MB vs
~29 MB of originals; originals are kept in `archive/`).

## Editing

- Shared header/footer/nav: `site/template.html`
- Styles: `site/style.css` (brand colors are CSS variables at the top)
- Home / New Patient / Family hub / Cosmetic hub / Dental Emergency: `site/fragments/*.html`
- The 20 service pages: `tools/pages_data.py`
- Then rebuild: `python3 tools/build.py` and commit `docs/`

## Go-live checklist (FUTURE task — owner's explicit instruction required)

1. **Strip the noindex tags** — each page has exactly one grep-able line:
   `grep -rl STAGING-NOINDEX docs/` … remove that line everywhere. The clean way is to
   delete the line from `site/template.html` and re-run `python3 tools/build.py`.
2. **Open up robots.txt** — replace `Disallow: /` with `Allow: /` (edit the
   `robots.txt` block in `tools/build.py`, or `docs/robots.txt` directly), and add
   `Sitemap: https://www.onahealthysmile.com/sitemap.xml`.
3. **Custom domain**: add `www.onahealthysmile.com` as the custom domain in the repo's
   Pages settings (this creates a `CNAME` file). Links are relative so nothing else changes.
4. **At SiteGround / DNS**: point `www` (CNAME → `benlirio.github.io`) and the apex
   (A records → GitHub Pages IPs) at GitHub Pages, **leaving MX records untouched** —
   info@onahealthysmile.com email must keep working.
5. Verify HTTPS is enforced, resubmit `sitemap.xml` in Google Search Console, and
   spot-check top rankings after a week.
