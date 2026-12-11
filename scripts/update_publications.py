#!/usr/bin/env python3
"""Rebuild _data/publications.yml from INSPIRE-HEP.

Run from the repository root:

    pip install pyyaml requests
    python scripts/update_publications.py

A GitHub Action (.github/workflows/update-publications.yml) also runs this
every Monday and commits the result, so normally you never need to run it.

What it does
------------
* Pulls every record on Stephanie Wissel's INSPIRE profile.
* Keeps refereed journal articles. Drops conference proceedings, theses, notes.
* Keeps recent arXiv-only articles (last PREPRINT_MONTHS months) as "preprints".
* Adds anything listed under `extra:` in _data/publications_manual.yml
  (papers that are on ORCID but not yet claimed on INSPIRE).
* Marks a paper as group-led when its first author is in _data/people.yml
  (PI, current members, or alumni), or when its arXiv number is listed under
  `group_led:` in _data/publications_manual.yml.
"""

from __future__ import annotations

import datetime as dt
import pathlib
import re
import sys

import requests
import yaml

INSPIRE_AUTHOR = "Stephanie.A.Wissel.1"
PREPRINT_MONTHS = 18
MAX_LISTED_AUTHORS = 8  # longer author lists are shortened to "A, B, C, et al."
COLLAB_AUTHOR_THRESHOLD = 15  # above this, show "<Collaboration> Collaboration"

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "_data"
API = "https://inspirehep.net/api/literature"
FIELDS = ",".join([
    "titles", "authors.full_name", "author_count", "collaborations",
    "publication_info", "dois", "arxiv_eprints", "document_type",
    "refereed", "earliest_date", "control_number",
])

# Collaboration names as INSPIRE spells them -> how we want them shown.
COLLAB_NAMES = {"PBR Team": "PBR", "VERTIAS": "VERITAS"}


def load_yaml(path: pathlib.Path):
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def fetch_inspire() -> list[dict]:
    records, page = [], 1
    while True:
        r = requests.get(API, params={
            "q": f"a {INSPIRE_AUTHOR}", "size": 250, "page": page,
            "sort": "mostrecent", "fields": FIELDS,
        }, timeout=60)
        r.raise_for_status()
        hits = r.json()["hits"]
        records += [h["metadata"] for h in hits["hits"]]
        if len(records) >= hits["total"] or not hits["hits"]:
            return records
        page += 1


def initials(full_name: str) -> str:
    """'Wissel, Stephanie A.' -> 'S. A. Wissel'."""
    if "," not in full_name:
        return full_name.strip()
    last, first = [s.strip() for s in full_name.split(",", 1)]
    parts = [p for p in re.split(r"[\s.\-]+", first) if p]
    if not parts:
        return last
    return " ".join(p[0] + "." for p in parts) + " " + last


def name_key(full_name: str) -> str:
    """'Wissel, Stephanie A.' -> 'wissel s' (last name + first initial)."""
    if "," not in full_name:
        return full_name.strip().lower()
    last, first = [s.strip() for s in full_name.split(",", 1)]
    return f"{last.lower()} {first[:1].lower()}"


def format_authors(names: list[str], n: int, collab: str) -> str:
    if collab and n > COLLAB_AUTHOR_THRESHOLD:
        return f"{collab} Collaboration"
    if n > MAX_LISTED_AUTHORS:
        short = ", ".join(initials(a) for a in names[:3]) + ", et al."
        return f"{short} ({collab} Collaboration)" if collab else short
    return ", ".join(initials(a) for a in names)


def format_journal(pi: dict) -> str:
    title = pi.get("journal_title", "")
    title = re.sub(r"\.(?=\S)", ". ", title)  # "Phys.Rev.D" -> "Phys. Rev. D"
    vol = pi.get("journal_volume", "")
    page = pi.get("artid") or pi.get("page_start") or ""
    out = f"{title} {vol}".strip()
    return f"{out}, {page}" if page else out


