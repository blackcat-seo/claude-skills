---
name: seo-brief
description: Writes SEO action briefs in the open seo-md format (one Markdown file per fix - target, evidence, exact values to paste, CMS steps, acceptance checks, rollback) and validates them. Use when turning an audit finding, Search Console data or a client request into a change someone or an agent will execute, or to check or execute an existing brief.
---

# seo-brief

Turns an SEO finding into a brief that can be executed without guessing: one action, one target, the evidence that triggered it, every value written in full, the steps in the CMS's own menus, checks that prove it worked, and how to undo it. The format is the open [seo-md specification](https://github.com/prediict/seo-md-spec) (v0.1). A validator is bundled.

## When to use it

- "Write a brief to fix the title of this page"
- Turning an audit into a list of tasks for a developer, a VA or an agent
- Checking a brief someone else wrote before running it
- Executing a brief on a site (see "Executing a brief")

## What it does

1. Gathers the evidence first: the target URL as seen on the site, the Search Console queries for that URL, the HTTP status when the action is destructive.
2. Writes the brief from [references/template.md](references/template.md), following [references/spec.md](references/spec.md).
3. Validates it with the bundled `seomd` and fixes every error before handing it over.
4. Splits unrelated fixes into separate briefs and links them with `depends_on`.

## How to use

### Basic

```
Write an seo-md brief: the title of https://www.example.com/services/ is "Services",
the page ranks 8 on "commercial plumber laval". WordPress with Yoast.
```

### Advanced

```
Here is my audit export. Write one brief per P1 finding, in French, and validate them.
```

### Validate

```bash
cd scripts && python3 -m seomd path/to/brief.md        # or a folder
python3 -m seomd briefs/ --strict --json               # warnings fail too
```

Python 3.8+, no dependency. Run it from this skill's `scripts` directory, or set `PYTHONPATH` to it.

## Writing a brief

1. One action per brief: `metadata`, `content-update`, `content-create`, `internal-links`, `structured-data`, `technical`, `redirect` or `deindex`. Two unrelated fixes are two briefs.
2. Target: only a URL seen on the site (sitemap, crawl, Search Console, or opened by you). For a new page, `status: to-create` with `parent_url` and `slug`. Never invent a URL.
3. Evidence: name the source. When it is Search Console, give the period and the queries of that exact URL; do not reuse queries from another page.
4. Changes table: `Element | Current | New`. `Current` is what is live now, read from the page, not remembered. `New` is the exact text to paste: title 70 characters or fewer (aim for 60), meta description 70 to 160, one H1. Long content goes in a fenced block under a `###` heading inside `## Changes`.
5. Steps: numbered, in the vocabulary of the CMS in `cms` (for WordPress with Yoast, the Yoast fields; for Shopify, "Search engine listing").
6. Acceptance: `- [ ]` items that anyone can observe after publishing: the live title, a status code, a rich results test, a link present in the HTML. Not "looks better".
7. Rollback: required except for `content-create`; give the previous values.
8. Validate, then hand over the file.

The field-by-field rules are in [references/spec.md](references/spec.md), the JSON Schema in [references/brief.schema.json](references/brief.schema.json), and six worked examples (WordPress, Shopify, Webflow, Wix, Squarespace, FR and EN) in [references/examples](references/examples).

## Destructive actions

A `redirect` needs `http_status: 404` or `410` with `checked_on`, verified with a real request on that date, plus the Search Console data of that URL. A `deindex` needs `http_status` and SHOULD show the URL earns no clicks over the period. A similar name or topic between two pages is never a reason to redirect or merge them. If the evidence is missing, write the brief as `technical` with the check to run, or do not write it.

## Executing a brief

When asked to run a brief on a site:

1. Validate it. If it fails, stop and report.
2. Open the target URL and compare the live values with `Current`. If they differ, report the difference and do not overwrite.
3. Change only what is in `Changes`, `Structured data` and `Internal links`.
4. Never execute a `redirect` or a `deindex` without the user's confirmation in the conversation, even with valid evidence.
5. Report each Acceptance item as passed or failed, with what you observed.

## Example

```markdown
---
spec: "0.1"
id: services-page-title
title: Rewrite the title of the services page around the query it already ranks for
site: https://www.example.com
cms: wordpress
cms_detail: Yoast SEO
language: en
action: metadata
scope: element
priority: P2
target:
  status: existing
  url: https://www.example.com/services/
evidence:
  source: [search-console]
  period: 2026-09-01/2026-11-30
  queries:
    - query: commercial plumber laval
      clicks: 4
      impressions: 610
      position: 8.2
created: 2026-12-28
---

## Why
...
```

The full version of this pattern is [references/examples/wordpress-metadata.fr.md](references/examples/wordpress-metadata.fr.md).

## Tips

- If you do not have the Search Console data, say so in `evidence.note` and use `source: [manual]` rather than inventing numbers.
- Briefs in a folder can be validated in one call, which makes them easy to review in a pull request.
- The same format works for any CMS; put the theme or plugin in `cms_detail` when it changes the steps.

Specification: [prediict/seo-md-spec](https://github.com/prediict/seo-md-spec) (spec CC BY 4.0, validator MIT).
