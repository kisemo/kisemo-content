---
title: "Erstmals echte KI-Klicks: Was Googles neue AI-Overview-Daten in der Search Console über GEO verraten"
description: "Seit 1. Dezember zeigt die Search Console Klicks und CTR aus AI Overviews und AI Mode. Warum Sichtbarkeit trotzdem der wichtigere KPI bleibt und was du jetzt messen solltest."
date: 2026-12-07
author: Lembke & Tegtmeier GbR
category: Analyse
tags: [search-console, ai-overviews, ai-mode, ki-klicks, citation-visibility, retrieval, query-groups, geo-messung]
related_parameters: [citation-hooks, qa-struktur, tldr-block, bot-allow]
sources:
  - url: https://techcrunch.com/2026/12/01/google-expands-its-tools-for-publishers-as-search-traffic-dries-up/
    title: "Google expands its tools for publishers as search traffic dries up"
    publisher: TechCrunch
    date: 2026-12-01
  - url: https://digiday.com/media/google-expands-ai-search-click-data-to-publishers-globally/
    title: "Google expands AI search click data to publishers globally"
    publisher: Digiday
    date: 2026-12-01
  - url: https://ppc.land/site-exits-google-ai-overviews-and-ai-mode-clicks-barely-move/
    title: "Site exits Google AI Overviews and AI Mode, clicks barely move"
    publisher: PPC Land
    date: 2026-11-22
  - url: https://arxiv.org/abs/2610.15033
    title: "What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization (GEO)"
    publisher: arXiv (Chen & Koudas)
    date: 2026-10-10
  - url: https://arxiv.org/abs/2610.15382
    title: "Understanding ChatGPT Citations: Evidence from Production Web Search Across Model Generations"
    publisher: arXiv (Jiang et al.)
    date: 2026-10-11
---
Seit dem 1. Dezember 2026 kann jeder Website-Betreiber in der Google Search Console sehen, was bisher eine Blackbox war: **Klicks und Click-Through-Rate aus AI Overviews und AI Mode**, direkt neben den Impressionen. Google rollt die Daten weltweit aus, kurz vor einer Frist der britischen Wettbewerbsbehörde CMA, die die Klickdaten für britische Publisher bis zum 3. Dezember verlangt hatte (Digiday). Das ist der erste offizielle Messpunkt dafür, ob Sichtbarkeit in Googles KI-Antworten auch Besuche bringt. Die Antwort fällt anders aus, als viele hoffen, und sie ändert, worauf du bei GEO optimieren solltest.

## Was jetzt neu in der Search Console steht

Laut TechCrunch und Digiday kommen drei Bausteine dazu:

- **Klicks und CTR aus KI-Features.** Bisher gab es für AI Overviews und AI Mode nur Impressionen. Jetzt siehst du, ob aus einer Einblendung ein Besuch wird.
- **Query Groups.** Die Search Console bündelt Suchanfragen zu Themen, bei denen deine Seite in AI Overviews oder AI Mode auftaucht, zum Beispiel alles rund um „Wetter“.
- **AI Impression Share je Themengruppe.** Du siehst deinen Anteil an den KI-Impressionen innerhalb eines Themas. Das ist im Kern eine Share-of-Voice-Metrik für Googles KI-Suche.

Dazu kommt ein zusammengeführtes Dashboard für KI-Performance über Web, Social und Video. Das frühere „Preferred Sources“ heißt jetzt „Favorites“ und gilt auch in AI Overviews und AI Mode. Laut Google hat sich die Nutzung des Features in diesem Jahr mehr als versiebenfacht. Nutzer klicken doppelt so oft auf eine Seite, die sie als bevorzugte Quelle markiert haben (TechCrunch).

## Die unbequeme Ausgangslage

Die neuen Daten kommen in einen schrumpfenden Markt. TechCrunch zitiert Axios: Der Google-Search-Traffic zu Publishern lag im Juli **34 % unter dem Vorjahr, im Oktober waren es 40,2 %**. Im Report „The Future of Publishing 2026“ gaben **73 % der Publisher** an, dass ihr Google-Traffic im letzten Jahr gesunken ist.

Google hält mit eigenen Zahlen dagegen. Laut einem Google-Blogpost, über den Digiday berichtet, führt fast ein Drittel der Klicks aus KI-Features zu Seiten, die der Nutzer im vergangenen Jahr nicht besucht hat. Und von den Seiten mit täglichen KI-Impressionen haben 50 % dort eine höhere CTR als in der Suche insgesamt. Wichtig: Das sind Googles eigene Angaben, keine unabhängige Messung.

SEO-Berater Barry Adams (Polemic Digital) dämpft die Erwartungen gegenüber Digiday: Die Daten würden wohl vor allem zeigen, dass es „ein paar Klicks aus der KI gibt, aber nicht viele“. Zum Vergleich: Die Klickrate von ChatGPT zu Publishern liegt laut einem OpenAI-Report, den Search Engine Journal zitiert, meist unter 1 %.

## Ein Praxisfall: KI-Features abgeschaltet, Klicks fast unverändert

Wie wenig Klicks an der KI-Sichtbarkeit hängen, zeigt ein Fall, den PPC Land am 22. November beschrieben hat. SEO-Berater Brodie Clark berichtet von einer (ungenannten) Website, die sich über die neue Search-Console-Einstellung für generative KI ganz aus AI Overviews und AI Mode herausgenommen hat. Laut Google steht diese Einstellung seit dem 31. August 2026 allen Websites weltweit zur Verfügung. Ergebnis: **Hunderttausende tägliche Impressionen weg, die Klicks „kaum spürbar“ verändert.**

