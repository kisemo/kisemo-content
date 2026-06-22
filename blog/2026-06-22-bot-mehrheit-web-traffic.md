---
title: "Die Maschinen-Mehrheit ist da — 57,5 % allen Web-Traffics sind 2026 keine Menschen mehr"
description: "Cloudflare: 57,5 % aller Web-Requests sind Bots, 42,5 % Menschen. Was diese erstmals erreichte Maschinen-Mehrheit für deine Sichtbarkeit ändert."
date: 2026-06-22
author: Lembke & Tegtmeier GbR
category: Markt
tags: [bot-traffic, cloudflare, agentic-ai, ai-crawler, gptbot, claudebot, perplexitybot, atomic-content-units, geo-2026]
related_parameters: [bot-allow, citation-hooks, article-schema]
sources:
  - url: https://www.techtimes.com/articles/317877/20260605/bot-traffic-passes-humans-online-cloudflare-says-agentic-ai-drove-575-share.htm
    title: "Bot Traffic Passes Humans Online — Cloudflare Says Agentic AI Drove 57,5 % Share"
    publisher: TechTimes
    date: 2026-06-05
  - url: https://searchengineland.com/cloudflare-bots-webpage-requests-479608
    title: "Cloudflare: Bots Now Make Up 57 % of Webpage Requests"
    publisher: Search Engine Land
    date: 2026-06
  - url: https://blog.cloudflare.com/ai-crawler-traffic-by-purpose-and-industry/
    title: "A Deeper Look at AI Crawlers — Breaking Down Traffic by Purpose and Industry"
    publisher: Cloudflare Blog
    date: 2026
  - url: https://technologychecker.io/blog/chatgpt-statistics
    title: "Cloudflare Crawl Data Mai/Juni 2026 — GPTBot überholt ClaudeBot"
    publisher: TechnologyChecker
    date: 2026-06
  - url: https://www.humansecurity.com/learn/blog/chatgpt-atlas-vs-perplexity-comet-agentic-browsers/
    title: "ChatGPT Atlas vs. Perplexity Comet — How Agentic Browsers Work"
    publisher: Human Security
    date: 2026
  - url: https://blog.google/products-and-platforms/products/search/search-io-2026/
    title: "Google Search I/O 2026 — Information Agents global since 12.06.2026"
    publisher: Google Blog
    date: 2026-05
  - url: https://ilembke.net/geo-pulse-003-bot-mehrheit-57-prozent/
    title: "Bot-Mehrheit — Vertiefungsartikel mit operativer Checkliste"
    publisher: iLembke
    date: 2026-06-22
---
Am 3. Juni 2026 hat Cloudflare-CEO Matthew Prince eine Zahl veröffentlicht, die das Internet stiller macht, als sie sollte: **57,5 % aller HTML-Web-Requests sind jetzt Bots, 42,5 % Menschen.** Zum ersten Mal in der Geschichte des öffentlichen Webs sind Maschinen in der Mehrheit. Prince hatte beim SXSW im März noch 2027 als Kipppunkt vorhergesagt — agentische AI hat ihn um über ein Jahr nach vorn gezogen.

## TL;DR

Cloudflare Radar misst seit dem 3. Juni 2026 erstmals **Bot-Mehrheit im HTML-Web** (57,5 % zu 42,5 %). Treiber: agentische KI — Browser-Agenten wie ChatGPT Atlas und Perplexity Comet (zusammen >10 Mio MAU), klassische LLM-Crawler (GPTBot, ClaudeBot, Meta-ExternalAgent) und Googles Information Agents (seit 12.06. global verfügbar). Praktische Konsequenz: Die Mehrheit aller Webseiten-„Leser" 2026 ist eine Maschine, die nicht liest, sondern extrahiert. Wer für Bots unlesbar ist, verliert ein Mehrheits-Publikum.

## Was Cloudflare gemessen hat

Cloudflare sitzt vor ungefähr einem Fünftel des gesamten Web-Traffics. Wenn Cloudflare „57,5 %" sagt, ist das keine Marketing-Schätzung, sondern eine Messung über Milliarden täglicher Requests.

| Metrik | Wert | Stand |
|---|---|---|
| **HTML-Requests Bots vs. Menschen** | **57,5 % vs. 42,5 %** | 03.06.2026 — erste Maschinen-Mehrheit |
| **AI-Crawler-Anteil am verifizierten Bot-Traffic** | **20,3 %** | Mai 2026 |
| **AI-Search-Bots zusätzlich** | **+6,5 %** | Mai 2026 |
| **AI-relevant insgesamt** | **~26,7 %** | Mai 2026 |
| **Anstieg agentischer Browser-Requests seit Juli 2025** | **+6.900 %** | Q1 2026, Similarweb |

