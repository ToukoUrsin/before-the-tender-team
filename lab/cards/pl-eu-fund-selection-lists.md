# PARTIAL: Poland: EU-fund project numbers on dated selection lists (FENG, FENX, FERS, KPO)

**Idea.** When a Polish funding body publishes a list of projects selected for funding, each project number on it is a coming purchase by the applicant, and the tender quotes the same number.
**Rule.** If a project number is on a published selection list, expect a TED contract notice quoting the same number within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** selection and ranking lists of Polish funding bodies (gov.pl attachments, opi.org.pl, parp.gov.pl, abm.gov.pl and others): 340 documents fetched, project numbers read with pdftotext

**Verdict: PARTIAL.** fails: hit rate (5.2%, 95% interval 3.9% to 6.8% (lower end must reach 10%))

| | |
|---|---|
| Signals | 2084 in the file, 931 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.2%: 48 of 931 (95% interval 3.9% to 6.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 84% (organisation level; after the signal: 74%; n=54) |
| Baseline 2: matched organisations without the signal | 74% (407 control organisations) |
| Same organisations, same length of time just before the signal | 83% |
| Lift over random days | 0.88 (95% interval 0.73 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.80 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 92 codes ever seen in a notice |
| Lead time (signal to tender) | median 186.5 days; middle half 134.2 to 296.0; 92% at least 30 days ahead (n=48) |
| Real tenders in scope | 18253; caught 347 (1.9%); missed 17906 |
| Of those in Viran's dataset | 68 in scope, 1 caught |

## What to tune: which lists count: selected only, or also application-stage and rejection lists
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["selected"] | 264 | 9.1% (24) | 0.5% (88 of 18253) | 0.92 |
| balanced | ["selected", "ranked_or_applied"] | 931 | 5.2% (48) | 1.9% (347 of 18253) | 0.88 |
| wide | ["selected", "ranked_or_applied", "listed_negative"] | 1070 | 4.5% (48) | 1.9% (347 of 18253) | 0.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 931 scoreable signals (need 30)
- FAIL **hit rate**: 5.2%, 95% interval 3.9% to 6.8% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 85 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.88 (95% interval 0.73 to 1.08) over a baseline of 84%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 195 of 2084 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 186.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-17: before 4.8% (44 of 916), after 27% (4 of 15)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 195. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 92; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 7.

## Out of time
- cut 2025-04-17: before 4.8% (44 of 916), after 27% (4 of 15). Holds.

## Organisations
- 450 organisations in the signals, 173 found as buyers in the corpus (135 exact name, 16 by name inside name, 22 by key words, 0 by national id); 277 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-11: Instytut Chemii Bioorganicznej Polskiej Akademii Nauk, System mobilnych sensorów kwantowych z zegarami optycznymi zintegrowanych w sieciach telekomunikacyjnych Q-ChronoS | list: Lista-projektow-wybranych-do-II-etapu-oceny-inst.-sieciowe.pdf (FENG.02.04-IP.04-0024/24). [source](https://opi.org.pl/feng/wp-content/uploads/2024/10/Lista-projektow-wybranych-do-II-etapu-oceny-inst.-sieciowe.pdf)  
  **Predicted** If a project number is on a published selection list, expect a TED contract notice quoting the same number within 540 days of the list. Window closes 2026-04-04.  
  **Happened** 2025-11-10, 395 days later: Uniwersytet Mikołaja Kopernika w Toruniu, Dostawa: Część 1 – przenośnego optycznego grzebienia częstotliwości optycznej; Część 2 – ultrastabilnego i ultrawąskiego ciągłego lasera zegarowego wraz z układem ultrastabilnej wnęki optycznej.. [ted:743791-2025](https://ted.europa.eu/en/notice/-/detail/743791-2025)
- **Saw** 2024-12-05: applicant not extracted from the list (see url), list: "Lista_przedsiewzie___skierowanych_do_oceny_merytorycznej_2024_ABM_4_KPO_05_11_2024.pdf" (KPOD.07.07-IW.07-0263/24). [source](https://abm.gov.pl/download/1/8677/Listaprzedsiewzieskierowanychdoocenymerytorycznej2024ABM4KPO05112024.pdf)  
  **Predicted** If a project number is on a published selection list, expect a TED contract notice quoting the same number within 540 days of the list. Window closes 2026-05-29.  
  **Happened** 2025-06-04, 181 days later: Politechnika Wrocławska, SZP/243-113/2025 System do zarządzania badaniami klinicznymi w ramach projektu „Utworzenie Centrum Wsparcia Badań Klinicznych i Medycyny Translacyjnej  integrującego ośrodki kliniczne Dolnego Śląska”. [ted:358767-2025](https://ted.europa.eu/en/notice/-/detail/358767-2025)
- **Saw** 2024-12-05: applicant not extracted from the list (see url), list: "Lista_przedsiewzie___skierowanych_do_oceny_merytorycznej_2024_ABM_4_KPO_05_11_2024.pdf" (KPOD.07.07-IW.07-0270/24). [source](https://abm.gov.pl/download/1/8677/Listaprzedsiewzieskierowanychdoocenymerytorycznej2024ABM4KPO05112024.pdf)  
  **Predicted** If a project number is on a published selection list, expect a TED contract notice quoting the same number within 540 days of the list. Window closes 2026-05-29.  
  **Happened** 2025-03-20, 105 days later: 1 Wojskowy Szpital Kliniczny z Polikliniką SPZOZ w Lublinie, Dostawa serwerów oraz wyposażenia IT na potrzeby utworzenia CWBK w 1 WSzKzP SPZOZ w Lublinie. [ted:181594-2025](https://ted.europa.eu/en/notice/-/detail/181594-2025)
- **Saw** 2025-02-28: applicant not extracted from the list (see url), list: 1_Lista_przedsięwzięć_ocenionych_pozytywnie_i_rekomendowanych_do_objęcia_wsparciem.pdf (KPOD.07.08-IP.10-0141/24). [source](https://www.gov.pl/attachment/61862a35-f875-4e61-8918-a3b823976096)  
  **Predicted** If a project number is on a published selection list, expect a TED contract notice quoting the same number within 540 days of the list. Window closes 2026-08-22.  
  **Happened** 2025-12-19, 294 days later: SZPITAL POWIATOWY W ZAMBROWIE SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, Dostawa urządzeń medycznych. [ted:847102-2025](https://ted.europa.eu/en/notice/-/detail/847102-2025)
- **Saw** 2025-03-10: applicant not extracted from the list (see url), list: Załącznik_nr_12_-_SOLO_I_-_Lista_przedsięwzięć_ocenionych_pozytywnie_i_rekomendowanych_do_objęcia_wsparciem_(2 (KPOD.07.02-IP.10-0154/24). [source](https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa)  
  **Predicted** If a project number is on a published selection list, expect a TED contract notice quoting the same number within 540 days of the list. Window closes 2026-09-01.  
  **Happened** 2025-04-16, 37 days later: Samodzielny Publiczny Specjalistyczny Szpital Zachodni im. św. Jana Pawła II w Grodzisku Mazowieckim, Roboty budowlane i prace instalacyjne związane z rozbudową Bloku Operacyjnego na terenie Samodzielnego Publicznego Specjalistycznego Szpitala Zachodniego  im. św. Jana Pawła II w Grodzisku Mazowieckim w zakresie objętym PFU.. [ted:247832-2025](https://ted.europa.eu/en/notice/-/detail/247832-2025)

Signals with no tender (false alarms): 2023-08-25 applicant not extracted from the list (see url) (KPOD.01.19-IP.04-0002/23); 2025-02-20 applicant not extracted from the list (see url) (FENG.02.07-IP.05-0005/23); 2025-04-17 applicant not extracted from the list (see url) (FENG.01.01-IP.02-0238/24).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824742-2026](https://ted.europa.eu/en/notice/-/detail/824742-2026) 2026-11-27; [ted:824802-2026](https://ted.europa.eu/en/notice/-/detail/824802-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/poland-ids.md; /bulk2/runs/prompthack-viran/work/poland-ids/out/summary.json; signals_summary.csv row poland-ids", "n_signals": 2084, "hit_rate": 0.086, "median_lead_days": 212, "baseline": null, "verdict": "PROVEN (backward), PARTIAL as watchlist", "text": "180 of 2,084 register project numbers have a TED contract notice quoting them (backward pairs: n=180, median 212 days, 94% at least 30 days ahead, 4 at or before the list); selected lists: n=100 pairs of 383 selected numbers, median 203 days; per list e.g. KPOD.07.08 20 of 83, KPOD.07.02 SOLO I 24 of 66"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
