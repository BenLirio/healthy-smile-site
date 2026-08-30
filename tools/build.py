#!/usr/bin/env python3
"""Build the static site into docs/ from site/ templates + tools/pages_data.py.

Usage: python3 tools/build.py
All internal links use a per-page relative prefix, so the output works both at
https://<user>.github.io/healthy-smile/ (staging) and at the domain root.
"""
import html
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pages_data import FAMILY_NAV, COSMETIC_NAV, FAMILY_PAGES, COSMETIC_PAGES

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DOCS = ROOT / "docs"
PROD_BASE = "https://www.onahealthysmile.com"  # used only for sitemap.xml (go-live)

TEMPLATE = (SITE / "template.html").read_text()

# Google Business Profile links. The old WordPress site linked a 2400-char
# search-results URL; these short forms target the same listing via its
# place_id (verified to resolve to Healthy Smile, 2021 44th St SE — the
# profile's ftid 0x8819b33bb23f06eb:0xabd27863ad69cc5a / cid 12381090695101402202).
PLACE_ID = "ChIJ6wY_sjuzGYgRWsxprWN40qs"
REVIEW_WRITE_URL = "https://search.google.com/local/writereview?placeid=" + PLACE_ID
REVIEW_READ_URL = "https://search.google.com/local/reviews?placeid=" + PLACE_ID

