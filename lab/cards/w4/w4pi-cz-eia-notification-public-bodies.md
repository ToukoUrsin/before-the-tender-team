# PARTIAL: Czechia: EIA notification published (oznámení záměru) by a state, regional or municipal body, then the design or works tender for the same named project

**Idea.** When a Czech public body's project reaches the step 'EIA notification published (oznámení záměru)' in the national EIA register, its tender for the design or the works of that named project follows.
**Rule.** If a Czech state, regional or municipal body has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Informační systém EIA (CENIA / Ministry of the Environment)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.00 (95% interval 0.64 to 1.57) over a baseline of 15%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 381 in the file, 250 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 37 of 250 (95% interval 11% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 15%; n=215) |
| Baseline 2: matched organisations without the signal | 0.1% (179 control organisations) |
| Same organisations, same length of time just before the signal | 8.6% |
| Lift over random days | 1.00 (95% interval 0.64 to 1.57) |
| Lift over matched organisations | 53.57 (95% interval 5.07 to 566.20) |
| Lead time (signal to tender) | median 406.0 days; middle half 180.0 to 537.0; 97% at least 30 days ahead (n=37) |
| Real tenders in scope | 9982; caught 154 (1.5%); missed 9828 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 319 | 6.6% (21) | 0.7% (69 of 9982) | 0.70 |
| balanced | 730 | 250 | 15% (37) | 1.5% (154 of 9982) | 1.00 |
| wide | 1095 | 200 | 20% (40) | 2.6% (257 of 9982) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 250 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 11% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.64 to 1.57) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 53.57 (95% interval 5.07 to 566.20) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 406.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-09: before 13% (23 of 175), after 19% (14 of 75)

## Leakage
- Signals with any linked tender: 71. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-09: before 13% (23 of 175), after 19% (14 of 75). Holds.

## Organisations
- 140 organisations in the signals, 140 found as buyers in the corpus (19 exact name, 0 by name inside name, 0 by key words, 121 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-05: Královéhradecký kraj, Rozšíření strategické průmyslové zóny Solnice – Kvasiny, část Solnice – jih (HKK1032). [source](https://portal.cenia.cz/eiasea/detail/EIA_HKK1032?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-08-05.  
  **Happened** 2021-10-11, 67 days later: Královéhradecký kraj, „II/298 Opočno, obchvat - II. etapa“ v rámci projektu „Rozšíření strategické průmyslové zóny Solnice - Kvasiny a zlepšení veřejné infrastruktury v Královéhradeckém regionu“. [ted:512561-2021](https://ted.europa.eu/en/notice/-/detail/512561-2021)
- **Saw** 2023-05-05: Město Bučovice, Areál UP Bučovice (JHM1727). [source](https://portal.cenia.cz/eiasea/detail/EIA_JHM1727?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2025-05-04.  
  **Happened** 2025-03-14, 679 days later: Město Bučovice, „V 00826 – projektová dokumentace pro provedení stavby – Areál UP Bučovice". [ted:167438-2025](https://ted.europa.eu/en/notice/-/detail/167438-2025)
- **Saw** 2024-01-09: Správa železnic, státní organizace, Rekonstrukce traťového úseku Chomutov (mimo) – Kadaň – Prunéřov (včetně) (OV4230). [source](https://portal.cenia.cz/eiasea/detail/EIA_OV4230?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-01-08.  
  **Happened** 2025-02-18, 406 days later: Správa železnic, státní organizace, Rekonstrukce traťového úseku Chomutov (mimo) – Kadaň-Prunéřov (včetně). [ted:107327-2025](https://ted.europa.eu/en/notice/-/detail/107327-2025)
- **Saw** 2024-05-15: Pražská developerská společnost, příspěvková organizace, Dolní Počernice - Projekt 1 (PHA1215). [source](https://portal.cenia.cz/eiasea/detail/EIA_PHA1215?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-05-15.  
  **Happened** 2024-11-11, 180 days later: Pražská developerská společnost, příspěvková organizace, VÝBĚR ZPRACOVATELE PROJEKTOVÉ DOKUMENTACE K PROJEKTU
DOLNÍ POČERNICE – PROJEKT 2; INVESTIČNÍ AKCE PDS Č. 0045900. [ted:683822-2024](https://ted.europa.eu/en/notice/-/detail/683822-2024)
- **Saw** 2024-10-24: Obec Zvole, Nová základní škola ve Zvoli (STC2734). [source](https://portal.cenia.cz/eiasea/detail/EIA_STC2734?lang=cs)  
  **Predicted** If a Czech state, regional or municipal body has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-10-24.  
  **Happened** 2026-04-14, 537 days later: Obec Zvole, Základní škola Zvole - projektové práce. [ted:251805-2026](https://ted.europa.eu/en/notice/-/detail/251805-2026)

Signals with no tender (false alarms): 2021-03-24 Ředitelství silnic a dálnic s. p. (HKK1014); 2021-01-11 Ředitelství silnic a dálnic s. p. (MZP504); 2024-03-08 Ředitelství silnic a dálnic s. p. (PLK2051).
Tenders with no signal (misses): [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:825006-2026](https://ted.europa.eu/en/notice/-/detail/825006-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
