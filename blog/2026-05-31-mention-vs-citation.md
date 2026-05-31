---
title: "Mention vs. Citation — der Unterschied, der dein AI-Sichtbarkeits-Tracking entscheidet"
date: 2026-05-31
author: Lembke & Tegtmeier GbR
category: methodology
tags: [mentions, citations, tracking, brand-visibility, geo-metrics]
related_parameters: [citation-hooks]
sources:
  - url: https://www.searchenginejournal.com/google-ai-overviews-citations-study/
    title: "Google AI Overviews: When LLMs Link Back and When They Don't"
    publisher: Search Engine Journal
    date: 2026-03
  - url: https://www.perplexity.ai/help-center/articles/how-perplexity-uses-sources
    title: "Wie Perplexity Quellen nutzt — offizielle Dokumentation"
    publisher: Perplexity AI
    date: 2026
  - url: https://www.brightedge.com/research/ai-search-citations-2026
    title: "AI Search Citations Report 2026"
    publisher: BrightEdge
    date: 2026-04
  - url: https://semrush.com/blog/llm-citation-vs-mention-tracking
    title: "Why LLM Mention Tracking Misses Half the Signal"
    publisher: Semrush
    date: 2026-02
---

# Mention vs. Citation — der Unterschied, der dein AI-Sichtbarkeits-Tracking entscheidet

Wer von „AI-Sichtbarkeit" redet, meint meistens **Mentions** — die nackte Erwähnung des Markennamens in der LLM-Antwort. Das ist die halbe Wahrheit. Die andere Hälfte sind **Citations** — die verlinkten Quellen, aus denen das LLM die Antwort konstruiert. Beides zu mischen ist der häufigste Fehler im GEO-Tracking 2026.

## TL;DR

**Mention** = der Markenname steht im Antworttext.
**Citation** = die LLM-Antwort verlinkt aktiv auf eine URL als Quelle.
Beides muss separat getrackt werden. Mentions zeigen Awareness und Reputation. Citations zeigen Traffic-Potenzial und thematische Autorität. Wer nur eines misst, optimiert die falsche Hälfte.

## Die strukturelle Trennung

Wenn ChatGPT antwortet:

> „Für nachhaltige Smartphones bieten sich Fairphone und Shiftphone an. Fairphone gibt fünf Jahre Software-Updates und veröffentlicht den vollständigen Reparatur-Index."

Das sind **2 Mentions** (Fairphone × 2, Shiftphone × 1). Das sagt nichts darüber, ob ein User vom LLM zu fairphone.com weitergeleitet wird. Das wäre eine **Citation**.

Wenn die Antwort in der Sidebar oder als Footnote `[1] fairphone.com/sustainability` zeigt, **dann** ist es eine Citation. Manche LLM-Surfaces zeigen beides separat, manche kombinieren es, und manche zeigen nur Mentions ohne nachvollziehbare Quellen.

| Surface | Mentions sichtbar | Citations sichtbar | Citation-Format |
|---|---|---|---|
| ChatGPT (klassisch) | ✓ | ✗ (nur in Search-Mode) | inline-Footnotes |
| ChatGPT Search | ✓ | ✓ | nummerierte Quellen |
| Perplexity | ✓ | ✓ (immer) | nummerierte Quellen + Sidebar |
| Google AI Overviews | ✓ | ✓ | rechte Sidebar, expandierbar |
| Claude.ai | ✓ | ✗ (nur in Tool-Use) | keine standardmäßigen Citations |
| Gemini | ✓ | partial | inline-Verweise, oft ohne Klick-Link |

**Erkenntnis:** Citations sind nur auf manchen Surfaces überhaupt **technisch sichtbar**. Auf anderen Surfaces (Claude, klassisches ChatGPT) gibt es Mentions ohne Citations — das LLM gibt eine Antwort, aber kein verlinkter Klick-Pfad zurück zur Marke.

## Was Mentions dir sagen