def group_keys(people: dict) -> set[str]:
    entries = [people.get("pi") or {}]
    for block in people.get("current") or []:
        entries += block.get("members") or []
    entries += people.get("alumni") or []
    return {name_key(e["inspire_name"]) for e in entries if e and e.get("inspire_name")}


def convert(rec: dict, keys: set[str], overrides: dict) -> tuple[str, dict] | None:
    types = rec.get("document_type") or []
    if not any("article" in t for t in types):
        return None  # conference papers, theses, notes, proceedings
    title = (rec.get("titles") or [{}])[0].get("title", "").strip()
    if re.search(r"ICRC|Snowmass 2021\)?$|Report of the Topical Group", title):
        return None
    names = [a["full_name"] for a in rec.get("authors") or []]
    n = rec.get("author_count") or len(names)
    collab = ", ".join(c["value"] for c in rec.get("collaborations") or [])
    collab = COLLAB_NAMES.get(collab.split(",")[0].strip(), collab.split(",")[0].strip())
    pi = next((p for p in rec.get("publication_info") or [] if p.get("journal_title")), {})
    arxiv = ((rec.get("arxiv_eprints") or [{}])[0]).get("value", "")
    dois = [d["value"] for d in rec.get("dois") or [] if not d["value"].startswith("10.48550")]
    date = rec.get("earliest_date", "")
    entry = {
        "year": int(pi.get("year") or date[:4] or 0),
        "title": title,
        "authors": format_authors(names, n, collab),
        "journal": format_journal(pi),
        "doi": dois[0] if dois else "",
        "arxiv": arxiv,
        "experiment": collab,
        "group_led": bool(names) and name_key(names[0]) in keys,
    }
    if arxiv in overrides:  # manual fixes, e.g. journal info INSPIRE is missing
        entry.update(overrides[arxiv])
        if entry.get("journal"):
            return "published", entry
    if rec.get("refereed") and pi:
        return "published", entry
    cutoff = (dt.date.today() - dt.timedelta(days=30 * PREPRINT_MONTHS)).isoformat()
    if not pi and arxiv and date >= cutoff:
        entry["date"] = date
        return "preprints", entry
    return None


def main() -> int:
    people = load_yaml(DATA / "people.yml")
    manual = load_yaml(DATA / "publications_manual.yml")
    keys = group_keys(people)
    exclude = {str(x).lower() for x in manual.get("exclude") or []}
    forced = {str(x) for x in manual.get("group_led") or []}
    overrides = {str(k): v for k, v in (manual.get("overrides") or {}).items()}

    out = {"published": [], "preprints": []}
    seen = set()
    for rec in fetch_inspire():
        res = convert(rec, keys, overrides)
        if not res:
            continue
        kind, e = res
        ids = {e["arxiv"].lower(), e["doi"].lower()} - {""}
        if ids & exclude or ids & seen:
            continue
        seen |= ids
        e["group_led"] = e["group_led"] or e["arxiv"] in forced
        out[kind].append(e)

    for e in manual.get("extra") or []:
        ids = {str(e.get("arxiv", "")).lower(), str(e.get("doi", "")).lower()} - {""}
        if ids & seen:
            continue  # it has since appeared on INSPIRE
        e = dict(e)
        e.setdefault("experiment", "")
        e["group_led"] = bool(e.get("group_led")) or str(e.get("arxiv", "")) in forced
        out["published"].append(e)

    out["published"].sort(key=lambda e: (-e["year"], e["title"].lower()))
    out["preprints"].sort(key=lambda e: e.get("date", ""), reverse=True)

    header = (
        "# GENERATED FILE - do not edit by hand.\n"
        "# Rebuilt from INSPIRE-HEP by scripts/update_publications.py\n"
        "# (runs automatically every week). To add, hide, or flag a paper,\n"
        "# edit _data/publications_manual.yml instead.\n"
        f"# Last updated: {dt.date.today().isoformat()}\n\n"
    )
    text = yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=1000)
    (DATA / "publications.yml").write_text(header + text, encoding="utf-8")
    print(f"{len(out['published'])} published, {len(out['preprints'])} preprints")
    return 0


if __name__ == "__main__":
    sys.exit(main())
