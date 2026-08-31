# Healthy Smile — static site rebuild

Static rebuild of [onahealthysmile.com](https://www.onahealthysmile.com/) (Healthy Smile,
Dr. Suzzette Lirio Ona, Grand Rapids MI), moved off WordPress after the site was
compromised via an outdated plugin. Zero server-side code, zero maintenance burden.

**This is a STAGING deployment.** Every page carries a `noindex, nofollow` meta tag and
`robots.txt` blocks all crawling. The live site, DNS, and SiteGround are untouched.

## Design (v2)

The site was redesigned in Aug 2026 around a researched direction ("warm neighborhood
premium" — see the redesign brief artifact): trust/conversion content first, template-y
visuals second. The system:

- **Type**: Fraunces (Google Fonts, variable) for display; system stack for body. 65ch
  prose measure.
- **Color**: brand purple `#630063` for voice, magenta `#b000b0` reserved for primary
  CTAs, plum-tinted neutrals (no pure greys), one deep-plum dark band + footer.
  All tokens are CSS variables at the top of `site/style.css`.
- **Homepage**: feeling-led hero with the real front-desk photo + proof chips → 3 care
  cards → Meet Dr. Ona (credentials surfaced) → dark "difference" band (comfort,
  sedation/hospital dentistry, disability care) → Google review quotes → insurance
  strip → map/hours → CTA band. The 12 staff bios moved to the new `/team/` page.
- **Emergency page** is phone-first with first-aid triage cards and a 911 note.
- **New Patient** page is framed as "Your First Visit" (URL unchanged) with
  what-to-expect steps and the insurance/CareCredit info anchored at `#insurance`.
- Service pages keep their Q&A structure and gain an insurance line + booking CTA.
- Accessibility: focus-visible states, 44px+ tap targets on tel/book links,
  `prefers-reduced-motion` guard, semantic headings, skip link.

The hero chip shows the real Google Business Profile rating (4.8, 290 reviews as of
Aug 2026 — verified against the Maps listing); refresh it now and then so it stays
truthful. **TODO when available**: real before/after photos need signed HIPAA
marketing authorizations.

## Layout

| Path | What it is |
|---|---|
| `docs/` | The built site — this is what GitHub Pages serves. Plain HTML/CSS, no build artifacts needed at runtime. |
| `site/` | Source: `template.html` (shared header/footer), `style.css` (design system), `fragments/` (home, new-patient, family, cosmetic, hospital, team) |
| `tools/pages_data.py` | Content for the 20 service pages, as data |
| `tools/build.py` | Stamps template + content into `docs/` — run `python3 tools/build.py` after any edit to `site/` or `tools/pages_data.py` |
| `archive/` | Read-only crawl of the live WordPress site (rendered HTML + full-res original images) — the source of truth, kept so nothing is ever lost |
| `tools/archive_crawl.py`, `tools/fetch_images.py`, `tools/extract_content.py` | The scripts that produced `archive/` and `content/` |
| `content/` | Plain-text extraction of every live page's copy (used to build the new pages) |
| `screenshots/` | Current v2 captures (headless Chrome; mobile shots use an iframe to defeat Chrome's ~500px min-window clamp) |

All 25 live URLs are preserved exactly, including the misspelled
`/family/sleep-apnea-snore-gaurd/` (it's what Google has indexed; only the visible text
is spelled correctly). One page is additive: `/team/`. Internal links are relative, so
the site works both at the staging subpath (`/healthy-smile/`) and at the domain root —
no changes needed at go-live.

Images were re-encoded from the full-resolution originals (whole site is ~2.8 MB vs
~29 MB of originals; originals are kept in `archive/`). The homepage hero
(`hero-team.jpg`) is the real front-desk photo from the archive.

## Editing

- Shared header/footer/nav: `site/template.html`
- Styles/design tokens: `site/style.css`
- Home / First Visit / Family hub / Cosmetic hub / Emergency / Team: `site/fragments/*.html`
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
