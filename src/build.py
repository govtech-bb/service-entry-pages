"""
Build static entry-point pages for every government form.

Outputs HTML, Markdown and JSON per service, plus a homepage, category
landings, and a shared 'common assumptions' index that calls out the recurring
guesses across the whole prototype.

Run from the repo root:
    python3 src/build.py

Output goes to ./dist/.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path
from html import escape

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
ROOT = SRC.parent
OUT = ROOT / "dist"
DATA_DIR = SRC / "data"
SERVICES_DIR = DATA_DIR / "services"

STYLES_URL = "https://unpkg.com/@govtech-bb/styles@1.0.0-alpha.16/dist/styles.css"
CREST_URL = "https://unpkg.com/@govtech-bb/styles@1.0.0-alpha.16/dist/assets/images/govbb-creast.svg"
LOGO_URL = "https://unpkg.com/@govtech-bb/styles@1.0.0-alpha.16/dist/assets/images/govbb-logo.svg"

LAST_UPDATED = "13 May 2026"

# Sections that are inferred by default. A service can opt-out per section by
# adding the section name to its `verified_sections` list.
DEFAULT_UNVERIFIED = {
    "who_can_apply",
    "documents",
    "fees",
    "how_to_apply",
    "edge_cases",
    "after",
    "contact",
}

# Common assumption patterns rendered on the shared /common-assumptions.html
# page. Each pattern is detected by a regex over each service's assumptions list.
COMMON_PATTERNS = [
    {
        "title": "Processing times",
        "what": "How long the service takes",
        "explanation": "We do not have published processing-time information for any of these services. Each entry page now says we do not know, and asks the citizen to check with the responsible agency. The pattern below shows you which pages need a real processing time added.",
        "match": lambda s: True,   # applies to every service – see below
        "section": "how_long",
    },
    {
        "title": "Fees",
        "what": "What the service costs",
        "explanation": "Most forms do not state a fee. Where we have shown one (for example $50 BBD for a vehicle investigation, $200 BBD for a short-term work permit), it came from the form itself. Where we have hedged with 'confirm with the agency' or 'fees vary', it is because the form was silent and we did not want to invent a figure.",
        "match": lambda a: any(k in a.lower() for k in ("fee", "$", "bbd", "cost")),
    },
    {
        "title": "Eligibility ages",
        "what": "Minimum and maximum ages for an applicant",
        "explanation": "Several forms do not name an age range, but our entry pages do (for example '18 or over', '16 to 30 for BYAC', 'aged 60+ for the pensioner declaration'). These are general practice or long-standing rules in Barbados rather than items quoted from the form.",
        "match": lambda a: any(k in a.lower() for k in ("aged", "over 18", "21 or over", "21+", "60 or over", "minimum age", "age range")),
    },
    {
        "title": "Document checklists",
        "what": "The list of things the citizen needs to bring or upload",
        "explanation": "Many Barbadian forms just have a signature line at the bottom – they do not enumerate the documents you should bring. Where the entry page lists documents (photo ID, birth certificate, police record, proof of insurance, etc.), the list is based on general practice for that kind of service.",
        "match": lambda a: "document" in a.lower() or "list of documents" in a.lower() or "checklist" in a.lower() or "bring" in a.lower(),
    },
    {
        "title": "Contact details",
        "what": "Agency address, phone number, email and opening hours",
        "explanation": "Where the form has a clear letterhead we used those numbers. Hours, email addresses and a few addresses are based on long-standing public information, not the form itself. Confirm before going live.",
        "match": lambda a: any(k in a.lower() for k in ("contact details", "address", "phone", "email", "hours", "letterhead")),
    },
    {
        "title": "Merged forms",
        "what": "Pages that combine two related forms into a single service",
        "explanation": "Some forms come in pairs that describe the same service for slightly different applicants – for example, the single-owner and joint-owner versions of the Sale of Vehicle form. Where it made sense for the citizen, we merged them onto one entry page. The agency may prefer to keep them separate.",
        "match": lambda a: "merged" in a.lower(),
    },
    {
        "title": "Working assumptions in the overview",
        "what": "Claims in the overview that are general practice rather than from the form",
        "explanation": "Some overview paragraphs include things like 'Most established schools are already approved' or 'Most active employers manage their NIS obligations through this portal'. These are working assumptions and need confirming.",
        "match": lambda a: any(k in a.lower() for k in ("working assumption", "general practice", "common practice", "general guidance")),
    },
]


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def is_unverified(svc: dict, section: str) -> bool:
    """True if a section is treated as 'guess content' for this service."""
    verified = set(svc.get("verified_sections", []))
    return section in DEFAULT_UNVERIFIED and section not in verified


def page_head(title: str, description: str = "", site_css: str = "../assets/site.css",
              title_suffix: str = " — The Government of Barbados") -> str:
    desc = escape(description) if description else ""
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{escape(title)}{escape(title_suffix)}</title>
    <meta name="description" content="{desc}" />
    <link rel="stylesheet" href="{STYLES_URL}" />
    <link rel="stylesheet" href="{site_css}" />
  </head>
  <body class="govbb-page">"""


HEADER_BANNER = f"""
    <div>
      <div class="govbb-official-banner">
        <div class="govbb-container govbb-official-banner__inner">
          <div class="govbb-official-banner__crest">
            <img class="govbb-official-banner__icon" src="{CREST_URL}" alt="" />
          </div>
          <div class="govbb-official-banner__text">
            <span>Official government website</span>
          </div>
        </div>
      </div>

      <header class="govbb-header">
        <div class="govbb-container govbb-header__inner">
          <a href="../index.html" aria-label="Go to the alpha.gov.bb homepage">
            <img class="govbb-header__logo" src="{LOGO_URL}" alt="GOVBB" />
          </a>
        </div>
      </header>
    </div>
"""