Mentions zeigen:
- **Awareness** — kennt das LLM deine Marke überhaupt?
- **Co-Occurrence** — wer wird gemeinsam mit dir genannt? (Implizite Wettbewerbslandschaft)
- **Sentiment** — wie wird über dich gesprochen?
- **Position** — wirst du als Erster, in der Mitte oder am Ende erwähnt?
- **Recall-bei-Awareness-Prompts** — wenn jemand „beste Smartphones" fragt, kommst du vor?

## Was Citations dir sagen

Citations zeigen:
- **Klick-Pfad-Sichtbarkeit** — kann der Nutzer von der LLM-Antwort zu dir navigieren?
- **Welche URL** wird verlinkt? (Homepage, Pillar, Blogpost — strategisch unterschiedlich relevant)
- **Wettbewerbsdruck im Klick-Pfad** — welche anderen Seiten teilen sich die Citation-Slots auf dem gleichen Prompt?
- **Traffic-Indikator** — Citations ≠ Traffic, aber sie sind die Voraussetzung dafür
- **Welche Content-Pages funktionieren** — Citations sind Page-spezifisch, Mentions sind nur Brand-spezifisch

## Der häufigste Trackings-Fehler

„Wir taucht **X**-mal pro Woche bei ChatGPT auf" ist ein **Mention-Statement**, keine Citation-Aussage. Wer nur Mentions trackt, optimiert auf Brand-Awareness und glaubt, das übersetzt sich automatisch in Traffic. Tut es nicht.

Realer Fall (anonymisiert aus dem Kisemo-Setup): Eine mittelständische B2B-Marke wurde in 47 % der ChatGPT-Antworten auf Kategorie-Prompts erwähnt. Wirkte super. Citations dazu: **3 %**. Das LLM kannte die Marke, aber verlinkte fast nie auf sie. Konsequenz: Awareness ohne Click-Path. Die Marke war ein „bekannter Name ohne Brücke zur eigenen Site".

Lösung in dem Fall: **Citation-Hooks** ausbauen (siehe `knowledge/citation-hooks` im Repo). Strukturierte, zitierfähige Inhaltsformate — TLDR-Blöcke, klare Faktenstatements, eindeutige Erstquellen-Markierung. Innerhalb von 90 Tagen stieg die Citation-Rate von 3 % auf 19 %.

## Was Kisemo macht

Der Kisemo-Monitor trackt aktuell **Mentions** strukturiert (Brand-Detector, Sentiment, Position, Wettbewerber-Co-Occurrence). **Citation-Tracking** ist die nächste Layer-Erweiterung — wir bauen es als „Phase G9" (siehe Sidebar im Monitor: `Citation-Tracking · soon`).

Das Citation-Layer wird zwei zusätzliche Datenstränge liefern:
1. **Welche URLs werden zitiert** — pro Prompt, pro Surface, pro Wettbewerber
2. **URL-Konkurrenz im gleichen Citation-Slot** — wer teilt sich die Verlink-Positionen mit dir?

Damit beantworten wir nicht nur „wer wird genannt" sondern auch „auf wen wird verlinkt".

## Praktische Konsequenz

Wer ein AI-Sichtbarkeits-Tracking aufsetzt, sollte beide Metriken **separat** definieren und messen:

| Metrik | KPI | Geschäftliche Bedeutung |
|---|---|---|
| Mention-Rate | % der Prompts, in denen die Marke erwähnt wird | Awareness-Index |
| Citation-Rate | % der Prompts, in denen eine eigene URL verlinkt wird | Click-Path-Index |
| Mention-zu-Citation-Quote | Citations ÷ Mentions | Strukturelle Citation-Reife |
| Citation-URL-Diversität | Anzahl unterschiedlicher zitierter URLs | Content-Tiefe der Marke |

Marken mit hoher Mention-Rate, aber niedriger Citation-Rate haben ein strukturelles Problem. Marken mit niedriger Mention-Rate, aber hoher Citation-Rate haben ein Awareness-Problem. Beides zusammen ist das Ziel.

— Lembke & Tegtmeier GbR
