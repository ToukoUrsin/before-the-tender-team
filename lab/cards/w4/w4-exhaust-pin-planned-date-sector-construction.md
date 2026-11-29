# PARTIAL: TED prior notices with a planned date: construction

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: lead time (median 26.0 days (need 30))

| | |
|---|---|
| Signals | 8692 in the file, 7901 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 6035 of 7901 (95% interval 75% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 76%; n=7901) |
| Baseline 2: matched organisations without the signal | 16% (4767 control organisations) |
| Same organisations, same length of time just before the signal | 61% |
| Lift over random days | 1.73 (95% interval 1.68 to 1.78) |
| Lift over matched organisations | 4.84 (95% interval 4.59 to 5.10) |
| Lead time (signal to tender) | median 26.0 days; middle half 7.0 to 64.0; 47% at least 30 days ahead (n=6035) |
| Real tenders in scope | 208420; caught 17481 (8.4%); missed 190939 |
| Of those in Viran's dataset | 2423 in scope, 146 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 8264 | 67% (5529) | 6.2% (12973 of 208420) | 1.85 |
| balanced | 90 | 7901 | 76% (6035) | 8.4% (17481 of 208420) | 1.73 |
| wide | 270 | 6468 | 85% (5477) | 11% (23551 of 208420) | 1.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7901 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 75% to 77% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.73 (95% interval 1.68 to 1.78) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.84 (95% interval 4.59 to 5.10) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 26.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-26: before 77% (4293 of 5542), after 74% (1742 of 2359)

## Leakage
- Signals with any linked tender: 7165. Tender on or before the signal (and none after): 104. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1341 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 8692.

## Out of time
- cut 2025-08-26: before 77% (4293 of 5542), after 74% (1742 of 2359). Holds.

## Organisations
- 2223 organisations in the signals, 2223 found as buyers in the corpus (727 exact name, 0 by name inside name, 0 by key words, 1496 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-10: Handwerkskammer Halle (Saale), Germany – Screed works – Campus Handwerk - Industrieheizboden | planned date of the contract notice (BT-127): 2024-06-06 | notice type pin-rtl (211332-2024). [source](https://ted.europa.eu/en/notice/-/detail/211332-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-09-04.  
  **Happened** 2024-08-09, 121 days later: Handwerkskammer Halle (Saale), Campus Handwerk - Klinkerfassade. [ted:480849-2024](https://ted.europa.eu/en/notice/-/detail/480849-2024)
- **Saw** 2024-10-18: SIA "Rīgas ūdens", Latvia – Construction work for water and sewage pipelines – Uzvaras parka sadzīves kanalizācijas remonta darbi posmā no K31275 līdz K31277 | planned date of the contract notice (BT-127): 2024-10-23 | notice type pin-only (631963-2024). [source](https://ted.europa.eu/en/notice/-/detail/631963-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-01-21.  
  **Happened** 2024-10-21, 3 days later: SIA "Rīgas ūdens", Ūdensvada un kanalizācijas tīklu sistēmu remontdarbi Rozena ielā, Rīgā. [ted:636267-2024](https://ted.europa.eu/en/notice/-/detail/636267-2024)
- **Saw** 2026-02-02: Jelgavas valstspilsētas pašvaldība, Latvia – Stadium construction work – Pirmsskolas izglītības iestādes "Lācītis" sporta laukuma izbūve | planned date of the contract notice (BT-127): 2026-03-09 | notice type pin-rtl (73369-2026). [source](https://ted.europa.eu/en/notice/-/detail/73369-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-06-07.  
  **Happened** 2026-02-09, 7 days later: Jelgavas valstspilsētas pašvaldība, Pirmsskolas izglītības iestādes jaunbūve, 1.būvniecība kārta, Nameja ielā 30, Jelgavā. [ted:92549-2026](https://ted.europa.eu/en/notice/-/detail/92549-2026)
- **Saw** 2026-04-16: Väylävirasto, Finland – Engineering design services for the construction of civil engineering works – Markkinainfo: Väyläviraston TS+TTS+RS+asiantuntijapalvelut puitesopimus 2026-2030 | planned date of the contract notice (BT-127): 2026-04-30 | notice type pin-only (258724-2026). [source](https://ted.europa.eu/en/notice/-/detail/258724-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-07-29.  
  **Happened** 2026-06-19, 64 days later: Väylävirasto, Kuusela ja Kuorasjärvi tasoristeysturvallisuuden parantaminen RaS. [ted:422856-2026](https://ted.europa.eu/en/notice/-/detail/422856-2026)
- **Saw** 2026-07-03: Jelgavas valstspilsētas pašvaldība, Latvia – Supervision of building work – Miera ielas posma, no Zemeņu ielas līdz Aizsargu ielas rotācijas aplim, pārbūves darbu būvuzraudzība, Jelgavā | planned date of the contract notice (BT-127): 2026-07-21 | notice type pin-only (457167-2026). [source](https://ted.europa.eu/en/notice/-/detail/457167-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-10-19.  
  **Happened** 2026-07-29, 26 days later: Jelgavas valstspilsētas pašvaldība, Miera ielas posma, no Zemeņu ielas līdz Aizsargu ielas rotācijas aplim, pārbūves darbu būvuzraudzība, Jelgavā. [ted:522689-2026](https://ted.europa.eu/en/notice/-/detail/522689-2026)

Signals with no tender (false alarms): 2023-10-02 Ministerie van Infrastructuur en Waterstaat (593118-2023); 2024-09-04 International Centre for Migration Policy Development (ICMPD) (531311-2024); 2025-08-25 Waterschap Scheldestromen (551766-2025).
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
