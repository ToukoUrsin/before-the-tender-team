# PARTIAL: Italy: a substance enters the AIFA transparency list for the first time; the buyers that tendered it run a competitive lot for it (clean recount, nothing dropped)

**Idea.** When the first equivalent of a medicine reaches the Italian market the substance appears on the monthly AIFA transparency list; the buyers that tendered the substance before bring its next competitive lot forward.
**Rule.** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** AIFA (Italian Medicines Agency) transparency lists: monthly list of off-patent medicines with reference prices; archive of dated monthly files

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.30 (95% interval 1.06 to 1.60) over a baseline of 17%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 924 in the file, 768 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 170 of 768 (95% interval 19% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 22%; n=768) |
| Baseline 2: matched organisations without the signal | 0.1% (219 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 1.30 (95% interval 1.06 to 1.60) |
| Lift over matched organisations | 113.67 (95% interval 22.85 to 565.39) |
| Lead time (signal to tender) | median 63.0 days; middle half 23.2 to 112.5; 71% at least 30 days ahead (n=170) |
| Real tenders in scope | 120379; caught 409 (0.3%); missed 119970 |
| Of those in Viran's dataset | 36 in scope, 0 caught |

## What to tune: how long we wait for the competitive lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 810 | 11% (89) | 0.2% (204 of 120379) | 1.74 |
| balanced | 180 | 768 | 22% (170) | 0.3% (409 of 120379) | 1.30 |
| wide | 365 | 718 | 34% (241) | 0.6% (749 of 120379) | 1.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 768 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 19% to 25% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.30 (95% interval 1.06 to 1.60) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 113.67 (95% interval 22.85 to 565.39) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-15: before 21% (116 of 563), after 26% (54 of 205)

## Leakage
- Signals with any linked tender: 329. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (7.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-15: before 21% (116 of 563), after 26% (54 of 205). Holds.

## Organisations
- 128 organisations in the signals, 128 found as buyers in the corpus (128 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-15: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., Active substance Salmeterolo: first on the AIFA transparency list named 2021-12-15 (main file Lista_farmaci_equivalenti.csv; public 2021-12-15; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2020-02-28, SISTEMA DINAMICO DI ACQUISIZIONE). (SALMETEROLO). [source](https://www.aifa.gov.it/documents/20142/825643/2021-12-15_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2022-06-13.  
  **Happened** 2022-02-16, 63 days later: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., LOTTO 1835 - SALMETEROLO. [anac:9084632B7A](https://dettaglio-cig.anticorruzione.it/cig/9084632B7A)
- **Saw** 2023-10-16: ENTE REGIONE MARCHE, Active substance Iloprost: first on the AIFA transparency list named 2023-09-15 (main file Lista_farmaci_equivalenti.csv; public 2023-10-16; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2021-06-30, PROCEDURA RISTRETTA). (ILOPROST). [source](https://www.aifa.gov.it/documents/20142/825643/2023-09-15_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2024-04-13.  
  **Happened** 2023-10-23, 7 days later: ENTE REGIONE MARCHE, LOTTO 56 - ILOPROST. [anac:A01FB7444B](https://dettaglio-cig.anticorruzione.it/cig/A01FB7444B)
- **Saw** 2025-01-15: AGENZIA REGIONALE PER L'INFORMATICA E LA TELEMATICA, Active substance Fingolimod: first on the AIFA transparency list named 2025-01-15 (main file Lista_farmaci_equivalenti.csv; public 2025-01-15; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2023-10-26, PROCEDURA RISTRETTA). (FINGOLIMOD). [source](https://www.aifa.gov.it/documents/20142/825643/2025-01-15_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2025-07-14.  
  **Happened** 2025-05-06, 111 days later: AGENZIA REGIONALE PER L'INFORMATICA E LA TELEMATICA, FINGOLIMOD. [anac:B6BBD93A9F](https://dettaglio-cig.anticorruzione.it/cig/B6BBD93A9F)
- **Saw** 2025-04-14: REGIONE TOSCANA, Active substance Lurasidone: first on the AIFA transparency list named 2025-04-14 (main file Lista_farmaci_equivalenti.csv; public 2025-04-14; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2023-12-27, PROCEDURA RISTRETTA). (LURASIDONE). [source](https://www.aifa.gov.it/documents/20142/825643/2025-04-14_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2025-10-11.  
  **Happened** 2025-05-07, 23 days later: REGIONE TOSCANA, LURASIDONE VARI DOSAGGI. [anac:B6BE58D7FD](https://dettaglio-cig.anticorruzione.it/cig/B6BE58D7FD)
- **Saw** 2025-11-17: UMBRIA SALUTE E SERVIZI SCARL, Active substance Glicopirronio: first on the AIFA transparency list named 2025-11-17 (main file Lista_farmaci_equivalenti.csv; public 2025-11-17; absent from every earlier list since 2014). This buyer ran a lot naming it before (last: 2024-11-08, PROCEDURA APERTA). (GLICOPIRRONIO). [source](https://www.aifa.gov.it/documents/20142/825643/2025-11-17_liste_farmaci_equivalenti.zip)  
  **Predicted** If an active substance appears for the first time on the monthly AIFA transparency list, expect a competitive lot naming that substance within 180 days from each buyer that had run a lot naming it before. Window closes 2026-05-16.  
  **Happened** 2026-04-17, 151 days later: UMBRIA SALUTE E SERVIZI SCARL, GLICOPIRRONIO BROMURO. [anac:BB4CB81CB2](https://dettaglio-cig.anticorruzione.it/cig/BB4CB81CB2)

Signals with no tender (false alarms): 2020-09-15 REGIONE LIGURIA (BRINZOLAMIDE + TIMOLOLO); 2022-09-22 AGENZIA REGIONALE PER L'INFORMATICA E LA TELEMATICA (MORFINA SOLFATO); 2023-12-15 AZIENDA SANITARIA PROVINCIALE DI RAGUSA (BETAINA).
Tenders with no signal (misses): [ted:671883-2026](https://ted.europa.eu/en/notice/-/detail/671883-2026) 2026-09-30; [ted:672177-2026](https://ted.europa.eu/en/notice/-/detail/672177-2026) 2026-09-30; [ted:672548-2026](https://ted.europa.eu/en/notice/-/detail/672548-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4s-excl-it-aifa-clean-lots.jsonl (270569 tenders). Thresholds: lab/bench.py, top of file.
