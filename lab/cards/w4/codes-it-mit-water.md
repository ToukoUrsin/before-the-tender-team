# PARTIAL: Italy: infrastructure ministry water-loss project codes (admitted proposals), then a competitive procedure quoting the code

**Idea.** The infrastructure ministry ranks proposals of water utilities for leak-reduction and smart-metering projects under a code like M2C4-I4.2_072; the utility quotes the code when it tenders meters, district metering, pipe works and engineering.
**Rule.** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero delle infrastrutture e dei trasporti, dams and water infrastructure directorate: ranking decrees of the call for water-loss reduction projects (recovery plan M2C4 investment 4.2)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: holds after the cut date (cut 2023-01-10: before 30% (35 of 117), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 117 in the file, 117 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 35 of 117 (95% interval 22% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 3 of 69 codes ever seen in a notice |
| Lead time (signal to tender) | median 171.0 days; middle half 112.5 to 428.5; 97% at least 30 days ahead (n=35) |
| Real tenders in scope | 66155; caught 142 (0.2%); missed 66013 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 117 | 20% (23) | 0.2% (124 of 66155) | n/a |
| balanced | 730 | 117 | 30% (35) | 0.2% (142 of 66155) | n/a |
| wide | 1095 | 117 | 31% (36) | 0.2% (145 of 66155) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 117 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 22% to 39% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 36 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 117 of 117 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 171.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-10: before 30% (35 of 117), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 117. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 69; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 33.

## Out of time
- cut 2023-01-10: before 30% (35 of 117), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 74 organisations in the signals, 58 found as buyers in the corpus (58 exact name, 0 by name inside name, 0 by key words, 0 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-10: Acque Veronesi Scarl, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_194 in the final ranking, admitted, not funded for lack of funds (window II) (M2C4-I4.2_194). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-06-30, 171 days later: Acque Veronesi Scarl, Fornitura e messa in funzione di un sistema di telecontrollo per Acque Veronesi s.c.ar.l.. [ted:394173-2023](https://ted.europa.eu/en/notice/-/detail/394173-2023)
- **Saw** 2023-01-10: IREN S.p.A. (in nome e per conto di Ireti S.p.A.), Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_219 in the final ranking, admitted and funded (window II) (M2C4-I4.2_219). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-05-02, 112 days later: IREN S.p.A. (in nome e per conto di Ireti S.p.A.), Tender_ 36456/2023 - Servizi attinenti all’architettura/ingegneria per prestazioni professionali per la gestione della sicurezza (D.Lgs. 81/2008 e s.m.i.)  in ambito progettazione reti idriche. [ted:260233-2023](https://ted.europa.eu/en/notice/-/detail/260233-2023)
- **Saw** 2023-01-10: ACQUE BRESCIANE S.R.L., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_148 in the final ranking, admitted, not funded for lack of funds (window II) (M2C4-I4.2_148). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2024-02-28, 414 days later: ACQUE BRESCIANE S.R.L., RIQUALIFICAZIONE, EFFICIENTAMENTO E RIFACIMENTO DELLE RETI DI DISTRIBUZIONE ACQUEDOTTO E RELATIVE DIRAMAZIONI D'UTENZA FINALIZZATO ALLA RIDUZIONE DELLE PERDITE COMUNI AREA OVEST - AREA EST - DIGITALIZZAZIONE DEISISTEMI IDRICI IN GESTIONE AD ACQUE BRESCIANE PROGETTO PNRR: M2C4-I4.2_148. [anac:B093C1DF33](https://dettaglio-cig.anticorruzione.it/cig/B093C1DF33)
- **Saw** 2023-01-10: Lario reti holding SpA, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_058 in the final ranking, admitted and funded (window I) (M2C4-I4.2_058). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-03-24, 73 days later: Lario reti holding SpA, FORNITURA DI ELETTROPOMPE SOMMERSE DA POZZO, GRUPPI DI PRESSURIZZAZIONE E POMPE DI RILANCIO IN GENERE PER GLI IMPIANTI DI ACQUEDOTTO GESTITI, DA LRH S.P.A. – ANNO 2023 – 2025. [ted:173953-2023](https://ted.europa.eu/en/notice/-/detail/173953-2023)
- **Saw** 2023-01-10: HERA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_095 in the final ranking, admitted, not funded for lack of funds (window I) (M2C4-I4.2_095). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2024-10-21, 650 days later: HERA S.p.A., Procedura aperta per la conclusione di accordi quadro per l’affidamento delle prestazioni connesse al servizio di raccolta dei dati di lettura e di esecuzione delle prestazioni tecniche sui gruppi di misura acqua, gas, teleriscaldamento, energia elettrica ed eventuali ulteriori settori merceologici, nel territorio gestito dalle società del Gruppo Hera, suddivisa in n. 2 Lotti.. [ted:635078-2024](https://ted.europa.eu/en/notice/-/detail/635078-2024)

Signals with no tender (false alarms): 2023-01-10 Implementing body named in the ranking row (region: Sicilia) (M2C4-I4.2_005); 2023-01-10 Implementing body named in the ranking row (region: see decree) (M2C4-I4.2_150); 2023-01-10 Implementing body named in the ranking row (region: Veneto) (M2C4-I4.2_196).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-it-mit-water.jsonl (512 tenders). Thresholds: lab/bench.py, top of file.
