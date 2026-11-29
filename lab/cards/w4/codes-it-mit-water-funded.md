# PARTIAL: Italy: infrastructure ministry water-loss project codes (funded proposals, dated by funding decree), then a competitive procedure quoting the code

**Idea.** The infrastructure ministry ranks proposals of water utilities for leak-reduction and smart-metering projects under a code like M2C4-I4.2_072; the utility quotes the code when it tenders meters, district metering, pipe works and engineering.
**Rule.** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a competitive tender quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero delle infrastrutture e dei trasporti, dams and water infrastructure directorate: ranking decrees of the call for water-loss reduction projects (recovery plan M2C4 investment 4.2)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: the code is not in tenders before the signal (8 of 34 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-01-10: before 61% (20 of 33), after 12% (8 of 64))

| | |
|---|---|
| Signals | 97 in the file, 97 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 28 of 97 (95% interval 21% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 10 of 65 codes ever seen in a notice |
| Lead time (signal to tender) | median 135.0 days; middle half 86.8 to 167.0; 96% at least 30 days ahead (n=28) |
| Real tenders in scope | 66155; caught 120 (0.2%); missed 66035 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 97 | 29% (28) | 0.2% (120 of 66155) | n/a |
| balanced | 730 | 97 | 29% (28) | 0.2% (120 of 66155) | n/a |
| wide | 1095 | 33 | 61% (20) | 0.2% (120 of 66155) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 97 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 21% to 39% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 8 of 34 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 33 of 97 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 135.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-10: before 61% (20 of 33), after 12% (8 of 64)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 18%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 33. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 65; already in a notice on or before the signal date: 10; only ever in awards, direct awards or prior notices (no call): 31.

## Out of time
- cut 2023-01-10: before 61% (20 of 33), after 12% (8 of 64). Does not hold.

## Organisations
- 69 organisations in the signals, 54 found as buyers in the corpus (54 exact name, 0 by name inside name, 0 by key words, 0 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-10: VIVA SERVIZI S.P.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_216 funded (decree no. 1 of 10 Jan 2023) (M2C4-I4.2_216). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-05-19, 129 days later: VIVA SERVIZI S.P.A., LAVORI DI RIPARAZIONE PERDITE - REALIZZAZIONE CAMERETTE PER PRV E MISURATORI - SOSTITUZIONI PRESE NELL'AMBITO DEL PROGETTO PNRR M2C4-I4.2_216. [anac:98174797F5](https://dettaglio-cig.anticorruzione.it/cig/98174797F5)
- **Saw** 2023-01-10: GAIA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_057 funded (decree no. 1 of 10 Jan 2023) (M2C4-I4.2_057). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-03-21, 70 days later: GAIA S.p.A., Avviso di consultazione preliminare di mercato, ai sensi dell’art. 66 D.Lgs n.50/2016 al fine di verificare l’esistenza sul mercato di soluzioni idonee a soddisfare le esigenze di GAIA S.p.A... [ted:167992-2023](https://ted.europa.eu/en/notice/-/detail/167992-2023)
- **Saw** 2023-01-10: BRIANZACQUE SRL, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_082 funded (decree no. 1 of 10 Jan 2023) (M2C4-I4.2_082). [source](https://dgdighe.mit.gov.it:5001/$DatiCmsUtente/Investimenti/Misura_4-2/PNRR-M2C4-I4.2_Decreto%20n.%201%20del%2010%20gennaio%202023.pdf)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a competitive tender quoting that code within 1095 days. Window closes 2025-01-09.  
  **Happened** 2023-06-29, 170 days later: BRIANZACQUE S.R.L., SERVIZIO DI SORVEGLIANZA E ASSISTENZA ARCHEOLOGICA DEGLI SCAVI NEGLI INTERVENTI DI SOSTITUZIONE RETI FINALIZZATI ALLA RIDUZIONE DELLE PERDITE NELLE RETI IDRICHE DI DISTRIBUZIONE NELL'AMBITO DELL'INTERVENTO PNRR BRIANZACQUE S.R.L. 'M2C4-I4.2_082'. [anac:99151375E4](https://dettaglio-cig.anticorruzione.it/cig/99151375E4)
- **Saw** 2024-05-07: PAVIA ACQUE SRL, Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_198 funded (decree of 6 May 2024, extra funds) (M2C4-I4.2_198). [source](https://www.mit.gov.it/comunicazione/news/pnrr-mit-19-miliardi-103-interventi-ridurre-le-perdite-idriche)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a competitive tender quoting that code within 1095 days. Window closes 2026-05-07.  
  **Happened** 2024-08-01, 86 days later: PAVIA ACQUE SRL, PNRR M2C4-I4.2_198 DIGITALIZZAZIONE. FORNITURA DI ATTREZZATURE DI LAVORO PER ALLESTIMENTO N. 2 AUTOMEZZI PER RICERCA PERDITE IDRICHE.. [anac:B2A81B0BE7](https://dettaglio-cig.anticorruzione.it/cig/B2A81B0BE7)
- **Saw** 2024-05-07: HERA S.p.A., Infrastructure ministry call for water-loss reduction projects (recovery plan M2C4 investment 4.2): proposal M2C4-I4.2_100 funded (decree of 6 May 2024, extra funds) (M2C4-I4.2_100). [source](https://www.mit.gov.it/comunicazione/news/pnrr-mit-19-miliardi-103-interventi-ridurre-le-perdite-idriche)  
  **Predicted** If the Italian infrastructure ministry funds a water-loss reduction proposal code, expect a competitive tender quoting that code within 1095 days. Window closes 2026-05-07.  
  **Happened** 2024-10-21, 167 days later: HERA S.p.A., Procedura aperta per la conclusione di accordi quadro per l’affidamento delle prestazioni connesse al servizio di raccolta dei dati di lettura e di esecuzione delle prestazioni tecniche sui gruppi di misura acqua, gas, teleriscaldamento, energia elettrica ed eventuali ulteriori settori merceologici, nel territorio gestito dalle società del Gruppo Hera, suddivisa in n. 2 Lotti.. [ted:635078-2024](https://ted.europa.eu/en/notice/-/detail/635078-2024)

Signals with no tender (false alarms): 2023-01-10 ACQUA NOVARA.VCO S.P.A. (M2C4-I4.2_013); 2024-05-07 Implementing body named in the ranking row (region: see decree) (M2C4-I4.2_150); 2024-05-07 Implementing body named in the ranking row (region: Veneto) (M2C4-I4.2_196).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-it-mit-water.jsonl (512 tenders). Thresholds: lab/bench.py, top of file.
