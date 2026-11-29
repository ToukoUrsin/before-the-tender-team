# PARTIAL: Italy: infrastructure ministry water-loss project codes (admitted proposals, dated by window), then a competitive procedure quoting the code

**Idea.** The infrastructure ministry ranks proposals of water utilities for leak-reduction and smart-metering projects under a code like M2C4-I4.2_072; the utility quotes the code when it tenders meters, district metering, pipe works and engineering.
**Rule.** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero delle infrastrutture e dei trasporti, dams and water infrastructure directorate: ranking decrees of the call for water-loss reduction projects (recovery plan M2C4 investment 4.2)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 117 in the file, 117 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 29 of 117 (95% interval 18% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 69 codes ever seen in a notice |
| Lead time (signal to tender) | median 225.0 days; middle half 163.0 to 307.0; 100% at least 30 days ahead (n=29) |
| Real tenders in scope | 71447; caught 143 (0.2%); missed 71304 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 117 | 20% (23) | 0.2% (124 of 71447) | n/a |
| balanced | 730 | 117 | 25% (29) | 0.2% (143 of 71447) | n/a |
| wide | 1095 | 117 | 31% (36) | 0.2% (147 of 71447) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 117 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 18% to 33% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 36 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 117 of 117 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 225.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-31: before 32% (13 of 40), after 21% (16 of 77)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 117. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 69; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 33.

## Out of time
- cut 2022-12-31: before 32% (13 of 40), after 21% (16 of 77). Holds.

## Organisations
- 74 organisations in the signals, 58 found as buyers in the corpus (58 exact name, 0 by name inside name, 0 by key words, 0 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-25: NUOVE ACQUE SPA, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_015 in the final ranking, admitted and funded (window I) First-window proposal: the first-window ranking was approved by decree no. 594 of 24 Aug 2022 and announced by the ministry  (M2C4-I4.2_015). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2023-04-07, 225 days later: NUOVE ACQUE SPA, PNRR M2C4-I4.2_015 - NUOVE ACQUE S.P.A - RIDUZIONE DELLE PERDITE, COMPRESA LA DIGITALIZZAZIONE, LA DISTRETTUALIZZAZIONE ED IL MONITORAGGIO, NELLE RETI IDRICHE GESTITE'- LINEA PROGETTUALE NUOVE ACQUE SPA: LOTTO E) IDENTIFICAZIONE DI TRATTI DA SOSTITUIRE PER LA RETE IDRICA DI AREZZO E LOTTO F) IDENTIFICAZIONE DI TRATTI DA SOSTITUIRE PER LE ALTRE RETI IDRICHE CUP: D15H22000000002. [anac:9754940F22](https://dettaglio-cig.anticorruzione.it/cig/9754940F22)
- **Saw** 2022-08-25: INVITALIA, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_103 in the final ranking, admitted and funded (window I) First-window proposal: the first-window ranking was approved by decree no. 594 of 24 Aug 2022 and announced by the ministry  (M2C4-I4.2_103). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2023-06-28, 307 days later: AZIENDA MERIDIONALE ACQUE MESSINA SPA, INTERVENTI DI RAZIONALIZZAZIONE, EFFICIENTAMENTO E RIDUZIONE DELLE PERDITE DELLE RETI IDRICHE INTERNE DI MESSINA - INTERVENTO M2C4-I4.2_103. [anac:9907060C88](https://dettaglio-cig.anticorruzione.it/cig/9907060C88)
- **Saw** 2022-08-25: BRIANZACQUE SRL, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_082 in the final ranking, admitted and funded (window I) First-window proposal: the first-window ranking was approved by decree no. 594 of 24 Aug 2022 and announced by the ministry  (M2C4-I4.2_082). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2024-08-24.  
  **Happened** 2022-11-21, 88 days later: BRIANZACQUE SRL, Progettazione Esecutiva ed esecuzione "Interventi di sostituzione reti finalizzati alla riduzione delle perdite nelle reti idriche di distribuzione". [ted:643848-2022](https://ted.europa.eu/en/notice/-/detail/643848-2022)
- **Saw** 2023-01-10: Grim Scarl- Gestione Risorse Idriche Molisane -, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_255 in the final ranking, admitted and funded (window II) (M2C4-I4.2_255). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-06-22, 163 days later: Grim Scarl- Gestione Risorse Idriche Molisane -, CIG 9802264C23 - CUP B13F22000160006 progettazione esecutiva e l’esecuzione di lavori relativi a “Digitalizzazione e monitoraggio delle reti di distribuzione idrica ATO Unica Molise. [ted:375723-2023](https://ted.europa.eu/en/notice/-/detail/375723-2023)
- **Saw** 2023-01-10: ACQUE BRESCIANE S.R.L., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_148 in the final ranking, admitted, not funded for lack of funds (window II) (M2C4-I4.2_148). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry admits a water-loss reduction proposal code in its ranking decree, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2024-02-28, 414 days later: ACQUE BRESCIANE S.R.L., RIQUALIFICAZIONE, EFFICIENTAMENTO E RIFACIMENTO DELLE RETI DI DISTRIBUZIONE ACQUEDOTTO E RELATIVE DIRAMAZIONI D'UTENZA FINALIZZATO ALLA RIDUZIONE DELLE PERDITE COMUNI AREA OVEST - AREA EST - DIGITALIZZAZIONE DEISISTEMI IDRICI IN GESTIONE AD ACQUE BRESCIANE PROGETTO PNRR: M2C4-I4.2_148. [anac:B093C1DF33](https://dettaglio-cig.anticorruzione.it/cig/B093C1DF33)

Signals with no tender (false alarms): 2022-08-25 Implementing body named in the ranking row (region: Sicilia) (M2C4-I4.2_005); 2023-01-10 S.I.I. SOCIETA CONSORTILE PER AZIONI (M2C4-I4.2_140); 2023-01-10 COMO ACQUA S.R.L. (M2C4-I4.2_192).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-it-mit-water.jsonl (512 tenders). Thresholds: lab/bench.py, top of file.
