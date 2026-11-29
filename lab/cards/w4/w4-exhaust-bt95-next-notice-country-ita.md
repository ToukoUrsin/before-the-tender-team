# DEAD: TED next-notice field, buyers in ITA

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.96, interval 0.81 to 1.14, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1194 in the file, 979 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 201 of 979 (95% interval 18% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 21%; n=979) |
| Baseline 2: matched organisations without the signal | 9.7% (702 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 0.96 (95% interval 0.81 to 1.14) |
| Lift over matched organisations | 2.11 (95% interval 1.68 to 2.65) |
| Lead time (signal to tender) | median 686.0 days; middle half 372.0 to 1017.0; 100% at least 30 days ahead (n=201) |
| Real tenders in scope | 16382; caught 386 (2.4%); missed 15996 |
| Of those in Viran's dataset | 65 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 994 | 16% (162) | 1.7% (274 of 16382) | 0.97 |
| balanced | 90 | 979 | 21% (201) | 2.4% (386 of 16382) | 0.96 |
| wide | 270 | 841 | 32% (265) | 4.0% (649 of 16382) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 979 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 18% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.81 to 1.14) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.11 (95% interval 1.68 to 2.65) over a baseline of 9.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 686.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-27: before 21% (141 of 685), after 20% (60 of 294)

## Leakage
- Signals with any linked tender: 331. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1194.

## Out of time
- cut 2023-01-27: before 21% (141 of 685), after 20% (60 of 294). Does not hold.

## Organisations
- 567 organisations in the signals, 567 found as buyers in the corpus (474 exact name, 1 by name inside name, 0 by key words, 92 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-10: ASL Roma 2, Procedura aperta per l’acquisizione della fornitura a noleggio di due sistemi automatizzati per l’esecuzione di colorazioni istochimiche | Estimated timing for further notices: Tre anni. | parsed window 2023-11-10..2024-05-10 (relative) (68489-2021). [source](https://ted.europa.eu/en/notice/-/detail/68489-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-05-09.  
  **Happened** 2023-11-24, 1017 days later: ASL Roma 2, PROCEDURA APERTA PER LA FORNITURA A NOLEGGIO DI DURATA TRIENNALE DI SISTEMI MACCHINA-REAGENTI PER LA DIAGNOSTICA RAPIDA DI MICRORGANISMI IN DIVERSI MATERIALI BIOLOGICI. [ted:714374-2023](https://ted.europa.eu/en/notice/-/detail/714374-2023)
- **Saw** 2021-05-12: IRCCS Policlinico Ospedale San Martino, Procedura aperta per la fornitura di un sistema analitico completo automatizzato per l'estrazione di acidi nucleici ad amplificazione PCCR real time ( | Estimated timing for further notices: 12 mesi | parsed window 2022-02-12..2022-08-12 (relative) (237660-2021). [source](https://ted.europa.eu/en/notice/-/detail/237660-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-08-11.  
  **Happened** 2022-02-23, 287 days later: IRCCS Policlinico Ospedale San Martino, fornitura di sistema completo test di biologia molecolare per patologie infettive e patologie trasmissibili per U.O. Igiene. [ted:97412-2022](https://ted.europa.eu/en/notice/-/detail/97412-2022)
- **Saw** 2021-06-22: AMAT Palermo SpA, Fornitura di materiale di ricambio originale e/o equivalente per autobus Bredabus, Bredamenarinibus e Menarinibus — CIG: 875505324B | Estimated timing for further notices: 2022 | parsed window 2022-01-01..2022-12-31 (year) (316126-2021). [source](https://ted.europa.eu/en/notice/-/detail/316126-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-30.  
  **Happened** 2022-06-29, 372 days later: AMAT PALERMO SPA, Fornitura di ricambi Bredamenarinibus – MENARINIBUS – I.I.A. - CIG 92452730A3. [ted:351008-2022](https://ted.europa.eu/en/notice/-/detail/351008-2022)
- **Saw** 2021-08-03: Azienda Ospedaliera S.Croce e Carle, Fornitura,suddivisa in lotti,di dispositivi medici per endoscopia digestiva con impiego in ercp-24mesi-S.C.Gastroenterologia-S.S.Endoscopia Digestiva- | Estimated timing for further notices: Possibile rinnovo per ulteriori 24 mesi | parsed window 2023-05-03..2023-11-03 (relative) (393491-2021). [source](https://ted.europa.eu/en/notice/-/detail/393491-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-01.  
  **Happened** 2023-06-20, 686 days later: Azienda Ospedaliera S.Croce e Carle, Fornitura, suddivisa in lotti, di dispositivi medici (comprensivi di pompe infusionali) - farmaci chemioterapici antiblastici - AIC 4 - Gara n. 9112292 - Cig Vari. [ted:365641-2023](https://ted.europa.eu/en/notice/-/detail/365641-2023)
- **Saw** 2022-10-05: Fondazione "Istituto G.Giglio di Cefalù", ornitura triennale , con eventuale opzione di rinnovo biennale, di dispositivi per Ortopedia-Traumatologia, in 108 lotti e comodato d’uso di una colon | Estimated timing for further notices: tre anni | parsed window 2025-07-05..2026-01-05 (relative) (543161-2022). [source](https://ted.europa.eu/en/notice/-/detail/543161-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-03.  
  **Happened** 2025-11-05, 1127 days later: Fondazione Istituto G. Giglio di Cefalù, gara  aperta per l’appalto della fornitura, fino al 30/10/2028, di guanti in nitrile monouso non sterili per la Fondazione Ospedale G. Giglio di Cefalù. [ted:730841-2025](https://ted.europa.eu/en/notice/-/detail/730841-2025)

Signals with no tender (false alarms): 2023-01-20 ConSer V.C.O. S.p.A. (35820-2023); 2021-01-18 Comune di Perugia — S.O. contratti e semplificazione — Vicesegretario (22622-2021); 2022-02-25 Azienda USL Roma 3 (102504-2022).
Tenders with no signal (misses): [ted:824816-2026](https://ted.europa.eu/en/notice/-/detail/824816-2026) 2026-11-27; [ted:825951-2026](https://ted.europa.eu/en/notice/-/detail/825951-2026) 2026-11-27; [ted:826364-2026](https://ted.europa.eu/en/notice/-/detail/826364-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
