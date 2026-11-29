# PARTIAL: Italy: infrastructure ministry water-loss project codes (admitted proposals), then a TED competition notice quoting the code

**Idea.** The infrastructure ministry ranks proposals of water utilities for leak-reduction and smart-metering projects under a code like M2C4-I4.2_072; the utility quotes the code when it tenders meters, district metering, pipe works and engineering.
**Rule.** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero delle infrastrutture e dei trasporti, dams and water infrastructure directorate: ranking decrees of the call for water-loss reduction projects (recovery plan M2C4 investment 4.2)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-01-10: before 25% (29 of 117), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 117 in the file, 117 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 29 of 117 (95% interval 18% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=2) |
| Baseline 2: matched organisations without the signal | 85% (185 control organisations) |
| Same organisations, same length of time just before the signal | 80% |
| Lift over random days | 1.00 (95% interval 0.49 to 2.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 0.88 to 1.20) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 30 codes ever seen in a notice |
| Lead time (signal to tender) | median 171.0 days; middle half 101.0 to 443.0; 97% at least 30 days ahead (n=29) |
| Real tenders in scope | 66066; caught 55 (0.1%); missed 66011 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 117 | 16% (19) | 0.1% (48 of 66066) | 1.08 |
| balanced | 730 | 117 | 25% (29) | 0.1% (55 of 66066) | 1.00 |
| wide | 1095 | 117 | 25% (29) | 0.1% (56 of 66066) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 117 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 18% to 33% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 29 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.49 to 2.05) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 117 of 117 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 171.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-10: before 25% (29 of 117), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 29. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 117. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 30; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2023-01-10: before 25% (29 of 117), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 74 organisations in the signals, 49 found as buyers in the corpus (42 exact name, 2 by name inside name, 5 by key words, 0 by national id); 25 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-10: Acque Veronesi Scarl, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_194 in the final ranking, admitted, not funded for lack of funds (window II) (M2C4-I4.2_194). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-06-30, 171 days later: Acque Veronesi Scarl, Fornitura e messa in funzione di un sistema di telecontrollo per Acque Veronesi s.c.ar.l.. [ted:394173-2023](https://ted.europa.eu/en/notice/-/detail/394173-2023)
- **Saw** 2023-01-10: S.A.L. SOCIETÀ ACQUA LODIGIANA SRL, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_164 in the final ranking, admitted and funded (window II) (M2C4-I4.2_164). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-04-21, 101 days later: S.A.L. SOCIETÀ ACQUA LODIGIANA SRL, Fornitura e sostituzione di contatori. [ted:235910-2023](https://ted.europa.eu/en/notice/-/detail/235910-2023)
- **Saw** 2023-01-10: AZIENDA CUNEESE DELL ACQUA S.P.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_231 in the final ranking, admitted, not funded for lack of funds (window II) (M2C4-I4.2_231). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2024-03-28, 443 days later: Azienda Cuneese dell'Acqua S.p.A., PNRR M2C4-I4.2_231 A.Q. FORNITURA,POSA,IMPLEMEN. DI STRUMENTI DI MISURA E SVILUPPO ED INTEGR. TLC A SERVIZIO RETI IDRICHE COMUNI GESTITI DA CO.GE.S.I. (ACDA, CALSO,INFERNOTTO ACQUA) E MONDO ACQUA. [ted:185856-2024](https://ted.europa.eu/en/notice/-/detail/185856-2024)
- **Saw** 2023-01-10: GAIA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_057 in the final ranking, admitted and funded (window I) (M2C4-I4.2_057). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-03-21, 70 days later: GAIA S.p.A., Avviso di consultazione preliminare di mercato, ai sensi dell’art. 66 D.Lgs n.50/2016 al fine di verificare l’esistenza sul mercato di soluzioni idonee a soddisfare le esigenze di GAIA S.p.A... [ted:167992-2023](https://ted.europa.eu/en/notice/-/detail/167992-2023)
- **Saw** 2023-01-10: HERA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_098 in the final ranking, admitted, not funded for lack of funds (window I) (M2C4-I4.2_098). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a TED competition notice quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2024-10-21, 650 days later: HERA S.p.A., Procedura aperta per la conclusione di accordi quadro per l’affidamento delle prestazioni connesse al servizio di raccolta dei dati di lettura e di esecuzione delle prestazioni tecniche sui gruppi di misura acqua, gas, teleriscaldamento, energia elettrica ed eventuali ulteriori settori merceologici, nel territorio gestito dalle società del Gruppo Hera, suddivisa in n. 2 Lotti.. [ted:635078-2024](https://ted.europa.eu/en/notice/-/detail/635078-2024)

Signals with no tender (false alarms): 2023-01-10 Implementing body named in the ranking row (region: Sicilia) (M2C4-I4.2_005); 2023-01-10 ACQUE BRESCIANE S.R.L. (M2C4-I4.2_148); 2023-01-10 Implementing body named in the ranking row (region: Veneto) (M2C4-I4.2_196).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
