#!/usr/bin/env python3
"""Read one page and report the on-page facts the leak checklist needs.

  python3 scripts/page_check.py https://www.example.com/page/
  python3 scripts/page_check.py saved-page.html --url https://www.example.com/page/
  add --json for machine output

Fetches a single URL (one request, no crawling) or reads a saved HTML file.
No dependency. Python 3.8+.

It reports facts, never a verdict: title and meta, headings, word count,
dates (visible, JSON-LD, meta), author signals, contact signals, links,
tables and images, JSON-LD types, robots and canonical.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

UA = "Mozilla/5.0 (compatible; leak-audit/0.1; +https://github.com/blackcat-seo/claude-skills)"
DATE_RE = re.compile(r"\b(20\d\d)-(0[1-9]|1[0-2])-([0-2]\d|3[01])\b")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.metas, self.links_rel = "", [], []
        self.h, self.cur_h, self.a = [], None, []
        self.text, self.skip = [], 0
        self.jsonld, self.in_ld, self.ld_buf = [], False, []
        self.times, self.tables, self.imgs, self.imgs_noalt = [], 0, 0, 0
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        at = dict((k.lower(), v or "") for k, v in attrs)
        if tag in ("script", "style", "noscript", "template", "svg"):
            if tag == "script" and "ld+json" in at.get("type", "").lower():
                self.in_ld, self.ld_buf = True, []
            else:
                self.skip += 1
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            self.metas.append(at)
        elif tag == "link":
            self.links_rel.append(at)
        elif tag in ("h1", "h2", "h3"):
            self.cur_h = [tag, ""]
        elif tag == "a":
            self.a.append(at.get("href", ""))
        elif tag == "time":
            self.times.append(at.get("datetime", ""))
        elif tag == "table":
            self.tables += 1
        elif tag == "img":
            self.imgs += 1
            if not at.get("alt", "").strip():
                self.imgs_noalt += 1

    def handle_endtag(self, tag):
        if tag == "script" and self.in_ld:
            self.in_ld = False
            self.jsonld.append("".join(self.ld_buf))
        elif tag in ("script", "style", "noscript", "template", "svg"):
            self.skip = max(0, self.skip - 1)
        elif tag == "title":
            self.in_title = False
        elif tag in ("h1", "h2", "h3") and self.cur_h:
            self.h.append((self.cur_h[0], " ".join(self.cur_h[1].split())))
            self.cur_h = None

    def handle_data(self, data):
        if self.in_ld:
            self.ld_buf.append(data)
            return
        if self.skip:
            return
        if self.in_title:
            self.title += data
        if self.cur_h is not None:
            self.cur_h[1] += data
        self.text.append(data)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            raw = r.read(4_000_000)
            charset = r.headers.get_content_charset() or "utf-8"
            return r.status, r.geturl(), dict(r.headers), raw.decode(charset, "replace")
    except urllib.error.HTTPError as e:
        return e.code, url, dict(e.headers or {}), e.read().decode("utf-8", "replace")


def walk_ld(obj, out):
    if isinstance(obj, list):
        for o in obj:
            walk_ld(o, out)
    elif isinstance(obj, dict):
        t = obj.get("@type")
        if t:
            out["types"].extend(t if isinstance(t, list) else [t])
        for k in ("datePublished", "dateModified", "dateCreated", "uploadDate"):
            if isinstance(obj.get(k), str):
                out["dates"][k] = obj[k]
        auth = obj.get("author")
        if auth:
            for a in (auth if isinstance(auth, list) else [auth]):
                out["authors"].append(a.get("name", "") if isinstance(a, dict) else str(a))
        for k in ("telephone", "address", "email", "vatID", "taxID", "legalName"):
            if obj.get(k):
                out["org"].append(k)
        for v in obj.values():
            if isinstance(v, (dict, list)):
                walk_ld(v, out)


def analyze(html, url, status=None, headers=None):
    p = Page()
    p.feed(html)
    meta = {}
    for m in p.metas:
        key = (m.get("name") or m.get("property") or m.get("itemprop") or "").lower()
        if key:
            meta.setdefault(key, m.get("content", ""))
    canonical = next((l.get("href") for l in p.links_rel if "canonical" in l.get("rel", "").lower()), None)
    text = " ".join(" ".join(p.text).split())
    words = len(re.findall(r"\w+", text))
    host = urlparse(url).netloc.lower() if url else ""
    internal = external = 0
    tel = mail = 0
    for href in p.a:
        if href.startswith("tel:"):
            tel += 1
            continue
        if href.startswith("mailto:"):
            mail += 1
            continue
        if not href or href.startswith(("#", "javascript:")):
            continue
        full = urljoin(url or "", href)
        h = urlparse(full).netloc.lower()
        if not h or h.replace("www.", "", 1) == host.replace("www.", "", 1):
            internal += 1
        else:
            external += 1
    ld = {"types": [], "dates": {}, "authors": [], "org": [], "errors": 0}
    for block in p.jsonld:
        try:
            walk_ld(json.loads(block), ld)
        except ValueError:
            ld["errors"] += 1
    visible_dates = sorted(set("-".join(m) for m in DATE_RE.findall(text)))
    robots = meta.get("robots", "")
    xrobots = (headers or {}).get("X-Robots-Tag") or (headers or {}).get("x-robots-tag")
    title = " ".join(p.title.split())
    desc = meta.get("description", "")
    return {
        "url": url, "status": status,
        "title": title, "title_length": len(title),
        "meta_description": desc, "meta_description_length": len(desc),
        "canonical": canonical,
        "canonical_is_self": (canonical.rstrip("/") == url.rstrip("/")) if canonical and url else None,
        "robots_meta": robots or None, "x_robots_tag": xrobots,
        "h1": [t for tag, t in p.h if tag == "h1"],
        "h2": [t for tag, t in p.h if tag == "h2"][:30],
        "word_count": words,
        "tables": p.tables, "images": p.imgs, "images_without_alt": p.imgs_noalt,
        "links_internal": internal, "links_external": external,
        "contact": {"tel_links": tel, "mailto_links": mail, "jsonld_org_fields": sorted(set(ld["org"]))},
        "dates": {
            "jsonld": ld["dates"],
            "meta_published": meta.get("article:published_time"),
            "meta_modified": meta.get("article:modified_time") or meta.get("og:updated_time"),
            "time_tags": [t for t in p.times if t][:10],
            "visible_iso_dates": visible_dates[:10],
        },
        "authors": sorted(set(a for a in ld["authors"] if a)) or ([meta["author"]] if meta.get("author") else []),
        "jsonld_types": sorted(set(map(str, ld["types"]))),
        "jsonld_parse_errors": ld["errors"],
    }


def render(r):
    out = ["URL            %s (HTTP %s)" % (r["url"], r["status"])]
    out.append("Title          %s  [%d chars]" % (r["title"] or "-", r["title_length"]))
    out.append("Meta desc.     %s  [%d chars]" % ((r["meta_description"] or "-")[:120], r["meta_description_length"]))
    out.append("Canonical      %s%s" % (r["canonical"] or "-", "" if r["canonical_is_self"] in (None, True) else "  (points elsewhere)"))
    out.append("Robots         meta=%s  header=%s" % (r["robots_meta"] or "-", r["x_robots_tag"] or "-"))
    out.append("H1             %s" % (" | ".join(r["h1"]) or "-"))
    out.append("H2             %d" % len(r["h2"]))
    out.append("Words          %d   tables %d   images %d (%d without alt)" % (r["word_count"], r["tables"], r["images"], r["images_without_alt"]))
    out.append("Links          %d internal, %d external" % (r["links_internal"], r["links_external"]))
    c = r["contact"]
    out.append("Contact        tel %d, mailto %d, JSON-LD org fields: %s" % (c["tel_links"], c["mailto_links"], ", ".join(c["jsonld_org_fields"]) or "-"))
    d = r["dates"]
    out.append("Dates          JSON-LD %s | meta pub %s mod %s | <time> %s | in text %s" % (
        d["jsonld"] or "-", d["meta_published"] or "-", d["meta_modified"] or "-", ", ".join(d["time_tags"]) or "-", ", ".join(d["visible_iso_dates"]) or "-"))
    out.append("Authors        %s" % (", ".join(r["authors"]) or "-"))
    out.append("JSON-LD        %s%s" % (", ".join(r["jsonld_types"]) or "-", "  (%d block(s) do not parse)" % r["jsonld_parse_errors"] if r["jsonld_parse_errors"] else ""))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="On-page facts for the leak checklist.")
    ap.add_argument("target", help="URL or saved HTML file")
    ap.add_argument("--url", help="the page's URL when target is a file")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if re.match(r"^https?://", args.target):
        try:
            status, final, headers, html = fetch(args.target)
        except (urllib.error.URLError, OSError) as e:
            print("Could not fetch %s (%s). Save the page as HTML and run: page_check.py page.html --url %s"
                  % (args.target, getattr(e, "reason", e), args.target), file=sys.stderr)
            return 2
        r = analyze(html, final, status, headers)
    else:
        with open(args.target, encoding="utf-8", errors="replace") as fh:
            r = analyze(fh.read(), args.url or "", None, {})
    print(json.dumps(r, ensure_ascii=False, indent=2) if args.json else render(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
