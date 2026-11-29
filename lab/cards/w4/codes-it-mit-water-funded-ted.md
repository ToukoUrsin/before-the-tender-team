# PARTIAL: Italy: infrastructure ministry water-loss project codes (funded proposals), then a TED competition notice quoting the code

**Idea.** The infrastructure ministry ranks proposals of water utilities for leak-reduction and smart-metering projects under a code like M2C4-I4.2_072; the utility quotes the code when it tenders meters, district metering, pipe works and engineering.
**Rule.** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a TED competition notice quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero delle infrastrutture e dei trasporti, dams and water infrastructure directorate: ranking decrees of the call for water-loss reduction projects (recovery plan M2C4 investment 4.2)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (7 of 28 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 0.85 to 1.27) over a baseline of 86%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-01-10: before 48% (16 of 33), after 11% (7 of 64))

| | |
|---|---|
| Signals | 97 in the file, 97 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 23 of 97 (95% interval 16% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 90%; n=29) |
| Baseline 2: matched organisations without the signal | 78% (185 control organisations) |
| Same organisations, same length of time just before the signal | 82% |
| Lift over random days | 1.04 (95% interval 0.85 to 1.27) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 0.97 to 1.36) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 7 of 29 codes ever seen in a notice |
| Lead time (signal to tender) | median 141.0 days; middle half 85.5 to 167.0; 96% at least 30 days ahead (n=23) |
| Real tenders in scope | 66066; caught 44 (0.1%); missed 66022 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 97 | 24% (23) | 0.1% (44 of 66066) | 1.08 |
| balanced | 730 | 97 | 24% (23) | 0.1% (44 of 66066) | 1.04 |
| wide | 1095 | 33 | 48% (16) | 0.1% (44 of 66066) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 97 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 16% to 33% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 7 of 28 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 0.85 to 1.27) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 33 of 97 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 141.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-10: before 48% (16 of 33), after 11% (7 of 64)

## Leakage
- Signals with any linked tender: 28. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 18%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 33. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 29; already in a notice on or before the signal date: 7; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2023-01-10: before 48% (16 of 33), after 11% (7 of 64). Does not hold.

## Organisations
- 69 organisations in the signals, 46 found as buyers in the corpus (39 exact name, 2 by name inside name, 5 by key words, 0 by national id); 23 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-10: ACA S.p.A in House Providing, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_074 funded (decree no. 1 of 10 Jan 2023) (M2C4-I4.2_074). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-05-31, 141 days later: ACA S.p.A in House Providing, Fornitura di misuratori di portata di tipo magnetico-induttivo per acqua potabile, dotati di sensore di misura e di convertitore di segnale elettronico. [ted:323693-2023](https://ted.europa.eu/en/notice/-/detail/323693-2023)
- **Saw** 2023-01-10: GAIA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_057 funded (decree no. 1 of 10 Jan 2023) (M2C4-I4.2_057). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-03-21, 70 days later: GAIA S.p.A., Avviso di consultazione preliminare di mercato, ai sensi dell’art. 66 D.Lgs n.50/2016 al fine di verificare l’esistenza sul mercato di soluzioni idonee a soddisfare le esigenze di GAIA S.p.A... [ted:167992-2023](https://ted.europa.eu/en/notice/-/detail/167992-2023)
- **Saw** 2024-05-07: TALETE - GESTIONE SII ATO 1 - SOCIETA' PER AZIONI (IN FORMA ABBREVIATA TALETE S.P.A.), Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_027 funded (decree of 6 May 2024, extra funds) (M2C4-I4.2_027). [source](https://www.mit.gov.it/comunicazione/news/pnrr-mit-19-miliardi-103-interventi-ridurre-le-perdite-idriche)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a TED competition notice quoting that code within 1095 days. Window closes 2026-05-07.  
  **Happened** 2024-07-25, 79 days later: TALETE SPA, “INTERVENTI VOLTI ALLA RIDUZIONE DELLE PERDITE NELLE RETI DI DISTRIBUZIONE, COMPRESA LA DIGITALIZZAZIONE E IL MONITORAGGIO DELLE RETI PER I COMUNI RICADENTI NELL'A.T.O.1 LAZIO NORD VITERBO GESTITI DALLA SOCIETÀ TALETE S.P.A.”. 
Codice intervento: PNRR- M2C4-I4.2_027
CUP C91D22000080001. [ted:446767-2024](https://ted.europa.eu/en/notice/-/detail/446767-2024)
- **Saw** 2024-05-07: HERA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_098 funded (decree of 6 May 2024, extra funds) (M2C4-I4.2_098). [source](https://www.mit.gov.it/comunicazione/news/pnrr-mit-19-miliardi-103-interventi-ridurre-le-perdite-idriche)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a TED competition notice quoting that code within 1095 days. Window closes 2026-05-07.  
  **Happened** 2024-10-21, 167 days later: HERA S.p.A., Procedura aperta per la conclusione di accordi quadro per l’affidamento delle prestazioni connesse al servizio di raccolta dei dati di lettura e di esecuzione delle prestazioni tecniche sui gruppi di misura acqua, gas, teleriscaldamento, energia elettrica ed eventuali ulteriori settori merceologici, nel territorio gestito dalle società del Gruppo Hera, suddivisa in n. 2 Lotti.. [ted:635078-2024](https://ted.europa.eu/en/notice/-/detail/635078-2024)
- **Saw** 2024-05-07: HERA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_106 funded (decree of 6 May 2024, extra funds) (M2C4-I4.2_106). [source](https://www.mit.gov.it/comunicazione/news/pnrr-mit-19-miliardi-103-interventi-ridurre-le-perdite-idriche)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a TED competition notice quoting that code within 1095 days. Window closes 2026-05-07.  
  **Happened** 2024-10-21, 167 days later: HERA S.p.A., Procedura aperta per la conclusione di accordi quadro per l’affidamento delle prestazioni connesse al servizio di raccolta dei dati di lettura e di esecuzione delle prestazioni tecniche sui gruppi di misura acqua, gas, teleriscaldamento, energia elettrica ed eventuali ulteriori settori merceologici, nel territorio gestito dalle società del Gruppo Hera, suddivisa in n. 2 Lotti.. [ted:635078-2024](https://ted.europa.eu/en/notice/-/detail/635078-2024)

Signals with no tender (false alarms): 2023-01-10 ACQUA NOVARA.VCO S.P.A. (M2C4-I4.2_013); 2024-05-07 VALLE UMBRA SERVIZI S.P.A. (M2C4-I4.2_143); 2024-05-07 Implementing body named in the ranking row (region: Lombardia) (M2C4-I4.2_193).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
