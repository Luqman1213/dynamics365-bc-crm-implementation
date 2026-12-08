# 3. Dynamics 365 Sales (CRM) und Integration mit Business Central

## Verkaufsprozess im CRM

Business Process Flow «Verkauf Alpenwerk» auf der Verkaufschance:

| Phase | Pflichtfelder | Wahrscheinlichkeit |
|---|---|---|
| 1 Qualifizieren | Firma, Kontakt, Bedarf, Budget, Entscheidungszeitpunkt | 20 % |
| 2 Entwickeln | Ansprechpartner der Entscheidung, Produkte, Demo durchgeführt | 40 % |
| 3 Anbieten | Angebot erstellt und versendet | 60 % |
| 4 Abschliessen | Auftrag bestätigt oder Verlustgrund | 100 % / 0 % |

Weitere Einrichtung: Sicherheitsrollen (Verkauf, Verkaufsleitung), Teams pro Region, Dashboard
«Pipeline nach Phase und Segment», Vorlagen für Angebote.

## Integration Business Central – Dataverse

Standard-Integration von Business Central mit Dynamics 365 Sales: Datensätze werden gekoppelt und
regelmässig synchronisiert. Grundsatz: **jede Information hat genau ein führendes System.**

| Business Central | Dynamics 365 Sales | Richtung | Führend |
|---|---|---|---|
| Debitor | Firma (Account) | beidseitig | Stammdaten BC, Verkaufsinfos CRM |
| Kontakt | Kontakt | beidseitig | CRM |
| Verkäufer | Benutzer | BC ← CRM | CRM |
| Artikel / Ressource | Produkt | BC → CRM | BC |
| Verkaufspreise | Preisliste | BC → CRM | BC |
| Währung | Währung | BC → CRM | BC |
| Verkaufsauftrag | Auftrag | CRM → BC | CRM (Erfassung), BC (Abwicklung) |
| Gebuchte Rechnung | Rechnung | BC → CRM | BC |
| Kundensegment (Erweiterung) | Feld auf Firma | BC → CRM über API-Seite / Power Automate | BC |

Konfliktregeln: Bei gleichzeitiger Änderung gewinnt das führende System; Synchronisationsfehler werden
im Integrationsprotokoll von BC überwacht und täglich durch den Key User geprüft.

## Datenmigration

1. Altdaten exportieren, Felder auf die BC-Struktur abbilden (Vorlagen in `migration/data`).
2. Prüfen mit `python migration/validate.py migration/data --report bericht.csv`:
   Pflichtfelder, Duplikate, Schweizer PLZ, **UID mit Prüfziffer**, **IBAN (Modulo 97)**,
   Buchungsgruppe passend zum Land, Zahlungsbedingungen, Einheiten, MWST-Gruppen.
3. Fehlerliste an die Datenverantwortlichen beim Kunden; Korrektur in der Quelle, erneut prüfen.
4. Import in einen Testmandanten mit Konfigurationspaketen, Abstimmung (Anzahl, offene Posten, Saldi).
5. Produktiver Import beim Go-Live gemäss Cutover-Plan, danach Kopplung mit dem CRM.
