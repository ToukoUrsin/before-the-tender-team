# PROVEN: TED prior notices: planned date at least 60 days ahead, same 8-digit CPV

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 12203 in the file, 9752 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 5429 of 9752 (95% interval 55% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 56%; n=9752) |
| Baseline 2: matched organisations without the signal | 9.6% (5741 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.70 (95% interval 1.64 to 1.75) |
| Lift over matched organisations | 5.79 (95% interval 5.43 to 6.17) |
| Lead time (signal to tender) | median 98.0 days; middle half 51.0 to 157.0; 85% at least 30 days ahead (n=5429) |
| Real tenders in scope | 243003; caught 15724 (6.5%); missed 227279 |
| Of those in Viran's dataset | 3569 in scope, 485 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 10599 | 46% (4827) | 4.8% (11691 of 243003) | 1.65 |
| balanced | 90 | 9752 | 56% (5429) | 6.5% (15724 of 243003) | 1.70 |
| wide | 270 | 8192 | 67% (5496) | 8.9% (21701 of 243003) | 1.62 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9752 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 55% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.70 (95% interval 1.64 to 1.75) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.79 (95% interval 5.43 to 6.17) over a baseline of 9.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-21: before 55% (3745 of 6840), after 58% (1684 of 2912)

## Leakage
- Signals with any linked tender: 7414. Tender on or before the signal (and none after): 21. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 214 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 12203.

## Out of time
- cut 2025-05-21: before 55% (3745 of 6840), after 58% (1684 of 2912). Holds.

## Organisations
- 2870 organisations in the signals, 2870 found as buyers in the corpus (1070 exact name, 0 by name inside name, 0 by key words, 1800 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-12: Kuntien Tiera Oy, Finland – Office and computing machinery, equipment and supplies except furniture and software packages – Tiera Verkkokauppa, ICT-laitteiden, -ohjelmistojen ja -palvelujen hankintakanava (ennakkoilmoitus) | planned date of the contract notice (BT-127): 2024-05-09 | notice type pin-only (23225-2024). [source](https://ted.europa.eu/en/notice/-/detail/23225-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2024-08-07.  
  **Happened** 2024-06-17, 157 days later: Kuntien Tiera Oy, Tiera Verkkokauppa - ICT-laitteiden, -ohjelmistojen ja -palvelujen hankintakanava. [ted:356556-2024](https://ted.europa.eu/en/notice/-/detail/356556-2024)
- **Saw** 2024-04-15: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Germany – Railway construction works – Hochleistungskorridor (HLK) Köln – Hagen | planned date of the contract notice (BT-127): 2024-09-02 | notice type pin-only (220065-2024). [source](https://ted.europa.eu/en/notice/-/detail/220065-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2024-12-01.  
  **Happened** 2024-06-05, 51 days later: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Erweiterungsvorhaben (PQ) WE Schwanheide Strecke 6100 (keine Verbundvergabe). [ted:332183-2024](https://ted.europa.eu/en/notice/-/detail/332183-2024)
- **Saw** 2025-02-03: Statens vegvesen, Norway – Construction work for bridges and tunnels, shafts and subways – Market meeting for the procurement of E39 Rogfast Electro and Automation. | planned date of the contract notice (BT-127): 2025-09-26 | notice type pin-only (73768-2025). [source](https://ted.europa.eu/en/notice/-/detail/73768-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2025-12-25.  
  **Happened** 2025-10-01, 240 days later: Statens vegvesen, E39 Rogfast - E07 Electro and automation system. [ted:641917-2025](https://ted.europa.eu/en/notice/-/detail/641917-2025)
- **Saw** 2025-02-17: Oslo kommune v/ Bymiljøetaten, Norway – IT services: consulting, software development, Internet and support – 163-BYM-2024 - Invitation to a dialogue conference for the procurement of a joint MOM system for the Agency for Urban Environment | planned date of the contract notice (BT-127): 2025-06-01 | notice type pin-only (103166-2025). [source](https://ted.europa.eu/en/notice/-/detail/103166-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2025-08-30.  
  **Happened** 2025-05-26, 98 days later: Oslo kommune v/ Bymiljøetaten, 150-BYM-2024 Project Hotel. [ted:335900-2025](https://ted.europa.eu/en/notice/-/detail/335900-2025)
- **Saw** 2025-03-20: Fimlab Laboratoriot Oy, Finland – Medical equipments, pharmaceuticals and personal care products – TIETOPYYNTÖ LC-MS/MS analyysimenetelmät, reagenssit, tarvikkeet ja tukipalvelut | planned date of the contract notice (BT-127): 2025-06-18 | notice type pin-only (181359-2025). [source](https://ted.europa.eu/en/notice/-/detail/181359-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2025-09-16.  
  **Happened** 2025-04-07, 18 days later: Fimlab Laboratoriot Oy, Valmiselatusaineet. [ted:221485-2025](https://ted.europa.eu/en/notice/-/detail/221485-2025)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-07-05 AZIENDA OSPEDALIERO UNIVERSITARIA SS ANTONIO E BIAGIO E C. ARRIGO (402394-2024); 2025-04-01 Direktoratet for samfunnssikkerhet og beredskap (DSB) (207507-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
