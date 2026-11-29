# PARTIAL: Hungary: the Arbitration Board annuls the call itself

**Idea.** When the Hungarian review body annuls the call and every later decision, the procedure is dead while the purchase is still needed, so the same buyer publishes a new call for the same object.
**Rule.** If the Arbitration Board annuls a buyer's call for competition (operative part 'megsemmisiti ... felhivast'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Hungarian Public Procurement Arbitration Board (Kozbeszerzesi Dontobizottsag), list of decisions with the decision file

**Verdict: PARTIAL.** fails: enough signals (19 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.27 (95% interval 0.48 to 3.38) over a baseline of 24%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 4.33 (95% interval 0.82 to 22.87) over a baseline of 5.3%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-05-07: before 31% (4 of 13), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 19 in the file, 19 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 6 of 19 (95% interval 15% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 32%; n=19) |
| Baseline 2: matched organisations without the signal | 5.3% (55 control organisations) |
| Same organisations, same length of time just before the signal | 59% |
| Lift over random days | 1.27 (95% interval 0.48 to 3.38) |
| Lift over matched organisations | 4.33 (95% interval 0.82 to 22.87) |
| Lead time (signal to tender) | median 137.5 days; middle half 85.5 to 167.0; 100% at least 30 days ahead (n=6) |
| Real tenders in scope | 2939; caught 10 (0.3%); missed 2929 |
| Of those in Viran's dataset | 39 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 19 | 11% (2) | 0.1% (2 of 2939) | 0.78 |
| balanced | 240 | 19 | 32% (6) | 0.3% (10 of 2939) | 1.27 |
| wide | 365 | 18 | 44% (8) | 0.5% (15 of 2939) | 1.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 19 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 15% to 54% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.27 (95% interval 0.48 to 3.38) over a baseline of 24%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 4.33 (95% interval 0.82 to 22.87) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 19 of 19 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 137.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-05-07: before 31% (4 of 13), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 19. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-07: before 31% (4 of 13), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (4 exact name, 0 by name inside name, 0 by key words, 14 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-10: NIF Nemzeti Infrastruktúra Fejlesztő zártkörűen működő Részvénytársaság, The Arbitration Board annuls the call for competition | challenged notice 222595-2021: Vonalas létesítm.-ek régész. lelőhely lőszerment. (D.282/2021). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/14291/reszletek/)  
  **Predicted** If the Arbitration Board annuls a buyer's call for competition (operative part 'megsemmisiti ... felhivast'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision. Window closes 2022-04-07.  
  **Happened** 2021-12-28, 140 days later: NIF Nemzeti Infrastruktúra Fejlesztő zártkörűen működő Részvénytársaság, Keretszerződés - Kézi- és gépi földmunka. [ted:669110-2021](https://ted.europa.eu/en/notice/-/detail/669110-2021)
- **Saw** 2024-01-16: Érd Megyei Jogú Város Önkormányzata, The Arbitration Board annuls the call for competition | challenged notice 512937-2023: Közös IT beszerzés II. (D.489/2023). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/13574/reszletek/)  
  **Predicted** If the Arbitration Board annuls a buyer's call for competition (operative part 'megsemmisiti ... felhivast'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision. Window closes 2024-09-12.  
  **Happened** 2024-05-30, 135 days later: Érd Megyei Jogú Város Önkormányzata, Közös informatikai eszközbeszerzés. [ted:319695-2024](https://ted.europa.eu/en/notice/-/detail/319695-2024)
- **Saw** 2024-05-07: Közbeszerzési és Ellátási Főigazgatóság, The Arbitration Board annuls the call for competition | challenged notice 359469-2021: Képalkotó diagnosztikai eszközök - 2021 (D.63/2024). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/13746/reszletek/)  
  **Predicted** If the Arbitration Board annuls a buyer's call for competition (operative part 'megsemmisiti ... felhivast'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision. Window closes 2025-01-02.  
  **Happened** 2024-07-15, 69 days later: Közbeszerzési és Ellátási Főigazgatóság, Képalkotó diagnosztikai eszközök - 2021. [ted:423720-2024](https://ted.europa.eu/en/notice/-/detail/423720-2024)
- **Saw** 2024-08-13: Petz Aladár Egyetemi Oktató Kórház, The Arbitration Board annuls the call for competition | challenged notice 433141-2023: Laboratóriumi reagensek beszerzése-2023 (D.398/2024). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/14079/reszletek/)  
  **Predicted** If the Arbitration Board annuls a buyer's call for competition (operative part 'megsemmisiti ... felhivast'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision. Window closes 2025-04-10.  
  **Happened** 2024-09-19, 37 days later: Győr-Moson-Sopron Vármegyei Petz Aladár Egyetemi Oktató Kórház, Laboratóriumi reagensek beszerzése, NEPHELOMETRIA. [ted:563777-2024](https://ted.europa.eu/en/notice/-/detail/563777-2024)
- **Saw** 2025-05-01: Jász-Nagykun-Szolnok Vármegyei Hetényi Géza Kórház-Rendelőintézet, The Arbitration Board annuls the call for competition | challenged notice 30806-2025: Élelmezési nyersanyagok beszerzése (D.197/2025). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/14918/reszletek/)  
  **Predicted** If the Arbitration Board annuls a buyer's call for competition (operative part 'megsemmisiti ... felhivast'), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision. Window closes 2025-12-27.  
  **Happened** 2025-10-24, 176 days later: Jász-Nagykun-Szolnok Vármegyei Hetényi Géza Kórház-Rendelőintézet, Élelmezési nyersanyagok beszerzése 11 részben. [ted:702165-2025](https://ted.europa.eu/en/notice/-/detail/702165-2025)

Signals with no tender (false alarms): 2021-08-24 Almási Balogh Pál Kórház (D.326/2021); 2022-03-11 Vasvári Nagytérségi Népfőiskoláért Alapítvány (D.12/2022); 2023-08-22 Borsod-Abaúj-Zemplén Megyei Központi Kórház és Egyetemi Oktatókórház (D.282/2023).
Tenders with no signal (misses): [ted:825029-2026](https://ted.europa.eu/en/notice/-/detail/825029-2026) 2026-11-27; [ted:827928-2026](https://ted.europa.eu/en/notice/-/detail/827928-2026) 2026-11-27; [ted:820978-2026](https://ted.europa.eu/en/notice/-/detail/820978-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
