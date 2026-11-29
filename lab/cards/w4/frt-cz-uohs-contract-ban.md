# PARTIAL: Czechia: UOHS bans performance of a signed contract

**Idea.** When the review body bans performance of a contract signed unlawfully, the buyer must buy the same thing again.
**Rule.** If UOHS imposes a ban on performing a contract (zakaz plneni smlouvy), expect a new call from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** UOHS decision collection, public procurement (uohs.gov.cz, Sbirky rozhodnuti)

**Verdict: PARTIAL.** fails: enough signals (10 scoreable signals (need 30)); fails: hit rate (20%, 95% interval 5.7% to 51% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.38 (95% interval 0.25 to 7.66) over a baseline of 13%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.57 (95% interval 0.29 to 44.17) over a baseline of 2.0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-09-29: before 14% (1 of 7), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 12 in the file, 10 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 2 of 10 (95% interval 5.7% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 20%; n=10) |
| Baseline 2: matched organisations without the signal | 2.0% (55 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.38 (95% interval 0.25 to 7.66) |
| Lift over matched organisations | 3.57 (95% interval 0.29 to 44.17) |
| Lead time (signal to tender) | median 48.5 days; middle half 43.8 to 53.2; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 3916; caught 5 (0.1%); missed 3911 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 10 | 20% (2) | 0.1% (5 of 3916) | 2.23 |
| balanced | 240 | 10 | 20% (2) | 0.1% (5 of 3916) | 1.38 |
| wide | 365 | 7 | 14% (1) | 0.1% (5 of 3916) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 10 scoreable signals (need 30)
- FAIL **hit rate**: 20%, 95% interval 5.7% to 51% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 0.25 to 7.66) over a baseline of 13%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.57 (95% interval 0.29 to 44.17) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 12 of 12 dates are estimates; scored 5 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-09-29: before 14% (1 of 7), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 12. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-29: before 14% (1 of 7), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 12 organisations in the signals, 12 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 6 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-07-20: Psychiatrická nemocnice Bohnice, UOHS bans performance of the signed contract | challenged notice 194035-2025: Zajištění úklidových služeb pro vybrané objekty PNB (S0298/2025/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-23028.html)  
  **Predicted** If UOHS imposes a ban on performing a contract (zakaz plneni smlouvy), expect a new call from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public. Window closes 2026-03-17.  
  **Happened** 2025-09-16, 58 days later: Psychiatrická nemocnice Bohnice, Zajištění úklidových služeb pro vybrané objekty PNB. [ted:604247-2025](https://ted.europa.eu/en/notice/-/detail/604247-2025)
- **Saw** 2025-12-22: Město Žďár nad Sázavou, UOHS bans performance of the signed contract | challenged notice 760407-2024: Sdílená jízdní kola 2025 - 2027 (S0278/2025/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-23546.html)  
  **Predicted** If UOHS imposes a ban on performing a contract (zakaz plneni smlouvy), expect a new call from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final and public. Window closes 2026-08-19.  
  **Happened** 2026-01-30, 39 days later: Město Žďár nad Sázavou, Sdílená jízdní kola 2026 - 2028. [ted:69856-2026](https://ted.europa.eu/en/notice/-/detail/69856-2026)

Signals with no tender (false alarms): 2021-07-12 Správa železnic, státní organizace (S0382/2020/VZ); 2023-11-01 Vysoká škola báňská - Technická univerzita Ostrava (S0368/2023/VZ); 2024-05-28 Ministerstvo pro místní rozvoj (S0788/2023/VZ).
Tenders with no signal (misses): [ted:824711-2026](https://ted.europa.eu/en/notice/-/detail/824711-2026) 2026-11-27; [ted:824889-2026](https://ted.europa.eu/en/notice/-/detail/824889-2026) 2026-11-27; [ted:825072-2026](https://ted.europa.eu/en/notice/-/detail/825072-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4frt-cz-vvz-2021.jsonl (6166 tenders). Thresholds: lab/bench.py, top of file.
