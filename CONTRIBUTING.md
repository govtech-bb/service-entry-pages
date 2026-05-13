# Contributing

Thanks for helping make Barbadian government services clearer.

## Confirm a working assumption

The fastest way to improve the site right now is to confirm or correct the working assumptions in the yellow callouts and the [common working assumptions](./dist/common-assumptions.html) page.

1. Pick a service from the list of categories on the homepage.
2. Read the page. Look at the ⚠ marked sections and the yellow callout at the bottom.
3. Confirm the facts with the responsible agency.
4. Edit the matching entry in `src/data/extensions*.py` (or `catalogue*.py` if you are changing the structured data like contact, documents, fees, etc.).
5. Run `python3 src/build.py` to rebuild.
6. Open a pull request describing what you changed and which agency confirmed it.

## Add a new service

```python
# in src/data/catalogue_new.py (or whichever file fits the category)
{
    "slug": "apply-for-a-new-thing",          # URL-safe, kebab-case, unique
    "title": "Apply for a new thing",
    "category": "driving-and-transport",      # must match a key in CATEGORIES
    "description": "Short single sentence summary.",
    "summary": ["First paragraph.", "Second paragraph."],
    "before_you_start": {
        "intro": "You will need to know:",
        "items": ["..."],
    },
    "documents": {
        "intro": "Bring with you:",
        "items": [
            {"name": "Photo ID"},
            {"name": "Birth certificate", "note": "Original or certified copy."},
        ],
    },
    "fees": {
        "items": [
            {"label": "Application fee", "amount": "$50 BBD"},
        ],
    },
    "how_to_apply": {
        "options": [
            {"heading": "In person",
             "content": ["Take the form to the office."]}
        ],
    },
    "contact": BLA,
},
```

Then add the long-form version in `src/data/extensions_3.py`:

```python
"apply-for-a-new-thing": {
    "summary": [
        "Paragraph one.",
        "Paragraph two.",
        "Paragraph three.",
        "Paragraph four.",
    ],
    "assumptions": [
        "Eligibility – inferred from common practice; the form does not state it.",
        "Document list – based on common practice.",
    ],
},
```

## Add a new category

Edit `CATEGORIES` in `src/data/catalogue.py`. Each entry needs a `slug`, a `name` and a short `description`. The slug becomes the URL: `/categories/<slug>.html`.

## Plain language

* Write for a 9-year-old. Short sentences, active voice, ‘you’ not ‘the applicant’.
* Use British English spelling.
* Never say *submit*, *provide*, *verify*, *select*, *commence*, *reside*, *prior to* – say *send*, *tell us*, *check*, *choose*, *start*, *live*, *before*.
* Don’t use jargon. If a technical term is unavoidable, explain it in a hint.

## Verified vs. inferred

A section is "verified" if it comes straight from the form or the underlying law. Everything else is "inferred". Inferred sections are marked ⚠ on the page and listed in the yellow callout.

By default, the following sections are treated as inferred: `who_can_apply`, `documents`, `fees`, `how_to_apply`, `edge_cases`, `after`, `contact`. If a section in your new service really does come from the form, opt it out by adding `"verified_sections": ["fees", ...]` to the service dict.

## Build locally

```sh
python3 src/build.py
open dist/index.html
```

No dependencies beyond the standard library. Python 3.10 or later.

## Commit hygiene

* One service correction per pull request when you can – it makes review and rollback easier.
* In the pull-request description, say which agency or document you used to confirm the change.
* Reference the slug in your PR title, e.g. `firearm-licence: confirm fee and processing time`.
