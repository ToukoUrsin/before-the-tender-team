# PARTIAL: Italy: purchase programme lines planned for the first year (goods and services, all buyers, all sectors)

**Idea.** Italian public buyers must list every purchase of goods or services of EUR 140,000 or more in a three-year purchase programme before they tender it; each line has a code (CUI), a CPV code, an amount and a planned year, and the tender lot is supposed to quote the code.
**Rule.** If a buyer lists a purchase for the first year of its three-year purchase programme, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali degli acquisti di beni e servizi (public REST API, no key)

**Verdict: PARTIAL.** fails: hit rate (9.0%, 95% interval 8.7% to 9.2% (lower end must reach 10%)); fails: the code is not in tenders before the signal (1833 of 6857 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.01) over a baseline of 92%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (25% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 45540 in the file, 45234 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.0%: 4056 of 45234 (95% interval 8.7% to 9.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 92%; n=25552) |
| Baseline 2: matched organisations without the signal | 72% (675 control organisations) |
| Same organisations, same length of time just before the signal | 92% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.27 (95% interval 1.26 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3385 of 8841 codes ever seen in a notice |
| Lead time (signal to tender) | median 136.0 days; middle half 61.0 to 226.0; 87% at least 30 days ahead (n=4056) |
| Real tenders in scope | 133573; caught 9912 (7.4%); missed 123661 |
| Of those in Viran's dataset | 215 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 45430 | 5.6% (2545) | 4.3% (5724 of 133573) | 1.00 |
| balanced | 365 | 45234 | 9.0% (4056) | 7.4% (9912 of 133573) | 1.00 |
| wide | 540 | 43994 | 11% (4667) | 8.8% (11718 of 133573) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 45234 scoreable signals (need 30)
- FAIL **hit rate**: 9.0%, 95% interval 8.7% to 9.2% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 1833 of 6857 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.01) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 25% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 136.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-21: before 9.3% (2947 of 31678), after 8.2% (1109 of 13556)

## Leakage
- Signals with any linked tender: 6857. Tender on or before the signal (and none after): 1687. Same procedure as the signal: 0. Share not ahead: 25%.
- Hits inside 7 days: 133 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 8841; already in a notice on or before the signal date: 3385; only ever in awards, direct awards or prior notices (no call): 1984.

## Out of time
- cut 2024-06-21: before 9.3% (2947 of 31678), after 8.2% (1109 of 13556). Holds.

## Organisations
- 3390 organisations in the signals, 3064 found as buyers in the corpus (1475 exact name, 54 by name inside name, 52 by key words, 1483 by national id); 326 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-11: UNIVERSITA' DEGLI STUDI DI PAVIA, SERVIZIO ASSICURATIVO RIMBORSO SPESE MEDICHE OSPEDALIERE RSMO [S0290] (S80007270186202400012). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=88061)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2024-11-10.  
  **Happened** 2024-09-12, 306 days later: UNIVERSITA' DEGLI STUDI DI PAVIA, PROCEDURA APERTA PER L'AFFIDAMENTO DEL SERVIZIO DI COPERTURA ASSICURATIVA PER IL RIMBORSO DELLE SPESE MEDICHE OSPEDALIERE A FAVORE DEL PERSONALE DELL'UNIVERSITÀ DEGLI STUDI DI PAVIA. [anac:B3019BE0C2](https://dettaglio-cig.anticorruzione.it/cig/B3019BE0C2)
- **Saw** 2023-11-13: AZIENDA REGIONALE PER L INNOVAZIONE E GLI ACQUISTI S.P.A., ARIA_2024_008_F_Gara servizi SIRE (S05017630152202400008). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=88096)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2024-11-12.  
  **Happened** 2024-03-28, 136 days later: AZIENDA REGIONALE PER L INNOVAZIONE E GLI ACQUISTI S.P.A., ATTIVITÀ DI SVILUPPO E SUPPORTO SPECIALISTICO, INERENTI AL SISTEMA INFORMATIVO REGIONALE DI REGIONE LOMBARDIA (SIR). [anac:B1031ACF7F](https://dettaglio-cig.anticorruzione.it/cig/B1031ACF7F)
- **Saw** 2024-04-23: AZIENDA OSPEDALIERA SANTA CROCE E CARLE, Fornitura Sir spheres - S.C. Medicina Nucleare (AB)  (F01127900049202300164). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=97398)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-04-23.  
  **Happened** 2024-12-05, 226 days later: AZIENDA OSPEDALIERA SANTA CROCE E CARLE, FORNITURA MICROSFERE PER RADIOEMBOLIZZAZIONE SIR SPHERES OCCORRENTI PER 24 MESI ALLA S.C. MEDICINA NUCLEARE. [anac:B4A56C9508](https://dettaglio-cig.anticorruzione.it/cig/B4A56C9508)
- **Saw** 2024-05-31: REGIONE AUTONOMA DELLA SARDEGNA, Promozione attrattori tramite società sportive (S80002870923202300330). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=98960)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-05-31.  
  **Happened** 2024-07-31, 61 days later: REGIONE AUTONOMA DELLA SARDEGNA,  CAGLIARI CALCIO SPA - REALIZZAZIONE DI CAMPAGNE PUBBLICITARIE DEGLI ATTRATTORI E DEI PRODOTTI DELLA SARDEGNA. ANNUALITÀ 2024 E 2025. L.R. 5 AGOSTO 2015, N. 21 E L.R. 19 DICEMBRE 2023, N. 17 . [anac:B2AB1BC232](https://dettaglio-cig.anticorruzione.it/cig/B2AB1BC232)
- **Saw** 2024-06-26: AZIENDA OSPEDALIERA UNIVERSITARIA CITTA' DELLA SALUTE E DELLA SCIENZA DI TORINO, FORNITURA DI VENTILATORI PEDIATRICI_CC_28_2024_TA (F10771180014202300382). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=99776)  
  **Predicted** If a buyer lists a purchase for the first year of its three-year purchase programme, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-06-26.  
  **Happened** 2024-07-18, 22 days later: AZIENDA OSPEDALIERA UNIVERSITARIA CITTA' DELLA SALUTE E DELLA SCIENZA DI TORINO, FORNITURA DI N.5 VENTILATORI CON ELEVATE PERFORMANCES DI VENTILAZIONE OSCILLATORIA AD ALTA FREQUENZA PER PAZIENTI NEONATALI A TERMINE E PEDIATRICI. [anac:B27F04030F](https://dettaglio-cig.anticorruzione.it/cig/B27F04030F)

Signals with no tender (false alarms): 2023-07-10 COMUNE DI VIGUZZOLO (F00430330068202200002); 2024-02-28 LIBERA UNIVERSITA DI BOLZANO (F94060760215202400018); 2024-05-31 REGIONE UMBRIA (S80000130544202400005).
Tenders with no signal (misses): [anac:BD9A2590CC](https://dettaglio-cig.anticorruzione.it/cig/BD9A2590CC) 2026-10-31; [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-purchases.jsonl (147387 tenders). Thresholds: lab/bench.py, top of file.