ALPHA_STATUS = """
      <div class="govbb-status-banner govbb-status-banner--alpha" role="status"
        aria-label="alpha status banner" aria-live="polite">
        <div class="govbb-container">
          <p>This page is in <a class="govbb-link govbb-link--secondary"
            href="#alpha">Alpha</a>.</p>
        </div>
      </div>
"""

FOOTER = f"""
    <footer class="govbb-footer">
      <div class="govbb-container govbb-footer__inner">
        <nav class="govbb-footer__nav" aria-label="Footer">
          <a class="govbb-footer__link" href="../index.html">Home</a>
          <a class="govbb-footer__link" href="../common-assumptions.html">Working assumptions</a>
          <a class="govbb-footer__link" href="#">Terms &amp; Conditions</a>
          <a class="govbb-footer__link" href="#">Careers</a>
        </nav>
        <hr class="govbb-footer__divider" aria-hidden="true" />
        <div class="govbb-footer__end">
          <img class="govbb-footer__coat" src="{CREST_URL}"
            alt="Government of Barbados Coat of Arms" />
          <p class="govbb-footer__copy">© 2026 Government of Barbados</p>
        </div>
      </div>
    </footer>
  </body>
</html>
"""

UNVERIFIED_TAG = (
    '<p class="service__unverified-tag" role="note">'
    '<span class="service__unverified-tag__icon" aria-hidden="true">⚠</span>'
    'Working draft – the content in this section was inferred rather than '
    'taken from the form. Please confirm it with the responsible agency.'
    '</p>'
)


# --------------------------------------------------------------------------- #
# Rendering helpers
# --------------------------------------------------------------------------- #
def render_para_list(items):
    if isinstance(items, str):
        return f'<p class="govbb-text-body">{escape(items)}</p>'
    return "\n".join(f'<p class="govbb-text-body">{escape(p)}</p>' for p in items)


def render_bullet_list(items):
    lis = "\n".join(f"<li>{escape(i)}</li>" for i in items)
    return f'<ul class="govbb-list govbb-list--bullet">{lis}</ul>'


def render_numbered_list(items):
    lis = "\n".join(f"<li>{escape(i)}</li>" for i in items)
    return f'<ol class="govbb-list govbb-list--number">{lis}</ol>'


def open_section(name: str, svc: dict, heading: str) -> str:
    """Open a <section> tag and stamp the inferred tag if applicable."""
    extra_class = " service__section--unverified" if is_unverified(svc, name) else ""
    tag = UNVERIFIED_TAG if is_unverified(svc, name) else ""
    return f"""
              <section class="service__section{extra_class}">
                <h2 class="govbb-text-h2">{escape(heading)}</h2>
                {tag}"""


