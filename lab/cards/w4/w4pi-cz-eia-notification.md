# PARTIAL: Czechia: EIA notification published (oznámení záměru) by a public buyer, then the design or works tender for the same named project

**Idea.** When a Czech public body's project reaches the step 'EIA notification published (oznámení záměru)' in the national EIA register, its tender for the design or the works of that named project follows.
**Rule.** If a Czech body that buys through TED has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Informační systém EIA (CENIA / Ministry of the Environment)

**Verdict: PARTIAL.** fails: hit rate (8.5%, 95% interval 6.4% to 11% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.06 (95% interval 0.67 to 1.66) over a baseline of 7.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 789 in the file, 527 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.5%: 45 of 527 (95% interval 6.4% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.7% (organisation level; after the signal: 8.1%; n=431) |
| Baseline 2: matched organisations without the signal | 0.0% (193 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 1.06 (95% interval 0.67 to 1.66) |
| Lift over matched organisations | 65.00 (95% interval 6.15 to 686.70) |
| Lead time (signal to tender) | median 389.0 days; middle half 180.0 to 537.0; 98% at least 30 days ahead (n=45) |
| Real tenders in scope | 10873; caught 184 (1.7%); missed 10689 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 677 | 3.7% (25) | 0.8% (82 of 10873) | 0.68 |
| balanced | 730 | 527 | 8.5% (45) | 1.7% (184 of 10873) | 1.06 |
| wide | 1095 | 393 | 11% (45) | 2.7% (291 of 10873) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 527 scoreable signals (need 30)
- FAIL **hit rate**: 8.5%, 95% interval 6.4% to 11% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.67 to 1.66) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 65.00 (95% interval 6.15 to 686.70) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 389.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-05: before 8.1% (30 of 369), after 9.5% (15 of 158)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-05: before 8.1% (30 of 369), after 9.5% (15 of 158). Holds.

## Organisations
- 327 organisations in the signals, 327 found as buyers in the corpus (28 exact name, 0 by name inside name, 0 by key words, 299 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-09: Správa železnic, státní organizace, Rekonstrukce traťového úseku Kutná Hora (mimo) - Kolín (mimo) (OV1244). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV1244?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-04-09.  
  **Happened** 2022-12-09, 609 days later: Správa železnic, státní organizace, Rekonstrukce traťového úseku Kutná Hora (mimo) - Kolín (mimo). [ted:682134-2022](https://ted.europa.eu/en/notice/-/detail/682134-2022)
- **Saw** 2021-08-05: Královéhradecký kraj, Rozšíření strategické průmyslové zóny Solnice – Kvasiny, část Solnice – jih (HKK1032). [source](https://portal.cenia.cz/eiasea/detail/EIA_HKK1032?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-08-05.  
  **Happened** 2021-10-11, 67 days later: Královéhradecký kraj, „II/298 Opočno, obchvat - II. etapa“ v rámci projektu „Rozšíření strategické průmyslové zóny Solnice - Kvasiny a zlepšení veřejné infrastruktury v Královéhradeckém regionu“. [ted:512561-2021](https://ted.europa.eu/en/notice/-/detail/512561-2021)
- **Saw** 2023-05-26: C-Energy Planá s.r.o., EVO Planá - Energie z odpadu Táborska (OV2080). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV2080?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2025-05-25.  
  **Happened** 2024-06-18, 389 days later: C-energy s.r.o., EVO Planá - Energie z odpadu Táborska. [ted:360546-2024](https://ted.europa.eu/en/notice/-/detail/360546-2024)
- **Saw** 2024-05-15: Pražská developerská společnost, příspěvková organizace, Dolní Počernice - Projekt 1 (PHA1215). [source](https://portal.cenia.cz/eiasea/detail/EIA_PHA1215?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-05-15.  
  **Happened** 2024-11-11, 180 days later: Pražská developerská společnost, příspěvková organizace, VÝBĚR ZPRACOVATELE PROJEKTOVÉ DOKUMENTACE K PROJEKTU
DOLNÍ POČERNICE – PROJEKT 2; INVESTIČNÍ AKCE PDS Č. 0045900. [ted:683822-2024](https://ted.europa.eu/en/notice/-/detail/683822-2024)
- **Saw** 2024-10-24: Obec Zvole, Nová základní škola ve Zvoli (STC2734). [source](https://portal.cenia.cz/eiasea/detail/EIA_STC2734?lang=cs)  
  **Predicted** If a Czech body that buys through TED has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-10-24.  
  **Happened** 2026-04-14, 537 days later: Obec Zvole, Základní škola Zvole - projektové práce. [ted:251805-2026](https://ted.europa.eu/en/notice/-/detail/251805-2026)

Signals with no tender (false alarms): 2021-01-04 GEMEC - UNION a.s. (HKK1001); 2024-04-22 KAMENOLOMY ČR s.r.o. (MSK2364); 2023-07-18 ČEZ Distribuce, a. s. (PLK2033).
Tenders with no signal (misses): [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:825006-2026](https://ted.europa.eu/en/notice/-/detail/825006-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
