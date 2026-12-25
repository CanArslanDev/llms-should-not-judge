"""Builds the article (HTML and PDF) and the website from Markdown.

    python paper/build.py

Needs pandoc on the path and the packages in paper/requirements.txt. The article is
paper/article.md. The other pages of the site are in site/. Output goes to
paper/article.html, paper/article.pdf and docs/.
"""
import html
import json
import pathlib
import re
import shutil
import subprocess
import tempfile

import typst
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAPER, SITE, DOCS = ROOT / "paper", ROOT / "site", ROOT / "docs"
BASE = "https://canarslandev.github.io/llms-should-not-judge"
REPO = "https://github.com/CanArslanDev/llms-should-not-judge"
BIB = str(PAPER / "references.bib")
PAGES = [("index", "Overview", ""), ("article", "Article", "article.html"), ("faq", "Questions", "faq.html"), ("data", "Data and code", "data.html")]
STRAIGHT = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"'})


def pandoc(text, to, *args):
    out = subprocess.run(["pandoc", "-f", "markdown-smart", "-t", to, "--wrap=none", *args],
                         input=text, capture_output=True, text=True, check=True)
    if out.stderr:
        raise SystemExit(out.stderr)
    return out.stdout.translate(STRAIGHT)


def split(path):
    """Returns the YAML header and the body of a Markdown file."""
    _, head, body = path.read_text().split("---\n", 2)
    return yaml.safe_load(head), body


def to_html(body, cite=False):
    args = ["--citeproc", "--bibliography", BIB, "-M", "link-citations=true"] if cite else []
    out = pandoc(body, "html5-smart", *args)
    out = re.sub(r"<table.*?</table>", lambda m: f'<div class="table" tabindex="0">{m.group(0)}</div>', out, flags=re.S)
    return out.replace('<img src=', '<img loading="lazy" src=')


def plain(text):
    return " ".join(pandoc(text, "plain").split())


def contents(body):
    """Nested list of the first two heading levels."""
    items = re.findall(r'<h([12]) id="([^"]+)"[^>]*>(.*?)</h\1>', body, flags=re.S)
    out, open_sub = ["<ul>"], False
    for level, anchor, title in items:
        if level == "2" and not open_sub:
            out.append("<ul>")
            open_sub = True
        if level == "1" and open_sub:
            out.append("</ul>")
            open_sub = False
        out.append(f'<li><a href="#{anchor}">{title}</a></li>')
    out.append("</ul></ul>" if open_sub else "</ul>")
    return f'<nav class="toc" aria-label="Contents"><details open><summary>Contents</summary>{"".join(out)}</details></nav>'


def shift_headings(body):
    """The page title is the only h1, so article headings move down one level."""
    return re.sub(r"<(/?)h([1-5])\b", lambda m: f"<{m.group(1)}h{int(m.group(2)) + 1}", body)


def page(name, meta, body, head="", ogtype="website"):
    file = dict((n, f) for n, _, f in PAGES)[name]
    nav = "\n".join(f'<a href="{f or "./"}"{" aria-current=" + chr(34) + "page" + chr(34) if n == name else ""}>{t}</a>' for n, t, f in PAGES)
    fields = {"title": html.escape(meta["title"]), "description": html.escape(meta["description"]), "author": meta["author"],
              "url": f"{BASE}/{file}", "base": BASE, "repo": REPO, "ogtype": ogtype, "year": "2026", "head": head, "nav": nav, "body": body}
    text = (SITE / "page.html").read_text()
    for k, v in fields.items():
        text = text.replace("{{" + k + "}}", v)
    (DOCS / f"{name}.html").write_text(text)


def ld(data):
    return f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False)}</script>\n'


def build_pdf(meta, body):
    meta = {**meta, "title-plain": meta["title"], "author-plain": meta["author"]}
    source = f"---\n{yaml.safe_dump(meta, allow_unicode=True)}---\n\n{body}"
    typ = pandoc(source, "typst-smart", "--citeproc", "--bibliography", BIB, "-M", "link-citations=true",
                 "--template", str(PAPER / "template.typ"))
    with tempfile.NamedTemporaryFile("w", suffix=".typ", dir=PAPER, delete=False) as fh:
        fh.write(typ)
    try:
        typst.compile(fh.name, output=str(PAPER / "article.pdf"))
    finally:
        pathlib.Path(fh.name).unlink()