def render_service_page(svc: dict, categories: dict) -> str:
    title = svc["title"]
    description = svc.get("description") or svc.get("summary", [""])[0]
    category_slug = svc["category"]
    category_name = categories[category_slug]["name"]
    sections: list[str] = []

    # Overview – never marked unverified (always treated as core copy)
    if svc.get("summary"):
        sections.append(f"""
              <section class="service__section">
                <h2 class="govbb-text-h2">Overview</h2>
                {render_para_list(svc["summary"])}
              </section>""")

    # Who can apply
    if svc.get("who_can_apply"):
        wca = svc["who_can_apply"]
        intro = ""
        if isinstance(wca, dict) and wca.get("intro"):
            intro = f'<p class="govbb-text-body">{escape(wca["intro"])}</p>'
        items = wca["items"] if isinstance(wca, dict) else wca
        sections.append(open_section("who_can_apply", svc, "Who can apply")
                        + f"\n{intro}\n{render_bullet_list(items)}\n              </section>")

    # Before you start (always treated as verified – it's from the form fields)
    if svc.get("before_you_start"):
        bys = svc["before_you_start"]
        intro = bys.get("intro", "You will need:")
        items_html = render_bullet_list(bys["items"])
        sections.append(f"""
              <section class="service__section">
                <h2 class="govbb-text-h2">Before you start</h2>
                <p class="govbb-text-body">{escape(intro)}</p>
                {items_html}
              </section>""")

    # Documents
    if svc.get("documents"):
        docs = svc["documents"]
        intro = docs.get("intro", "You will need to bring or upload:")
        list_html = []
        for d in docs["items"]:
            if isinstance(d, dict):
                name = escape(d["name"])
                note = d.get("note", "")
                note_html = f' <span class="service__doc-note">{escape(note)}</span>' if note else ""
                list_html.append(f"<li><strong>{name}</strong>{note_html}</li>")
            else:
                list_html.append(f"<li>{escape(d)}</li>")
        items_html = '<ul class="govbb-list govbb-list--bullet service__doc-list">' + "\n".join(list_html) + "</ul>"
        sections.append(open_section("documents", svc, "Documents you need")
                        + f'\n<p class="govbb-text-body">{escape(intro)}</p>\n{items_html}\n              </section>')

    # Cost / Fees
    if svc.get("fees"):
        fees = svc["fees"]
        body_parts: list[str] = []
        if isinstance(fees, str):
            body_parts.append(f'<p class="govbb-text-body">{escape(fees)}</p>')
        else:
            if fees.get("summary"):
                body_parts.append(render_para_list(fees["summary"]))
            if fees.get("items"):
                rows = "".join(
                    f'<tr><th scope="row">{escape(i["label"])}</th><td>{escape(i["amount"])}</td></tr>'
                    for i in fees["items"]
                )
                body_parts.append(f'<table class="service__fees"><tbody>{rows}</tbody></table>')
            if fees.get("notes"):
                body_parts.append(render_para_list(fees["notes"]))
        sections.append(open_section("fees", svc, "Cost") + "\n" + "\n".join(body_parts) + "\n              </section>")

    # How long it takes – always a generic message, never a guess
    contact_agency = (svc.get("contact") or {}).get("agency", "the responsible agency")
    sections.append(f"""
              <section class="service__section service__section--unverified">
                <h2 class="govbb-text-h2">How long it takes</h2>
                {UNVERIFIED_TAG}
                <p class="govbb-text-body">We do not currently have processing-time information for this service. Check with {escape(contact_agency)} before you apply if you need to plan around a deadline.</p>
              </section>""")

    # How to apply
    if svc.get("how_to_apply"):
        h2a = svc["how_to_apply"]
        body_parts: list[str] = []
        if isinstance(h2a, dict):
            if h2a.get("intro"):
                body_parts.append(render_para_list(h2a["intro"]))
            if h2a.get("steps"):
                body_parts.append(render_numbered_list(h2a["steps"]))
            if h2a.get("options"):
                for opt in h2a["options"]:
                    head = f'<h3 class="govbb-text-h3">{escape(opt["heading"])}</h3>'
                    content = render_para_list(opt["content"])
                    body_parts.append(head + content)
        else:
            body_parts.append(render_numbered_list(h2a))
        sections.append(open_section("how_to_apply", svc, "How to apply") + "\n" + "\n".join(body_parts) + "\n              </section>")

    # Edge cases
    for ec in svc.get("edge_cases", []):
        head = escape(ec["heading"])
        content = render_para_list(ec["content"])
        cls = " service__section--unverified" if is_unverified(svc, "edge_cases") else ""
        tag = UNVERIFIED_TAG if is_unverified(svc, "edge_cases") else ""
        sections.append(f"""
              <section class="service__section{cls}">
                <h2 class="govbb-text-h2">{head}</h2>
                {tag}
                {content}
              </section>""")

    # After
    if svc.get("after"):
        sections.append(open_section("after", svc, "After you apply") + "\n" + render_para_list(svc["after"]) + "\n              </section>")

    # Contact
    if svc.get("contact"):
        c = svc["contact"]
        lines = []
        if c.get("agency"):
            lines.append(f'<p class="govbb-text-body"><strong>{escape(c["agency"])}</strong></p>')
        if c.get("address"):
            addr_lines = "<br>".join(escape(l) for l in c["address"].split("\n"))
            lines.append(f'<p class="govbb-text-body">{addr_lines}</p>')
        if c.get("phone"):
            phones = c["phone"] if isinstance(c["phone"], list) else [c["phone"]]
            for p in phones:
                lines.append(f'<p class="govbb-text-body">{escape(p)}</p>')
        if c.get("email"):
            lines.append(f'<p class="govbb-text-body"><a class="govbb-link" href="mailto:{escape(c["email"])}">{escape(c["email"])}</a></p>')
        if c.get("hours"):
            lines.append(f'<p class="govbb-text-body">{escape(c["hours"])}</p>')
        sections.append(open_section("contact", svc, "Contact") + "\n" + "".join(lines) + "\n              </section>")

    # Assumptions (the yellow callout at the bottom)
    if svc.get("assumptions"):
        items = svc["assumptions"]
        lis = "\n".join(f"<li>{escape(i)}</li>" for i in items)
        sections.append(f"""
              <section class="service__section service__section--assumptions">
                <div class="service__assumptions">
                  <h2 class="govbb-text-h2">What we've assumed on this page</h2>
                  <p class="govbb-text-body">This entry page is a working draft. The points below were inferred from the form, or from how similar Barbadian services usually work – they have not been confirmed by the responsible agency. See <a class="govbb-link" href="../common-assumptions.html">common working assumptions</a> for patterns that recur across the site.</p>
                  <ul class="govbb-list govbb-list--bullet">{lis}</ul>
                </div>
              </section>""")

    # Related forms
    if svc.get("related"):
        rel = "\n".join(
            f'<li><a class="govbb-link" href="{escape(r["slug"])}.html">{escape(r["title"])}</a></li>'
            for r in svc["related"]
        )
        sections.append(f"""
              <section class="service__section">
                <h2 class="govbb-text-h2">Related services</h2>
                <ul class="govbb-list govbb-list--bullet">{rel}</ul>
              </section>""")

    # Markdown link
    sections.append(f"""
              <section class="service__section">
                <h2 class="govbb-text-h2">Other formats</h2>
                <p class="govbb-text-body"><a class="govbb-link" href="../markdown/services/{escape(svc['slug'])}.md">View this page as Markdown</a> · <a class="govbb-link" href="../data/services/{escape(svc['slug'])}.json">View the JSON source</a></p>
              </section>""")

    sections_html = "\n".join(sections)

    return f"""{page_head(title, description)}
    {HEADER_BANNER}
    <main class="govbb-page__main">
      {ALPHA_STATUS}
      <div class="govbb-container service-page">
        <nav class="govbb-breadcrumbs" aria-label="Breadcrumb">
          <ol class="govbb-breadcrumbs__list">
            <li class="govbb-breadcrumbs__item">
              <a class="govbb-breadcrumbs__link" href="../index.html">Home</a>
            </li>
            <li class="govbb-breadcrumbs__item">
              <a class="govbb-breadcrumbs__link"
                href="../categories/{escape(category_slug)}.html">{escape(category_name)}</a>
            </li>
            <li class="govbb-breadcrumbs__item" aria-current="page">{escape(title)}</li>
          </ol>
        </nav>

        <div class="service__grid">
          <div class="service__main">
            <h1 class="govbb-text-display">{escape(title)}</h1>
            <div class="service__meta">
              <p class="govbb-text-caption">Last updated: {escape(LAST_UPDATED)} · Working draft – sections marked ⚠ have not been confirmed by the responsible agency.</p>
            </div>
            <div class="service__sections">
{sections_html}
              <div class="service__feedback">
                <h3 class="govbb-text-h3">Was this helpful?</h3>
                <p class="govbb-text-body">Give us your feedback about this page.</p>
                <a class="govbb-link govbb-link--secondary govbb-font-body" href="#">Help us improve alpha.gov.bb</a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
    {FOOTER}"""


