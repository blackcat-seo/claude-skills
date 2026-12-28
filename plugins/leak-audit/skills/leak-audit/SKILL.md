---
name: leak-audit
description: Audits a site or a page against the 2024 Google Content Warehouse leak - 25 checks tied to 71 verified attributes, with what the doc says, what it does not say, and the fix. Use for "audit my site with the Google leak", "what does the leak say about X", or to fact-check an SEO claim (DA, dwell time, bounce rate).
---

# leak-audit

Runs the 25-point checklist of [leak-atlas](https://github.com/blackcat-seo/leak-atlas) on a site and answers questions about the 2024 Google Content Warehouse leak from its verified atlas: 71 attributes, each with the doc line, a reading, an action and the nearest public measure.

## When to use it

- "Audit my site in light of the Google leak"
- "Does Google use domain authority / dwell time / bounce rate?"
- Checking a page's dates, author, contact details and structure against the attributes they relate to
- Sorting an SEO recommendation into documented, interpreted or myth

## What it does

1. Answers from the atlas, never from memory: every attribute cited is looked up in `references/atlas.json` and linked to its explorer page.
2. Reads pages with `scripts/page_check.py` (one request per page) and maps the facts to the checklist items it can verify from the page alone.
3. Asks for what a page cannot show (Search Console, Analytics, crawl data) instead of guessing it.
4. Produces a report by family: pass, fix, or cannot verify, with the attribute and the source for each.

## How to use

### Tools in this skill

```bash
python3 scripts/lookup.py siteAuthority                 # one attribute
python3 scripts/lookup.py --search "date"               # search the atlas
python3 scripts/lookup.py --family liens                # one family (see --families)
python3 scripts/lookup.py --myths                       # fields people quote that are not in the leak
python3 scripts/page_check.py https://www.example.com/page/
python3 scripts/page_check.py page.html --url https://www.example.com/page/
```

Add `--lang fr` to `lookup.py` for the French reading. Both scripts are Python 3.8+ with no dependency; run them from this skill's directory. If the page cannot be fetched (firewall, bot protection), ask the user to save it as HTML and pass the file.

The checklist is in [references/checklist.en.md](references/checklist.en.md) and, in French, [references/checklist.fr.md](references/checklist.fr.md).

### Basic

```
Audit https://www.example.com/services/plumbing/ with the leak checklist.
```

### Advanced

```
Audit example.com with the leak checklist. Here is a Search Console export
(Performance, last 3 months) and a Screaming Frog crawl CSV.
```

### Method

1. Scope: one page, a template (several pages of one type) or the whole site. Ask for the market (country, language) once, since checks 4 and 11 depend on it.
2. Pages: run `page_check.py` on the home page and on each page in scope, one at a time. Do not crawl a whole site with it; ask for a crawl export instead.
3. Map facts to checks. From the page alone you can judge, at most: 8 (title against the queries, if the user gives them), 10 (by reading), 14 (by describing what loads first, when you have a browser), 15 (contact and identity), 17 (internal links on the page), 20 (tables, images, own data), 22, 23 (author and date on health or news), 24 (date consistency). Everything else needs Search Console, Analytics or a crawl: mark it "cannot verify" and say which report would settle it.
4. Look up each cited attribute with `lookup.py` and quote the doc line, not a summary from memory. If an attribute is not in the atlas, say so: absence from the atlas does not prove absence from the leak.
5. Report.

### Report format

For each family (authority and links, clicks, site quality, content, dates and index):

| # | Check | Status | What was observed | Attribute | Fix |
|---|---|---|---|---|---|

Status is one of `pass`, `fix`, `cannot verify`. "What was observed" is a fact with its source (the page, the export, the user). Then three to five priorities, in order, each with the attribute that motivates it.

## Rules

- The leak documents that fields exist, not their weight or how they combine. Never present an attribute as a ranking factor with a known effect. Write "the doc describes..." or "BlackCat's reading is..." and keep the two apart.
- Never recommend a redirect, a noindex or deleting a page from a leak attribute alone (thin content, low impressions). Those need the Search Console query report for that exact URL and, for a redirect, a confirmed 404 or 410 status.
- No figure, date or name that does not come from the page, the user's data or a linked source.
- Myths: when someone cites domain authority, dwell time, bounce rate or time on page, run `lookup.py --myths` and give the verdict with its nuance (for example, dwell counters exist, but only for some verticals).

## Example

Prompt: "Does Google use domain authority?"

Output: The atlas has `siteAuthority` in CompressedQualitySignals, described in the doc as "converted from quality_nsr.SiteAuthority, applied in Qstar" ([explorer](https://blackcat-seo.github.io/leak-atlas/#siteAuthority)). So a site-level authority field exists and is applied. It is not Moz DA or Ahrefs DR, and nobody outside Google measures it. The nearest public signals are referring domains in the Search Console Links report, branded searches and domain age. What the leak does not tell you is how much it weighs.

## Tips

- Run `page_check.py` before reading the page yourself: it catches JSON-LD dates that disagree with the visible date, which is check 24 and the most common finding.
- A client who asks "is X a ranking factor" usually wants a decision, not a lecture: answer with the attribute, what to change, and what would prove it worked.
- The atlas was checked against the v0.4.0 docs on the date in `references/atlas.json` (`meta.verifie_le`). For newer findings, see the [leak-atlas repository](https://github.com/blackcat-seo/leak-atlas).

## Common use cases

- First-hour audit of a new client site, before any paid tool
- Fact-checking a vendor's SEO pitch
- Training a team on what the leak does and does not say
- Writing an article on the leak with every claim linked to its source

Data: [leak-atlas](https://github.com/blackcat-seo/leak-atlas) (CC BY 4.0), by [BlackCat SEO](https://blackcatseo.ca/). Public statements by Google compared with the leak: [google-dit-vs-leak](https://github.com/blackcat-seo/google-dit-vs-leak).
