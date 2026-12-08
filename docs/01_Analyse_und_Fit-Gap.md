# 1. Ausgangslage, Prozessanalyse und Fit-Gap

## Ausgangslage (fiktives Kundenprojekt)

**Alpenwerk Handels AG**, Region Basel, 35 Mitarbeitende, Handel mit Laborbedarf und Dienstleistungen
(Installation, Wartung) für Kunden in der Schweiz, der EU und den USA.

Heute: Kundendaten in Excel und Outlook, Buchhaltung in einer veralteten Lösung, Offerten in Word.
Probleme: keine Übersicht über laufende Verkaufschancen, doppelte Datenerfassung zwischen Verkauf und
Buchhaltung, Zahlungsausfälle bei Gelegenheitskunden.

**Ziel:** Dynamics 365 Sales (CRM) für Verkauf und Kundenbeziehung, Business Central (ERP) für Auftrag,
Lager, Rechnung und Finanzen, mit einer Integration, sodass jeder Datensatz nur einmal erfasst wird.

## Anforderungen und Fit-Gap

Legende: **Fit** = Standard, **Konfig** = Einrichtung ohne Programmierung, **Gap** = Erweiterung oder
Integration nötig.

| Nr. | Anforderung | Bereich | Bewertung | Lösung |
|---|---|---|---|---|
| A01 | Leads erfassen und qualifizieren | CRM | Fit | Lead-Qualifizierung in Dynamics 365 Sales |
| A02 | Verkaufschancen mit Phasen und Wahrscheinlichkeit verfolgen | CRM | Konfig | Business Process Flow «Verkauf Alpenwerk» mit 4 Phasen |
| A03 | Kunden, Kontakte und Artikel nur einmal pflegen | CRM + BC | Konfig | Standard-Integration BC – Dataverse (Kopplung, Synchronisation) |
| A04 | Offerte im CRM, Auftrag in BC ohne Neuerfassung | CRM + BC | Konfig | Auftragsintegration Dynamics 365 Sales → BC |
| A05 | Kundensegment A/B/C in CRM und BC sichtbar | CRM + BC | Gap | AL-Erweiterung: Feld, API-Seite für Dataverse |
| A06 | Gelegenheitskunden nur gegen Vorauszahlung beliefern | BC | Gap | AL-Erweiterung: Prüfung bei Freigabe des Auftrags |
| A07 | Lieferhinweise des Kunden auf jedem Auftrag | BC | Gap | AL-Erweiterung: Feld wird in neue Belege übernommen |
| A08 | Schweizer MWST (8.1 %, 2.6 %, 3.8 %), EU und Export | BC | Konfig | MWST-Buchungsmatrix, Kapitel 3 |
| A09 | QR-Rechnung | BC | Fit | Schweizer Lokalisierung von Business Central |
| A10 | Zahlungsvorschlag und Mahnwesen | BC | Konfig | Zahlungsvorschläge, Mahnmethoden |
| A11 | Altdaten übernehmen (Kunden, Lieferanten, Artikel) | BC | Konfig | Konfigurationspakete, vorher Prüfung mit `migration/validate.py` |
| A12 | Auswertung Pipeline und Umsatz | CRM + BC | Fit | Standard-Dashboards; Power BI als spätere Phase |

Ergebnis: 3 Gaps, alle klein und mit einer Erweiterung lösbar. Alles andere ist Standard oder
Einrichtung, was Einführung und spätere Updates einfach hält.

## Lead-to-Cash-Prozess

```mermaid
flowchart LR
    subgraph CRM["Dynamics 365 Sales"]
        L[Lead] -->|qualifizieren| O[Verkaufschance]
        O --> Q[Angebot]
        Q -->|gewonnen| SO[Auftrag]
    end
    subgraph BC["Business Central"]
        BSO[Verkaufsauftrag] -->|Freigabe mit Prüfung| S[Lieferung]
        S --> I[Rechnung mit QR-Code]
        I --> P[Zahlungseingang]
        P --> M[Mahnung bei Verzug]
    end
    SO -->|Auftragsintegration| BSO
    BC -.->|Kunden, Artikel, Preise,<br/>Rechnungsstatus| CRM
```