# --------------------------------------------------------------------------- #
# Category landing page renderer
# --------------------------------------------------------------------------- #
def render_category_page(cat_slug: str, category: dict, services: list[dict]) -> str:
    items_html = "\n".join(
        f'''<div class="category__item">
              <a class="govbb-link category__link" href="../services/{escape(s["slug"])}.html">{escape(s["title"])}</a>
            </div>'''
        for s in services
    )
    return f"""{page_head(category["name"], category.get("description", ""))}
    {HEADER_BANNER}
    <main class="govbb-page__main">
      {ALPHA_STATUS}
      <div class="govbb-container category-page">
        <nav class="govbb-breadcrumbs" aria-label="Breadcrumb">
          <ol class="govbb-breadcrumbs__list">
            <li class="govbb-breadcrumbs__item">
              <a class="govbb-breadcrumbs__link" href="../index.html">Home</a>
            </li>
            <li class="govbb-breadcrumbs__item" aria-current="page">{escape(category["name"])}</li>
          </ol>
        </nav>

        <div class="category">
          <h1 class="govbb-text-display">{escape(category["name"])}</h1>
          <p class="govbb-text-body">{escape(category.get("description", ""))}</p>
          <div class="category__list">
            {items_html}
          </div>
          <div class="category__feedback">
            <h3 class="govbb-text-h3">Was this helpful?</h3>
            <p class="govbb-text-body">Give us your feedback about this page.</p>
            <a class="govbb-link govbb-link--secondary govbb-font-body" href="#">Help us improve alpha.gov.bb</a>
          </div>
        </div>
      </div>
    </main>
    {FOOTER}"""


# --------------------------------------------------------------------------- #
# Homepage renderer
# --------------------------------------------------------------------------- #
def render_homepage(categories: dict, services_by_cat: dict) -> str:
    cat_cards = []
    for slug, cat in categories.items():
        n = len(services_by_cat.get(slug, []))
        cat_cards.append(f'''
          <div class="home__card">
            <h2 class="govbb-text-h2"><a class="govbb-link" href="categories/{escape(slug)}.html">{escape(cat["name"])}</a></h2>
            <p class="govbb-text-body">{escape(cat.get("description", ""))}</p>
            <p class="govbb-text-caption">{n} service{"s" if n != 1 else ""}</p>
          </div>''')
    cards_html = "\n".join(cat_cards)
    return f"""{page_head("Find a government service", "Find out what you need before you start a government form. Each entry page tells you what documents to bring, how long it takes, and what it will cost.", site_css="assets/site.css")}
    {HEADER_BANNER.replace('href="../index.html"', 'href="index.html"')}
    <main class="govbb-page__main">
      {ALPHA_STATUS}
      <div class="govbb-container home-page">
        <div class="home__intro">
          <h1 class="govbb-text-display">Find a government service</h1>
          <p class="govbb-text-body home__lede">Before you start a form or go to a government office, find out what you will need. Each page tells you what to bring, how long it takes and what it will cost.</p>
          <p class="govbb-text-body"><a class="govbb-link" href="common-assumptions.html">See the common working assumptions across these pages →</a></p>
        </div>
        <div class="home__grid">
          {cards_html}
        </div>
        <div class="category__feedback" style="margin-top: var(--spacing-l);">
          <h3 class="govbb-text-h3">Was this helpful?</h3>
          <p class="govbb-text-body">Give us your feedback about this page.</p>
          <a class="govbb-link govbb-link--secondary govbb-font-body" href="#">Help us improve alpha.gov.bb</a>
        </div>
      </div>
    </main>
    <footer class="govbb-footer">
      <div class="govbb-container govbb-footer__inner">
        <nav class="govbb-footer__nav" aria-label="Footer">
          <a class="govbb-footer__link" href="index.html">Home</a>
          <a class="govbb-footer__link" href="common-assumptions.html">Working assumptions</a>
          <a class="govbb-footer__link" href="#">Terms &amp; Conditions</a>
          <a class="govbb-footer__link" href="#">Careers</a>
        </nav>
        <hr class="govbb-footer__divider" aria-hidden="true" />
        <div class="govbb-footer__end">
          <img class="govbb-footer__coat" src="{CREST_URL}" alt="Government of Barbados Coat of Arms" />
          <p class="govbb-footer__copy">© 2026 Government of Barbados</p>
        </div>
      </div>
    </footer>
  </body>
</html>
"""


