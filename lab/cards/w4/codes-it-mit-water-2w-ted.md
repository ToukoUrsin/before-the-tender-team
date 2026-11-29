# PROVEN: Italy: infrastructure ministry water-loss project codes (admitted proposals, dated by window), then a TED competition notice quoting the code

**Idea.** The infrastructure ministry ranks proposals of water utilities for leak-reduction and smart-metering projects under a code like M2C4-I4.2_072; the utility quotes the code when it tenders meters, district metering, pipe works and engineering.
**Rule.** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero delle infrastrutture e dei trasporti, dams and water infrastructure directorate: ranking decrees of the call for water-loss reduction projects (recovery plan M2C4 investment 4.2)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 117 in the file, 117 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 23 of 117 (95% interval 13% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 85%; n=13) |
| Baseline 2: matched organisations without the signal | 85% (185 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 1.21 (95% interval 0.78 to 1.87) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 0.88 to 1.20) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 30 codes ever seen in a notice |
| Lead time (signal to tender) | median 211.0 days; middle half 141.5 to 294.5; 100% at least 30 days ahead (n=23) |
| Real tenders in scope | 71358; caught 56 (0.1%); missed 71302 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 117 | 16% (19) | 0.1% (48 of 71358) | 1.01 |
| balanced | 730 | 117 | 20% (23) | 0.1% (56 of 71358) | 1.21 |
| wide | 1095 | 117 | 25% (29) | 0.1% (58 of 71358) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 117 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 13% to 28% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 29 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.21 (95% interval 0.78 to 1.87) over a baseline of 69%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 117 of 117 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 211.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-31: before 28% (11 of 40), after 16% (12 of 77)

## Leakage
- Signals with any linked tender: 29. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 117. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 30; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2022-12-31: before 28% (11 of 40), after 16% (12 of 77). Holds.

## Organisations
- 74 organisations in the signals, 49 found as buyers in the corpus (42 exact name, 2 by name inside name, 5 by key words, 0 by national id); 25 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-25: Lario reti holding SpA, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_058 in the final ranking, admitted and funded (window I) First-window proposal: the first-window ranking was approved by decree no. 594 of 24 Aug 2022 and announced by the ministry  (M2C4-I4.2_058). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2023-03-24, 211 days later: Lario reti holding SpA, FORNITURA DI ELETTROPOMPE SOMMERSE DA POZZO, GRUPPI DI PRESSURIZZAZIONE E POMPE DI RILANCIO IN GENERE PER GLI IMPIANTI DI ACQUEDOTTO GESTITI, DA LRH S.P.A. – ANNO 2023 – 2025. [ted:173953-2023](https://ted.europa.eu/en/notice/-/detail/173953-2023)
- **Saw** 2022-08-25: GAIA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_057 in the final ranking, admitted and funded (window I) First-window proposal: the first-window ranking was approved by decree no. 594 of 24 Aug 2022 and announced by the ministry  (M2C4-I4.2_057). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2022-12-23, 120 days later: GAIA S.p.A., Procedura aperta avente ad oggetto il servizio di ammodernamento parco contatori. [ted:724063-2022](https://ted.europa.eu/en/notice/-/detail/724063-2022)
- **Saw** 2022-08-25: ABBANOA SPA, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_125 in the final ranking, admitted and funded (window I) First-window proposal: the first-window ranking was approved by decree no. 594 of 24 Aug 2022 and announced by the ministry  (M2C4-I4.2_125). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2023-06-02, 281 days later: ABBANOA SPA, Procedura aperta per l’affidamento lavori degli Interventi finalizzati alla riduzione perdite idriche e distrettualizzazione delle reti idriche in 15comuni della Regione Sardegna ID PNRR_M2C4-I4.2_125. [ted:328679-2023](https://ted.europa.eu/en/notice/-/detail/328679-2023)
- **Saw** 2022-08-25: BRIANZACQUE SRL, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_082 in the final ranking, admitted and funded (window I) First-window proposal: the first-window ranking was approved by decree no. 594 of 24 Aug 2022 and announced by the ministry  (M2C4-I4.2_082). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2022-11-21, 88 days later: BRIANZACQUE SRL, Progettazione Esecutiva ed esecuzione "Interventi di sostituzione reti finalizzati alla riduzione delle perdite nelle reti idriche di distribuzione". [ted:643848-2022](https://ted.europa.eu/en/notice/-/detail/643848-2022)
- **Saw** 2023-01-10: MARCHE MULTISERVIZI SPA, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_156 in the final ranking, admitted, not funded for lack of funds (window II) (M2C4-I4.2_156). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2024-01-31, 386 days later: Marche Multiservizi S.p.A., Servizio di Progettazione di fattibilita’ tecnico economica, esecutiva, C.S.P., Direzione Lavori e C.S.E. per i progetti relativi al Lotto 6: Rinnovamento Reti per il recupero di risorsa idrica - Intervento PNRR M2C4-I4.2_156 - Tender T24_3378  RdO R24_3859. [ted:65230-2024](https://ted.europa.eu/en/notice/-/detail/65230-2024)

Signals with no tender (false alarms): 2022-08-25 Implementing body named in the ranking row (region: Sicilia) (M2C4-I4.2_005); 2023-01-10 S.I.I. SOCIETA CONSORTILE PER AZIONI (M2C4-I4.2_140); 2023-01-10 COMO ACQUA S.R.L. (M2C4-I4.2_192).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
