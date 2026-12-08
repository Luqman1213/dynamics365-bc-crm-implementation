# Dynamics 365 Business Central & CRM – Einführungsprojekt (Beispiel)

[![CI](https://github.com/Luqman1213/dynamics365-bc-crm-implementation/actions/workflows/ci.yml/badge.svg)](https://github.com/Luqman1213/dynamics365-bc-crm-implementation/actions/workflows/ci.yml)

Einführung von **Microsoft Dynamics 365 Business Central (ERP)** und **Dynamics 365 Sales (CRM / Customer
Engagement)** für ein fiktives Schweizer KMU, vom Workshop bis zum Go-Live: Prozessanalyse, Fit-Gap,
Einrichtung mit Schweizer MWST, Integration BC – Dataverse, AL-Erweiterung, geprüfte Datenmigration,
Schulung und Abnahmetests.

| Kapitel | Inhalt |
|---|---|
| [1 Analyse und Fit-Gap](docs/01_Analyse_und_Fit-Gap.md) | Ausgangslage, 12 Anforderungen mit Fit/Konfig/Gap, Lead-to-Cash-Prozess |
| [2 Business Central Einrichtung](docs/02_Business_Central_Einrichtung.md) | Buchungsgruppen, MWST-Matrix (8.1 / 2.6 / 3.8 %), Zahlungsbedingungen, QR-Rechnung, Mahnwesen, AL-Objekte |
| [3 CRM und Integration](docs/03_CRM_und_Integration.md) | Business Process Flow, Integration BC – Dynamics 365 Sales (führendes System pro Datensatz), Datenmigration |
| [4 Workshops, Schulung, Test](docs/04_Workshops_Schulung_Test.md) | Projektphasen, Workshop-Agenda, Schulungsplan nach Rollen, Abnahmetests |

## AL-Erweiterung (`al/`)

Kleine Business-Central-Erweiterung für die drei Gaps aus der Analyse, nur mit Events und
Erweiterungsobjekten (update-sicher):

* Kundensegment A/B/C, CRM-Kundenbetreuer und Lieferhinweise auf Debitor und Verkaufsauftrag
* Übernahme von Segment und Lieferhinweisen, sobald der Kunde auf dem Beleg gewählt wird
* Freigabeprüfung: Aufträge von Gelegenheitskunden ohne Kreditlimit nur mit Vorauszahlung
* API-Seite `customerSegments` (v1.0) für Dataverse / Power Automate
* Berechtigungssatz

## Datenmigration (`migration/`)

`validate.py` prüft Debitoren, Kreditoren und Artikel vor dem Import mit Konfigurationspaketen:
Pflichtfelder, Duplikate, Schweizer PLZ, **UID mit Modulo-11-Prüfziffer**, **IBAN mit Modulo 97**,
Buchungsgruppe passend zum Land, Zahlungsbedingungen, Einheiten und MWST-Gruppen. Ergebnis ist eine
Fehlerliste (CSV) für die Datenverantwortlichen.

```bash
python migration/validate.py migration/data --report validation_report.csv
```

Die Beispieldaten enthalten absichtlich 11 typische Fehler, die alle gefunden werden.

## Tests

23 Tests laufen bei jedem Push (GitHub Actions): Prüfregeln der Migration (UID, IBAN, Buchungsgruppen,
Beispieldaten) und statische Prüfungen der AL-Erweiterung (ID-Bereich, Präfix, Tooltips,
DataClassification, Berechtigungssatz).

```bash
pip install pytest && pytest -q
```

## Hinweise

Unternehmen und Daten sind fiktiv. Die AL-Erweiterung ist für Business Central 2024 Wave 2 (Runtime 14)
geschrieben und wird in CI statisch geprüft; kompiliert und getestet wird sie in einer Business-Central-
Sandbox (Visual Studio Code mit AL Language Extension). MWST-Sätze und Konten sind im Projekt mit der
Buchhaltung des Kunden abzustimmen.

---

**English summary:** Example implementation of Dynamics 365 Business Central and Dynamics 365 Sales for a
fictional Swiss SME: requirements and fit-gap analysis, lead-to-cash process, Swiss VAT setup, BC–Dataverse
integration design, a small AL extension (customer segment, prepayment check on release, API page), a tested
migration validator (Swiss UID and IBAN checks), workshop agenda, training plan and UAT test cases.
