# DEAD: Czech Republic: hospital on the dated list of REACT-EU project applications (IROP call 98) -> any medical-equipment tender of its own (CPV 331)

**Idea.** The Czech managing body published, on 14 June 2021, every hospital project applying for REACT-EU money to renew equipment, with the amount and the state of evaluation. The list names the hospital and the money, not the device; each hospital then tenders for the equipment itself.
**Rule.** If a hospital is on the dated list of REACT-EU project applications, expect a call for tenders of its own on TED for medical equipment (CPV 331) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Centre for Regional Development (CRR) of the Czech Republic: table of project applications in IROP call 98 (REACT-EU), data as of 14 June 2021

**Verdict: DEAD.** these organisations publish such a tender anyway: 78% of random days are followed by one inside the window, so the best possible lift is 1.28 and the measured one is 1.20

| | |
|---|---|
| Signals | 114 in the file, 113 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 94%: 106 of 113 (95% interval 88% to 97%) |
| Baseline 1: same organisations, random days away from the signal's own window | 78% (organisation level; after the signal: 94%; n=113) |
| Baseline 2: matched organisations without the signal | 59% (46 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.20 (95% interval 1.07 to 1.33) |
| Lift over matched organisations | 1.60 (95% interval 1.36 to 1.88) |
| Lead time (signal to tender) | median 60.5 days; middle half 8.0 to 208.5; 59% at least 30 days ahead (n=106) |
| Real tenders in scope | 7728; caught 893 (12%); missed 6835 |
| Of those in Viran's dataset | 35 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 113 | 65% (74) | 4.1% (314 of 7728) | 0.89 |
| balanced | 365 | 113 | 94% (106) | 12% (893 of 7728) | 1.20 |
| wide | 730 | 113 | 98% (111) | 28% (2153 of 7728) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 113 scoreable signals (need 30)
- PASS **hit rate**: 94%, 95% interval 88% to 97% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.20 (95% interval 1.07 to 1.33) over a baseline of 78%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.60 (95% interval 1.36 to 1.88) over a baseline of 59%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.5 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-14: before 94% (106 of 113), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 111. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-06-14: before 94% (106 of 113), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 83 organisations in the signals, 82 found as buyers in the corpus (82 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-14: Nemocnice České Budějovice, a.s., REACT-EU project application 'Přístavby, nástavby a stavební úpravy pavilonu CH Nemocnice České Budějovice, a.s.' (EU contribution CZK 500,000,000; state on 14 Jun 2021: Pozitivně ukončeno hodnocení) (IROP98-049). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect a call for tenders of its own on TED for medical equipment (CPV 331) within 365 days. Window closes 2022-06-14.  
  **Happened** 2021-08-10, 57 days later: Nemocnice České Budějovice, a.s., Dezinfektory a sušící skříně pro flexibilní endoskopy. [ted:406448-2021](https://ted.europa.eu/en/notice/-/detail/406448-2021)
- **Saw** 2021-06-14: Nemocnice Pardubického kraje, a.s., REACT-EU project application 'NPK, a.s., Pardubická nemocnice - vybavení navazujících oborů na UP 1' (EU contribution CZK 500,000,000; state on 14 Jun 2021: Negativně ukončeno hodnocení) (IROP98-042). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect a call for tenders of its own on TED for medical equipment (CPV 331) within 365 days. Window closes 2022-06-14.  
  **Happened** 2021-06-22, 8 days later: Nemocnice Pardubického kraje, a.s., Flexibilní endoskopy. [ted:312591-2021](https://ted.europa.eu/en/notice/-/detail/312591-2021)
- **Saw** 2021-06-14: Nemocnice Blansko, REACT-EU project application 'Přístrojové vybavení pro Nemocnici Blansko' (EU contribution CZK 88,140,620; state on 14 Jun 2021: Probíhá Analýza rizik ex-ante) (IROP98-027). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect a call for tenders of its own on TED for medical equipment (CPV 331) within 365 days. Window closes 2022-06-14.  
  **Happened** 2022-01-04, 204 days later: Nemocnice Blansko, Dodávka monitorovacího systému do Nemocnice Blansko. [ted:2498-2022](https://ted.europa.eu/en/notice/-/detail/2498-2022)
- **Saw** 2021-06-14: Krajská zdravotní, a.s., REACT-EU project application 'Přístrojové vybavení nemocnice Most' (EU contribution CZK 137,557,000; state on 14 Jun 2021: Probíhá hodnocení Formálních náležitostí a přijatelnosti) (IROP98-095). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect a call for tenders of its own on TED for medical equipment (CPV 331) within 365 days. Window closes 2022-06-14.  
  **Happened** 2021-06-16, 2 days later: Krajská zdravotní, a.s., Dodávky zdravotnického vybavení pro Krajskou zdravotní, a.s., 2021. [ted:301466-2021](https://ted.europa.eu/en/notice/-/detail/301466-2021)
- **Saw** 2021-06-14: Uherskohradišťská nemocnice a.s., REACT-EU project application 'Rozvoj, modernizace a posílení odolnosti v Uherskohradišťské nemocnici a. s. s ohledem na potenciální hrozby' (EU contribution CZK 115,637,570; state on 14 Jun 2021: Probíhá hodnocení Formálních náležitostí a přijatelnosti) (IROP98-066). [source](https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf)  
  **Predicted** If a hospital is on the dated list of REACT-EU project applications, expect a call for tenders of its own on TED for medical equipment (CPV 331) within 365 days. Window closes 2022-06-14.  
  **Happened** 2022-04-15, 305 days later: Uherskohradišťská nemocnice a.s., Dodávky odběrových souprav pro odběry plné krve včetně bezplatné výpůjčky automatických lisů na zpracování krve a odběrových míchacích vah. [ted:199035-2022](https://ted.europa.eu/en/notice/-/detail/199035-2022)

Signals with no tender (false alarms): 2021-06-14 Městská nemocnice Čáslav (IROP98-043); 2021-06-14 Krajská majetková, příspěvková organizace (IROP98-058); 2021-06-14 Nemocnice TGM Hodonín, příspěvková organizace (IROP98-093).
Tenders with no signal (misses): [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27; [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
