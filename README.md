# service-entry-pages

Citizen-facing entry pages for every Government of Barbados form we have in scope. Modelled on the alpha.gov.bb pattern at <https://alpha.gov.bb/family-birth-relationships/get-birth-certificate>. Uses the published [@govtech-bb/styles](https://github.com/GovTechBB/design-system) design system.

We started this work after user research told us citizens wanted to know what they would need – documents, information, ID, fees – **before** they started filling out a form or went to a government office. Each entry page in this repo is that pre-form moment.

## Status

This is a **working draft**. Most of the pages contain copy that was inferred from the form itself or from how similar Barbadian services usually work – we have not yet confirmed the detail with the responsible agency. Sections that are inferred are marked with ⚠ on the rendered page, and the yellow callout at the bottom of every page lists each guess. The [common working assumptions](./dist/common-assumptions.html) page groups the recurring guesses across the whole site so you can plan one round of conversations to confirm them all.

## What's in the repo

| Path | What it is |
| --- | --- |
| `src/build.py` | The build script. Reads the Python catalogue, emits HTML, Markdown and JSON. |
| `src/data/catalogue.py` | Category list, contact records, and the core set of services. |
| `src/data/catalogue_business.py` | Services in the Business and companies and Trade categories. |
| `src/data/catalogue_youth.py` | Services in the Youth and community category. |
| `src/data/catalogue_new.py` | Services added after the second round of forms came in (Immigration, Housing, Senior care, Family, plus additions to existing categories). |
| `src/data/extensions.py` / `extensions_2.py` / `extensions_3.py` | Per-service long-form overviews and the list of working assumptions. |
| `dist/` | Generated output. Created by the build, deployed by CI. Not committed. |
| `.github/workflows/deploy.yml` | Builds the site and deploys to GitHub Pages on every push to `main`. |

## Quick start

```sh
# clone
git clone git@github.com:GovTechBB/service-entry-pages.git
cd service-entry-pages

# build (no dependencies beyond standard library Python 3.10+)
python3 src/build.py

# open the result
open dist/index.html
```

## Adding or correcting a service

See [CONTRIBUTING.md](./CONTRIBUTING.md).

The short version: add a service dict to one of the `catalogue_*.py` files, add a matching long-form entry to one of the `extensions_*.py` files, and run the build. Every service must have a unique `slug`, a category, a title, a description and a summary. Everything else is optional.

## Categories

| Category | Services |
| --- | --- |
| Driving and transport | 19 |
| Family, births and certificates | 1 |
| National Insurance and benefits | 12 |
| Immigration and citizenship | 18 |
| Housing and land | 4 |
| Senior care and elder support | 3 |
| Firearms | 4 |
| Safety and public events | 3 |
| Business and companies | 12 |
| Trade, exports and imports | 7 |
| Youth and community programmes | 12 |

## Plain language

Every entry page is written for citizens, not civil servants. Short sentences, active voice, ‘you’ not ‘the applicant’, British English spelling. See the [GovBB plain-language patterns](https://govtech-bb.github.io/design-system/llm/references/service-patterns.md) for the wider GovTech standard.

## How the entry pages flag what is and isn't from the form

Every entry page is generated from a structured service definition. Each section of a page is one of:

| Source | Examples |
| --- | --- |
| **Verified** – came from the form itself or from law | Overview (paragraphs we wrote referencing the Act), Before you start (the field list on the form), the title |
| **Inferred** – general practice, common rules, what we expect | Who can apply, Documents, Cost, How long it takes, How to apply, Edge cases, After you apply, Contact |

The inferred sections are marked in two places:

1. Inline on the rendered page, with a yellow ⚠ "Working draft – please confirm" tag at the top of the section.
2. In the yellow "What we've assumed on this page" callout at the bottom of every entry page.

Recurring patterns across the whole site are summarised on the [common working assumptions](./dist/common-assumptions.html) page.

## Licence

MIT – see [LICENSE](./LICENSE). Free to reuse, including by other Caribbean governments.
