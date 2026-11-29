# PROVEN: Lithuania: 2023-2024 plan lines marked as international procedure, medical and laboratory (CPV 33, 38)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line marked as an international procedure for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4658 in the file, 4543 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 1877 of 4543 (95% interval 40% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 41%; n=4543) |
| Baseline 2: matched organisations without the signal | 0.8% (61 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 2.13 (95% interval 1.99 to 2.29) |
| Lift over matched organisations | 50.61 (95% interval 36.66 to 69.85) |
| Lead time (signal to tender) | median 41.0 days; middle half 14.0 to 105.0; 58% at least 30 days ahead (n=1877) |
| Real tenders in scope | 5898; caught 2205 (37%); missed 3693 |
| Of those in Viran's dataset | 184 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4543 | 36% (1641) | 30% (1750 of 5898) | 2.75 |
| balanced | 365 | 4543 | 41% (1877) | 37% (2205 of 5898) | 2.13 |
| wide | 540 | 4543 | 43% (1975) | 43% (2511 of 5898) | 1.78 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4543 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 40% to 43% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.13 (95% interval 1.99 to 2.29) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 50.61 (95% interval 36.66 to 69.85) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-12: before 41% (1315 of 3207), after 42% (562 of 1336)

## Leakage
- Signals with any linked tender: 2050. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 298 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-12: before 41% (1315 of 3207), after 42% (562 of 1336). Holds.

## Organisations
- 211 organisations in the signals, 187 found as buyers in the corpus (24 exact name, 1 by name inside name, 16 by key words, 146 by national id); 24 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-13: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Medicininės įrangos atsarginės dalys ir serviso paslaugos | CPV 33100000 50421000 | planned start: 2023-I ketv. - 2023-IV ketv. | Atviras konkursas | value 520661,16 (264500). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/264500?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-12.  
  **Happened** 2023-03-27, 14 days later: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Medicininės įrangos atsarginės dalys ir serviso paslaugos. [ted:180618-2023](https://ted.europa.eu/en/notice/-/detail/180618-2023)
- **Saw** 2023-04-20: Viešoji įstaiga Joniškio ligoninė, VIDEO ENDOSKOPINĖ SISTEMA | CPV 33168000 | planned start: 2023-II ketv. - 2023-II ketv. | Atviras konkursas | value  (276336). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/276336?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-04-19.  
  **Happened** 2023-04-25, 5 days later: Viešoji įstaiga Joniškio ligoninė, VIDEO ENDOSKOPINĖ SISTEMA. [ted:244135-2023](https://ted.europa.eu/en/notice/-/detail/244135-2023)
- **Saw** 2024-01-22: VšĮ Respublikinė Vilniaus universitetinė ligoninė, Automatinė instrumentų plovimo mašina | CPV 33191000 | planned start: 2024-I ketv. - 2024-I ketv. | Atviras konkursas | value  (304669). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/304669?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-21.  
  **Happened** 2024-08-20, 211 days later: VšĮ Respublikinė Vilniaus universitetinė ligoninė, „Garo sterilizatorius, automatinė instrumentų plovimo mašina (Nr. 8711, 8714)“. [ted:499342-2024](https://ted.europa.eu/en/notice/-/detail/499342-2024)
- **Saw** 2024-03-04: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Reagentai ir papildomos priemonės metabolinių ligų ir vaistų koncentracijų tyrimams ir kitiems genetiniams tyrimams | CPV 33140000 33190000 33192500 | planned start: 2024-I ketv. - 2024-IV ketv. | Atviras konkursas | value 400000 (301390). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/301390?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-04.  
  **Happened** 2024-06-17, 105 days later: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Reagentai ir papildomos priemonės metabolinių ligų ir vaistų koncentracijų tyrimams ir kitiems genetiniams tyrimams. [ted:355534-2024](https://ted.europa.eu/en/notice/-/detail/355534-2024)
- **Saw** 2024-05-10: Lietuvos Respublikos sveikatos apsaugos ministerija, Kompiuterinis tomografas | CPV 33115000 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas | value  (335060). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/335060?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-05-10.  
  **Happened** 2024-06-20, 41 days later: Lietuvos respublikos sveikatos apsaugos ministerija, KOMPIUTERINIŲ TOMOGRAFŲ PIRKIMAS, VUL SK NR. 8948. [ted:367149-2024](https://ted.europa.eu/en/notice/-/detail/367149-2024)

Signals with no tender (false alarms): 2023-01-02 Valstybės įmonė Ignalinos atominė elektrinė (235664); 2023-08-23 Viešoji įstaiga Ukmergės ligoninė (285790); 2024-03-05 Viešoji įstaiga Jurbarko ligoninė (318453).
Tenders with no signal (misses): [ted:825153-2026](https://ted.europa.eu/en/notice/-/detail/825153-2026) 2026-11-27; [ted:826240-2026](https://ted.europa.eu/en/notice/-/detail/826240-2026) 2026-11-27; [ted:826916-2026](https://ted.europa.eu/en/notice/-/detail/826916-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
