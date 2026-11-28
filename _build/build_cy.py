"""Build the Welsh pages (/cy/ and /cy/work/) from the English pages.

The English pages are the source. Their script holds the translations:
  CY   - visible text, keyed by the English text
  ATTR - aria-label, placeholder and alt text
  META - Welsh page title and meta description

Run from the site root after changing an English page or its translations:
    python _build/build_cy.py

Any English text with no entry in CY is reported, and stays in English.
(GitHub Pages does not publish folders starting with an underscore.)
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://draigworks.uk"
PAGES = [  # (English source, Welsh output, English path, Welsh path)
    ("index.html", "cy/index.html", "/", "/cy/"),
    ("work/index.html", "cy/work/index.html", "/work/", "/cy/work/"),
]
SKIP = ("script", "style", "svg")
TOKEN = re.compile(r"<!--.*?-->|<[^>]+>", re.S)
ATTR_RE = re.compile(r'\b(aria-label|placeholder|alt)="([^"]*)"')


def sub1(s, old, new):
    if s.count(old) != 1:
        sys.exit(f"Expected one match for {old[:70]!r}, found {s.count(old)}")
    return s.replace(old, new)


def load_dict(s, name):
    m = re.search(r"\n  var " + name + r"=(\{.*?\});\n", s)
    if not m:
        sys.exit(f"Could not find var {name}")
    return json.loads(m.group(1))


def translate_body(body, cy, attr, missing):
    """Mirror of the old in-page translation: whole text nodes and a few attributes."""
    out, pos, skip, count = [], 0, [], 0
    for m in TOKEN.finditer(body):
        text = body[pos:m.start()]
        if text and not skip:
            raw = html.unescape(text)
            key = re.sub(r"\s+", " ", raw).strip()
            if key in cy:
                lead = raw[: len(raw) - len(raw.lstrip())]
                trail = raw[len(raw.rstrip()):]
                text = lead + html.escape(cy[key], quote=False) + trail
                count += 1
            elif key and re.search(r"[A-Za-z]{3}", key) and not key.startswith("©"):
                missing.add(key)
        out.append(text)
        tag = m.group(0)
        name = re.match(r"</?\s*([a-zA-Z0-9]+)", tag)
        name = name.group(1).lower() if name else ""
        if not tag.startswith("<!--") and not (skip and skip[-1] in ("script", "style")):
            tag = ATTR_RE.sub(
                lambda a: f'{a.group(1)}="{html.escape(attr.get(html.unescape(a.group(2)), html.unescape(a.group(2))))}"',
                tag,
            )
        if name in SKIP:
            if tag.startswith("</"):
                if skip and skip[-1] == name:
                    skip.pop()
            elif not tag.endswith("/>"):
                skip.append(name)
        out.append(tag)
        pos = m.end()
    out.append(body[pos:])
    return "".join(out), count


def translate_ld(s, cy, meta, en_path, cy_path):
    m = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', s, re.S)
    data = json.loads(m.group(2))
    graph = []
    for node in data["@graph"]:
        t = node.get("@type")
        if t == "FAQPage":
            qs = node["mainEntity"]
            if all(q["name"] in cy and q["acceptedAnswer"]["text"] in cy for q in qs):
                node["@id"] = SITE + cy_path + "#faq"
                node["inLanguage"] = "cy"
                for q in qs:
                    q["name"] = cy[q["name"]]
                    q["acceptedAnswer"]["text"] = cy[q["acceptedAnswer"]["text"]]
            else:
                continue  # never describe English FAQs on a Welsh page
        elif t == "CollectionPage":
            node["@id"] = node["url"] = SITE + cy_path
            node["name"] = cy.get(node["name"], node["name"])
            node["description"] = meta["desc"]
            node["inLanguage"] = "cy"
            node["breadcrumb"] = {"@id": SITE + cy_path + "#breadcrumb"}
        elif t == "BreadcrumbList":
            node["@id"] = SITE + cy_path + "#breadcrumb"
            for item in node["itemListElement"]:
                item["name"] = cy.get(item["name"], {"Home": "Hafan", "Case studies": "Astudiaethau achos"}.get(item["name"], item["name"]))
                item["item"] = item["item"].replace(SITE + "/", SITE + "/cy/", 1)
        graph.append(node)
    data["@graph"] = graph
    return s[: m.start(2)] + json.dumps(data, indent=1, ensure_ascii=False) + s[m.end(2):]


def build(src, dst, en_path, cy_path):
    s = (ROOT / src).read_text(encoding="utf-8")
    cy, attr, meta = load_dict(s, "CY"), load_dict(s, "ATTR"), load_dict(s, "META")
    title, desc = html.escape(meta["title"], quote=False), html.escape(meta["desc"])

    # Head
    s = sub1(s, '<html lang="en-GB">', '<html lang="cy">')
    s = sub1(s, "<!doctype html>", f"<!doctype html>\n<!-- Generated from /{src} by _build/build_cy.py. Do not edit by hand. -->") if "<!doctype html>" in s else s
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = sub1(s, f'<link rel="canonical" href="{SITE}{en_path}">', f'<link rel="canonical" href="{SITE}{cy_path}">')
    s = sub1(s, f'<meta property="og:url" content="{SITE}{en_path}">', f'<meta property="og:url" content="{SITE}{cy_path}">')
    s = sub1(s, '<meta property="og:locale" content="en_GB">\n<meta property="og:locale:alternate" content="cy_GB">',
             '<meta property="og:locale" content="cy_GB">\n<meta property="og:locale:alternate" content="en_GB">')
    for prop in ("og:title", "twitter:title"):
        s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*(">)', lambda m: m.group(1) + html.escape(meta["title"]) + m.group(2), s, count=1)
    for prop in ("og:description", "twitter:description"):
        s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*(">)', lambda m: m.group(1) + desc + m.group(2), s, count=1)
    s = translate_ld(s, cy, meta, en_path, cy_path)

    # Language switch: Welsh is the current page
    s = sub1(s, f'<a href="{en_path}" hreflang="en-GB" lang="en" aria-current="page" title="English">EN</a>',
             f'<a href="{en_path}" hreflang="en-GB" lang="en" title="English">EN</a>')
    s = sub1(s, f'<a href="{cy_path}" hreflang="cy" lang="cy" title="Cymraeg">CY</a>',
             f'<a href="{cy_path}" hreflang="cy" lang="cy" aria-current="page" title="Cymraeg">CY</a>')

    # Body text, up to the page script
    b0 = s.index("<body>")
    b1 = s.rindex("<script>")
    missing = set()
    body, count = translate_body(s[b0:b1], cy, attr, missing)
    s = s[:b0] + body + s[b1:]

    out = ROOT / dst
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding="utf-8", newline="")
    print(f"{dst}: {count} text blocks translated")
    for k in sorted(missing):
        print(f"  no Welsh for: {k[:90]}")


if __name__ == "__main__":
    for page in PAGES:
        build(*page)