Das ist ein einzelner Fall ohne veröffentlichte Klickzahlen, also nur ein Hinweis, kein Beweis. Er zeigt aber die Grundfrage: Wenn KI-Sichtbarkeit kaum Klicks bringt, was bringt sie dann? Ein Publishing-Manager antwortet gegenüber Digiday: Marken wollen weder Klicks noch Zitate kaufen, sondern **Einfluss auf den Absatz, den das Modell schreibt.** Und wer sich ausschließt, verliert genau diesen Einfluss. Laut Googles Dokumentation werden Inhalte einer ausgeschlossenen Seite nicht mehr als Grundlage für KI-Antworten verwendet. Die Antwort erscheint trotzdem, nur mit Inhalten der Konkurrenz.

## Was die Forschung über den Weg zur Zitierung sagt

Zwei aktuelle Studien erklären, warum Klicks der falsche Haupt-KPI sind und Sichtbarkeit der richtige.

**Chen & Koudas (arXiv, 10. Oktober 2026)** haben 158.099 KI-Antworten mit 468.037 Zitierungen aus zwei 90-Tage-Zeiträumen ausgewertet. Die wichtigsten Ergebnisse:

- Ob ChatGPT eine Seite **abruft**, erklärt einen viel größeren Teil der Unterschiede zwischen zitierten und nicht zitierten Seiten als die Eigenschaften der Seite: **32 % gegenüber 2,8 %**. Jede Seite, die ChatGPT zitiert, hat seine eigene Suche vorher gefunden.
- Innerhalb einer Website hilft beim Inhalt vor allem eines: **Titel und Absätze, die zu den Fragen der Nutzer passen.** FAQ-Blöcke, strukturierte Daten, Zusammenfassungsboxen und Ladezeit wirken nur im Vergleich zwischen Websites.
- Das Modell schreibt Marken, die es kennt, in seine eigenen Suchanfragen. Gleichzeitig nennt es bekannte Marken auch ohne passende Quelle. Kurz: Seiten werden zitiert, wenn sie gefunden werden, und Marken genannt, wenn sich das Modell an sie erinnert.

**Jiang et al. (arXiv, 11. Oktober 2026)** haben ChatGPT Web in den Versionen 5.2 bis 5.5 untersucht. Weder die Google-Suche noch die OpenAI Responses API spiegeln die Auswahl gut. Selbst zusammen finden sie **nur etwa ein Viertel der zitierten URLs**, auf Ebene von Domain und Entität dagegen deutlich mehr. Ihr Fazit: GEO muss **Retrieval-Sichtbarkeit von Citation-Sichtbarkeit trennen** und auf Domain- und Entitätsebene messen, nicht nur pro einzelner URL.

## Was das für deine GEO-Messung bedeutet

Die neuen Search-Console-Daten sind wertvoll, aber nur als eine von mehreren Ebenen. So baust du daraus ein sinnvolles Messsystem:

1. **Query Groups als Themenlandkarte nutzen.** Exportiere die Gruppen und vergleiche sie mit deinen Kernthemen. Wo dein AI Impression Share niedrig ist, fehlen Inhalte, die zu den Fragen passen. Laut Chen & Koudas ist genau das der eine Inhaltsfaktor, der auch innerhalb einer Website wirkt.
2. **KI-CTR getrennt von der klassischen CTR betrachten.** Rechne nicht mit einem Klick-Ausgleich. Bewerte KI-Impressionen als Reichweite und Markenkontakt, nicht als Traffic-Ersatz.
3. **Überschriften und Einstiegsabsätze als Antworten formulieren.** Jeder H2 sollte eine echte Frage aufgreifen, der erste Absatz darunter sie in zwei bis drei Sätzen beantworten (Atomic Content Units, [QA-Struktur](/knowledge/qa-struktur), [TL;DR-Block](/knowledge/tldr-block)).
4. **Zitierfähige eigene Zahlen liefern.** [Citation-Hooks](/knowledge/citation-hooks) mit Quelle und Datum machen deinen Absatz zur Vorlage für den Text, den das Modell schreibt. Dort entsteht der Einfluss, den Marken suchen.
5. **Nicht vorschnell abschalten.** Wer sich aus den KI-Features herausnimmt, verliert Sichtbarkeit und Einfluss auf die Antwort, gewinnt aber kaum Klicks. Prüfe gleichzeitig, ob deine robots-Regeln KI-Crawler nicht versehentlich aussperren ([Bot-Allow](/knowledge/bot-allow)).
6. **Auf Marken- und Domainebene messen.** Verfolge neben Zitierungen auch, wie oft deine Marke ohne Link genannt wird, und zwar über mehrere Durchläufe und Modelle hinweg, weil die Antworten zwischen den Durchläufen schwanken.

## Fazit

Googles Klickdaten bestätigen, was die Branche vermutet hat: KI-Sichtbarkeit ist ein Reichweiten- und Einflusskanal, kein Traffic-Kanal. Wer GEO nur an Klicks misst, wird enttäuscht und schaltet im schlimmsten Fall genau die Sichtbarkeit ab, die die Antwort prägt. **Dein nächster Schritt diese Woche:** Öffne in der Search Console den KI-Bericht, exportiere die Query Groups mit deinem AI Impression Share und markiere die drei Themen mit dem größten Abstand zur Konkurrenz. Genau dort schreibst du als Nächstes Inhalte, die die Fragen in Titel und erstem Absatz direkt beantworten.
