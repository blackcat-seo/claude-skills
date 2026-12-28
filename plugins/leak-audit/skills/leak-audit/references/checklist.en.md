# CHECKLIST - auditing a site in light of the leak

25 checks. Public tools. About an hour. English translation of [CHECKLIST.md](https://github.com/blackcat-seo/leak-atlas/blob/main/CHECKLIST.md) in leak-atlas, which remains the reference.

Each check points to the leak attributes behind it. Open an attribute to read what the doc says and BlackCat's reading in the [explorer](https://blackcat-seo.github.io/leak-atlas/).

Tools: [Google Search Console](https://search.google.com/search-console), a crawler (Screaming Frog or similar), the browser. Nothing paid is required.

> Reminder: the leak documents that fields exist, not how much they weigh. These checks are a practitioner's priorities, not a ranking formula.

## 1. Authority and links

| # | Check | Attributes | How to verify |
|---|---|---|---|
| 1 | The home page receives a share of external links and passes it on to the key pages | [`homepagePagerankNs`](https://blackcat-seo.github.io/leak-atlas/#homepagePagerankNs) | Search Console Links report: most linked pages externally. Crawl: links from the home page to service pages. |
| 2 | Links come from pages that are indexed, linked and visited, not from buried pages | [`sourceType`](https://blackcat-seo.github.io/leak-atlas/#sourceType), [`AnchorsAnchorSource.nsr`](https://blackcat-seo.github.io/leak-atlas/#AnchorsAnchorSource.nsr) | `site:` on the source article URL. Check it is linked from the media's home page or a category. |
| 3 | No source pages that link to dozens of sites | [`AnchorsAnchorSource.outsites`](https://blackcat-seo.github.io/leak-atlas/#AnchorsAnchorSource.outsites) | Count the external outbound links of each source page. Past about ten brands, deprioritize. |
| 4 | Links come mostly from the target market | [`AnchorsAnchorSource.localCountryCodes`](https://blackcat-seo.github.io/leak-atlas/#AnchorsAnchorSource.localCountryCodes) | Search Console Links report: referring domains. Share of domains from the target country. |
| 5 | Anchors describe the target page accurately | [`anchorMismatchDemotion`](https://blackcat-seo.github.io/leak-atlas/#anchorMismatchDemotion) | Search Console, top linking text. Compare with the real topic of the target pages. |
| 6 | No spike of identical anchors over a few days | [`phraseAnchorSpamDays`](https://blackcat-seo.github.io/leak-atlas/#phraseAnchorSpamDays), [`phraseAnchorSpamPenalty`](https://blackcat-seo.github.io/leak-atlas/#phraseAnchorSpamPenalty) | History of link campaigns: publication dates and anchors used. Spread them out if needed. |
| 7 | Service pages receive external links themselves | [`numOffdomainAnchors`](https://blackcat-seo.github.io/leak-atlas/#numOffdomainAnchors) | Search Console, top linked pages: are the conversion pages in the list? |

## 2. Clicks and satisfaction

| # | Check | Attributes | How to verify |
|---|---|---|---|
| 8 | Title tags use the real words of the queries | [`titlematchScore`](https://blackcat-seo.github.io/leak-atlas/#titlematchScore) | Search Console, Performance, filtered by page: compare the main queries with the title. |
| 9 | CTR is consistent with position on key queries | [`goodClicks`](https://blackcat-seo.github.io/leak-atlas/#goodClicks), [`impressions`](https://blackcat-seo.github.io/leak-atlas/#impressions) | Search Console: queries in positions 1 to 5 with an abnormally low CTR. Rewrite title and meta. |
| 10 | The page ends the search: answer, proof, next step | [`lastLongestClicks`](https://blackcat-seo.github.io/leak-atlas/#lastLongestClicks) | Manual test: after reading, do you need to go back to Google? If so, what is missing is the next section. |
| 11 | Performance is tracked by country and by device | [`country`](https://blackcat-seo.github.io/leak-atlas/#country), [`device`](https://blackcat-seo.github.io/leak-atlas/#device) | Search Console, Countries and Devices tabs. A mobile / desktop gap is a project in itself. |
| 12 | The site gets traffic outside Google (direct, brand, social, email) | [`chromeInTotal`](https://blackcat-seo.github.io/leak-atlas/#chromeInTotal) | Analytics: share of direct and branded searches. Search Console: volume of branded queries. |

## 3. Site quality

| # | Check | Attributes | How to verify |
|---|---|---|---|
| 13 | No mass of thin pages dragging the average down | [`pandaDemotion`](https://blackcat-seo.github.io/leak-atlas/#pandaDemotion), [`siteQualityStddev`](https://blackcat-seo.github.io/leak-atlas/#siteQualityStddev) | Crawl: indexable pages under 300 words. Cross with their Search Console impressions before any decision. |
| 14 | No stacked pop-ups or intrusive ad scripts | [`clutterScore`](https://blackcat-seo.github.io/leak-atlas/#clutterScore) | Open the key pages on mobile: count what shows before the content. |
| 15 | Full contact details, company identity, clear terms | [`scamness`](https://blackcat-seo.github.io/leak-atlas/#scamness) | Footer and Contact page: address, phone, business number, policies. |
| 16 | An exact-match domain backed by a real brand | [`exactMatchDomainDemotion`](https://blackcat-seo.github.io/leak-atlas/#exactMatchDomainDemotion) | Does the domain repeat a query word for word? If so, check branded searches. |
| 17 | Navigation without dead ends | [`navDemotion`](https://blackcat-seo.github.io/leak-atlas/#navDemotion) | Crawl: pages with no internal outbound link, depth greater than 3 clicks. |

## 4. Content and topic

| # | Check | Attributes | How to verify |
|---|---|---|---|
| 18 | The site centers on a clear topic | [`siteFocusScore`](https://blackcat-seo.github.io/leak-atlas/#siteFocusScore) | List the sections. Those outside the core topic are isolated or removed (after checking Search Console). |
| 19 | New content stays within the site's radius | [`siteRadius`](https://blackcat-seo.github.io/leak-atlas/#siteRadius) | Before publishing: does the article support an existing service page? |
| 20 | Articles contain what is costly to produce | [`contentEffort`](https://blackcat-seo.github.io/leak-atlas/#contentEffort) | Each article: own data, screenshots, table, real case or signed opinion. At least two of five. |
| 21 | Short pages (product, category) have original text | [`OriginalContentScore`](https://blackcat-seo.github.io/leak-atlas/#OriginalContentScore) | Search a sentence of the page in quotes: does it appear elsewhere? |
| 22 | Informational pages and sales pages are separate | [`commercialScore`](https://blackcat-seo.github.io/leak-atlas/#commercialScore) | A guide that pushes a product in every paragraph: split it and connect the two with internal links. |
| 23 | Health or news topics have a qualified author, sources and a date | [`ymylHealthScore`](https://blackcat-seo.github.io/leak-atlas/#ymylHealthScore), [`ymylNewsScore`](https://blackcat-seo.github.io/leak-atlas/#ymylNewsScore) | Check byline, review, cited sources and a visible update date. |

## 5. Dates, authors, index

| # | Check | Attributes | How to verify |
|---|---|---|---|
| 24 | Displayed dates are consistent with the real content and the schema | [`semanticDate`](https://blackcat-seo.github.io/leak-atlas/#semanticDate), [`bylineDate`](https://blackcat-seo.github.io/leak-atlas/#bylineDate), [`lastSignificantUpdate`](https://blackcat-seo.github.io/leak-atlas/#lastSignificantUpdate) | Compare the visible date, `datePublished`, `dateModified` and what really changed. |
| 25 | Indexed pages earn impressions | [`scaledSelectionTierRank`](https://blackcat-seo.github.io/leak-atlas/#scaledSelectionTierRank) | Search Console: indexed pages with zero impressions over 3 months. Indexed does not mean eligible. |
