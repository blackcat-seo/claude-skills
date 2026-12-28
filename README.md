# claude-skills

[Français](README.fr.md)

SEO skills for [Claude Code](https://code.claude.com/docs/en/overview), packaged as a plugin marketplace. Each one bundles its data and scripts: no API key, no account, nothing sent anywhere except the pages you ask it to read.

| Plugin | Skills | What it does | Built on |
|---|---|---|---|
| `seo-humanizer` | `humanize`, `humanize-fr` | Finds the patterns that make a text read as machine-written (FR and EN), scores them, rewrites, and checks the rewrite kept title, headings, links and keywords. | [seo-humanizer](https://github.com/blackcat-seo/seo-humanizer) |
| `leak-audit` | `leak-audit` | Audits a site or a page against the 2024 Google Content Warehouse leak: 25 checks, 71 verified attributes, the doc line behind each, and the myths it does not support. | [leak-atlas](https://github.com/blackcat-seo/leak-atlas) |
| `seo-brief` | `seo-brief` | Writes SEO action briefs in the open seo-md format (one fix per file, with evidence, exact values, CMS steps, acceptance checks and rollback) and validates them. | [seo-md-spec](https://github.com/prediict/seo-md-spec) |

## Install

In Claude Code:

```
/plugin marketplace add blackcat-seo/claude-skills
/plugin install seo-humanizer@blackcat-seo
/plugin install leak-audit@blackcat-seo
/plugin install seo-brief@blackcat-seo
```

Or from a terminal:

```bash
claude plugin marketplace add blackcat-seo/claude-skills
claude plugin install leak-audit@blackcat-seo
```

Update later with `/plugin marketplace update blackcat-seo`.

## Use

Ask in plain words and Claude picks the skill, or call it by name:

```
/leak-audit:leak-audit audit https://www.example.com/services/ with the leak checklist
/seo-brief:seo-brief write a brief to fix the title of https://www.example.com/contact/
/seo-humanizer:humanize-fr réécris ce texte sans casser le SEO : ...
```

The scripts run with Python 3.8 or newer and the standard library only.

## What the skills refuse to do

Three rules hold across the set, because they are the mistakes that cost clients traffic:

- No redirect, noindex or page removal without the Search Console data of that exact URL and a verified 404 or 410. A similar name is never a reason.
- No figure, date or source that is not in the page, the user's data or a linked document.
- The leak shows that fields exist. None of these skills claims to know how much a field weighs.

## Layout

```
.claude-plugin/marketplace.json
plugins/<plugin>/.claude-plugin/plugin.json
plugins/<plugin>/skills/<skill>/SKILL.md
plugins/<plugin>/skills/<skill>/scripts/      bundled tools
plugins/<plugin>/skills/<skill>/references/   data the skill reads
tests/                                        smoke tests run in CI
```

Check a change locally:

```bash
claude plugin validate .
python3 -m unittest discover -s tests
```

## Contributing

Issues and pull requests are welcome, especially false positives from the humanizer and leak attributes that deserve a check. Data corrections belong upstream, in [leak-atlas](https://github.com/blackcat-seo/leak-atlas) or [seo-humanizer](https://github.com/blackcat-seo/seo-humanizer), and are copied here at each release.

## License

Code and skills: [MIT](LICENSE). The atlas data in `leak-audit` and the seo-md specification in `seo-brief` are CC BY 4.0, from their source repositories.

By [BlackCat SEO](https://blackcatseo.ca/), Montreal.
