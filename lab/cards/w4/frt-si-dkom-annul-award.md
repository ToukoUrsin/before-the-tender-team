# PARTIAL: Slovenia: the review commission annuls only the award decision (control group)

**Idea.** Control group: when only the award decision is annulled, the buyer decides again inside the same procedure and no new call is needed.
**Rule.** Control: if the review commission annuls only the award decision ('razveljavi odlocitev o oddaji'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being published.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Slovenian National Review Commission (Drzavna revizijska komisija, DKOM), published decisions

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.35 (95% interval 0.84 to 2.19) over a baseline of 22%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 123 in the file, 99 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 29 of 99 (95% interval 21% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 29%; n=99) |
| Baseline 2: matched organisations without the signal | 1.2% (164 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 1.35 (95% interval 0.84 to 2.19) |
| Lift over matched organisations | 17.35 (95% interval 3.79 to 79.41) |
| Lead time (signal to tender) | median 84.0 days; middle half 30.0 to 187.0; 76% at least 30 days ahead (n=29) |
| Real tenders in scope | 12057; caught 61 (0.5%); missed 11996 |
| Of those in Viran's dataset | 85 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 108 | 17% (18) | 0.3% (38 of 12057) | 1.26 |
| balanced | 240 | 99 | 29% (29) | 0.5% (61 of 12057) | 1.35 |
| wide | 365 | 90 | 39% (35) | 0.7% (88 of 12057) | 1.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 99 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 21% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.35 (95% interval 0.84 to 2.19) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.35 (95% interval 3.79 to 79.41) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 123 of 123 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 84.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-13: before 33% (23 of 69), after 20% (6 of 30)

## Leakage
- Signals with any linked tender: 43. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (10%). Signals dated by an archive copy or an estimate: 123. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-13: before 33% (23 of 69), after 20% (6 of 30). Holds.

## Organisations
- 83 organisations in the signals, 83 found as buyers in the corpus (19 exact name, 0 by name inside name, 0 by key words, 64 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-23: ONKOLOŠKI INŠTITUT LJUBLJANA, The review commission annuls only the award decision; the procedure continues | challenged notice 333873-2023: Nakup mamografskega aparata za potrebe oddelka radiologije (018-119/2023). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2023101609224038/)  
  **Predicted** Control: if the review commission annuls only the award decision ('razveljavi odlocitev o oddaji'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being published. Window closes 2024-06-19.  
  **Happened** 2024-05-28, 218 days later: ONKOLOŠKI INŠTITUT LJUBLJANA, NAKUP MAMOGRAFSKEGA APARATA ZA POTREBE ODDELKA RADIOLOGIJE. [ted:314376-2024](https://ted.europa.eu/en/notice/-/detail/314376-2024)
- **Saw** 2024-02-20: REPUBLIKA SLOVENIJA UPRAVNA ENOTA LJUBLJANA, The review commission annuls only the award decision; the procedure continues | challenged notice 618032-2023: ČIŠČENJE POSLOVNIH PROSTOROV Z DOBAVO SANITARNEGA MATERIALA (018-160/2023). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2024021313380244/)  
  **Predicted** Control: if the review commission annuls only the award decision ('razveljavi odlocitev o oddaji'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being published. Window closes 2024-10-17.  
  **Happened** 2024-03-21, 30 days later: REPUBLIKA SLOVENIJA UPRAVNA ENOTA LJUBLJANA, ČIŠČENJE POSLOVNIH PROSTOROV Z DOBAVO SANITARNEGA MATERIALA. [ted:171702-2024](https://ted.europa.eu/en/notice/-/detail/171702-2024)
- **Saw** 2025-06-05: NACIONALNI LABORATORIJ ZA ZDRAVJE, OKOLJE IN HRANO, The review commission annuls only the award decision; the procedure continues | challenged notice 72459-2025: Izvajanje storitev varovanja (018-037/2025). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2025052909282515/)  
  **Predicted** Control: if the review commission annuls only the award decision ('razveljavi odlocitev o oddaji'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being published. Window closes 2026-01-31.  
  **Happened** 2025-12-09, 187 days later: UNIVERZITETNI KLINIČNI CENTER LJUBLJANA, Izvajanje zavarovalnih storitev za potrebe UKC Ljubljana. [ted:815240-2025](https://ted.europa.eu/en/notice/-/detail/815240-2025)
- **Saw** 2025-11-04: UNIVERZITETNI KLINIČNI CENTER LJUBLJANA, The review commission annuls only the award decision; the procedure continues | challenged notice 129304-2025: Nakup robotiziranega sistema za pripravo, shranjevanje in razdeljevanje zdravil za Lekarno UKC Ljubljana (018-117/2025). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2025102813165030/)  
  **Predicted** Control: if the review commission annuls only the award decision ('razveljavi odlocitev o oddaji'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being published. Window closes 2026-07-02.  
  **Happened** 2025-11-10, 6 days later: SPLOŠNA BOLNIŠNICA DR. JOŽETA POTRČA PTUJ, Nabava lekarniškega robota. [ted:744127-2025](https://ted.europa.eu/en/notice/-/detail/744127-2025)
- **Saw** 2026-02-26: OKROŽNO SODIŠČE V MARIBORU, The review commission annuls only the award decision; the procedure continues | challenged notice 646892-2025: Fizično in tehnično varovanje Okrožnega sodišča v Mariboru, Okrajnega sodišča v Mariboru, Okrajnega sodišča v Slovenski Bistrici in Okrajnega sodišča v Lenartu (018-003/2026). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2026021911514428/)  
  **Predicted** Control: if the review commission annuls only the award decision ('razveljavi odlocitev o oddaji'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision being published. Window closes 2026-10-24.  
  **Happened** 2026-05-21, 84 days later: OKROŽNO SODIŠČE V MARIBORU, Izbira izvajalca za opravljanje fizičnega, tehničnega in intervencijskega varovanja.. [ted:347993-2026](https://ted.europa.eu/en/notice/-/detail/347993-2026)

Signals with no tender (false alarms): 2021-09-07 Slovensko narodno gledališče Maribor (018-129/2021); 2023-05-02 OBČINA TREBNJE (018-042/2023); 2024-12-06 ELES, d. o. o., operater kombiniranega prenosnega in distribucijskega elektroenergetskega omrežja (018-133/2024).
Tenders with no signal (misses): [ted:824615-2026](https://ted.europa.eu/en/notice/-/detail/824615-2026) 2026-11-27; [ted:824715-2026](https://ted.europa.eu/en/notice/-/detail/824715-2026) 2026-11-27; [ted:825010-2026](https://ted.europa.eu/en/notice/-/detail/825010-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
