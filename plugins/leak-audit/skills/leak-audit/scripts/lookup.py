#!/usr/bin/env python3
"""Search the leak atlas (references/atlas.json).

  python3 scripts/lookup.py siteAuthority          # one attribute, by exact id
  python3 scripts/lookup.py --search "fresh date"  # words in id, doc, reading or action
  python3 scripts/lookup.py --family liens         # all attributes of a family
  python3 scripts/lookup.py --families             # list families
  python3 scripts/lookup.py --myths                # fields people quote that are NOT in the leak
  add --lang fr for the French reading, --json for raw records

No dependency. Python 3.8+.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = os.path.join(HERE, "..", "references", "atlas.json")
EXPLORER = "https://blackcat-seo.github.io/leak-atlas/#"


NO_DOC = "(pas de description dans la doc)"


def _doc(a, lang):
    d = a.get("doc") or ""
    if not d or d == NO_DOC:
        return "(no description in the doc)" if lang == "en" else NO_DOC
    return d


def load():
    with open(ATLAS, encoding="utf-8") as fh:
        return json.load(fh)


def fmt(a, lang):
    fr = lang == "fr"
    usage = {"explicite": "usage described in the doc", "nomme": "field named, usage not described"}.get(a.get("usage"), a.get("usage", ""))
    if fr:
        usage = {"explicite": "usage décrit dans la doc", "nomme": "champ nommé, usage non décrit"}.get(a.get("usage"), a.get("usage", ""))
    lines = [
        "%s  (%s, %s.%s, %s)" % (a["id"], a["famille_label"] if fr else a.get("famille_label_en", a["famille"]), a.get("module", ""), a.get("attribut", a["id"]), usage),
        "  doc:      " + _doc(a, lang),
        "  reading:  " + ((a.get("lecture") if fr else a.get("lecture_en")) or "-"),
        "  action:   " + ((a.get("action") if fr else a.get("action_en")) or "-"),
        "  measure:  " + ((a.get("mesure") if fr else a.get("mesure_en")) or "-"),
        "  source:   " + a.get("url", ""),
        "  explorer: " + EXPLORER + a["id"],
    ]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Search the leak atlas.")
    ap.add_argument("attribute", nargs="?", help="exact attribute id")
    ap.add_argument("--search", help="words to look for (all must match)")
    ap.add_argument("--family", help="family key, see --families")
    ap.add_argument("--families", action="store_true")
    ap.add_argument("--myths", action="store_true")
    ap.add_argument("--lang", choices=["en", "fr"], default="en")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    d = load()
    attrs = d["attributs"]

    if args.families:
        labels = d["familles"] if args.lang == "fr" else d.get("familles_en", d["familles"])
        for k, v in labels.items():
            print("%-10s %-40s %d" % (k, v, sum(1 for a in attrs if a["famille"] == k)))
        return 0
    if args.myths:
        for m in d["mythes"]:
            print("%s\n  %s" % (m["nom"], m["verdict"] if args.lang == "fr" else m.get("verdict_en", m["verdict"])))
        return 0

    if args.attribute:
        hits = [a for a in attrs if a["id"].lower() == args.attribute.lower()]
        if not hits:
            near = [a["id"] for a in attrs if args.attribute.lower() in a["id"].lower()]
            print("Not in the atlas: %s%s" % (args.attribute, (". Close: " + ", ".join(near)) if near else
                  ". The atlas covers 71 selected attributes; absence here does not prove absence from the leak."), file=sys.stderr)
            return 1
    elif args.family:
        hits = [a for a in attrs if a["famille"] == args.family]
    elif args.search:
        words = args.search.lower().split()
        def text(a):
            return " ".join(str(a.get(k, "")) for k in ("id", "doc", "lecture", "lecture_en", "action", "action_en", "mesure", "mesure_en", "module")).lower()
        hits = [a for a in attrs if all(w in text(a) for w in words)]
    else:
        ap.print_help()
        return 2

    if args.json:
        print(json.dumps(hits, ensure_ascii=False, indent=2))
    else:
        print("\n\n".join(fmt(a, args.lang) for a in hits) if hits else "No match.")
    return 0 if hits else 1


if __name__ == "__main__":
    sys.exit(main())
