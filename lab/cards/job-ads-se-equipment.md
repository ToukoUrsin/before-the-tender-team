# PARTIAL: Sweden: a public employer's job advert says equipment will be procured or replaced

**Idea.** A hospital job advert that says a scanner or lab system will be procured or replaced comes before the tender.
**Rule.** If a Swedish public employer's job advert says a named piece of medical or lab equipment will be procured or replaced, expect a competition notice from the same organisation for that equipment within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Arbetsförmedlingen / JobTech historical job adverts (full yearly dumps 2022 to 2026-Q3, 3.83m adverts)

**Verdict: PARTIAL.** fails: enough signals (5 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.52 to 1.92) over a baseline of 80%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.88 (95% interval 0.50 to 1.56) over a baseline of 92%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-09-25: before 67% (2 of 3), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 39 in the file, 5 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 80%: 4 of 5 (95% interval 38% to 96%) |
| Baseline 1: same organisations, random days away from the signal's own window | 80% (organisation level; after the signal: 80%; n=5) |
| Baseline 2: matched organisations without the signal | 92% (25 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 1.00 (95% interval 0.52 to 1.92) |
| Lift over matched organisations | 0.88 (95% interval 0.50 to 1.56) |
| Lead time (signal to tender) | median 36.0 days; middle half 11.0 to 76.8; 50% at least 30 days ahead (n=4) |
| Real tenders in scope | 3863; caught 245 (6.3%); missed 3618 |
| Of those in Viran's dataset | 152 in scope, 0 caught |

## What to tune: which advert wording counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["procurement or replacement verb"] | 5 | 80% (4) | 6.3% (245 of 3863) | 1.00 |
| balanced | ["procurement or replacement verb"] | 5 | 80% (4) | 6.3% (245 of 3863) | 1.00 |
| wide | ["procurement or replacement verb", "installation verb"] | 30 | 60% (18) | 8.1% (312 of 3863) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 5 scoreable signals (need 30)
- PASS **hit rate**: 80%, 95% interval 38% to 96% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.52 to 1.92) over a baseline of 80%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.88 (95% interval 0.50 to 1.56) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-25: before 67% (2 of 3), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (25%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-25: before 67% (2 of 3), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 19 organisations in the signals, 19 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 14 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-26: Region Gävleborg, Job advert 'Biomedicinsk analytiker klinisk mikrobiologi Gävle': Laboratoriet har en upphandling av nya instrument på gång, förbättrings- och utvecklingsprojekt pågår ständigt. (AB1360B6E5B451DD0A857E753F6B78B0E5636591). [source](https://historical.api.jobtechdev.se/ad/ab1360b6e5b451dd0a857e753f6b78b0e5636591)  
  **Predicted** If a Swedish public employer's job advert says a named piece of medical or lab equipment will be procured or replaced, expect a competition notice from the same organisation for that equipment within 540 days. Window closes 2023-07-20.  
  **Happened** 2022-06-08, 133 days later: Region Gävleborg, Containrar för sterilt gods. [ted:308033-2022](https://ted.europa.eu/en/notice/-/detail/308033-2022)
- **Saw** 2022-05-18: Västra Götalandsregionen, Job advert 'Applikationsspecialist till Primärvård': Det blir en spännande och utmanande resa de kommande åren då stora delar av vårdens många IT-system ska ersättas för att skapa en ny, modern och gemensam vårdinformationsmiljö och vi kommer att behöva din kompetens och ditt engagemang. (556A73A63DE8F3DDE3C3B3E9E8EC12FB6ECE8091). [source](https://historical.api.jobtechdev.se/ad/556a73a63de8f3dde3c3b3e9e8ec12fb6ece8091)  
  **Predicted** If a Swedish public employer's job advert says a named piece of medical or lab equipment will be procured or replaced, expect a competition notice from the same organisation for that equipment within 540 days. Window closes 2023-11-09.  
  **Happened** 2022-05-20, 2 days later: Västra Götalandsregionen, Förband och sårläkningsprodukter inkl. gips samt gipssåg med tillbehör. [ted:268011-2022](https://ted.europa.eu/en/notice/-/detail/268011-2022)
- **Saw** 2024-03-27: Linköpings Universitet, Job advert 'Postdoktor inom Materialfysik': Studierna skall egenhändigt utföras vid gruppens monokromerade och dubbelkorrigerade Titan3 som kommer att ersättas med ett state-of-the-art instrument under 2025. (7A6D962A6D6BE8D48A7C4ACD0E5B9A23F0E1994F). [source](https://historical.api.jobtechdev.se/ad/7a6d962a6d6be8d48a7c4acd0e5b9a23f0e1994f)  
  **Predicted** If a Swedish public employer's job advert says a named piece of medical or lab equipment will be procured or replaced, expect a competition notice from the same organisation for that equipment within 540 days. Window closes 2025-09-18.  
  **Happened** 2024-05-24, 58 days later: Linköpings universitet, Förbrukningsprodukter och mindre instrument till labb. [ted:307095-2024](https://ted.europa.eu/en/notice/-/detail/307095-2024)
- **Saw** 2024-10-02: Region Örebro Län, Job advert 'Röntgensjuksköterskor Röntgenkliniken Universitetssjukhuset Örebro': En ny 1.5T kamera kommer att upphandlas under 2025. (155284AAA06041522009FF6D1194F60E6EAAE01F). [source](https://historical.api.jobtechdev.se/ad/155284aaa06041522009ff6d1194f60e6eaae01f)  
  **Predicted** If a Swedish public employer's job advert says a named piece of medical or lab equipment will be procured or replaced, expect a competition notice from the same organisation for that equipment within 540 days. Window closes 2026-03-26.  
  **Happened** 2024-10-16, 14 days later: Region Örebro Län, Funktion gällande behandling av åderbråck (varicer). [ted:624756-2024](https://ted.europa.eu/en/notice/-/detail/624756-2024)

Signals with no tender (false alarms): 2023-09-25 Region Stockholm (71AFF2B7D764089F46DBE437797480AD9858B071).
Tenders with no signal (misses): [ted:825726-2026](https://ted.europa.eu/en/notice/-/detail/825726-2026) 2026-11-27; [ted:826349-2026](https://ted.europa.eu/en/notice/-/detail/826349-2026) 2026-11-27; [ted:827071-2026](https://ted.europa.eu/en/notice/-/detail/827071-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row job-ads; job-ads.md; WRITEUP.md section 3", "n_signals": 5, "hit_rate": 0.6, "median_lead_days": 338, "baseline": null, "verdict": "PARTIAL", "text": "procurement or replacement verb: 8 adverts, 3 led the tender (160, 338, 492 days), 2 lagged, 1 open, 2 not checkable; installation verb: 5 of 6 lagged; coverage under 1% of Swedish imaging, radiotherapy and lab tenders"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
