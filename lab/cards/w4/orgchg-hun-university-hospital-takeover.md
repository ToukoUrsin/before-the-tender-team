# DEAD: Hungary: a law hands a hospital to a university -> medical supply calls of the university

**Idea.** From 2023 Hungarian laws handed state and town hospitals to the four medical universities. The university becomes the buyer for the extra beds, so its calls for medical supplies should follow the law.
**Rule.** If a law hands a hospital to a Hungarian university, expect a call for tenders from that university for medical supplies (CPV 33) within 730 days of the publication of the law.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Hungarian laws as published in Magyar Közlöny (text read in the parliament's law collection, mkogy.jogtar.hu, gazette state)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.82 to 1.22, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 12 in the file, 10 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 10 of 10 (95% interval 72% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=9) |
| Baseline 2: matched organisations without the signal | 90% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.82 to 1.22) |
| Lift over matched organisations | 1.11 (95% interval 0.85 to 1.44) |
| Lead time (signal to tender) | median 7.0 days; middle half 2.2 to 102.0; 40% at least 30 days ahead (n=10) |
| Real tenders in scope | 531; caught 329 (62%); missed 202 |
| Of those in Viran's dataset | 32 in scope, 7 caught |

## What to tune: how long after the law we wait for the university's medical supply call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 12 | 100% (12) | 38% (201 of 531) | 1.00 |
| balanced | 730 | 10 | 100% (10) | 62% (329 of 531) | 1.00 |
| wide | 1095 | 8 | 100% (8) | 84% (447 of 531) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 10 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 72% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.82 to 1.22) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.11 (95% interval 0.85 to 1.44) over a baseline of 90%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-11: before 100% (7 of 7), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 12. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (50%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-11: before 100% (7 of 7), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 4 organisations in the signals, 4 found as buyers in the corpus (2 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-11: Szegedi Tudományegyetem, Act XIX of 2023 § 111 (new § 6/A of Act XXIII of 2021) hands Csongrád-Csanád Megyei Dr. Bugyi István Kórház (Szentes) to Szegedi Tudományegyetem; take-over on 2023-07-01; maintainer rights and property pass to the university; the hospital stops being a budget body (HUN-UH-03). [source](https://mkogy.jogtar.hu/jogszabaly?docid=A2300019.TV&pagenum=2)  
  **Predicted** If a law hands a hospital to a Hungarian university, expect a call for tenders from that university for medical supplies (CPV 33) within 730 days of the publication of the law. Window closes 2025-05-10.  
  **Happened** 2023-05-12, 1 days later: Szegedi Tudományegyetem, Elektrokemoterápiás kezelésekhez elektródák. [ted:283182-2023](https://ted.europa.eu/en/notice/-/detail/283182-2023)
- **Saw** 2023-05-11: Pécsi Tudományegyetem, Act XIX of 2023 § 115 (new § 6/A of Act XXVI of 2021) hands Komlói Egészségcentrum (Komló) to Pécsi Tudományegyetem; take-over on 2023-07-01; maintainer rights and property pass to the university; the hospital stops being a budget body (HUN-UH-04). [source](https://mkogy.jogtar.hu/jogszabaly?docid=A2300019.TV&pagenum=2)  
  **Predicted** If a law hands a hospital to a Hungarian university, expect a call for tenders from that university for medical supplies (CPV 33) within 730 days of the publication of the law. Window closes 2025-05-10.  
  **Happened** 2023-08-21, 102 days later: Pécsi Tudományegyetem, TP Smart eszközök beszerzés GINOP-2.3.1 keretében. [ted:505593-2023](https://ted.europa.eu/en/notice/-/detail/505593-2023)
- **Saw** 2023-05-11: Debreceni Egyetem, Act XIX of 2023 § 104 (new § 6/A of Act XIII of 2021) hands Gróf Tisza István Kórház (Berettyóújfalu) to Debreceni Egyetem; take-over on 2023-07-01; maintainer rights and property pass to the university; the hospital stops being a budget body (HUN-UH-01). [source](https://mkogy.jogtar.hu/jogszabaly?docid=A2300019.TV&pagenum=2)  
  **Predicted** If a law hands a hospital to a Hungarian university, expect a call for tenders from that university for medical supplies (CPV 33) within 730 days of the publication of the law. Window closes 2025-05-10.  
  **Happened** 2023-05-12, 1 days later: Debreceni Egyetem, DEK-1256 Mosdóhig kéztörlők és törlőpapírok besz. [ted:282272-2023](https://ted.europa.eu/en/notice/-/detail/282272-2023)
- **Saw** 2023-05-11: Pécsi Tudományegyetem, Act XIX of 2023 § 115 (new § 6/A of Act XXVI of 2021) hands Szigetvári Kórház (Szigetvár) to Pécsi Tudományegyetem; take-over on 2023-07-01; maintainer rights and property pass to the university; the hospital stops being a budget body (HUN-UH-06). [source](https://mkogy.jogtar.hu/jogszabaly?docid=A2300019.TV&pagenum=2)  
  **Predicted** If a law hands a hospital to a Hungarian university, expect a call for tenders from that university for medical supplies (CPV 33) within 730 days of the publication of the law. Window closes 2025-05-10.  
  **Happened** 2023-08-21, 102 days later: Pécsi Tudományegyetem, TP Smart eszközök beszerzés GINOP-2.3.1 keretében. [ted:505593-2023](https://ted.europa.eu/en/notice/-/detail/505593-2023)
- **Saw** 2023-12-13: Semmelweis Egyetem, Act LXXXV of 2023 § 50 (new § 5 (1c) of Act XX of 2021) hands Országos Mozgásszervi Intézet, Szanatórium utca site (the former Országos Orvosi Rehabilitációs Intézet) (Budapest) to Semmelweis Egyetem; take-over on 2024-03-01; one site of a national institute; the university is legal successor for th (HUN-UH-10). [source](https://mkogy.jogtar.hu/jogszabaly?docid=A2300085.TV)  
  **Predicted** If a law hands a hospital to a Hungarian university, expect a call for tenders from that university for medical supplies (CPV 33) within 730 days of the publication of the law. Window closes 2025-12-12.  
  **Happened** 2023-12-19, 6 days later: Semmelweis Egyetem, Hemodinamikai DSA berendezés cseréje és áttelep.. [ted:769185-2023](https://ted.europa.eu/en/notice/-/detail/769185-2023)
Tenders with no signal (misses): [ted:816212-2026](https://ted.europa.eu/en/notice/-/detail/816212-2026) 2026-11-24; [ted:793094-2026](https://ted.europa.eu/en/notice/-/detail/793094-2026) 2026-11-16; [ted:792481-2026](https://ted.europa.eu/en/notice/-/detail/792481-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
