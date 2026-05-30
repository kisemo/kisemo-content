---
title: "Kisemo Content geht live — 12 Parameter, transparent verifiziert"
date: 2026-05-30
author: Lembke & Tegtmeier GbR
category: meta
tags: [launch, geo, parameter, methodologie]
related_parameters: []
sources:
  - url: https://420sge.com
    title: 420SGE — The GEO Observatory (Vorgänger)
  - url: https://kisemo.com
    title: Kisemo (neue Marken-Heimat)
---

# Kisemo Content geht live — 12 Parameter, transparent verifiziert

Mit diesem Beitrag startet **kisemo.com/blog** als zentrale Wissens- und Beobachtungsstelle für Generative Engine Optimization (GEO). Was vorher als Observatory unter `420sge.com` separat lief, ist ab heute Teil der Marke Kisemo — eines Angebots der **Lembke & Tegtmeier GbR**.

## Warum die Zusammenführung

Bisher war `420sge.com` ein eigenständiges Observatory und `kisemo.com` "nur" das SaaS-Tool für GEO-Monitoring. Diese Trennung war historisch gewachsen, hat aber zwei Probleme produziert:

1. **Doppelte Pflege** — Parameter mussten in zwei Welten gespiegelt werden
2. **Verschenkte Authority** — die Wissensbasis stärkte die Tool-Brand nicht, sondern eine separate Domain

Mit dem Umzug aller Inhalte nach `kisemo.com/knowledge` profitiert das Tool direkt von der inhaltlichen Autorität — und der Audit-Engine im Monitor stehen alle Parameter automatisch zur Verfügung.

## Was hier liegt

| Bereich | Inhalt |
|---|---|
| `/knowledge` | 12 GEO-Parameter mit je mindestens drei Quellen |
| `/blog` | Wöchentliche Beobachtungen, monatliche Recaps |
| `/trends` | Was bewegt sich gerade — aktualisiert mit jedem Monatsreview |

## Die ersten 12 Parameter (v1.0)

Migriert aus dem 420SGE-Bestand, jeder mit Audit-Hook für den Kisemo-Monitor und Score-Beitrag:

| # | Parameter | Kategorie | Status | Score |
|---|---|---|---|---|
| 1 | Bot-Allow | Crawler | etabliert | 10 |
| 2 | llms.txt | Crawler | experimentell | 2 |
| 3 | Article-Schema | Markup | etabliert | 8 |
| 4 | FAQ-Schema | Markup | experimentell | 4 |
| 5 | Date-Stamping | Markup | etabliert | 7 |
| 6 | TL;DR-Block | Content | experimentell | 2 |
| 7 | Q&A-Struktur | Content | etabliert | 7 |
| 8 | Author-Entity | Authority | etabliert | 8 |
| 9 | Wikidata-Eintrag | Authority | etabliert | 25 |
| 10 | Knowledge-Graph | Authority | etabliert | 20 |
| 11 | Citation-Hooks | Citation | experimentell | 7 |
| 12 | Prompt-Injection | Adversarial | spekulativ | 0 |

**Summe Score-Beiträge: 100.** Der Kisemo-Score ist damit auf 0–100 normalisiert.

## Rhythmus ab jetzt

- **Wöchentlich** (Sonntag/Montag): 1 Beitrag mit aktuellen Beobachtungen, Quellen-Hinweisen, ggf. Vorschlägen für neue Parameter
- **Monatlich** (1. des Monats): vollständiges Review aller Parameter, Re-Gewichtung der Score-Beiträge, Promote/Reject neuer Kandidaten

Konkrete Daten und Begründung dazu findest du in der `CONTRIBUTING.md` im [kisemo-content Repo](https://github.com/kisemo/kisemo-content).

## Was als nächstes folgt

- Vollständige Audit-Engine im Monitor (Phase G2–G4 unseres Konzepts)
- GEO-Score pro Kunden-Site, gamifiziert (Phase G5)
- Wettbewerber-Reverse-Audit als Atlas-Feature (Phase G10)
- Custom Multi-LLM Pulse für Pre-Sales-Checks (Phase G11)

Alle Inhalte hier — Parameter wie Beiträge — sind **öffentlich, quellenbelegt und versioniert**. Pull-Requests willkommen.