JSONLD_HOME = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "name": "Healthy Smile",
  "alternateName": "Ona Healthy Smile - Family & Cosmetic Dentistry",
  "url": "https://www.onahealthysmile.com/",
  "telephone": "+16162818338",
  "email": "info@onahealthysmile.com",
  "image": "https://www.onahealthysmile.com/assets/img/hero.jpg",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "2021 44th St SE, Suite A",
    "addressLocality": "Grand Rapids",
    "addressRegion": "MI",
    "postalCode": "49508",
    "addressCountry": "US"
  },
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "08:00", "closes": "20:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday", "Saturday"], "opens": "08:00", "closes": "16:00"}
  ],
  "founder": {"@type": "Person", "name": "Dr. Suzzette Lirio Ona", "jobTitle": "General Dentist"},
  "hasMap": "https://www.google.com/maps/search/?api=1&query=Healthy+Smile+2021+44th+St+SE+Suite+A+Grand+Rapids+MI+49508",
  "sameAs": ["https://www.facebook.com/onahealthysmile/"]
}
</script>"""


def render(path, title, desc, content, nav_key=None, jsonld=""):
    """path: '' for home, 'family/implants/' etc."""
    depth = path.rstrip("/").count("/") + 1 if path else 0
    rel = "../" * depth
    out = TEMPLATE
    out = out.replace("{{title}}", html.escape(title))
    out = out.replace("{{desc}}", html.escape(desc))
    out = out.replace("{{jsonld}}", jsonld)
    out = out.replace("{{content}}", content)
    out = out.replace("{{review-url}}", REVIEW_WRITE_URL)
    out = out.replace("{{reviews-url}}", REVIEW_READ_URL)
    for key in ("home", "new-patient", "family", "cosmetic", "hospital", "team"):
        out = out.replace("{{cur-%s}}" % key,
                          ' aria-current="page"' if key == nav_key else "")
    out = out.replace("{{root}}", rel if rel else "./")
    dest = DOCS / path / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)
    return path


def service_body(section, slug, page, nav):
    """Article + sibling-services sidebar for one service page."""
    parts = ['<section class="page-title"><div class="wrap"><h1>%s</h1></div></section>' % page["h1"],
             '<div class="wrap content-cols">', '<article class="article">']
    for item in page["sections"]:
        kind = item[0]
        if kind == "h2":
            parts.append("<h2>%s</h2>" % item[1])
        elif kind == "p":
            parts.append("<p>%s</p>" % item[1])
        elif kind == "ul":
            parts.append("<ul>%s</ul>" % "".join("<li>%s</li>" % li for li in item[1]))
        elif kind == "img":
            parts.append('<img src="{{root}}%s" alt="%s" loading="lazy">' % (item[1], html.escape(item[2])))
    parts.append(
        '<div class="article-cta">'
        "<h2>Questions about %s?</h2>"
        '<p>We accept almost all insurance plans, and CareCredit payment plans are available &mdash; '
        'see <a href="{{root}}new-patient/#insurance">insurance &amp; payment details</a>. '
        "Call us or book online and we&rsquo;ll walk you through your options.</p>"
        '<div class="hero-ctas">'
        '<a class="btn btn-primary" href="https://app.nexhealth.com/appt/healthy-smile">Book an Appointment</a>'
        '<a class="btn btn-outline" href="tel:+16162818338">Call (616) 281-8338</a>'
        "</div></div>" % page.get("cta_topic", page["h1"].lower())
    )
    parts.append("</article>")

    hub_label = "Family" if section == "family" else "Cosmetic"
    links = "".join(
        '<li><a href="{{root}}%s/%s/"%s>%s</a></li>'
        % (section, s, ' aria-current="page"' if s == slug else "", label)
        for s, label in nav
    )
    parts.append(
        '<aside class="sidebar">'
        '<div class="sidebox"><h2>%s Services</h2><ul>%s</ul></div>'
        '<div class="sidebox"><h2>Questions?</h2>'
        '<p>Call us at <a href="tel:+16162818338">(616) 281-8338</a> or book online.</p>'
        '<a class="btn btn-primary" href="https://app.nexhealth.com/appt/healthy-smile">Book an Appointment</a>'
        "</div></aside>" % (hub_label, links)
    )
    parts.append("</div>")
    return "\n".join(parts)


def main():
    # fresh output, keeping the pre-optimized images in docs/assets/img
    for p in DOCS.iterdir() if DOCS.exists() else []:
        if p.name == "assets":
            continue
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SITE / "style.css", DOCS / "assets" / "style.css")

    frag = lambda name: (SITE / "fragments" / (name + ".html")).read_text()
    site_desc = ("Family & Cosmetic Dentistry in Grand Rapids, Michigan. We work every day "
                 "so that we can give each other and the people we care for something to smile about!")
    pages = []

    pages.append(render("", "Family & Cosmetic Dentistry - Healthy Smile - Grand Rapids",
                        site_desc, frag("home"), "home", JSONLD_HOME))
    pages.append(render("new-patient/", "Your First Visit - Healthy Smile - Grand Rapids",
                        "What to expect at your first visit to Healthy Smile in Grand Rapids: "
                        "a gentle exam, clear options, and how insurance and payment plans work.",
                        frag("new-patient"), "new-patient"))
    pages.append(render("team/", "Our Team - Healthy Smile - Grand Rapids",
                        "Meet Dr. Suzzette Lirio Ona and the Healthy Smile team: hygienists, "
                        "assistants and coordinators caring for Grand Rapids families.",
                        frag("team"), "team"))
    pages.append(render("family/", "Family - Healthy Smile",
                        "Comprehensive, compassionate dental care for children, adolescents and "
                        "the whole family at Healthy Smile in Grand Rapids, Michigan.",
                        frag("family"), "family"))
    pages.append(render("cosmetic/", "Cosmetic Dentistry - Grand Rapids - Healthy Smile",
                        "Cosmetic Dentistry in Grand Rapids, Michigan. We work every day so that we can "
                        "give each other and the people we care for something to smile about!",
                        frag("cosmetic"), "cosmetic"))
    pages.append(render("hospital/", "Dental Emergency - Healthy Smile - Grand Rapids",
                        "Dental emergency? Healthy Smile reserves time for emergency appointments "
                        "Monday through Saturday. Call (616) 281-8338.",
                        frag("hospital"), "hospital"))

    for slug, _label in FAMILY_NAV:
        page = FAMILY_PAGES[slug]
        pages.append(render("family/%s/" % slug, page["title"], page["desc"],
                            service_body("family", slug, page, FAMILY_NAV), "family"))
    for slug, _label in COSMETIC_NAV:
        page = COSMETIC_PAGES[slug]
        pages.append(render("cosmetic/%s/" % slug, page["title"], page["desc"],
                            service_body("cosmetic", slug, page, COSMETIC_NAV), "cosmetic"))

    # staging robots.txt — open this up at go-live
    (DOCS / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
    (DOCS / ".nojekyll").write_text("")
    # sitemap uses production URLs; harmless on staging (everything is noindex'd anyway)
    urls = "\n".join("  <url><loc>%s/%s</loc></url>" % (PROD_BASE, p) for p in pages)
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % urls)

    print("Built %d pages into docs/" % len(pages))
    # 25 preserved live URLs + the new /team/ page
    assert len(pages) == 26, "expected 26 pages, got %d" % len(pages)


if __name__ == "__main__":
    main()
