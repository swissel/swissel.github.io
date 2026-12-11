"""
INSPIRE-HEP plugin (added for the Wissel Lab site).

Receives one entry from _data/inspire.yaml, e.g.

    - author: Stephanie.A.Wissel.1
      preprint-months: 18

and returns that author's refereed journal articles (conference proceedings,
theses and notes are skipped) plus recent arXiv-only preprints, with title,
authors, journal reference and date already filled in, so Manubot does not
need to look them up.

A paper is tagged "group-led" when its first author is a current member
(_members/*.md, using `name` and `aliases`) or an alum (_data/alumni.yaml,
using `name` and `inspire`).
"""

import json
import re
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import yaml
from util import *

API = "https://inspirehep.net/api/literature"
FIELDS = ",".join(
    [
        "titles",
        "authors.full_name",
        "author_count",
        "collaborations",
        "publication_info",
        "imprints",
        "dois",
        "arxiv_eprints",
        "document_type",
        "refereed",
        "earliest_date",
    ]
)
MAX_LISTED_AUTHORS = 8
COLLAB_AUTHOR_THRESHOLD = 15
COLLAB_NAMES = {"PBR Team": "PBR", "VERTIAS": "VERITAS"}


def name_key(name):
    """'Wissel, Stephanie A.' or 'Stephanie A. Wissel' -> 'wissel s'"""
    name = name.strip()
    if "," in name:
        last, first = [s.strip() for s in name.split(",", 1)]
    else:
        parts = name.split()
        if len(parts) < 2:
            return name.lower()
        last, first = parts[-1], parts[0]
    return f"{last.lower()} {first[:1].lower()}"


def group_keys():
    """name keys for current members and alumni"""
    keys = set()
    for file in Path("_members").glob("*.md"):
        text = file.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---", text, re.S)
        if not match:
            continue
        data = yaml.safe_load(match.group(1)) or {}
        for name in [data.get("name", "")] + (data.get("aliases") or []):
            if name and (" " in str(name).strip() or "," in str(name)):
                keys.add(name_key(str(name)))
    alumni = Path("_data/alumni.yaml")
    if alumni.exists():
        for person in yaml.safe_load(alumni.read_text(encoding="utf-8")) or []:
            for name in [person.get("name", ""), person.get("inspire", "")]:
                if name:
                    keys.add(name_key(name))
    return keys


def initials(full_name):
    """'Wissel, Stephanie A.' -> 'S. A. Wissel'"""
    if "," not in full_name:
        return full_name.strip()
    last, first = [s.strip() for s in full_name.split(",", 1)]
    suffix = ""
    match = re.search(r",?\s*\b(Jr|Sr|II|III|IV)\.?$", first)
    if match:
        suffix = " " + match.group(1) + ("." if match.group(1) in ("Jr", "Sr") else "")
        first = first[: match.start()]
    parts = [p for p in re.split(r"[\s.,\-]+", first) if p]
    name = " ".join(p[0] + "." for p in parts) + " " + last if parts else last
    return name + suffix


def format_authors(names, count, collab):
    if collab and count > COLLAB_AUTHOR_THRESHOLD:
        return [f"{collab} Collaboration"]
    if count > MAX_LISTED_AUTHORS:
        short = [initials(a) for a in names[:3]] + ["et al."]
        return short + [f"({collab} Collaboration)"] if collab else short
    return [initials(a) for a in names]


def format_journal(info):
    title = re.sub(r"\.(?=\S)", ". ", info.get("journal_title", ""))
    volume = info.get("journal_volume", "")
    page = info.get("artid") or info.get("page_start") or ""
    ref = f"{title} {volume}".strip()
    return f"{ref}, {page}" if page else ref


def full_date(value, issue=""):
    """pad partial dates ('2026', '2026-09') to YYYY-MM-DD for sorting"""
    parts = str(value).split("-")
    if not parts[0].isdigit():
        return ""
    if len(parts) == 1:
        month = issue if str(issue).isdigit() and 1 <= int(issue) <= 12 else "1"
        parts.append(str(month))
    if len(parts) == 2:
        parts.append("1")
    year, month, day = (int(p) for p in parts[:3])
    return f"{year:04d}-{month:02d}-{day:02d}"


def main(entry):
    author = get_safe(entry, "author", "")
    if not author:
        raise Exception('No "author" key')
    months = int(get_safe(entry, "preprint-months", 18))
    cutoff = (date.today() - timedelta(days=30 * months)).isoformat()

    @log_cache
    @cache.memoize(name=__file__, expire=1 * (60 * 60 * 24))
    def query(author):
        records, page = [], 1
        while True:
            params = urlencode(
                {
                    "q": f"a {author}",
                    "size": 250,
                    "page": page,
                    "sort": "mostrecent",
                    "fields": FIELDS,
                }
            )
            request = Request(f"{API}?{params}", headers={"Accept": "application/json"})
            hits = json.loads(urlopen(request, timeout=60).read())["hits"]
            records += [hit["metadata"] for hit in hits["hits"]]
            if len(records) >= hits["total"] or not hits["hits"]:
                return records
            page += 1

    keys = group_keys()
    sources = []
    for record in query(author):
        types = get_safe(record, "document_type", [])
        if not any("article" in t for t in types):
            continue
        title = get_safe(record, "titles.0.title", "").strip()
        if re.search(r"ICRC|Snowmass 2021|Report of the Topical Group", title):
            continue

        names = [a["full_name"] for a in get_safe(record, "authors", [])]
        count = get_safe(record, "author_count", 0) or len(names)
        collab = get_safe(record, "collaborations.0.value", "").strip()
        collab = COLLAB_NAMES.get(collab, collab)
        info = next(
            (p for p in get_safe(record, "publication_info", []) if p.get("journal_title")),
            {},
        )
        arxiv = get_safe(record, "arxiv_eprints.0.value", "")
        dois = [
            d["value"]
            for d in get_safe(record, "dois", [])
            if not d["value"].startswith("10.48550")
        ]
        earliest = get_safe(record, "earliest_date", "")
        published_date = full_date(
            get_safe(record, "imprints.0.date", "") or str(info.get("year", "")) or earliest,
            info.get("journal_issue", ""),
        )

        if get_safe(record, "refereed", False) and info:
            kind, when = "paper", published_date
        elif not info and arxiv and earliest >= cutoff:
            kind, when = "preprint", earliest
        else:
            continue

        tags = [collab] if collab else []
        if names and name_key(names[0]) in keys:
            tags.append("group-led")

        _id = f"doi:{dois[0]}" if dois else f"arxiv:{arxiv}"
        source = {
            "id": _id,
            "type": kind,
            "title": title,
            "authors": format_authors(names, count, collab),
            "publisher": format_journal(info) if kind == "paper" else "arXiv preprint",
            "date": when,
            "link": f"https://doi.org/{dois[0]}" if dois else f"https://arxiv.org/abs/{arxiv}",
            "tags": tags,
        }
        if arxiv:
            source["buttons"] = [
                {"type": "preprint", "text": f"arXiv:{arxiv}", "link": f"https://arxiv.org/abs/{arxiv}"}
            ]
        sources.append(source)

    return sources
