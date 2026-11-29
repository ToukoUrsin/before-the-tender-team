# PARTIAL: Italy: purchase programme lines for design, engineering and construction-related purchases, first year, not yet tendered

**Idea.** Italian public buyers must list every purchase of goods or services of EUR 140,000 or more in a three-year purchase programme before they tender it; each line has a code (CUI), a CPV code, an amount and a planned year, and the tender lot is supposed to quote the code.
**Rule.** If a buyer lists a design, engineering or construction-related purchase (CPV 71 or 45) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali degli acquisti di beni e servizi (public REST API, no key)

**Verdict: PARTIAL.** fails: hit rate (4.5%, 95% interval 3.9% to 5.2% (lower end must reach 10%))

| | |
|---|---|
| Signals | 3691 in the file, 3666 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.5%: 164 of 3666 (95% interval 3.9% to 5.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 89%; n=3522) |
| Baseline 2: matched organisations without the signal | 77% (804 control organisations) |
| Same organisations, same length of time just before the signal | 89% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 1.12 to 1.17) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 247 codes ever seen in a notice |
| Lead time (signal to tender) | median 123.0 days; middle half 40.0 to 205.2; 80% at least 30 days ahead (n=164) |
| Real tenders in scope | 78218; caught 224 (0.3%); missed 77994 |
| Of those in Viran's dataset | 94 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3679 | 3.0% (111) | 0.2% (147 of 78218) | 1.01 |
| balanced | 365 | 3666 | 4.5% (164) | 0.3% (224 of 78218) | 1.00 |
| wide | 540 | 3623 | 5.3% (194) | 0.3% (261 of 78218) | 0.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3666 scoreable signals (need 30)
- FAIL **hit rate**: 4.5%, 95% interval 3.9% to 5.2% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 227 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.02) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 123.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-28: before 4.3% (110 of 2573), after 4.9% (54 of 1093)

## Leakage
- Signals with any linked tender: 227. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (4.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 247; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 20.

## Out of time
- cut 2024-06-28: before 4.3% (110 of 2573), after 4.9% (54 of 1093). Holds.

## Organisations
- 969 organisations in the signals, 913 found as buyers in the corpus (301 exact name, 14 by name inside name, 11 by key words, 587 by national id); 56 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-31: COMUNE DI MILANO, SERVIZIO REALIZZAZIONE, POSA E MANUTENZIONE DELLE TARGHE E DEI CIVICI DELLA TOPONOMASTICA DEL COMUNE DI MILANO (S01199250158202000167). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=93104)  
  **Predicted** If a buyer lists a design, engineering or construction-related purchase (CPV 71 or 45) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-01-30.  
  **Happened** 2024-11-21, 295 days later: COMUNE DI MILANO, AFFIDAMENTO DEL SERVIZIO REALIZZAZIONE, POSA E MANUTENZIONE DELLE TARGHE E DEI CIVICI DELLA TOPONOMASTICA DEL COMUNE DI MILANO. [anac:B459656C89](https://dettaglio-cig.anticorruzione.it/cig/B459656C89)
- **Saw** 2024-03-04: CITTA' METROPOLITANA DI MILANO, Incarico per DL e CSE –  Istituto Vespucci di Milano – Nuova edificazione corpo aule e palestra - 9.800.000 (S08911820960202200026). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=94637)  
  **Predicted** If a buyer lists a design, engineering or construction-related purchase (CPV 71 or 45) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-03-04.  
  **Happened** 2024-07-05, 123 days later: CITTA' METROPOLITANA DI MILANO, PROCEDURA APERTA PER L'AFFIDAMENTO DEI SERVIZI DI DIREZIONE LAVORI E COORDINAMENTO DELLA SICUREZZA IN FASE DI ESECUZIONE DEI LAVORI DI AMPLIAMENTO DELL'ISTITUTO SCOLASTICO VESPUCCI DI MILANO, FINANZIATO DAL PNRR CUP I45H18000560001. [anac:B255BB7BCA](https://dettaglio-cig.anticorruzione.it/cig/B255BB7BCA)
- **Saw** 2024-07-09: CONSORZIO PER IL SISTEMA INFORMATIVO (CSI PIEMONTE), Triennale Lavori - Incarico professionale di  Direzione Lavori -Manutenzione Edile ed Impiantistica delle sedi del CSI-Piemonte per il triennio 2025-2027 (S01995120019202400071). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=100093)  
  **Predicted** If a buyer lists a design, engineering or construction-related purchase (CPV 71 or 45) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-07-09.  
  **Happened** 2024-07-22, 13 days later: CONSORZIO PER IL SISTEMA INFORMATIVO (CSI PIEMONTE), AFFIDAMENTO DELL'INCARICO DI DIREZIONE DEI LAVORI RELATIVA ALLA MANUTENZIONE EDILE ED IMPIANTISTICA DELLE SEDI DEL CSI-PIEMONTE PER IL TRIENNIO 2025-2027. [anac:B28C348911](https://dettaglio-cig.anticorruzione.it/cig/B28C348911)
- **Saw** 2024-10-31: PROVINCIA AUTONOMA DI BOLZANO, 122102.M0000C.70.02406 - Appalto relativo a operazioni topografiche per rilievi e redazione tipi di frazionamento dell’intera rete di piste ciclabili ed itinerari ciclopedonali (S00390090215202400063). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=103911)  
  **Predicted** If a buyer lists a design, engineering or construction-related purchase (CPV 71 or 45) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-10-31.  
  **Happened** 2025-05-23, 204 days later: PROVINCIA AUTONOMA DI BOLZANO, COMUNITÀ COMPRENSORIALE BASSA/ATESINA TOT. KM 29,100 BEZIRKSGEMEINSCHAFT ÜBERETSCH/UNTERLAND TOT. KM 29,100. [anac:B6F8E5131E](https://dettaglio-cig.anticorruzione.it/cig/B6F8E5131E)
- **Saw** 2024-11-21: GEMEINDE STILFS, PNRR M1C3|2.1 - Progettazione (livello unico) e direzione lavori per il risanamento ecologico di un edificio abitativo con fienile  (M14 / M16) CUP: D25I22000310001 (S82008420216202400003). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=105032)  
  **Predicted** If a buyer lists a design, engineering or construction-related purchase (CPV 71 or 45) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-11-21.  
  **Happened** 2024-12-31, 40 days later: GEMEINDE STILFS, PNRR M1C3 2.1 - STELVIO – RACCONTARE LA RESILIENZA - PROGETTAZIONE E DIREZIONE LAVORI RISANAMENTO ECOLOGICO DI UN EDIFICIO ABITATIVO (M14) E RISANAMENTO DEL FIENILE CON TRASFORMAZIONE IN UNO SPAZIO PER L'ARTIGIANATO CREATIVO ATELIER (M16). [anac:B510E4D244](https://dettaglio-cig.anticorruzione.it/cig/B510E4D244)

Signals with no tender (false alarms): 2023-08-02 COMUNITA' MONTANA BUSSENTO-LAMBRO E MINGARDO (F04672600659202300006); 2024-02-28 COMUNE DI LECCO (S00623530136202300007); 2024-06-07 PROVINCIA DI PIACENZA (S00233540335202400015).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-purchases.jsonl (147387 tenders). Thresholds: lab/bench.py, top of file.
