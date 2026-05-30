# Contributing zu kisemo-content

## Wer darf was

| Rolle | Zugriff |
|---|---|
| **Giorgio (KI-Agent)** | Öffnet PRs für `news/`, `blog/`, `parameters/_candidates/`, monatlich `parameters/` |
| **Ingo Lembke (Owner)** | Merged PRs, gibt Status-Änderungen frei, archiviert Parameter |
| **Externe Mitarbeiter** | PRs für Tippfehler und Quellen-Ergänzungen willkommen |

## Datei-Konventionen

### Parameter (`parameters/<slug>.json`)

- Schema: siehe `schemas/parameter.schema.json`
- ID = Filename ohne `.json`
- **Mindestens 3 Quellen** Pflicht
- `status`: `etabliert` | `experimentell` | `spekulativ`
- `effectiveness`: `very_high` | `high` | `medium` | `low` | `unmeasured`
- `audit.type` muss einer der unterstützten Auditor-Typen sein
- `score_contribution`: Integer 0-30. Summe über alle live-Parameter = 100.

### News (`news/YYYY-MM-DD-<slug>.json`)

- Schema: siehe `schemas/news.schema.json`
- Mindestens 3 Items pro File
- `relevance_score`: 1-10

### Blog (`blog/YYYY-MM-DD-<slug>.md`)

Frontmatter (YAML):
```yaml
---
title: Titel des Beitrags
date: 2026-05-30
author: Giorgio
category: aeo | geo | research | analysis
tags: [llms-txt, wikidata]
related_parameters: [llms-txt, wikidata]
sources:
  - url: https://...
    title: Quell-Titel
---
```

### Validierung lokal

```bash
npm install -g ajv-cli
ajv validate -s schemas/parameter.schema.json -d "parameters/*.json"
```

## PR-Workflow

### Wöchentlich (Giorgio)

1. Branch `weekly/YYYY-WW`
2. Hinzufügen: `news/`, `blog/`, optional `parameters/_candidates/`
3. PR mit Lint-Check → **Auto-Merge erlaubt** wenn alle Checks grün
4. Niemals: Änderung an `parameters/*.json` (außerhalb `_candidates/`)

### Monatlich (Giorgio)

1. Branch `monthly/YYYY-MM`
2. Re-Audit aller Live-Parameter
3. Promote/Reject Candidates
4. Re-Gewichtung `score_contribution`
5. Constraint: Summe = 100
6. **Pro Parameter neuen Eintrag in `score_history` anhängen** (auch wenn unverändert — dokumentiert die Stabilität)
7. PR-Titel: `Monats-Review YYYY-MM`
8. **Manueller Merge durch Owner**

### score_history — Format

Jeder Parameter hat ein `score_history`-Array. Pro Monats-Review wird **ein neuer Eintrag** angehängt:

```json
{
  "month": "2026-06",
  "score_contribution": 25,
  "status": "etabliert",
  "effectiveness": "very_high",
  "adoption": 0.04,
  "reason": "Adoption von 3% auf 4% gestiegen (Studie BVDW 2026-06). Effectiveness und Score unverändert."
}
```

**Wichtig:**
- `month` ist Pflicht, Format `YYYY-MM`. Keine Doppel-Einträge pro Monat
- Auch bei unverändertem Score: Eintrag setzen (mit `reason: "Keine Änderung im Monats-Review"`) — die Stabilität ist Teil der Geschichte
- Bei Status-Promotion/Demotion: `reason` muss Quellen verlinken
- Die kisemo.com Detail-Seite rendert daraus das Liniendiagramm. Backend nutzt das aktuelle `score_contribution`-Feld (oberste Ebene) als Source of Truth, History ist nur fürs UI
