#!/usr/bin/env python3
"""Read-only validation for Puzzlday's public Markdown catalog and tracker."""
import argparse
import collections
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

SITE = "https://puzzlday.com"
CATEGORIES = ("Word Puzzles", "Trivia and General Knowledge", "Geography and Maps", "Grids and Logic")
ORIGINS = ("Submitted", "Contact", "Discovered", "Unrecorded")
STATUSES = ("Queued", "Needs information or re-test", "Not listed", "Listed")
ROW_LINK = re.compile(r"^\[\*\*(.+?)\*\*\]\(<([^>]+)>\)$")
DETAIL_LINK = re.compile(r"^\[✅ Review\]\(<([^>]+)>\)$")


def cells(line):
    if not line.startswith("|") or not line.rstrip().endswith("|"):
        return []
    return [v.strip() for v in re.split(r"(?<!\\)\|", line)[1:-1]]


def integer(value):
    return int(value.replace("*", "").replace(",", "").strip())


def norm_url(url):
    p = urllib.parse.urlsplit(url)
    if p.scheme.lower() not in {"http", "https"} or not p.hostname or p.username or p.password:
        raise ValueError("invalid public URL")
    host = p.hostname.lower().removeprefix("www.")
    if p.port and p.port not in {80, 443}:
        host += ":" + str(p.port)
    query = []
    for key, val in urllib.parse.parse_qsl(p.query, keep_blank_values=True):
        if key.lower().startswith("utm_"):
            continue
        if key.lower() in {"via", "src", "ref"} and val.lower() in {"puzzlday", "puzzlday.com"}:
            continue
        query.append((key, val))
    return urllib.parse.urlunsplit(("", host, p.path.rstrip("/"), urllib.parse.urlencode(query), p.fragment))


def parse_catalog(text):
    rows, summary, errors = [], {}, []
    group, legacy = None, False
    for line in text.splitlines():
        if line.startswith("## "):
            title = line[3:].strip()
            if title == "Legacy listings pending review":
                group, legacy = "Legacy", True
            elif title in CATEGORIES:
                group, legacy = title, False
            else:
                group, legacy = None, False
        elif line.startswith("### ") and legacy:
            group = "Legacy"
        c = cells(line)
        if len(c) == 7 and c[0].startswith("[") and not c[0].startswith("[**") and "#" in c[0]:
            for title in CATEGORIES + ("Legacy listings",):
                if title in c[0]:
                    try:
                        summary["Legacy" if title == "Legacy listings" else title] = list(map(integer, c[1:]))
                    except ValueError:
                        errors.append("Malformed summary: " + title)
                    break
        if len(c) == 7 and c[0] == "**Total**":
            try:
                summary["Total"] = list(map(integer, c[1:]))
            except ValueError:
                errors.append("Malformed catalog total")
        if line.startswith("| [**"):
            if len(c) != 7:
                errors.append("Malformed game table row")
                continue
            match = ROW_LINK.match(c[0])
            if not match or not group:
                errors.append("Game row without valid direct link or category")
                continue
            title, url = match.groups()
            try:
                key = norm_url(url)
            except ValueError:
                errors.append("Invalid game URL: " + title)
                continue
            detail = DETAIL_LINK.match(c[2])
            detail_url = detail[1] if detail else None
            if detail_url and not detail_url.startswith(SITE + "/games/"):
                errors.append("Invalid individual detail page: " + title)
            if not detail_url and c[2] != "— None":
                errors.append("Unexpected detail status: " + title)
            if c[1] not in {"✅ Listed", "⚠️ Listed", "❌ Not listed"}:
                errors.append("Unexpected site listing status: " + title)
            origin = next((label for label in ORIGINS if c[5].endswith(label)), None)
            if not origin:
                errors.append("Invalid origin: " + title)
            if not re.fullmatch(r"\d{4}-\d\d-\d\d", c[6]):
                errors.append("Invalid historical check date: " + title)
            rows.append(dict(title=title, url=url, key=key, group=group, listing=c[1],
                             detail=detail_url, origin=origin))
    duplicates = [k for k, n in collections.Counter(r["key"] for r in rows).items() if n > 1]
    if duplicates:
        errors.append(f"Duplicate normalized catalog game URLs: {len(duplicates)}")
    def totals(seq):
        return [len(seq), sum(bool(x["detail"]) for x in seq)] + [sum(x["origin"] == o for x in seq) for o in ORIGINS]
    for group in CATEGORIES + ("Legacy", "Total"):
        actual = totals(rows if group == "Total" else [r for r in rows if r["group"] == group])
        if summary.get(group) != actual:
            errors.append(f"{group}: summary counts {summary.get(group)} != actual {actual}")
    if not rows:
        errors.append("No catalog game table rows found")
    return rows, errors


