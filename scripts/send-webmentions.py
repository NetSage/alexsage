#!/usr/bin/env python3
"""Send webmentions for posts and notes changed in a push.

Run by the deploy workflow after the site is uploaded. Reads `git diff
--name-status` lines on stdin, finds each changed page under content/ in the
built site (public/), collects the links in its body (the h-entry's
e-content), and notifies every linked page that has a webmention endpoint.
Pages that don't accept webmentions (most of the web) are skipped quietly.

Standard library only. Never fails the build: errors are printed and skipped.

Usage: git diff --name-status A B | python3 scripts/send-webmentions.py
"""

import html.parser
import ipaddress
import re
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
CONTENT = ROOT / "content"
UA = "alexsage.com-webmention-sender (+https://alexsage.com/)"
TIMEOUT = 15
MAX_BYTES = 1_000_000
MAX_TARGETS = 50
# NFSN caches pages for up to 5 minutes (static/.htaccess), so a receiver
# checking an edited page right away could see the old copy.
CACHE_WAIT = 300


def config():
    return tomllib.loads((ROOT / "config.toml").read_text())


def front_matter(md: Path) -> dict:
    text = md.read_text(encoding="utf-8")
    m = re.match(r"\A\+\+\+\s*\n(.*?)\n\+\+\+", text, re.S)
    return tomllib.loads(m.group(1)) if m else {}


def slugify(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def page_path(md: Path) -> str | None:
    """URL path Zola gives a page, e.g. /blog/making-the-blog/.

    Follows Zola's rules for the cases this site uses: `path` or `slug` in
    front matter, else the file or bundle folder name with a leading date
    removed, under its sections' folder names.
    """
    rel = md.relative_to(CONTENT)
    if rel.name == "_index.md":
        return None
    fm = front_matter(md)
    if fm.get("draft"):
        return None
    if fm.get("path"):
        return "/" + fm["path"].strip("/") + "/"
    stem = rel.parent.name if rel.name == "index.md" else rel.stem
    parents = rel.parent.parent.parts if rel.name == "index.md" else rel.parent.parts
    slug = fm.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}(T[\d:]+(Z|[+-][\d:]+)?)?[_-]", "", stem)
    parts = [slugify(p) for p in parents] + [slugify(slug)]
    return "/" + "/".join(parts) + "/"


class ContentLinks(html.parser.HTMLParser):
    """hrefs of <a> elements inside the element with class e-content."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0  # >0 while inside e-content
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.depth:
            if tag not in ("br", "img", "hr", "input", "meta", "link", "source", "wbr"):
                self.depth += 1
            if tag == "a" and a.get("href"):
                self.links.append(a["href"])
        elif "e-content" in (a.get("class") or "").split():
            self.depth = 1

    def handle_endtag(self, tag):
        if self.depth:
            self.depth -= 1


class EndpointFinder(html.parser.HTMLParser):
    """First <link> or <a> with rel containing "webmention"."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.href = None

    def handle_starttag(self, tag, attrs):
        if self.href is not None or tag not in ("link", "a"):
            return
        a = dict(attrs)
        if "webmention" in (a.get("rel") or "").lower().split() and a.get("href") is not None:
            self.href = a["href"]


def is_public_http(url: str) -> bool:
    p = urllib.parse.urlsplit(url)
    if p.scheme not in ("http", "https") or not p.hostname:
        return False
    if p.hostname == "localhost":
        return False
    try:
        ip = ipaddress.ip_address(p.hostname)
        return ip.is_global
    except ValueError:
        return True


def discover(target: str) -> str | None:
    req = urllib.request.Request(target, headers={"User-Agent": UA, "Accept": "text/html"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        final = r.geturl()
        for link in r.headers.get_all("Link") or []:
            for part in link.split(","):
                m = re.match(r'\s*<([^>]*)>\s*;(.*)', part)
                if m and re.search(r'rel\s*=\s*"?[^"]*\bwebmention\b', m.group(2), re.I):
                    return urllib.parse.urljoin(final, m.group(1))
        if "html" not in (r.headers.get_content_type() or ""):
            return None
        body = r.read(MAX_BYTES).decode(r.headers.get_content_charset() or "utf-8", "replace")
    f = EndpointFinder()
    f.feed(body)
    return None if f.href is None else urllib.parse.urljoin(final, f.href)


def send(endpoint: str, source: str, target: str) -> int:
    data = urllib.parse.urlencode({"source": source, "target": target}).encode()
    req = urllib.request.Request(endpoint, data=data, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.status


def main():
    cfg = config()
    base = cfg["base_url"].rstrip("/")
    own = {urllib.parse.urlsplit(base).hostname, "www." + urllib.parse.urlsplit(base).hostname}

    pages = []  # (status, path)
    for line in sys.stdin:
        bits = line.rstrip("\n").split("\t")
        if len(bits) < 2:
            continue
        status, name = bits[0][0], bits[-1]
        if status not in "AMR" or not name.startswith("content/") or not name.endswith(".md"):
            continue
        md = ROOT / name
        if not md.exists():
            continue
        path = page_path(md)
        if path:
            pages.append((status, path))

    jobs = []
    for status, path in pages:
        built = PUBLIC / path.strip("/") / "index.html"
        if not built.exists():
            print(f"skip {path}: not in the built site")
            continue
        source = base + path
        parser = ContentLinks()
        parser.feed(built.read_text(encoding="utf-8"))
        targets = []
        for href in parser.links:
            url = urllib.parse.urljoin(source, href).split("#")[0]
            if is_public_http(url) and urllib.parse.urlsplit(url).hostname not in own and url not in targets:
                targets.append(url)
        if targets:
            jobs.append((status, source, targets[:MAX_TARGETS]))
        print(f"{source}: {len(targets)} outside link(s)")

    if not jobs:
        print("No webmentions to send.")
        return
    if any(status == "M" for status, _, _ in jobs):
        print(f"An edited page may still be cached; waiting {CACHE_WAIT}s.")
        time.sleep(CACHE_WAIT)

    for _, source, targets in jobs:
        for target in targets:
            try:
                endpoint = discover(target)
                if not endpoint:
                    continue
                if not is_public_http(endpoint):
                    print(f"  {target}: endpoint {endpoint} isn't a public URL, skipped")
                    continue
                code = send(endpoint, source, target)
                print(f"  sent {source} -> {target} ({code})")
            except (urllib.error.URLError, OSError, ValueError) as e:
                print(f"  {target}: {e}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never fail the deploy
        print(f"webmention sender stopped: {e}")