Wichtiger als die Punkt-Zahl ist die Trajektorie. Anfang 2025 lag der Bot-Anteil bei ~50 %. Innerhalb von ~18 Monaten ist daraus ein stabiles Mehrheits-Plateau geworden.

## Wer sind die neuen Mehrheits-„Leser"?

**Klasse 1 — Klassische Such-Crawler.** Googlebot bleibt mit 27,3 % der größte einzelne Bot im verifizierten Traffic.

**Klasse 2 — LLM-Trainings- und Live-Index-Crawler.** GPTBot (11,5 %), ClaudeBot (9,7 %), Meta-ExternalAgent (16,7 %), PerplexityBot. GPTBot hat ClaudeBot im Mai 2026 erstmals überholt — die Rangordnung verschiebt sich kontinuierlich.

**Klasse 3 — Agentische Browser und Live-Agenten.** ChatGPT Atlas (~5 Mio MAU, macOS only), Perplexity Comet (~3 Mio MAU, alle Plattformen mit free Agent Mode seit 18.03.2026), plus Googles Information Agents (seit 12.06.2026 global für AI Ultra). Sie lesen Pages **im Auftrag des Nutzers**, oft ohne dass jemals ein Mensch direkt auf der Seite landet — und tauchen in Analytics ohne dedizierten Filter kaum als Bot auf.

## Die unbequeme Asymmetrie

SEOmator hat Cloudflare-Daten für Q1 2026 ausgewertet und das Verhältnis von Crawl-Requests zu menschlichen Referrals berechnet:

| Bot | Crawl-zu-Referral-Ratio (Q1 2026) |
|---|---|
| **ClaudeBot** | **23.951 Pages crawled : 1 menschlicher Visit zurück** |
| **PerplexityBot** | ~111 : 1 |
| **Googlebot (klassisch)** | ~4,9 : 1 |

Heißt: Anthropic holt 23.951 Seiten von dir ab — und schickt dir einen einzigen menschlichen Besucher zurück. Das alte Such-Geschäft (Crawler liest, Mensch besucht, du verdienst) bricht zusammen. Was bleibt, ist die Erwähnung in der LLM-Antwort als neue Zahlungs-Schicht. Wer dort fehlt, verschwindet doppelt.

## Was Kisemo daraus macht

Der Parameter [`bot-allow`](https://www.kisemo.com/knowledge/bot-allow/) ist seit Launch als etabliert geführt (Adoption ~78 %, Score-Beitrag +10). Mit der Bot-Mehrheits-Zahl ändern wir im **nächsten Monats-Review** (Juli 2026) drei Dinge:

- **Score-Anhebung von `bot-allow`.** Aktuell +10, geplant +12 — bei einer Mehrheits-Leser-Population ist der Crawl-Allow-Status kein „nice to have" mehr, sondern Basis-Hygiene.
- **Neue Auditor-Logik für JS-Sichtbarkeit.** Vergleich zwischen `curl`-Render und Headless-Browser-Render der Money-Pages. Pages mit Substanz-Drift zwischen den beiden landen im Audit als „bot-blind".
- **Neuer Parameter-Kandidat fürs Q3-Review:** „Atomic Content Unit Density" — Anzahl extrahierbarer Sinn-Einheiten pro 1.000 Wörter auf Hub-Pages. Direktes Folgekonzept aus [GEO Pulse #002 — Dark Opportunity Pattern](https://ilembke.net/geo-pulse-002-dark-opportunity-pattern/).

## Drei konkrete Schritte

In dieser Reihenfolge ihrer Wirkungs-Hebel:

1. **AI-Crawler-Audit.** ClaudeBot, GPTBot, PerplexityBot, Google-Extended, OAI-SearchBot (für ChatGPT Atlas), Applebot-Extended müssen in `robots.txt` explizit allowed sein. Test: `curl -A "ClaudeBot" https://deine-domain.de/robots.txt`.
2. **JavaScript-Sichtbarkeitscheck.** Klassische Crawler rendern JS oft nicht. `curl -s https://deine-domain.de/wichtige-seite | grep "wichtige-aussage"` — wenn die Aussage erst nach JS-Render auftaucht, ist sie für die Mehrheit deiner Leser unsichtbar.
3. **Atomic Content Units.** Extrahierbare Sinn-Einheiten mit Zahl, Quelle, Datum, isolierbar gerendert. Vollständige Definition in [GEO Pulse #002](https://ilembke.net/geo-pulse-002-dark-opportunity-pattern/).

## Vertiefung

Die operative Checkliste mit konkreten Beispielen pro Bot-Klasse, Schema-Snippets und Audit-Workflow:
**[Bot-Mehrheit 57,5 % — Vertiefungsartikel von Ingo Lembke](https://ilembke.net/geo-pulse-003-bot-mehrheit-57-prozent/)** (~7 Min Lesezeit).

— Lembke & Tegtmeier GbR
