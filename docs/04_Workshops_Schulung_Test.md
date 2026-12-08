# 4. Workshops, Schulung und Abnahmetests

## Projektablauf

| Phase | Inhalt | Ergebnis |
|---|---|---|
| Analyse | 3 Workshops (Verkauf, Auftrag/Lager, Finanzen) | Anforderungen, Fit-Gap (Kapitel 1) |
| Konzept | Lösungsdesign, Integrationskonzept | freigegebenes Konzept |
| Umsetzung | Einrichtung, Erweiterung, Integration, Datenmigration im Testmandanten | Testsystem |
| Test | Abnahmetests mit Key Usern | Abnahmeprotokoll |
| Schulung | Schulung nach Rollen, Unterlagen | geschulte Anwender |
| Go-Live | Cutover, Datenübernahme, Begleitung erste Wochen | produktives System |
| Betreuung | Support, Weiterentwicklung | laufende Optimierung |

## Workshop «Verkaufsprozess» (Beispiel, 3 Stunden)

| Zeit | Thema |
|---|---|
| 0:00 | Ziele, heutiger Ablauf vom Erstkontakt bis zur Rechnung |
| 0:45 | Schwachstellen und Doppelerfassungen sammeln |
| 1:30 | Pause |
| 1:45 | Demo Dynamics 365 Sales und Business Central mit Beispieldaten des Kunden |
| 2:30 | Anforderungen priorisieren (muss / soll / kann), offene Punkte, nächste Schritte |

## Schulungsplan

| Rolle | Dauer | Inhalt |
|---|---|---|
| Verkauf | 0.5 Tag | Leads, Verkaufschancen, Angebote, Aufträge an BC, Dashboards |
| Auftragsabwicklung / Lager | 0.5 Tag | Verkaufsauftrag freigeben, Lieferung, Rechnung, Lagerbuchungen |
| Buchhaltung | 1 Tag | MWST, Zahlungsvorschlag, QR-Rechnung, Mahnwesen, Abschluss |
| Key User | 1 Tag | Stammdaten, Integrationsprotokoll, einfache Einrichtung, erste Unterstützung |

## Abnahmetests (Auszug)

| Nr. | Testfall | Erwartetes Ergebnis | Anf. |
|---|---|---|---|
| T01 | Lead qualifizieren | Firma, Kontakt und Verkaufschance werden erstellt | A01 |
| T02 | Verkaufschance durch alle Phasen führen | Pflichtfelder pro Phase verlangt | A02 |
| T03 | Neuen Debitor in BC anlegen | Firma erscheint nach der Synchronisation im CRM | A03 |
| T04 | Auftrag im CRM gewinnen | Verkaufsauftrag in BC mit Opportunity-ID | A04 |
| T05 | Debitor mit Segment A wählen | Segment und Lieferhinweise auf dem Auftrag | A05, A07 |
| T06 | Auftrag für C-Kunde ohne Kreditlimit mit 30T freigeben | Fehlermeldung, Freigabe nur mit VORAUS | A06 |
| T07 | Inlandrechnung mit Handelsware und Fachbuch | MWST 8.1 % und 2.6 % korrekt, QR-Code vorhanden | A08, A09 |
| T08 | Rechnung an EU-Kunden | 0 % MWST (Export) | A08 |
| T09 | Migrationsdaten mit Fehlern prüfen | alle Fehler im Bericht, kein Import | A11 |