# --------------------------------------------------------------------------- #
# Common-assumptions index page
# --------------------------------------------------------------------------- #
def build_common_assumptions(services: list[dict]) -> dict:
    """Group services by which common assumption patterns each one matches."""
    grouped = defaultdict(list)
    for svc in services:
        assumptions = svc.get("assumptions", [])
        for pattern in COMMON_PATTERNS:
            if pattern["title"] == "Processing times":
                grouped[pattern["title"]].append(svc)
                continue
            for a in assumptions:
                if pattern["match"](a):
                    grouped[pattern["title"]].append(svc)
                    break
    # Dedupe and sort each list
    for k, v in grouped.items():
        seen = set()
        deduped = []
        for s in sorted(v, key=lambda s: s["title"]):
            if s["slug"] not in seen:
                deduped.append(s)
                seen.add(s["slug"])
        grouped[k] = deduped
    return grouped


def render_common_assumptions_html(grouped: dict) -> str:
    blocks = []
    for pattern in COMMON_PATTERNS:
        services = grouped.get(pattern["title"], [])
        if not services:
            continue
        items = "\n".join(
            f'<li><a class="govbb-link" href="services/{escape(s["slug"])}.html">{escape(s["title"])}</a></li>'
            for s in services
        )
        blocks.append(f"""
        <section class="service__section">
          <h2 class="govbb-text-h2">{escape(pattern["title"])}</h2>
          <p class="govbb-text-body"><strong>{escape(pattern["what"])}</strong></p>
          <p class="govbb-text-body">{escape(pattern["explanation"])}</p>
          <details>
            <summary class="govbb-text-body" style="cursor: pointer;">Pages affected ({len(services)})</summary>
            <ul class="govbb-list govbb-list--bullet">{items}</ul>
          </details>
        </section>""")
    blocks_html = "\n".join(blocks)
    return f"""{page_head("Common working assumptions", "The recurring guesses across every entry page – fees, processing times, eligibility ages, document lists, contact details. Use this page to plan what to confirm with each agency.", site_css="assets/site.css")}
    {HEADER_BANNER.replace('href="../index.html"', 'href="index.html"')}
    <main class="govbb-page__main">
      {ALPHA_STATUS}
      <div class="govbb-container service-page">
        <nav class="govbb-breadcrumbs" aria-label="Breadcrumb">
          <ol class="govbb-breadcrumbs__list">
            <li class="govbb-breadcrumbs__item">
              <a class="govbb-breadcrumbs__link" href="index.html">Home</a>
            </li>
            <li class="govbb-breadcrumbs__item" aria-current="page">Common working assumptions</li>
          </ol>
        </nav>

        <div class="service__grid">
          <div class="service__main">
            <h1 class="govbb-text-display">Common working assumptions</h1>
            <div class="service__meta">
              <p class="govbb-text-caption">Recurring guesses across every entry page</p>
            </div>
            <div class="service__sections">
              <section class="service__section">
                <h2 class="govbb-text-h2">Why this page exists</h2>
                <p class="govbb-text-body">Most of the government forms we worked from are scans, letter templates or short field-only PDFs. They rarely tell the citizen things like ‘how long will this take?’, ‘what is the fee?’ or ‘can a 17 year old apply?’. To make the entry pages useful, we filled those gaps using general practice in Barbados.</p>
                <p class="govbb-text-body">Everything we guessed is flagged in two places: inline on the entry page (sections marked with ⚠) and in the yellow callout at the bottom of each entry page. This page groups the recurring patterns so you can plan one round of agency conversations to confirm them all at once.</p>
              </section>
              {blocks_html}
              <div class="service__feedback">
                <h3 class="govbb-text-h3">Was this helpful?</h3>
                <p class="govbb-text-body">Give us your feedback about this page.</p>
                <a class="govbb-link govbb-link--secondary govbb-font-body" href="#">Help us improve alpha.gov.bb</a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
    <footer class="govbb-footer">
      <div class="govbb-container govbb-footer__inner">
        <nav class="govbb-footer__nav" aria-label="Footer">
          <a class="govbb-footer__link" href="index.html">Home</a>
          <a class="govbb-footer__link" href="common-assumptions.html">Working assumptions</a>
          <a class="govbb-footer__link" href="#">Terms &amp; Conditions</a>
          <a class="govbb-footer__link" href="#">Careers</a>
        </nav>
        <hr class="govbb-footer__divider" aria-hidden="true" />
        <div class="govbb-footer__end">
          <img class="govbb-footer__coat" src="{CREST_URL}" alt="Government of Barbados Coat of Arms" />
          <p class="govbb-footer__copy">© 2026 Government of Barbados</p>
        </div>
      </div>
    </footer>
  </body>
</html>
"""


# --------------------------------------------------------------------------- #
# Markdown renderers
# --------------------------------------------------------------------------- #
def md_list(items, bullet="-"):
    lines = []
    for i in items:
        if isinstance(i, dict):
            note = i.get("note", "")
            note = f" – {note}" if note else ""
            lines.append(f"{bullet} **{i['name']}**{note}")
        else:
            lines.append(f"{bullet} {i}")
    return "\n".join(lines)


def md_para_list(items):
    if isinstance(items, str):
        return items
    return "\n\n".join(items)


