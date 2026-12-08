# 2. Einrichtung Business Central

## Buchungsgruppen

| Geschäftsbuchungsgruppe (Debitor/Kreditor) | Einsatz |
|---|---|
| INLAND | Schweiz und Liechtenstein |
| EU | Kunden und Lieferanten in der EU |
| AUSLAND | übrige Länder (z. B. USA) |

| Produktbuchungsgruppe | Einsatz |
|---|---|
| HANDEL | Handelsware |
| DIENSTL | Dienstleistungen (Installation, Wartung) |

## MWST-Buchungsmatrix (Sätze ab 1.1.2024)

| MWST-Geschäftsbuchungsgruppe \ MWST-Produktbuchungsgruppe | NORMAL | REDUZIERT | BEHERBERGUNG | OHNE |
|---|---|---|---|---|
| INLAND | 8.1 % | 2.6 % | 3.8 % | 0 % |
| EU | 0 % (Export) | 0 % (Export) | 0 % | 0 % |
| AUSLAND | 0 % (Export) | 0 % (Export) | 0 % | 0 % |

Bezug von Dienstleistungen aus dem Ausland: Bezugsteuer über eine eigene MWST-Einrichtung (Reverse Charge).
Die Sätze und Konten werden mit der Treuhand / Buchhaltung des Kunden abgestimmt.

## Weitere Einrichtung

| Bereich | Einrichtung |
|---|---|
| Zahlungsbedingungen | 10T, 30T, 30T2% (2 % Skonto), VORAUS (Vorauszahlung) |
| Währungen | CHF (Mandantenwährung), EUR, USD mit Wechselkursdienst |
| Nummernserien | Debitoren K10000…, Kreditoren L20000…, Artikel A-/D-, Belege pro Belegart |
| Rechnungen | QR-Rechnung mit QR-IBAN, Layout mit Logo |
| Mahnwesen | 3 Stufen: Zahlungserinnerung (10 Tage), 1. Mahnung, 2. Mahnung mit Gebühr |
| Zahlungen | Zahlungsvorschlag für Kreditoren, Export pain.001, Einlesen camt.054 |
| Berechtigungen | Rollencenter und Berechtigungssätze für Verkauf, Einkauf, Lager, Buchhaltung |

## Erweiterung (AL), Ordner `al/`

| Objekt | Zweck | Anforderung |
|---|---|---|
| Enum 50100 *AWK Customer Segment* | Segment A/B/C | A05 |
| Tabellenerweiterung Customer | Segment, CRM-Kundenbetreuer, Lieferhinweise | A05, A07 |
| Tabellenerweiterung Sales Header | Opportunity-ID aus dem CRM, Lieferhinweise, Segment | A04, A07 |
| Seitenerweiterungen Debitorkarte, Verkaufsauftrag | Felder anzeigen | A05, A07 |
| Codeunit 50100 *AWK Sales Events* | übernimmt Segment und Lieferhinweise beim Wählen des Kunden; verhindert die Freigabe von Aufträgen für C-Kunden ohne Kreditlimit, wenn nicht VORAUS | A06, A07 |
| API-Seite 50100 *customerSegments* | stellt das Segment für Dataverse / Power Automate bereit | A05 |
| Berechtigungssatz *AWK CRM EXT* | Berechtigungen für die neuen Objekte | – |

Die Erweiterung verwendet nur Events und Erweiterungsobjekte, ändert also keinen Standardcode und bleibt
bei Updates von Business Central kompatibel.
