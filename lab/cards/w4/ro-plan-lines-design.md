# PARTIAL: Romania: PAAP lines for design and engineering services (CPV 71)

**Idea.** The buyer must publish its annual procurement plan (PAAP) in SEAP; each plan line with a published procedure is a tender announced in advance.
**Rule.** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SEAP public list of annual procurement plans (PAAP), every published version

**Verdict: PARTIAL.** fails: enough signals (29 scoreable signals (need 30)); fails: hit rate (17%, 95% interval 7.6% to 35% (lower end must reach 10%)); fails: lead time (median 6.0 days (need 30)); fails: holds after the cut date (cut 2025-06-30: before 31% (5 of 16), after 0% (0 of 13))

| | |
|---|---|
| Signals | 31 in the file, 29 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 5 of 29 (95% interval 7.6% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0% (10 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 49.00 (95% interval 3.12 to 769.47) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 5 codes ever seen in a notice |
| Lead time (signal to tender) | median 6.0 days; middle half 1.0 to 180.0; 40% at least 30 days ahead (n=5) |
| Real tenders in scope | 275; caught 5 (1.8%); missed 270 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 31 | 13% (4) | 1.5% (4 of 275) | 0.88 |
| balanced | 365 | 29 | 17% (5) | 1.8% (5 of 275) | n/a |
| wide | 540 | 13 | 38% (5) | 1.8% (5 of 275) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 29 scoreable signals (need 30)
- FAIL **hit rate**: 17%, 95% interval 7.6% to 35% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 5 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 6.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-30: before 31% (5 of 16), after 0% (0 of 13)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (60%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-30: before 31% (5 of 16), after 0% (0 of 13). Does not hold.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 7 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-04: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, COD PROIECT: 2022-I-2866 D -  "LUCRĂRI DE REABILITARE DRUMURI, REȚEA DE ILUMINAT PERIMETRALĂ ȘI ÎMPREJMUIRI ÎN CAZARMA 2866 MAMAIA SAT" (PAAPD1542945; Licitatie deschisa; planned start 2025-03-31) (ROPAAP-48253059-2025-PAAPD1542945). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100188631)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-03-04.  
  **Happened** 2025-03-10, 6 days later: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, "LUCRĂRI DE REABILITARE DRUMURI, REȚEA DE ILUMINAT PERIMETRALĂ ȘI ÎMPREJMUIRI ÎN CAZARMA 2866 MAMAIA SAT". [seap:CN1078720](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100192062)
- **Saw** 2025-03-17: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, ”REABILITAREA PAVILIOANELOR C2 SI T1 DIN CAZARMA 2979 MEDGIDIA” - cod de investiție imobiliară 2022-C/I-2979" (PAAPD1544828; Licitatie deschisa; planned start 2025-03-21) (ROPAAP-48253059-2025-PAAPD1544828). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100189313)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-03-17.  
  **Happened** 2025-03-18, 1 days later: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, ”REABILITAREA PAVILIOANELOR C2 SI T1 DIN CAZARMA 2979 MEDGIDIA” - cod de investiție imobiliară 2022-C/I-2979. [seap:CN1079019](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100192509)
- **Saw** 2025-04-01: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, ”REALIZARE CONSTRUCȚII ȘI AMENAJĂRI ÎN CAZARMA 3613  MIHAI VITEAZU” - cod proiect 2020-I-3613 (PAAPD1549428; Licitatie deschisa; planned start 2025-04-10) (ROPAAP-48253059-2025-PAAPD1549428). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100190442)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-04-01.  
  **Happened** 2025-04-02, 1 days later: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, Cod proiect: 2020 – I – 3613 - ”Realizare construcții și amenajări în cazarma 3613 - Mihai Viteazu. [seap:CN1079700](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100193571)
- **Saw** 2025-04-04: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, „REABILITAREA PAVILIONULUI V-BAZIN DE INOT DIN CAZARMA 870 MANGALIA”- cod de investiție imobiliară 2022-C/I-870 (PAAPD1550742; Licitatie deschisa; planned start 2025-04-07) (ROPAAP-48253059-2025-PAAPD1550742). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100190639)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-04-04.  
  **Happened** 2025-11-14, 224 days later: Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța, 2022-C/I-870 Mangalia - Reabilitarea pavilionului V - bazin inot din  cazarma 870 Mangalia (proiectare și execuție). [seap:CN1087467](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100202422)
- **Saw** 2025-05-08: Compania APA Brasov, SERVICII DE CONSILIERE SI DE CONSULTANTA IN INGINERIE - STUDIU FEZABILITATE SI CS PENTRU FITOREMEDIERE SI INCHIDERE COMPARTIMENT 2 SI 3 (PAAPD1525073; Procedura simplificata; planned start 2025-01-30) (ROPAAP-R1096128-2025-PAAPD1525073). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100192655)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-05-08.  
  **Happened** 2025-11-04, 180 days later: Compania APA Brasov, Servicii de proiectare tehnica - inchidere in situ a compartimentului nr.1 si fitoremedierea compartimentelor 2 si 3 epuizate ale depozitului de namol de epurare apartinand Companiei Apa Brasov. [seap:SCN1169681](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100233307)

Signals with no tender (false alarms): 2024-12-30 ADMINISTRATIA PENTRU SANATATE SI EDUCATIE A MUNICIPIULUI TIMISOARA (ROPAAP-45858102-2025-PAAPD1526320); 2025-07-01 MUNICIPIUL BACAU (ROPAAP-R4278337-2025-PAAPD1564987); 2025-11-21 Ministerul Apărarii Naționale - Unitatea Militară 02311 Constanța (ROPAAP-48253059-2025-PAAPD1576837).
Tenders with no signal (misses): [seap:SCN1182686](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247980) 2026-11-27; [seap:CN1098674](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100214624) 2026-11-25; [seap:SCN1182396](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247627) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-12-02 to 2026-11-27; plus lab/corpus_extra/w4pe-ro-seap-notices.jsonl (485 tenders). Thresholds: lab/bench.py, top of file.