def md_section_header(name: str, svc: dict, heading: str) -> str:
    """Emit a Markdown H2, with an inline 'Working draft' note if unverified."""
    tag = ""
    if is_unverified(svc, name):
        tag = "\n\n> ⚠ **Working draft** – the content in this section was inferred. Please confirm with the responsible agency.\n"
    return f"\n## {heading}{tag}\n"


def render_service_markdown(svc: dict, categories: dict) -> str:
    title = svc["title"]
    category_name = categories[svc["category"]]["name"]
    parts: list[str] = []

    parts.append(f"# {title}\n")
    parts.append(f"*Category: {category_name} · Last updated: {LAST_UPDATED}*\n")
    parts.append(f"_{svc.get('description', '')}_\n")

    if svc.get("summary"):
        parts.append("## Overview\n")
        parts.append(md_para_list(svc["summary"]) + "\n")

    if svc.get("who_can_apply"):
        parts.append(md_section_header("who_can_apply", svc, "Who can apply"))
        wca = svc["who_can_apply"]
        if isinstance(wca, dict):
            if wca.get("intro"):
                parts.append(wca["intro"] + "\n")
            parts.append(md_list(wca["items"]) + "\n")
        else:
            parts.append(md_list(wca) + "\n")

    if svc.get("before_you_start"):
        bys = svc["before_you_start"]
        parts.append("\n## Before you start\n")
        parts.append(bys.get("intro", "You will need:") + "\n")
        parts.append(md_list(bys["items"]) + "\n")

    if svc.get("documents"):
        docs = svc["documents"]
        parts.append(md_section_header("documents", svc, "Documents you need"))
        parts.append(docs.get("intro", "You will need to bring or upload:") + "\n")
        parts.append(md_list(docs["items"]) + "\n")

    if svc.get("fees"):
        parts.append(md_section_header("fees", svc, "Cost"))
        fees = svc["fees"]
        if isinstance(fees, str):
            parts.append(fees + "\n")
        else:
            if fees.get("summary"):
                parts.append(md_para_list(fees["summary"]) + "\n")
            if fees.get("items"):
                rows = ["| Item | Amount |", "| --- | --- |"]
                for i in fees["items"]:
                    rows.append(f"| {i['label']} | {i['amount']} |")
                parts.append("\n".join(rows) + "\n")
            if fees.get("notes"):
                parts.append(md_para_list(fees["notes"]) + "\n")

    # How long it takes – generic message
    agency = (svc.get("contact") or {}).get("agency", "the responsible agency")
    parts.append("\n## How long it takes\n")
    parts.append(f"> ⚠ **Working draft** – the content in this section was inferred. Please confirm with the responsible agency.\n")
    parts.append(f"We do not currently have processing-time information for this service. Check with {agency} before you apply if you need to plan around a deadline.\n")

    if svc.get("how_to_apply"):
        h2a = svc["how_to_apply"]
        parts.append(md_section_header("how_to_apply", svc, "How to apply"))
        if isinstance(h2a, dict):
            if h2a.get("intro"):
                parts.append(md_para_list(h2a["intro"]) + "\n")
            if h2a.get("steps"):
                parts.append(md_list(h2a["steps"]) + "\n")
            if h2a.get("options"):
                for opt in h2a["options"]:
                    parts.append(f"\n### {opt['heading']}\n")
                    parts.append(md_para_list(opt["content"]) + "\n")
        else:
            parts.append(md_list(h2a) + "\n")

    for ec in svc.get("edge_cases", []):
        parts.append(md_section_header("edge_cases", svc, ec["heading"]))
        parts.append(md_para_list(ec["content"]) + "\n")

    if svc.get("after"):
        parts.append(md_section_header("after", svc, "After you apply"))
        parts.append(md_para_list(svc["after"]) + "\n")

    if svc.get("contact"):
        c = svc["contact"]
        parts.append(md_section_header("contact", svc, "Contact"))
        if c.get("agency"):
            parts.append(f"**{c['agency']}**\n")
        if c.get("address"):
            parts.append(c["address"].replace("\n", "  \n") + "\n")
        if c.get("phone"):
            phones = c["phone"] if isinstance(c["phone"], list) else [c["phone"]]
            for p in phones:
                parts.append(f"{p}\n")
        if c.get("email"):
            parts.append(f"<{c['email']}>\n")
        if c.get("hours"):
            parts.append(c["hours"] + "\n")

    if svc.get("assumptions"):
        parts.append("\n## What we've assumed on this page\n")
        parts.append("This entry page is a working draft. The points below were inferred from the form, or from how similar Barbadian services usually work – they have not been confirmed by the responsible agency. See the [common working assumptions](../common-assumptions.md) page for patterns that recur across the site.\n")
        parts.append(md_list(svc["assumptions"]) + "\n")

    if svc.get("related"):
        parts.append("\n## Related services\n")
        parts.append("\n".join(f"- [{r['title']}]({r['slug']}.md)" for r in svc["related"]) + "\n")

    parts.append("\n---\n")
    parts.append(f"_Source data: [`data/services/{svc['slug']}.json`](../data/services/{svc['slug']}.json) · [HTML version](../services/{svc['slug']}.html)_\n")
    return "\n".join(parts)


