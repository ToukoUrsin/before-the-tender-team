# PROVEN: Italy: infrastructure ministry water-loss project codes (every code admitted in the two ranking decrees, dated by the day each decree file was posted), then a TED competition notice quoting the code

**Idea.** The infrastructure ministry ranks proposals of water utilities for leak-reduction and smart-metering projects under a code like M2C4-I4.2_072; the utility quotes the code when it tenders meters, district metering, pipe works and engineering.
**Rule.** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero delle infrastrutture e dei trasporti, dams and water infrastructure directorate: ranking decrees of the call for water-loss reduction projects (recovery plan M2C4 investment 4.2)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 164 in the file, 164 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 24 of 164 (95% interval 10% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 82%; n=17) |
| Baseline 2: matched organisations without the signal | 83% (185 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 0.91 (95% interval 0.69 to 1.20) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.04 (95% interval 0.89 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 31 codes ever seen in a notice |
| Lead time (signal to tender) | median 220.5 days; middle half 147.0 to 303.8; 100% at least 30 days ahead (n=24) |
| Real tenders in scope | 71358; caught 60 (0.1%); missed 71298 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 164 | 12% (19) | 0.1% (48 of 71358) | 1.05 |
| balanced | 730 | 164 | 15% (24) | 0.1% (60 of 71358) | 0.91 |
| wide | 1095 | 164 | 18% (30) | 0.1% (62 of 71358) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 164 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 10% to 21% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 30 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.91 (95% interval 0.69 to 1.20) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 220.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-31: before 14% (12 of 87), after 16% (12 of 77)

## Leakage
- Signals with any linked tender: 30. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 31; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2022-12-31: before 14% (12 of 87), after 16% (12 of 77). Holds.

## Organisations
- 76 organisations in the signals, 49 found as buyers in the corpus (42 exact name, 2 by name inside name, 5 by key words, 0 by national id); 27 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-25: Lario reti holding SpA, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_058 in the final ranking, admitted and funded (window I) Listed as admitted in the first-window ranking, decree no. 594 of 24 Aug 2022 (file on the ministry site dated 25 Aug 2022); (M2C4-I4.2_058). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR%20M2C4%20I4.2_Decreto%20n.%20594%2024%20agosto%202022_Prima%20finestra%20temporale.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2023-03-24, 211 days later: Lario reti holding SpA, FORNITURA DI ELETTROPOMPE SOMMERSE DA POZZO, GRUPPI DI PRESSURIZZAZIONE E POMPE DI RILANCIO IN GENERE PER GLI IMPIANTI DI ACQUEDOTTO GESTITI, DA LRH S.P.A. – ANNO 2023 – 2025. [ted:173953-2023](https://ted.europa.eu/en/notice/-/detail/173953-2023)
- **Saw** 2022-08-25: GAIA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_057 in the final ranking, admitted and funded (window I) Listed as admitted in the first-window ranking, decree no. 594 of 24 Aug 2022 (file on the ministry site dated 25 Aug 2022); (M2C4-I4.2_057). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR%20M2C4%20I4.2_Decreto%20n.%20594%2024%20agosto%202022_Prima%20finestra%20temporale.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2022-12-23, 120 days later: GAIA S.p.A., Procedura aperta avente ad oggetto il servizio di ammodernamento parco contatori. [ted:724063-2022](https://ted.europa.eu/en/notice/-/detail/724063-2022)
- **Saw** 2022-08-25: BRIANZACQUE SRL, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_082 in the final ranking, admitted and funded (window I) Listed as admitted in the first-window ranking, decree no. 594 of 24 Aug 2022 (file on the ministry site dated 25 Aug 2022); (M2C4-I4.2_082). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR%20M2C4%20I4.2_Decreto%20n.%20594%2024%20agosto%202022_Prima%20finestra%20temporale.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2022-11-21, 88 days later: BRIANZACQUE SRL, Progettazione Esecutiva ed esecuzione "Interventi di sostituzione reti finalizzati alla riduzione delle perdite nelle reti idriche di distribuzione". [ted:643848-2022](https://ted.europa.eu/en/notice/-/detail/643848-2022)
- **Saw** 2023-01-17: A.S.A. - AZIENDA SERVIZI AMBIENTALI S.P.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_168 in the final ranking, admitted, not funded for lack of funds (window II) Decree no. 1 is dated 10 Jan 2023; the file on the ministry site is dated 17 Jan 2023, used as the publi (M2C4-I4.2_168). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-16.  
  **Happened** 2023-11-14, 301 days later: A.S.A. AZIENDA SERVIZI AMBIENTALI S.p.A., ACCORDO QUADRO PER RICERCA PERDITE RETE. [ted:688646-2023](https://ted.europa.eu/en/notice/-/detail/688646-2023)
- **Saw** 2023-01-17: MARCHE MULTISERVIZI SPA, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_156 in the final ranking, admitted, not funded for lack of funds (window II) Decree no. 1 is dated 10 Jan 2023; the file on the ministry site is dated 17 Jan 2023, used as the publi (M2C4-I4.2_156). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-16.  
  **Happened** 2024-01-31, 379 days later: Marche Multiservizi S.p.A., Servizio di Progettazione di fattibilita’ tecnico economica, esecutiva, C.S.P., Direzione Lavori e C.S.E. per i progetti relativi al Lotto 6: Rinnovamento Reti per il recupero di risorsa idrica - Intervento PNRR M2C4-I4.2_156 - Tender T24_3378  RdO R24_3859. [ted:65230-2024](https://ted.europa.eu/en/notice/-/detail/65230-2024)

Signals with no tender (false alarms): 2022-08-25 Implementing body named in the ranking row (region: Lombardia) (M2C4-I4.2_002); 2022-08-25 Implementing body named in the ranking row (region: Marche) (M2C4-I4.2_075); 2023-01-17 Implementing body named in the ranking row (region: Toscana) (M2C4-I4.2_166).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
