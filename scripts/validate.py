#!/usr/bin/env python3
"""
kisemo-content Validator
- Pruefte Parameter-JSONs gegen das Schema (Light-Validation, ohne externe Deps)
- Pruefte Score-Contribution-Summe = 100
- Pruefte score_history-Konsistenz
- Pruefte News-Filename-Konvention
- Pruefte Blog-Frontmatter

Lokal:   python3 scripts/validate.py
GH-CI:   wird vom Workflow aufgerufen
"""
import json
import glob
import os
import re
import sys

OK = "[ok]"
ERR = "[!!]"

errors: list[str] = []
warnings: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)
    print(f"  {ERR} {msg}")


def warn(msg: str) -> None:
    warnings.append(msg)
    print(f"  -- {msg}")


# ── 1. Parameter-Schema-Light-Check ────────────────────────────────
print("== Parameter ==")

REQUIRED_PARAM_KEYS = [
    "id", "category", "name", "status", "effectiveness",
    "description", "sources", "audit",
    "score_contribution", "action_for_client",
    "last_updated", "version", "score_history",
]
VALID_CATEGORIES = {"crawler", "markup", "content", "authority", "citation", "adversarial"}
VALID_STATUS = {"etabliert", "experimentell", "spekulativ", "archiviert"}
VALID_EFFECTIVENESS = {"very_high", "high", "medium", "low", "unmeasured"}
VALID_AUDIT_TYPES = {
    "http_check", "robots_txt", "json_ld", "meta_tag", "regex_match",
    "dom_selector", "wikidata_lookup", "knowledge_graph",
    "external_api", "manual_only",
}

score_sum = 0
live_count = 0
params_seen: set[str] = set()

for f in sorted(glob.glob("parameters/*.json")):
    try:
        with open(f, encoding="utf-8") as fp:
            d = json.load(fp)
    except json.JSONDecodeError as e:
        fail(f"{f}: JSON parse error: {e}")
        continue

    pid = d.get("id", "<missing>")
    if pid in params_seen:
        fail(f"{f}: doppelte id '{pid}'")
    params_seen.add(pid)

    # Required keys
    for k in REQUIRED_PARAM_KEYS:
        if k not in d:
            fail(f"{f}: required key '{k}' fehlt")

    # Filename = id
    expected_name = f"parameters/{pid}.json"
    if f != expected_name:
        fail(f"{f}: filename muss '{expected_name}' sein (entspricht id)")

    # Enum-Checks
    if d.get("category") not in VALID_CATEGORIES:
        fail(f"{f}: category '{d.get('category')}' ungueltig")
    if d.get("status") not in VALID_STATUS:
        fail(f"{f}: status '{d.get('status')}' ungueltig")
    if d.get("effectiveness") not in VALID_EFFECTIVENESS:
        fail(f"{f}: effectiveness '{d.get('effectiveness')}' ungueltig")

    # Audit
    audit = d.get("audit") or {}
    atype = audit.get("type")
    if atype not in VALID_AUDIT_TYPES:
        fail(f"{f}: audit.type '{atype}' ungueltig")

    # Sources >= 3
    sources = d.get("sources") or []
    if len(sources) < 3:
        fail(f"{f}: weniger als 3 Quellen ({len(sources)})")

    # Score-Contribution
    sc = d.get("score_contribution")
    if not isinstance(sc, int) or sc < 0 or sc > 30:
        fail(f"{f}: score_contribution muss Int 0-30 sein, ist {sc!r}")

    # last_updated Format
    lu = d.get("last_updated", "")
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", lu):
        fail(f"{f}: last_updated '{lu}' nicht YYYY-MM-DD")

    # archived?
    if d.get("archived"):
        continue
    if isinstance(sc, int):
        score_sum += sc
        live_count += 1

    # score_history
    hist = d.get("score_history") or []
    if not hist:
        fail(f"{f}: score_history leer")
    else:
        months = [e.get("month", "") for e in hist]
        if len(months) != len(set(months)):
            fail(f"{f}: doppelte Monats-Eintraege in score_history")
        if months != sorted(months):
            fail(f"{f}: score_history nicht chronologisch sortiert")
        last = hist[-1]
        if last.get("score_contribution") != sc:
            fail(
                f"{f}: aktuelles score_contribution={sc} "
                f"!= letzter history-Eintrag {last.get('score_contribution')} "
                f"(month={last.get('month')})"
            )
        for e in hist:
            if not re.match(r"^\d{4}-\d{2}$", e.get("month", "")):
                fail(f"{f}: history month '{e.get('month')}' nicht YYYY-MM")
            if e.get("status") not in VALID_STATUS:
                fail(f"{f}: history status '{e.get('status')}' ungueltig")

print(f"  {OK} {live_count} live Parameter, {len(params_seen)} total")

# Score-Summe
if score_sum != 100:
    fail(f"Score-Summe = {score_sum}, muss 100 sein")
else:
    print(f"  {OK} Score-Summe = 100")


# ── 2. News-Filename-Konvention ────────────────────────────────────
print("== News ==")
news_count = 0
news_pattern = re.compile(r"^news/\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.json$")
for f in glob.glob("news/*.json"):
    if not news_pattern.match(f):
        fail(f"{f}: muss 'news/YYYY-MM-DD-<slug>.json' sein")
    else:
        try:
            with open(f, encoding="utf-8") as fp:
                json.load(fp)
        except json.JSONDecodeError as e:
            fail(f"{f}: JSON parse error: {e}")
        news_count += 1
print(f"  {OK} {news_count} news files")


# ── 3. Blog-Frontmatter ───────────────────────────────────────────
print("== Blog ==")
blog_count = 0
blog_pattern = re.compile(r"^blog/\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$")
for f in glob.glob("blog/*.md"):
    if not blog_pattern.match(f):
        fail(f"{f}: muss 'blog/YYYY-MM-DD-<slug>.md' sein")
    with open(f, encoding="utf-8") as fp:
        first = fp.readline().strip()
    if first != "---":
        fail(f"{f}: fehlt Frontmatter (--- in erster Zeile)")
    blog_count += 1
print(f"  {OK} {blog_count} blog posts")


# ── 4. trends/current.json ────────────────────────────────────────
print("== Trends ==")
trends_path = "trends/current.json"
if os.path.exists(trends_path):
    try:
        with open(trends_path, encoding="utf-8") as fp:
            t = json.load(fp)
        n = len(t.get("trends") or [])
        print(f"  {OK} {n} trends in current.json")
    except json.JSONDecodeError as e:
        fail(f"{trends_path}: JSON parse error: {e}")
else:
    warn("trends/current.json fehlt")


# ── 5. meta.json ──────────────────────────────────────────────────
print("== Meta ==")
if os.path.exists("meta.json"):
    try:
        with open("meta.json", encoding="utf-8") as fp:
            m = json.load(fp)
        print(f"  {OK} meta.json valide (version {m.get('version', '?')})")
    except json.JSONDecodeError as e:
        fail(f"meta.json: JSON parse error: {e}")
else:
    fail("meta.json fehlt")


# ── Summary ───────────────────────────────────────────────────────
print()
if errors:
    print(f"FEHLER: {len(errors)}")
    if warnings:
        print(f"WARNUNGEN: {len(warnings)}")
    sys.exit(1)
print(f"FERTIG. {len(warnings)} Warnungen, 0 Fehler.")
sys.exit(0)
