# PROVEN: TED prior notices with a planned date: FIN

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2203 in the file, 1988 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 1507 of 1988 (95% interval 74% to 78%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 76%; n=1988) |
| Baseline 2: matched organisations without the signal | 13% (381 control organisations) |
| Same organisations, same length of time just before the signal | 52% |
| Lift over random days | 1.87 (95% interval 1.76 to 1.98) |
| Lift over matched organisations | 5.67 (95% interval 5.06 to 6.36) |
| Lead time (signal to tender) | median 48.0 days; middle half 21.0 to 95.0; 67% at least 30 days ahead (n=1507) |
| Real tenders in scope | 17920; caught 3822 (21%); missed 14098 |
| Of those in Viran's dataset | 1036 in scope, 205 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2078 | 65% (1354) | 16% (2944 of 17920) | 1.86 |
| balanced | 90 | 1988 | 76% (1507) | 21% (3822 of 17920) | 1.87 |
| wide | 270 | 1808 | 85% (1532) | 27% (4908 of 17920) | 1.76 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1988 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 74% to 78% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.87 (95% interval 1.76 to 1.98) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.67 (95% interval 5.06 to 6.36) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-16: before 74% (1036 of 1392), after 79% (471 of 596)

## Leakage
- Signals with any linked tender: 1837. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 152 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2203.

## Out of time
- cut 2025-05-16: before 74% (1036 of 1392), after 79% (471 of 596). Holds.

## Organisations
- 359 organisations in the signals, 359 found as buyers in the corpus (158 exact name, 0 by name inside name, 0 by key words, 201 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-31: HUS-yhtymä, Finland – IT services: consulting, software development, Internet and support – Tietopyyntö: Projektisalkkujärjestelmästä | planned date of the contract notice (BT-127): 2024-01-31 | notice type pin-only (665615-2023). [source](https://ted.europa.eu/en/notice/-/detail/665615-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-04-30.  
  **Happened** 2023-11-21, 21 days later: HUS-yhtymä, Myyntilaskujen välityspalvelut. [ted:706641-2023](https://ted.europa.eu/en/notice/-/detail/706641-2023)
- **Saw** 2024-11-22: HUS-yhtymä, Finland – Endoscopy, endosurgery devices – Tietopyyntö: Jäykät endoskoppit ja niihin liittyvät tarvikkeet gynekologiaan | planned date of the contract notice (BT-127): 2025-02-28 | notice type pin-only (712803-2024). [source](https://ted.europa.eu/en/notice/-/detail/712803-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-05-29.  
  **Happened** 2025-04-25, 154 days later: HUS-yhtymä, Gynekologiset tarvikkeet 2025-2031 (DPS). [ted:266464-2025](https://ted.europa.eu/en/notice/-/detail/266464-2025)
- **Saw** 2025-10-31: HUS-yhtymä, Finland – Medical equipments, pharmaceuticals and personal care products – Tietopyyntö: Piirturipaperit | planned date of the contract notice (BT-127): 2026-01-19 | notice type pin-only (722067-2025). [source](https://ted.europa.eu/en/notice/-/detail/722067-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-04-19.  
  **Happened** 2025-11-06, 6 days later: HUS-yhtymä, Biopsiatarvikkeet. [ted:734524-2025](https://ted.europa.eu/en/notice/-/detail/734524-2025)
- **Saw** 2025-12-04: Tuusulan kunta, Finland – Accounting, auditing and fiscal services – Talous- ja henkilöstöhallinnonpalvelut | planned date of the contract notice (BT-127): 2026-02-09 | notice type pin-only (804354-2025). [source](https://ted.europa.eu/en/notice/-/detail/804354-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-05-10.  
  **Happened** 2026-03-09, 95 days later: Tuusulan kunta, Talous- ja henkilöstöhallinnon palvelut ja tietojärjestelmät. [ted:162877-2026](https://ted.europa.eu/en/notice/-/detail/162877-2026)
- **Saw** 2026-07-01: HUS Kiinteistöt Oy, Finland – Construction work for buildings relating to health – HUS Naistenkinikan B-osan peruskorjaus, yhteistoiminnallinen projektinjohtourakka | planned date of the contract notice (BT-127): 2026-08-07 | notice type pin-rtl (450401-2026). [source](https://ted.europa.eu/en/notice/-/detail/450401-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-11-05.  
  **Happened** 2026-08-18, 48 days later: HUS Kiinteistöt Oy, HUS Naistenklinikan B-osan peruskorjaus, yhteistoiminnallinen projektinjohtourakka. [ted:570124-2026](https://ted.europa.eu/en/notice/-/detail/570124-2026)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-06-06 Tuomi Logistiikka Oy (333399-2024); 2025-04-04 Puolustusvoimat (217336-2025).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:825186-2026](https://ted.europa.eu/en/notice/-/detail/825186-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
