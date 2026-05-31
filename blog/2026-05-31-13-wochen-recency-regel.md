---
title: "Die 13-Wochen-Regel — warum Recency 2026 wichtiger ist als jedes Schema-Markup"
date: 2026-05-31
author: Lembke & Tegtmeier GbR
category: methodology
tags: [recency, content-freshness, geo, llm-citations, refresh-strategy]
related_parameters: [date-stamping]
sources:
  - url: https://salespeak.ai/aeo-news/content-freshness-ai-search
    title: "Content Freshness and AI Search — Salespeak / Amsive Research"
    publisher: Salespeak / Amsive
    date: 2026-04
  - url: https://rank-and-convert.ghost.io/the-13-week-rule-how-content-freshness-drives-ai-search-citations/
    title: "The 13-Week Rule — How Content Freshness Drives AI Search Citations"
    publisher: Rank & Convert
    date: 2026-05
  - url: https://seo.ai/blog/generative-engine-optimization-geo
    title: "Generative Engine Optimization Study — Princeton/Georgia Tech/Allen Institute"
    publisher: KDD Conference 2024
    date: 2024-08
  - url: https://www.demandlocal.com/blog/content-freshness-ai-rankings/
    title: "Content Freshness AI Rankings — 2026 Agency Brief"
    publisher: Demand Local
    date: 2026-02
  - url: https://www.stackmatix.com/blog/ai-search-market-share-2026
    title: "Perplexity AI Optimization Strategy — Citation Guide"
    publisher: Stackmatix
    date: 2026-03
  - url: https://ilembke.net/recency-13-wochen/
    title: "Die 13-Wochen-Regel (Vertiefung mit 5-Schritte-Plan)"
    publisher: iLembke
    date: 2026-05-18
  - url: https://ahrefs.com/blog/schema-ai-citations/
    title: "We Tracked 1.885 Pages Adding Schema — Citation Impact Study"
    publisher: Ahrefs
    date: 2026-02
---

# Die 13-Wochen-Regel — warum Recency 2026 wichtiger ist als jedes Schema-Markup

Die GEO-Branche hat einen neuen Stresstest. Drei voneinander unabhängige Forschungs-Cluster haben dieselbe Zahl gemessen: **50 % aller URLs, die in AI-Antworten zitiert werden, sind jünger als 13 Wochen.** Das verschiebt die strategische Balance — und macht die meisten klassischen GEO-Audits unvollständig.

## TL;DR

Recency ist 2026 kein Optimierungs-Bonus, sondern ein struktureller Filter mit drei Schichten: Trainings-Cutoff der LLMs, Live-Index-Retrieval, Freshness-Gewichtung der Such-Engine selbst. Wer Money-Seiten älter als 90 Tage unverändert lässt, fällt aus dem AI-Antwortset. Das blanke Bumpen von `dateModified` reicht nicht und kann sogar schaden. Pflicht: 20–30 % Body-Text wirklich ändern, dann Timestamp setzen.

## Was die Daten sagen

| Studie | Stichprobe | Kernzahl |
|---|---|---|
| Lily Ray / Amsive Research (2026) | tausende LLM-Antworten | **50 %** der zitierten URLs **< 13 Wochen** alt |
| Princeton / Georgia Tech / Allen Institute (KDD 2024, fortgeschrieben) | erste peer-reviewte GEO-Studie | AI-zitierter Content **25,7 % frischer** als Top-10-Google |
| Demand Local Agency Brief (2026) | Citation-Tracking-Sample | Pages mit Update < 30 Tagen erhalten **3,2× mehr** AI-Citations |

Drei Methodiken, drei Daten-Sets, dieselbe Richtung. Das ist keine Korrelation, das ist Architektur.

## Warum die Filterung so hart ist

LLMs haben dreifache Recency-Gewichtung gebaut, ob sie wollen oder nicht:

1. **Trainings-Cutoff.** Jedes Modell hat einen Stichtag. Alles danach kennt es nicht.
2. **Live-Index-Pull.** Antworten ziehen ihre Quellen in Echtzeit aus einer Such-Engine.
3. **Suchmaschinen-Bias.** Google, Bing & Co. gewichten Freshness selbst — und das LLM erbt diesen Bias.

Drei voneinander unabhängige Schichten filtern in dieselbe Richtung. Wenn ein System so gebaut ist, ändert sich auch das Spiel nicht durch eine clevere Mikro-Optimierung.

## Plattform-Unterschiede

Die drei großen Surfaces gewichten unterschiedlich hart:

- **Perplexity** — härtester Filter. 50 % der Zitate < 13 Wochen, 50 % sogar aus 2025/2026. Wer hier sichtbar bleibt, ist es überall.
- **ChatGPT** — hybrid. **76,4 %** der Top-Cited Pages haben ein Update in den letzten 30 Tagen. Trotzdem sind 29 % der Zitate älter als 2022 (Trainings-Bias auf Long-Tail-Themen).
- **Google AI Overviews** — Pages mit Update < 30 Tagen werden **3,2× häufiger** zitiert. Mit Gemini 3 als neuer Default seit Mai 2026 verschärft sich das Signal noch.

Logische Konsequenz: optimiere für den härtesten Filter (Perplexity). Wer dort durchkommt, kommt überall durch.

## Der häufigste Fehler

Schema-Markup `dateModified` aktualisieren, ohne den Body zu ändern. Ahrefs hat 1.885 Pages getrackt, die genau das gemacht haben — **kaum messbarer Citation-Uplift**. Schlimmer: LLMs vergleichen Schema-Datum mit tatsächlicher Content-Veränderung. Wenn das Schema „frisch" sagt und der Body identisch ist mit dem Vorjahr, wertet das System die Page wegen Fake-Freshness-Signal **ab**.

Echter Refresh bedeutet:
- mindestens 20–30 % Body-Text geändert,
- Zahlen aktualisiert,
- Beispiele ausgetauscht,
- mindestens eine eigene neue Aussage / Datenpunkt,
- Quellen re-checked.
- Dann erst `dateModified` setzen — auf das echte Update-Datum.

## Refresh-Kadenz, die funktioniert

| Page-Typ | Kadenz |
|---|---|
| High-Priority-Hubs (Service-Seiten, Pillar-Pages) | alle **90 Tage** |
| News- und Trend-Posts | alle **30 Tage** |
| Evergreen-Guides | alle **6 Monate** |
| Archiv-Inhalte | jährlicher Audit (refreshen, redirecten oder ehrlich löschen) |

90 Tage ist exakt das Doppelte des 13-Wochen-Cutoffs. Damit liegst du sicher im frischen Citation-Set.

## Was Kisemo daraus macht

Im Parameter-Set ist `date-stamping` ein etablierter Audit-Hook. Wir prüfen **strukturell** (Schema vorhanden, ISO-konform) und werden im Q3 2026 zusätzlich auf **Substanz-Refresh** prüfen — also vergleichen, ob sich der Body-Text seit dem letzten `dateModified`-Bump auch wirklich verändert hat. Die Hypothese: Pages mit Substanz-Drift werden im Citation-Set überproportional rausfallen.

## Vertiefung

Wer den vollständigen 5-Schritte-Refresh-Plan, mehr Studien-Details und konkrete Implementierungs-Tipps will, liest bei **iLembke** weiter:
**[Die 13-Wochen-Regel — Vertiefungs-Artikel von Ingo Lembke](https://ilembke.net/recency-13-wochen/)** (12 Min Lesezeit).

— Lembke & Tegtmeier GbR
