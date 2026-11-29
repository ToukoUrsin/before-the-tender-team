# PARTIAL: Romania: annual plan (PAAP) lines with a published procedure (SEAP)

**Idea.** The buyer must publish its annual procurement plan (PAAP) in SEAP; each plan line with a published procedure is a tender announced in advance.
**Rule.** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SEAP public list of annual procurement plans (PAAP), every published version

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (9 of 51 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 22.0 days (need 30))

| | |
|---|---|
| Signals | 266 in the file, 256 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 41 of 256 (95% interval 12% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 18% (17 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 3.93 (95% interval 2.98 to 5.17) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 9 of 51 codes ever seen in a notice |
| Lead time (signal to tender) | median 22.0 days; middle half 6.0 to 65.0; 44% at least 30 days ahead (n=41) |
| Real tenders in scope | 419; caught 42 (10%); missed 377 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 265 | 14% (36) | 8.6% (36 of 419) | 1.38 |
| balanced | 365 | 256 | 16% (41) | 10% (42 of 419) | n/a |
| wide | 540 | 152 | 18% (27) | 10% (42 of 419) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 256 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 12% to 21% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 9 of 51 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 22.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-30: before 16% (30 of 184), after 15% (11 of 72)

## Leakage
- Signals with any linked tender: 51. Tender on or before the signal (and none after): 9. Same procedure as the signal: 0. Share not ahead: 18%.
- Hits inside 7 days: 11 (27%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 51; already in a notice on or before the signal date: 9; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-30: before 16% (30 of 184), after 15% (11 of 72). Holds.

## Organisations
- 29 organisations in the signals, 29 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 22 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-28: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, NSIP 2018/3AF35021-00 ”Asigurare platformă parcare aeronave” Mihail Kogalniceanu (PAAPD1541590; Licitatie restransa; planned start 2025-02-27) (ROPAAP-48253059-2025-PAAPD1541590). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100188470)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-02-28.  
  **Happened** 2025-03-03, 3 days later: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, NSIP 3AF35021 ”Asigurare platformă parcare aeronave” în cazarma 888 Mihail Kogălniceanu. [seap:CN1078400](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100191677)
- **Saw** 2025-03-04: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, COD PROIECT: 2022-I-2866 D -  "LUCRĂRI DE REABILITARE DRUMURI, REȚEA DE ILUMINAT PERIMETRALĂ ȘI ÎMPREJMUIRI ÎN CAZARMA 2866 MAMAIA SAT" (PAAPD1542945; Licitatie deschisa; planned start 2025-03-31) (ROPAAP-48253059-2025-PAAPD1542945). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100188631)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-03-04.  
  **Happened** 2025-03-10, 6 days later: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, "LUCRĂRI DE REABILITARE DRUMURI, REȚEA DE ILUMINAT PERIMETRALĂ ȘI ÎMPREJMUIRI ÎN CAZARMA 2866 MAMAIA SAT". [seap:CN1078720](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100192062)
- **Saw** 2025-04-07: Midia Green Energy S.A., Realizare capacității de stocare a energiei electrice (baterii) pentru 2,15 MWh la CEF Midia de 3 MWp (PAAPD1550691; Licitatie deschisa; planned start 2025-07-01) (ROPAAP-RO14325363-2025-PAAPD1550691). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100190626)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-04-07.  
  **Happened** 2025-10-14, 190 days later: Midia Green Energy S.A., Realizare capacității de stocare a energiei electrice (baterii) pentru 2,15 MWh la CEF Midia de 3 MWp (Furnizare de echipamente de stocare a energiei electrice, inclusiv proiectare, montaj mecanic si punerea in funcțiune). [seap:CN1086394](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100201279)
- **Saw** 2025-07-01: MUNICIPIUL BACAU, Servicii de proiectare faza DALI pentru ob.de inv. "Reabilitare si modernizare pasaj gara", aplicatie POR 2021-2027 (PAAPD1564984; Procedura simplificata; planned start 2025-06-13) (ROPAAP-R4278337-2025-PAAPD1564984). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100194794)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-07-01.  
  **Happened** 2025-09-04, 65 days later: MUNICIPIUL BACAU, Servicii de proiectare – faza DALI pentru obiectivul de investiţii “Reabilitare si modernizare pasaj gara, aplicatie POR 2021-2027”. [seap:SCN1167534](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100230914)
- **Saw** 2025-10-28: Directia Generala pentru Evidenta Persoanelor, Furnizare echipamente IT (PAAPD1574751; Licitatie deschisa; planned start 2025-11-03) (ROPAAP-26362870-2025-PAAPD1574751). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100199187)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-10-28.  
  **Happened** 2025-11-19, 22 days later: Directia Generala pentru Evidenta Persoanelor, Furnizare echipamente IT. [seap:CN1087545](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100202501)

Signals with no tender (false alarms): 2025-05-08 Compania APA Brasov (ROPAAP-R1096128-2025-PAAPD1525029); 2025-07-01 MUNICIPIUL BACAU (ROPAAP-R4278337-2025-PAAPD1565001); 2025-05-28 Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța (ROPAAP-48253059-2025-PAAPD1561070).
Tenders with no signal (misses): [seap:SCN1182686](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247980) 2026-11-27; [seap:CN1098674](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100214624) 2026-11-25; [seap:SCN1182396](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247627) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-12-02 to 2026-11-27; plus lab/corpus_extra/w4pe-ro-seap-notices.jsonl (485 tenders). Thresholds: lab/bench.py, top of file.
