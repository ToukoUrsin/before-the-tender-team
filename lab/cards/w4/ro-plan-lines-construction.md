# PARTIAL: Romania: PAAP lines for construction works (CPV 45)

**Idea.** The buyer must publish its annual procurement plan (PAAP) in SEAP; each plan line with a published procedure is a tender announced in advance.
**Rule.** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SEAP public list of annual procurement plans (PAAP), every published version

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (6 of 22 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (27% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 27.0 days (need 30))

| | |
|---|---|
| Signals | 89 in the file, 86 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 15 of 86 (95% interval 11% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 23% (19 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 3.37 (95% interval 2.27 to 5.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 22 codes ever seen in a notice |
| Lead time (signal to tender) | median 27.0 days; middle half 10.5 to 63.0; 47% at least 30 days ahead (n=15) |
| Real tenders in scope | 376; caught 16 (4.3%); missed 360 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 89 | 18% (16) | 4.3% (16 of 376) | 1.22 |
| balanced | 365 | 86 | 17% (15) | 4.3% (16 of 376) | n/a |
| wide | 540 | 64 | 17% (11) | 4.3% (16 of 376) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 86 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 11% to 27% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 6 of 22 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 27% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 27.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-08: before 17% (10 of 60), after 19% (5 of 26)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 27%.
- Hits inside 7 days: 3 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 22; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-05-08: before 17% (10 of 60), after 19% (5 of 26). Holds.

## Organisations
- 19 organisations in the signals, 19 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 14 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-14: JUDETUL GIURGIU, Execuție lucrări pentru obiectivul: ,,Modernizarea drumului județean DJ 504, Giurgiu-Vieru- Putineiu-Gogoșari - limita județ Teleorman, sectoare km 3+263 - 9+473; km 10+753 - 20+200” (PAAPD1539424; Licitatie deschisa; planned start 2025-02-14) (ROPAAP-4938042-2025-PAAPD1539424). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100187816)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-02-14.  
  **Happened** 2025-02-24, 10 days later: JUDETUL GIURGIU, ,,Modernizarea drumului județean DJ 504, Giurgiu-Vieru- Putineiu-Gogoșari - limita județ Teleorman, sectoare km 3+263 - 9+473; km 10+753 - 20+200”. [seap:CN1078111](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100191368)
- **Saw** 2025-02-28: ORASUL FLAMANZI, Lucrări pentru obiectivul de investiții ,,CAPACITĂȚI DE PRODUCERE ENERGIE DIN SURSE REGENERABILE DE ENERGIE PENTRU CONSUM PROPRIU ÎN ORAȘUL FLĂMÂNZI” (PAAPD1542235; Procedura simplificata; planned start 2025-03-14) (ROPAAP-3372173-2025-PAAPD1542235). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100188477)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-02-28.  
  **Happened** 2025-03-27, 27 days later: ORASUL FLAMANZI, Lucrari executie sistem fotovoltaic in cadrul proiectului cu titlul ,,CAPACITĂȚI DE PRODUCERE ENERGIE DIN SURSE REGENERABILE DE ENERGIE PENTRU CONSUM PROPRIU ÎN ORAȘUL FLĂMÂNZI”. [seap:SCN1160580](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100222982)
- **Saw** 2025-02-28: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, NSIP 3AF35023 - ”Asigurare facilități depozitare materiale speciale” în cazarma 888 Mihail Kogălniceanu (PAAPD1542206; Licitatie restransa; planned start 2025-02-28) (ROPAAP-48253059-2025-PAAPD1542206). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100188470)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-02-28.  
  **Happened** 2025-03-03, 3 days later: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, NSIP 3AF35023  - ”Asigurare facilități depozitare materiale speciale” în cazarma 888 Mihail Kogălniceanu. [seap:CN1078441](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100191717)
- **Saw** 2025-05-08: Compania APA Brasov, Statii de pomapre a apelor reziduale- Reabilitare SPAU Rupea , Homorod,Harman , Sanpetru,Mari capacitati SPAU Pasunii (PAAPD1525206; Procedura simplificata; planned start 2025-01-29) (ROPAAP-R1096128-2025-PAAPD1525206). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100192655)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-05-08.  
  **Happened** 2025-07-15, 68 days later: Compania APA Brasov, Lucrari de reabilitare statii de pompare apa uzata in Harman si Sanpetru.. [seap:SCN1165364](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100228331)
- **Saw** 2025-05-12: Directia Generala pentru Evidenta Persoanelor, Servicii de proiectare si executie lucrări la obiectivul de investitii  Modernizare DATA CENTER (PAAPD1559040; Procedura simplificata; planned start 2025-05-12) (ROPAAP-26362870-2025-PAAPD1559040). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100192736)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-05-12.  
  **Happened** 2025-07-14, 63 days later: Directia Generala pentru Evidenta Persoanelor, Servicii de proiectare și executie lucrari privind realizarea obiectivului de investitii ” Modernizare Data Center" din cadrul Direcției Generale pentru Evidența Persoanelor din str. Obcina Mare nr. 2, sector 6, Bucureşti.. [seap:SCN1165304](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100228267)

Signals with no tender (false alarms): 2025-05-08 Compania APA Brasov (ROPAAP-R1096128-2025-PAAPD1525172); 2025-05-08 Compania APA Brasov (ROPAAP-R1096128-2025-PAAPD1525337); 2025-09-24 DIRECTIA GENERALA REGIONALA A FINANTELOR PUBLICE BRASOV (ROPAAP-4317495-2025-PAAPD1566454).
Tenders with no signal (misses): [seap:SCN1182686](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247980) 2026-11-27; [seap:CN1098674](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100214624) 2026-11-25; [seap:SCN1182396](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247627) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-12-02 to 2026-11-27; plus lab/corpus_extra/w4pe-ro-seap-notices.jsonl (485 tenders). Thresholds: lab/bench.py, top of file.
