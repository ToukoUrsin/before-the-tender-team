# PROVEN: Italy: procurement-support contract with a project code (CUP), then the works tender with the same CUP (advertised procedures)

**Idea.** When an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents under a project code (CUP), the works for that project are tendered under the same code within two years.
**Rule.** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of all Italian public purchases (CIG) with the CIG-to-CUP project-code table; from 2024 the same record is a dated notice on ANAC's legal-publicity site

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4742 in the file, 3265 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 393 of 3265 (95% interval 11% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 54% (organisation level; after the signal: 52%; n=3114) |
| Baseline 2: matched organisations without the signal | 54% (805 control organisations) |
| Same organisations, same length of time just before the signal | 54% |
| Lift over random days | 0.97 (95% interval 0.92 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.97 (95% interval 0.93 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 10 of 1377 codes ever seen in a notice |
| Lead time (signal to tender) | median 183.0 days; middle half 79.0 to 342.0; 92% at least 30 days ahead (n=393) |
| Real tenders in scope | 34329; caught 532 (1.6%); missed 33797 |
| Of those in Viran's dataset | 59 in scope, 1 caught |

## What to tune: 0.9 = the support contract has an engineering CPV (71), 0.6 = any CPV
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 1938 | 16% (318) | 1.2% (416 of 34329) | 1.03 |
| balanced | 0.6 | 3265 | 12% (393) | 1.6% (532 of 34329) | 0.97 |
| wide | 0.6 | 3265 | 12% (393) | 1.6% (532 of 34329) | 0.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3265 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 11% to 13% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 596 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.97 (95% interval 0.92 to 1.02) over a baseline of 54%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2901 of 4742 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 183.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-28: before 13% (295 of 2285), after 10% (98 of 980)

## Leakage
- Signals with any linked tender: 596. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (1.0%). Signals dated by an archive copy or an estimate: 2901. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1377; already in a notice on or before the signal date: 10; only ever in awards, direct awards or prior notices (no call): 781.

## Out of time
- cut 2023-08-28: before 13% (295 of 2285), after 10% (98 of 980). Holds.

## Organisations
- 2201 organisations in the signals, 2109 found as buyers in the corpus (2052 exact name, 38 by name inside name, 19 by key words, 0 by national id); 92 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-29: CITTA' METROPOLITANA DI REGGIO CALABRIA, INCARICO PROFESSIONALE DI SUPPORTO AL RUP, AFFERENTE L'INTERVENTO 'RIFUNZIONALIZZAZIONE ECOSOSTENIBILE DI IMMOBILI PER SERVIZI METROPOLITANI'. (B34H22000140006). [source](https://dettaglio-cig.anticorruzione.it/cig/950863235B)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2024-12-28.  
  **Happened** 2023-06-30, 183 days later: CITTA' METROPOLITANA DI REGGIO CALABRIA, RIFUNZIONALIZZAZIONE ECOSOSTENIBILE DI IMMOBILI PER SERVIZI METROPOLITANI. [anac:98497720FE](https://dettaglio-cig.anticorruzione.it/cig/98497720FE)
- **Saw** 2023-06-24: COMUNE DI JOPPOLO, SUPPORTO AL RUP PROGETTO LAVORI RIPRISTINO FUNZIONALITÀ IDRAULICA TORRENTE POZZO TRATTO IN PROSSIMITÀ DELLA STAZIONE FERROVIARIA (B28H22000610002). [source](https://dettaglio-cig.anticorruzione.it/cig/98370037AC)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2025-06-23.  
  **Happened** 2024-05-31, 342 days later: COMUNE DI JOPPOLO, BANDO DI GARA A PROCEDURA APERTA ESPLETATA TRAMITE PIATTAFORMA TELEMATICA N. 41/2024 - PIANO NAZIONALE RIPRESA E RESILIENZA - PNRR - MISSIONE 2 - COMPONENTE 4 - INVESTIMENTO 2.1B - LAVORI DI RIPRISTINO DELLA FUNZIONALITÀ IDRAULICA TORRENTE POZZO NEL TRATTO IN PROSSIMITÀ DELLA STAZIONE FERROVIARIA CO. [anac:B1EA7D1AB8](https://dettaglio-cig.anticorruzione.it/cig/B1EA7D1AB8)
- **Saw** 2023-07-12: COMUNE DI FONTE NUOVA, INCARICO PROFESSIONALE DI SUPPORTO AL RESPONSABILE UNICO DEL PROCEDIMENTO NELL'AMBITO DELL'INTERVENTO DI 'RISTRUTTURAZIONE E ADEGUAMENTO SISMICO ISTITUTO COMPRENSIVO SANDRO PERTINI VIA CUOCO/VIA BATTISTI - LOTTO CORPO A  (D33H18000120006). [source](https://dettaglio-cig.anticorruzione.it/cig/9827199D26)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2025-07-11.  
  **Happened** 2023-08-18, 37 days later: COMUNE DI FONTE NUOVA, 'RISTRUTTURAZIONE E ADEGUAMENTO SISMICO ISTITUTO COMPRENSIVO SANDRO PERTINI VIA CUOCO/ VIA BATTISTI EDIFICIO A E C' PROCEDURA APERTA AFFIDAMENTO LAVORI E PROGETTAZIONE ESECUTIVA. [anac:A003C43B93](https://dettaglio-cig.anticorruzione.it/cig/A003C43B93)
- **Saw** 2024-02-03: ISTITUTO TECNICO SUPERIORE TURISMO E ATTIVITA' CULTURALI, ACQUISIZIONE IN AFFIDAMENTO DIRETTO PER ATTIVITÀ DI SUPPORTO AL RUP NELL'AMBITO BUILDING, ARREDI 4.0 E ATTREZZATURE (I94D23000850006). [source](https://dettaglio-cig.anticorruzione.it/cig/A0320085BA)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2026-02-02.  
  **Happened** 2024-04-22, 79 days later: Fondazione ITS Turismo e Attività Culturali, GARA EUROPEA A PROCEDURA APERTA PER L’APPALTO DI FORNITURA E POSA IN OPERA DI DISPOSITIVI HARDWARE E SOFTWARE DESTINATI AI LABORATORI DIDATTICI E INNOVATIVI DI CUI AL PROGETTO “ACADEMY ITS TURISMO E ATTIVITÀ CULTURALI PIEMONTE – INNOVAZIONE E COMPETENZA” A VALERE SULLA MISSIONE 4-ISTRUZIONE E RICERCA, COMPONENTE 1 – POTENZIAMENTO DELL’OFFERTA DEI SERVIZI DI ISTRUZIONE: DAGLI ASILI NIDO ALL’UNIVERS. [ted:236065-2024](https://ted.europa.eu/en/notice/-/detail/236065-2024)
- **Saw** 2024-06-11: COMUNE DI ALTOMONTE, CONTRATTO ISTITUZIONALE DI SVILUPPO CALABRIA – ALTOMONTE BORGO DEL GUSTO – AFFIDAMENTO INCARICO TECNICO DI SUPPORTO AL RUP (I89J21017540001). [source](https://dettaglio-cig.anticorruzione.it/cig/B20C33593E)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2026-06-11.  
  **Happened** 2025-10-22, 498 days later: COMUNE DI COSENZA, LAVORI DI CONTRATTO ISTITUZIONALE DI SVILUPPO CALABRIA - ALTOMONTE BORGO DEL GUSTO. [anac:B8AA37E328](https://dettaglio-cig.anticorruzione.it/cig/B8AA37E328)

Signals with no tender (false alarms): 2020-02-19 COMUNE DI VALTORTA (D83B19000080002); 2023-02-06 COMUNE DI CITTADELLA (C81B21005130001); 2023-08-15 COMUNE DI MESSINA (F47G22000150001).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670738-2026](https://ted.europa.eu/en/notice/-/detail/670738-2026) 2026-09-30; [ted:670900-2026](https://ted.europa.eu/en/notice/-/detail/670900-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4-precursors-it-anac-works.jsonl (240672 tenders). Thresholds: lab/bench.py, top of file.