def parse_tracker(text):
    counts, declared, seen, errors = collections.Counter(), {}, set(), []
    section = None
    for line in text.splitlines():
        if line.startswith("## "):
            title = line[3:].strip()
            section = title if title in STATUSES else None
        c = cells(line)
        if not c:
            continue
        if len(c) == 3 and c[0].startswith("[") and "#" in c[0]:
            for status in STATUSES:
                if status in c[0] and (status != "Listed" or "Not listed" not in c[0]):
                    try:
                        declared[status] = integer(c[1])
                    except ValueError:
                        errors.append("Malformed tracker summary: " + status)
                    break
        if c[0] == "**Public tracker total**":
            try:
                declared["Total"] = integer(c[1])
            except ValueError:
                errors.append("Malformed tracker total")
        if section and line.startswith("| **") and len(c) == 4:
            name, location = c[0], c[1]
            if not (location.startswith("\x60") and location.endswith("\x60")):
                errors.append("Expected non-promotional public location: " + name)
            key = (name.casefold(), location.casefold().rstrip("/"))
            if key in seen:
                errors.append("Duplicate tracker record: " + name)
            seen.add(key)
            counts[section] += 1
    for status in STATUSES:
        if declared.get(status) != counts[status]:
            errors.append(f"{status}: tracker summary {declared.get(status)} != {counts[status]}")
    if declared.get("Total") != sum(counts.values()):
        errors.append("Tracker total mismatch")
    # Heuristic only: editorial review is still required before sharing files.
    if re.search(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b|\bmt_[a-z0-9]{8,}\b|mailto:|(?:access_token|invite_token|api_key)=", text, re.I):
        errors.append("Potential private identifier in tracker; inspect before publishing")
    return counts, errors


class BoardParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.cards = []
        self.extra = []
        self.current = None
        self.in_extra = False
        self.parts = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "article" and "data-game-card" in a and a.get("data-game-url"):
            self.current = {"id": a.get("data-game-id"), "u": a["data-game-url"], "review": None}
            self.cards.append(self.current)
        if tag == "a" and self.current and "deck-review-link" in a.get("class", "").split():
            self.current["review"] = a.get("href")
        if tag == "script" and a.get("id") == "deck-more-data":
            self.in_extra = True
            self.parts = []
    def handle_data(self, data):
        if self.in_extra:
            self.parts.append(data)
    def handle_endtag(self, tag):
        if tag == "article":
            self.current = None
        if tag == "script" and self.in_extra:
            self.in_extra = False
            self.extra = json.loads("".join(self.parts))


def fetch_public(path):
    request = urllib.request.Request(SITE + path, headers={"User-Agent": "Puzzlday public catalog audit", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=20) as response:
        if response.status != 200 or not response.geturl().startswith(SITE + "/"):
            raise RuntimeError("unexpected public response or redirect")
        return response.read(4_000_000).decode("utf-8")


def audit_live(rows, readme):
    parser = BoardParser()
    parser.feed(fetch_public("/"))
    actual = parser.cards + parser.extra
    if not actual:
        raise RuntimeError("no full board records; page format changed")
    live = {norm_url(x["u"]): x for x in actual}
    if len(live) != len(actual):
        raise RuntimeError("duplicate live board URLs; verify source")
    root = ET.fromstring(fetch_public("/sitemap.xml"))
    sitemap = {el.text for el in root.iter() if el.tag.split("}")[-1] == "loc"}
    if not sitemap:
        raise RuntimeError("empty sitemap")
    details = {u for u in sitemap if u and u.startswith(SITE + "/games/")}
    matched, errors = set(), []
    for row in rows:
        card = live.get(row["key"])
        expected_listed = row["listing"] != "❌ Not listed"
        if bool(card) != expected_listed:
            errors.append("Live status differs: " + row["title"])
        if card:
            matched.add(row["key"])
            review = card.get("review")
            # A standalone sitemap path must correspond to the exact board game id.
            detail = urllib.parse.urljoin(SITE, review) if review else SITE + "/games/" + str(card.get("id", ""))
            actual_detail = detail if detail in details else None
            if actual_detail != row["detail"]:
                errors.append("Standalone detail status differs: " + row["title"])
        elif row["detail"] and row["detail"] not in details:
            errors.append("Former standalone detail no longer in sitemap: " + row["title"])
    declared_live = re.search(r"The site itself lists (\d[\d,]*) games", readme)
    if declared_live and integer(declared_live[1]) != len(actual):
        errors.append("Live board total differs from README coverage summary")
    declared_reviews = re.search(r"(\d[\d,]*)\s+standalone reviews", readme)
    if declared_reviews and integer(declared_reviews[1]) != len(details):
        errors.append("Live detail total differs from README coverage summary")
    # Don't expose names or links of untracked games; one may intentionally be private.
    print(f"Live board: {len(actual)}; matched catalog: {len(matched)}; untracked live records: {len(live)-len(matched)}")
    print(f"Standalone reviews in live sitemap: {len(details)}; catalog review links: {sum(bool(x['detail']) for x in rows)}")
    if len(live) > len(matched):
        print("Untracked live records are intentionally not added by this audit; reconcile separately.")
    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--live", action="store_true", help="reconcile the public homepage and sitemap; read-only")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = ap.parse_args()
    try:
        readme = (args.root / "README.md").read_text(encoding="utf-8")
        tracker = (args.root / "SUBMISSIONS.md").read_text(encoding="utf-8")
        rows, errors = parse_catalog(readme)
        counts, second = parse_tracker(tracker)
        errors.extend(second)
        print(f"Catalog: {len(rows)} rows, {sum(bool(x['detail']) for x in rows)} detail links")
        print("Tracker:", ", ".join(f"{label}={counts[label]}" for label in STATUSES), f"total={sum(counts.values())}")
        if args.live:
            errors.extend(audit_live(rows, readme))
        else:
            print("Offline mode: no public network requests.")
    except Exception as exc:
        print(f"BLOCKED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("REVIEW REQUIRED:")
        for error in errors:
            print(" - " + error)
        return 1
    print("PASS: checked catalog and tracker consistency. No writes performed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