def main():
    meta, body = split(PAPER / "article.md")
    build_pdf(meta, body)
    abstract = plain(meta["abstract"])
    article = to_html(body, cite=True)
    toc = contents(article)
    article = shift_headings(article)
    iso = meta["published"].isoformat()
    front = (f"<h1>{meta['title']}</h1>\n<p class=\"meta\">{meta['author']}<br>Version {meta['version']}, {meta['date']}. "
             f"<a href=\"article.pdf\">PDF</a></p>\n"
             f"<div class=\"abstract\"><h2>Abstract</h2>{to_html(meta['abstract'])}<p class=\"meta\">Keywords: {', '.join(meta['keywords'])}</p></div>\n")
    full = front + toc + article

    css = (SITE / "style.css").read_text()
    (PAPER / "article.html").write_text(
        f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{html.escape(meta["title"])}</title>\n<meta name="author" content="{meta["author"]}">\n<link rel="canonical" href="{BASE}/article.html">\n'
        f"<style>\n{css}</style>\n</head>\n<body>\n<main>\n{full}\n</main>\n</body>\n</html>\n")

    DOCS.mkdir(exist_ok=True)
    for old in DOCS.glob("*.html"):
        old.unlink()
    (DOCS / ".nojekyll").touch()
    shutil.copy(PAPER / "article.pdf", DOCS / "article.pdf")
    for f in ("style.css", "favicon.svg", "social.png"):
        shutil.copy(SITE / f, DOCS / f)
    (DOCS / "figures").mkdir(exist_ok=True)
    for f in (PAPER / "figures").glob("*.svg"):
        shutil.copy(f, DOCS / "figures" / f.name)

    scholar = {"citation_title": meta["title"], "citation_author": meta["author"], "citation_publication_date": iso.replace("-", "/"),
               "citation_language": "en", "citation_pdf_url": f"{BASE}/article.pdf", "citation_fulltext_html_url": f"{BASE}/article.html",
               "citation_abstract_html_url": f"{BASE}/article.html", "citation_keywords": "; ".join(meta["keywords"])}
    tags = "".join(f'<meta name="{k}" content="{html.escape(v)}">\n' for k, v in scholar.items())
    person = {"@type": "Person", "name": meta["author"], "url": "https://github.com/CanArslanDev"}
    tags += ld({"@type": "ScholarlyArticle", "headline": meta["title"], "name": meta["title"], "abstract": abstract, "author": person,
                "datePublished": iso, "version": meta["version"], "inLanguage": "en", "keywords": meta["keywords"],
                "license": "https://creativecommons.org/licenses/by/4.0/", "url": f"{BASE}/article.html", "image": f"{BASE}/social.png",
                "isAccessibleForFree": True, "encoding": {"@type": "MediaObject", "contentUrl": f"{BASE}/article.pdf", "encodingFormat": "application/pdf"}})
    page("article", {"title": meta["title"], "description": meta["description"], "author": meta["author"]}, full, tags, "article")

    for name in ("index", "faq", "data"):
        m, text = split(SITE / f"{name}.md")
        m["author"] = meta["author"]
        body_html = to_html(text)
        extra = ""
        if name == "index":
            extra = ld({"@type": "WebSite", "name": "LLMs should not judge", "url": f"{BASE}/", "description": m["description"], "author": person})
        if name == "faq":
            parts = re.split(r"^## (.+)$", text, flags=re.M)[1:]
            extra = ld({"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q.strip(), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in zip(parts[::2], parts[1::2])]})
        if name == "data":
            extra = ld({"@type": "Dataset", "name": "Answers of three Claude models to fictional legal cases", "description": m["description"],
                        "url": f"{BASE}/data.html", "creator": person, "license": "https://creativecommons.org/licenses/by/4.0/", "datePublished": iso,
                        "distribution": {"@type": "DataDownload", "encodingFormat": "application/jsonl", "contentUrl": f"{REPO}/raw/main/data/main.jsonl"}})
        page(name, m, body_html, extra)

    urls = "".join(f"<url><loc>{BASE}/{f}</loc><lastmod>{iso}</lastmod></url>\n" for _, _, f in PAGES)
    (DOCS / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    print("built paper/article.html, paper/article.pdf and docs/")


if __name__ == "__main__":
    main()
