# PROVEN: TED prior notices with a planned date: it

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4194 in the file, 3502 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 62%: 2174 of 3502 (95% interval 60% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 62%; n=3502) |
| Baseline 2: matched organisations without the signal | 17% (3421 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 1.81 (95% interval 1.72 to 1.91) |
| Lift over matched organisations | 3.68 (95% interval 3.41 to 3.98) |
| Lead time (signal to tender) | median 54.0 days; middle half 22.0 to 100.0; 69% at least 30 days ahead (n=2174) |
| Real tenders in scope | 158655; caught 4724 (3.0%); missed 153931 |
| Of those in Viran's dataset | 2620 in scope, 165 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 3727 | 49% (1810) | 2.0% (3224 of 158655) | 1.79 |
| balanced | 90 | 3502 | 62% (2174) | 3.0% (4724 of 158655) | 1.81 |
| wide | 270 | 2964 | 76% (2240) | 4.3% (6801 of 158655) | 1.62 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3502 scoreable signals (need 30)
- PASS **hit rate**: 62%, 95% interval 60% to 64% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.81 (95% interval 1.72 to 1.91) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.68 (95% interval 3.41 to 3.98) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-07: before 62% (1519 of 2459), after 63% (655 of 1043)

## Leakage
- Signals with any linked tender: 2958. Tender on or before the signal (and none after): 35. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 181 (8.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4194.

## Out of time
- cut 2025-07-07: before 62% (1519 of 2459), after 63% (655 of 1043). Holds.

## Organisations
- 1436 organisations in the signals, 1436 found as buyers in the corpus (501 exact name, 0 by name inside name, 0 by key words, 935 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-18: Gemeente Zwolle, Netherlands – IT services: consulting, software development, Internet and support – Financieel systeem (SaaS) | planned date of the contract notice (BT-127): 2024-04-29 | notice type pin-only (160047-2024). [source](https://ted.europa.eu/en/notice/-/detail/160047-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-07-28.  
  **Happened** 2024-04-09, 22 days later: Gemeente Zwolle, Anonimisering. [ted:208859-2024](https://ted.europa.eu/en/notice/-/detail/208859-2024)
- **Saw** 2024-05-02: Bærum kommune, Norway – Computer facilities management services – Invitation to market dialogue - procurement of operational services for operation of the Contracting Authority ́s own hybrid data centres, including backup system(s). | planned date of the contract notice (BT-127): 2024-06-06 | notice type pin-only (260899-2024). [source](https://ted.europa.eu/en/notice/-/detail/260899-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-09-04.  
  **Happened** 2024-06-25, 54 days later: Bærum kommune, Qualification - Procurement of IT operational services for the customer ́s computer centres with storage and network/infrastructure.. [ted:374812-2024](https://ted.europa.eu/en/notice/-/detail/374812-2024)
- **Saw** 2025-03-31: Region Örebro Län, Sweden – IT services: consulting, software development, Internet and support – RFI IT-system och stöd för inköp och beställning av tandtekniska tjänster | planned date of the contract notice (BT-127): 2025-09-11 | notice type pin-only (203054-2025). [source](https://ted.europa.eu/en/notice/-/detail/203054-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-12-10.  
  **Happened** 2025-07-09, 100 days later: Region Örebro Län, System för tolk- och översättarservice. [ted:445518-2025](https://ted.europa.eu/en/notice/-/detail/445518-2025)
- **Saw** 2025-04-24: Centrum Informatyki Resortu Finansów, Poland – Technical computer support services – Świadczenie usługi rozwoju i utrzymania systemu Cyfrowa Granica | planned date of the contract notice (BT-127): 2025-12-31 | notice type pin-rtl (263822-2025). [source](https://ted.europa.eu/en/notice/-/detail/263822-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-03-31.  
  **Happened** 2025-10-07, 166 days later: Centrum Informatyki Resortu Finansów, Świadczenie Usługi Wsparcia, dla posiadanego oprogramowania Fokus Magazyn, Ewidencje US oraz Właściwość Miejscowa. [ted:656681-2025](https://ted.europa.eu/en/notice/-/detail/656681-2025)
- **Saw** 2026-04-29: Max-Planck-Gesellschaft zur Förderung der Wissenschaften e.V., handelnd durch Max Planck Information and Technology (MaxIT), Germany – Software package and information systems – Lieferung von Softwarelizenzen sowie Wartungs- und Supportleistungen für eine Client-Management-Lösung (Matrix42) | planned date of the contract notice (BT-127): 2026-06-03 | notice type pin-rtl (294098-2026). [source](https://ted.europa.eu/en/notice/-/detail/294098-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-09-01.  
  **Happened** 2026-05-06, 7 days later: Max Planck Information and Technology (MaxIT), GitLab 2026. [ted:308976-2026](https://ted.europa.eu/en/notice/-/detail/308976-2026)

Signals with no tender (false alarms): 2023-10-02 Gemeente Edam-Volendam (593119-2023); 2024-08-23 Ríkiskaup (507710-2024); 2025-05-23 Wismut GmbH (334743-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