def render_category_markdown(cat_slug: str, category: dict, services: list[dict]) -> str:
    parts = [f"# {category['name']}\n", f"_{category.get('description', '')}_\n", "## Services\n"]
    for s in services:
        parts.append(f"- [{s['title']}]({'../services/' + s['slug']}.md) – {s.get('description', '')}")
    parts.append("\n---\n_[Back to the homepage](../README.md) · [Common working assumptions](../common-assumptions.md)_\n")
    return "\n".join(parts)


def render_homepage_markdown(categories: dict, services_by_cat: dict) -> str:
    parts = [
        "# Find a government service",
        "",
        "Before you start a form or go to a government office, find out what you will need. Each page tells you what to bring, how long it takes and what it will cost.",
        "",
        "**See the [common working assumptions](common-assumptions.md) across these pages** for a fast read on what still needs confirming with each agency.",
        "",
        "## Categories",
        "",
    ]
    for slug, cat in categories.items():
        n = len(services_by_cat.get(slug, []))
        parts.append(f"### [{cat['name']}](markdown/categories/{slug}.md) ({n} service{'s' if n != 1 else ''})")
        parts.append("")
        parts.append(cat.get("description", ""))
        parts.append("")
    return "\n".join(parts)


def render_common_assumptions_markdown(grouped: dict) -> str:
    parts = [
        "# Common working assumptions",
        "",
        "_Recurring guesses across every entry page._",
        "",
        "## Why this page exists",
        "",
        "Most of the government forms we worked from are scans, letter templates or short field-only PDFs. They rarely tell the citizen things like 'how long will this take?', 'what is the fee?' or 'can a 17 year old apply?'. To make the entry pages useful, we filled those gaps using general practice in Barbados.",
        "",
        "Everything we guessed is flagged in two places: inline on the entry page (sections marked with ⚠) and in the yellow callout at the bottom of each entry page. This page groups the recurring patterns so you can plan one round of agency conversations to confirm them all at once.",
        "",
    ]
    for pattern in COMMON_PATTERNS:
        services = grouped.get(pattern["title"], [])
        if not services:
            continue
        parts.append(f"## {pattern['title']}")
        parts.append("")
        parts.append(f"**{pattern['what']}**")
        parts.append("")
        parts.append(pattern["explanation"])
        parts.append("")
        parts.append(f"**Pages affected ({len(services)}):**")
        parts.append("")
        for s in services:
            parts.append(f"- [{s['title']}](markdown/services/{s['slug']}.md)")
        parts.append("")
    return "\n".join(parts)


# --------------------------------------------------------------------------- #
# Build
# --------------------------------------------------------------------------- #
SITE_CSS = """/* Page-specific layout on top of @govtech-bb/styles */

.service-page,
.category-page,
.home-page {
  padding-block: var(--spacing-m);
  display: flex;
  flex-direction: column;
  gap: var(--spacing-m);
}

.service__grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: var(--spacing-m);
}

.service__main {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-m);
}

.service__meta {
  padding-bottom: var(--spacing-s);
  border-bottom: 4px solid var(--color-blue-10);
  color: var(--color-mid-grey-00);
}

.service__sections {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-m);
}

.service__section {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-s);
}

.service__section--unverified {
  border-left: 4px solid var(--color-yellow-100, #F1C40F);
  padding-left: var(--spacing-m);
  background: linear-gradient(to right, rgba(255, 247, 214, 0.4), transparent 50%);
}

.service__unverified-tag {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin: 0;
  padding: 6px 12px;
  background: var(--color-yellow-40, #FFF7D6);
  border: 1px solid var(--color-yellow-100, #F1C40F);
  border-radius: 4px;
  font-size: var(--font-size-body-sm);
  color: var(--color-mid-grey-00);
  align-self: flex-start;
}

.service__unverified-tag__icon {
  font-size: 1.1em;
}

.service__feedback,
.category__feedback {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: var(--spacing-xs);
  border: 4px solid var(--color-yellow-100);
  background: var(--color-yellow-40);
  padding: var(--spacing-xm) var(--spacing-s);
}

.service__assumptions {
  border-left: 6px solid var(--color-yellow-100);
  background: var(--color-yellow-40, #FFF7D6);
  padding: var(--spacing-s) var(--spacing-m);
  display: flex;
  flex-direction: column;
  gap: var(--spacing-xs);
}

.service__assumptions h2 {
  margin: 0;
}

.service__assumptions p {
  margin: 0;
}

.service__assumptions ul {
  margin: 0;
}

.service__doc-note {
  display: block;
  color: var(--color-mid-grey-00);
  font-size: var(--font-size-body-sm);
}

.service__fees {
  width: 100%;
  border-collapse: collapse;
  font-size: var(--font-size-body);
}

.service__fees th,
.service__fees td {
  text-align: left;
  padding: var(--spacing-xs) var(--spacing-s);
  border-bottom: 1px solid var(--color-grey-00);
}

.service__fees th {
  font-weight: 600;
  width: 60%;
}

.category {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-s);
}

.category__list {
  display: flex;
  flex-direction: column;
  border-bottom: 2px solid var(--color-grey-00);
}

.category__item {
  padding-block: var(--spacing-s);
  border-top: 2px solid var(--color-grey-00);
}

.category__link {
  font-size: var(--font-size-body-lg);
  line-height: var(--line-height-body-lg);
}

.home__intro {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-s);
}

.home__lede {
  font-size: var(--font-size-body-lg);
}

.home__grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: var(--spacing-m);
}

.home__card {
  padding: var(--spacing-m);
  border: 2px solid var(--color-grey-00);
  border-top: 6px solid var(--color-blue-100);
  display: flex;
  flex-direction: column;
  gap: var(--spacing-xs);
  background: var(--color-white, #fff);
}

@media (width >= 1024px) {
  .service__grid {
    grid-template-columns: repeat(3, 1fr);
    gap: var(--spacing-xl);
  }
  .service__main {
    grid-column: span 2;
  }
  .home__grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .category__item {
    padding-block: var(--spacing-m);
  }
  .category__link {
    font-size: var(--font-size-h3);
    line-height: var(--line-height-h3);
  }
}
"""


