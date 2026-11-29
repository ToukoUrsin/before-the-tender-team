# PROVEN: Interreg 2021-27 cross-border programmes: project number in the programme list of selected projects (13 programmes)

**Idea.** When a cross-border programme lists a selected project with its number, the partners quote that number in the tenders that spend the grant.
**Rule.** If an Interreg 2021-27 cross-border project is listed with its project number in a programme list of selected or contracted projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.)
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Interreg programme websites (RO-HU, RO-BG, RO-UA, RO-MD, RO-RS, PL-UA, PL-SK, PL-SN, HU-SK, HU-HR, BG-TR, BG-MK, BG-RS)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 861 in the file, 463 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 87 of 463 (95% interval 15% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 8 of 150 codes ever seen in a notice |
| Lead time (signal to tender) | median 313.0 days; middle half 206.5 to 404.0; 99% at least 30 days ahead (n=87) |
| Real tenders in scope | 311394; caught 334 (0.1%); missed 311060 |
| Of those in Viran's dataset | 2046 in scope, 3 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 540 | 12% (66) | 0.1% (191 of 311394) | n/a |
| balanced | 540 | 463 | 19% (87) | 0.1% (334 of 311394) | n/a |
| wide | 730 | 234 | 18% (41) | 0.1% (436 of 311394) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 463 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 15% to 23% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 7 of 138 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 313.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-14: before 19% (62 of 329), after 19% (25 of 134)

## Leakage
- Signals with any linked tender: 138. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 4.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 147. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 150; already in a notice on or before the signal date: 8; only ever in awards, direct awards or prior notices (no call): 12.

## Out of time
- cut 2025-01-14: before 19% (62 of 329), after 19% (25 of 134). Holds.

## Organisations
- 4 organisations in the signals, 0 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-18: lead partner named in the list (name not extracted), signal (HUSK/2302/1.2/082). [source](https://web.archive.org/web/20240418022153/https://www.skhu.eu/_download?id=660c015b369103f7320fb264)  
  **Predicted** If an Interreg 2021-27 cross-border project is listed with its project number in a programme list of selected or contracted projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2025-10-10.  
  **Happened** 2025-05-26, 403 days later: Észak-magyarországi Vízügyi Igazgatóság, Dél-Borsodi Tisza jobb parti hullámtér rendezése. [ted:339244-2025](https://ted.europa.eu/en/notice/-/detail/339244-2025)
- **Saw** 2024-04-20: lead partner named in the list (name not extracted), signal (PLUA.02.01-IP.01-0119/23). [source](https://web.archive.org/web/20240420080959/https://pl-ua.eu/files/uploads/pages_en/pbu2021-2027/I%20nab%C3%B3r/PL_UA%20I%20nab%C3%B3r%20ZDROWIE%20-%20PL%20zestawienie.pdf)  
  **Predicted** If an Interreg 2021-27 cross-border project is listed with its project number in a programme list of selected or contracted projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2025-10-12.  
  **Happened** 2025-02-27, 313 days later: Uniwersytecki Szpital Kliniczny Nr 1 w Lublinie, Zakup aparatury i sprzętu medycznego na potrzeby Centrum Diagnostyki i Leczenia Chorób Nowotworowych Skóry w ramach projektu pn.: „HEALTH BRIDGES: Establishment of a cross-border telemedicine diagnostics and therapeutic platform for doctors and patients” realizowanego w ramach Programu Interreg NEXT Polska – Ukraina 2021-2027, nr PLUA.02.01-IP.01-0119/23
Nr postępowania: EO/TA 2722/IX/25. [ted:130441-2025](https://ted.europa.eu/en/notice/-/detail/130441-2025)
- **Saw** 2024-05-21: lead partner named in the list (name not extracted), signal (ROBG00090). [source](https://interregviarobg.eu/assets/2024/03/list-of-selected-projects.XLSX)  
  **Predicted** If an Interreg 2021-27 cross-border project is listed with its project number in a programme list of selected or contracted projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2025-11-12.  
  **Happened** 2024-10-10, 142 days later: REGIA AUTONOMA "ADMINISTRATIA FLUVIALA A DUNARII DE JOS" GALATI, Furnizare nave tehnice pentru semnalizare costiera. [ted:610553-2024](https://ted.europa.eu/en/notice/-/detail/610553-2024)
- **Saw** 2024-11-14: lead partner named in the list (name not extracted), signal (ROHU00083). [source](https://interreg-rohu.eu/wp-content/uploads/2024/11/List-of-projects-selected_Priority-1_SO_2.2_2.4_2.7_1stOC_public-Corrected.xlsx)  
  **Predicted** If an Interreg 2021-27 cross-border project is listed with its project number in a programme list of selected or contracted projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-05-08.  
  **Happened** 2025-06-06, 204 days later: Hortobágyi Nemzeti Park Igazgatóság, Biotikai felmérés ROHU00083. [ted:366548-2025](https://ted.europa.eu/en/notice/-/detail/366548-2025)
- **Saw** 2025-01-14: lead partner named in the list (name not extracted), signal (ROHU00259). [source](https://interreg-rohu.eu/wp-content/uploads/2025/01/Annex-1_Lists-of-projects-selected-for-support-under-Priority-2-public.xlsx)  
  **Predicted** If an Interreg 2021-27 cross-border project is listed with its project number in a programme list of selected or contracted projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-07-08.  
  **Happened** 2026-04-10, 451 days later: Hódmezővásárhelyi-Makói Egészségügyi Ellátó Központ, ROHU00259 Orvosi eszközök beszerzése. [ted:245039-2026](https://ted.europa.eu/en/notice/-/detail/245039-2026)

Signals with no tender (false alarms): 2023-09-24 lead partner named in the list (name not extracted) (RORS00004); 2024-08-31 lead partner named in the list (name not extracted) (PLUA.02.01-IP.01-0002/24); 2025-01-13 lead partner named in the list (name not extracted) (RORS00127).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Interreg 2021-27 family", "n_signals": 540, "hit_rate": 0.2556, "median_lead_days": 300, "baseline": 0.0, "verdict": "PROVEN", "text": "138 of 540 numbers listed by 2025-11-30 followed by a TED competition notice; placebo 0 of 436"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