def _drop_lead_time_assumptions(items: list[str]) -> list[str]:
    """Strip assumption items that are about processing times, since we no
    longer claim a processing time on the page."""
    keep = []
    for item in items:
        lower = item.lower()
        if any(kw in lower for kw in (
            "processing time",
            "weeks’ processing",
            "weeks' processing",
            "weeks’ to",
            "weeks' to",
            "weeks is an estimate",
            "decision is usually given",
            "decision usually takes",
            "decision is usually",
            "ready within",
            "issued within",
            "active within",
            "approval is usually",
            "places are usually offered",
            "places are usually confirmed",
            "permits are usually issued",
            "is an estimate",
            "an estimate.",
            "approval given the same day",
            "recorded the same day",
            "same day with your attorney",
            "several months",
            "you will be contacted within",
            "completion within",
            "lead time",
            "deadline",
            "submitted in duplicate",
        )):
            continue
        keep.append(item)
    return keep


def main():
    from data.catalogue import CATEGORIES, _all_services
    from data.extensions import EXTENSIONS
    from data.extensions_2 import EXTENSIONS_2
    from data.extensions_3 import EXTENSIONS_3
    merged_extensions = {**EXTENSIONS, **EXTENSIONS_2, **EXTENSIONS_3}
    SERVICES = _all_services()

    # Merge extensions and strip lead-time guesses
    for svc in SERVICES:
        ext = merged_extensions.get(svc["slug"])
        if ext:
            if "summary" in ext:
                svc["summary"] = ext["summary"]
            if "assumptions" in ext:
                svc["assumptions"] = ext["assumptions"]
        # Always drop how_long – we no longer state a processing time.
        svc.pop("how_long", None)
        # Trim lead-time hedges from assumptions.
        if svc.get("assumptions"):
            svc["assumptions"] = _drop_lead_time_assumptions(svc["assumptions"])

    # Reset output – tolerate sandboxed filesystems where rmtree may fail.
    if OUT.exists():
        try:
            shutil.rmtree(OUT)
        except PermissionError:
            # On sandboxed filesystems we can overwrite but not delete; that is
            # fine because every file we emit below is written fresh.
            pass
    (OUT / "services").mkdir(parents=True, exist_ok=True)
    (OUT / "categories").mkdir(exist_ok=True)
    (OUT / "assets").mkdir(exist_ok=True)
    (OUT / "data" / "services").mkdir(parents=True, exist_ok=True)
    (OUT / "markdown" / "services").mkdir(parents=True, exist_ok=True)
    (OUT / "markdown" / "categories").mkdir(parents=True, exist_ok=True)

    (OUT / "assets" / "site.css").write_text(SITE_CSS)

    # Group services by category and sort by title
    services_by_cat: dict[str, list[dict]] = {slug: [] for slug in CATEGORIES}
    for svc in SERVICES:
        services_by_cat.setdefault(svc["category"], []).append(svc)
    for slug in services_by_cat:
        services_by_cat[slug].sort(key=lambda s: s["title"])

    # Write JSON per service
    for svc in SERVICES:
        path = OUT / "data" / "services" / f"{svc['slug']}.json"
        path.write_text(json.dumps(svc, indent=2, ensure_ascii=False))

    # Master manifest
    manifest = {
        "categories": CATEGORIES,
        "services": [
            {
                "slug": s["slug"],
                "title": s["title"],
                "category": s["category"],
                "description": s.get("description", ""),
            }
            for s in SERVICES
        ],
    }
    (OUT / "data" / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))

    # Render service pages (HTML + Markdown)
    for svc in SERVICES:
        (OUT / "services" / f"{svc['slug']}.html").write_text(render_service_page(svc, CATEGORIES))
        (OUT / "markdown" / "services" / f"{svc['slug']}.md").write_text(render_service_markdown(svc, CATEGORIES))

    # Render category pages (HTML + Markdown)
    for slug, cat in CATEGORIES.items():
        (OUT / "categories" / f"{slug}.html").write_text(render_category_page(slug, cat, services_by_cat[slug]))
        (OUT / "markdown" / "categories" / f"{slug}.md").write_text(render_category_markdown(slug, cat, services_by_cat[slug]))

    # Render homepage (HTML + Markdown README)
    (OUT / "index.html").write_text(render_homepage(CATEGORIES, services_by_cat))
    (OUT / "README.md").write_text(render_homepage_markdown(CATEGORIES, services_by_cat))

    # Common assumptions
    grouped = build_common_assumptions(SERVICES)
    (OUT / "common-assumptions.html").write_text(render_common_assumptions_html(grouped))
    (OUT / "common-assumptions.md").write_text(render_common_assumptions_markdown(grouped))

    print(f"Built {len(SERVICES)} service pages across {len(CATEGORIES)} categories.")
    print(f"  HTML, Markdown and JSON per service.")
    print(f"  Plus homepage, category pages, and common-assumptions index.")
    print(f"Output: {OUT}")


if __name__ == "__main__":
    main()
