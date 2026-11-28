# PARTIAL: EU: Horizon Europe grants (CORDIS), grant number quoted in a later tender

**Idea.** A research grant gets a public number when it is signed; the lab that later buys an instrument with the money quotes that number in its tender.
**Rule.** If a Horizon Europe grant is signed, expect a TED contract notice that quotes the grant number within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** CORDIS bulk data, Horizon Europe projects

**Verdict: PARTIAL.** fails: hit rate (1.2%, 95% interval 1.0% to 1.6% (lower end must reach 10%)); fails: the code is not in tenders before the signal (46 of 205 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 24413 in the file, 4930 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.2%: 61 of 4930 (95% interval 1.0% to 1.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 93% (4988 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 0.98 (95% interval 0.97 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 61 of 263 codes ever seen in a notice |
| Lead time (signal to tender) | median 287.0 days; middle half 111.0 to 587.0; 95% at least 30 days ahead (n=61) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which grant schemes count: only ERC grants, or all research and innovation schemes, or every scheme
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["ERC"] | 2282 | 0.8% (19) | n/a (0 of 0) | n/a |
| balanced | ["ERC", "RIA", "IA", "EIC", "JU"] | 4930 | 1.2% (61) | n/a (0 of 0) | n/a |
| wide | ["CSA", "EIC", "ERC", "IA", "JU", "MSCA", "RIA", "other"] | 8730 | 0.9% (78) | n/a (0 of 0) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4930 scoreable signals (need 30)
- FAIL **hit rate**: 1.2%, 95% interval 1.0% to 1.6% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 46 of 205 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 24413 of 24413 dates are estimates; scored 120 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 287.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-26: before 1.3% (44 of 3452), after 1.1% (17 of 1478)

## Leakage
- Signals with any linked tender: 205. Tender on or before the signal (and none after): 38. Same procedure as the signal: 0. Share not ahead: 18%.
- Hits inside 7 days: 1 (1.6%). Signals dated by an archive copy or an estimate: 24413. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 263; already in a notice on or before the signal date: 61; only ever in awards, direct awards or prior notices (no call): 58.

## Out of time
- cut 2023-05-26: before 1.3% (44 of 3452), after 1.1% (17 of 1478). Holds.

## Organisations
- 14761 organisations in the signals, 9828 found as buyers in the corpus (8253 exact name, 1065 by name inside name, 510 by key words, 0 by national id); 4933 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-19: INM - LEIBNIZ-INSTITUT FUER NEUE MATERIALIEN GEMEINNUETZIGE GMBH, LoopOfFun | Closed-loop control of fungal materials | HORIZON-EIC (101070817). [source](https://cordis.europa.eu/project/id/101070817)  
  **Predicted** If a Horizon Europe grant is signed, expect a TED contract notice that quotes the grant number within 1,095 days. Window closes 2025-10-18.  
  **Happened** 2023-08-02, 287 days later: Kemijski inštitut, Nanomanipulator posameznih molekul na osnovi TIRF in optične pincete. [ted:470953-2023](https://ted.europa.eu/en/notice/-/detail/470953-2023)
- **Saw** 2023-03-14: EREVNITIKO PANEPISTIMIAKO INSTITOUTO SYSTIMATON EPIKOINONION KAI YPOLOGISTON, DigInTraCE | A Digital value chain Integration Traceability framework for process industries for Circularity and low Emissions by waste reduction and use of second | HORIZON-RIA (101091801). [source](https://cordis.europa.eu/project/id/101091801)  
  **Predicted** If a Horizon Europe grant is signed, expect a TED contract notice that quotes the grant number within 1,095 days. Window closes 2026-03-13.  
  **Happened** 2023-07-03, 111 days later: Ερευνητικό Πανεπιστημιακό Ινστιτούτο Συστημάτων Επικοινωνιών και Υπολογιστών, Προμήθεια συστήματος πολυφασματικών καμερών. [ted:398068-2023](https://ted.europa.eu/en/notice/-/detail/398068-2023)
- **Saw** 2023-03-31: INESC ID INSTITUTO DE ENGENHARIADE SISTEMAS E COMPUTADORES INVESTIGACAO E DESENVOLVIMENTO EM LISBOA, ACES | Autopoietic Cognitive Edge-cloud Services | HORIZON-RIA (101093126). [source](https://cordis.europa.eu/project/id/101093126)  
  **Predicted** If a Horizon Europe grant is signed, expect a TED contract notice that quotes the grant number within 1,095 days. Window closes 2026-03-30.  
  **Happened** 2023-05-19, 49 days later: Swedavia AB, Möbler och tillhörande inredning. [ted:297544-2023](https://ted.europa.eu/en/notice/-/detail/297544-2023)
- **Saw** 2023-06-08: UNIWERSYTET JAGIELLONSKI, COeXISTENCE | Playing urban mobility games with intelligent machines. Framework to discover and mitigate human-machine conflicts. | HORIZON-ERC (101075838). [source](https://cordis.europa.eu/project/id/101075838)  
  **Predicted** If a Horizon Europe grant is signed, expect a TED contract notice that quotes the grant number within 1,095 days. Window closes 2026-06-07.  
  **Happened** 2025-10-31, 876 days later: Uniwersytet Jagielloński, Wyłonienie Wykonawcy w zakresie dostawy 4 szt. serwerów dla Wydziału Matematyki i Informatyki Uniwersytetu Jagiellońskiego w podziale na trzy części.. [ted:723441-2025](https://ted.europa.eu/en/notice/-/detail/723441-2025)
- **Saw** 2023-11-17: UNIVERSIDADE DO MINHO, NBSINFRA | CITYNATURE-BASED SOLUTIONS INTEGRATION TO LOCAL URBAN INFRASTRUCTURE PROTECTION FOR A CLIMATE RESILIENT SOCIETY | HORIZON-RIA (101121210). [source](https://cordis.europa.eu/project/id/101121210)  
  **Predicted** If a Horizon Europe grant is signed, expect a TED contract notice that quotes the grant number within 1,095 days. Window closes 2026-11-16.  
  **Happened** 2025-06-26, 587 days later: ОБЩИНА РУСЕ, Доставка на компютърна и периферна техника за Община Русе и за всички второстепенни разпоредители с бюджетни кредити, които нямат статут на юридически лица и не са възложители по ЗОП, по обособени позиции. [ted:414531-2025](https://ted.europa.eu/en/notice/-/detail/414531-2025)

Signals with no tender (false alarms): 2022-03-11 UNIVERSITA DEGLI STUDI DI PADOVA (101045989); 2022-11-05 UNIVERSITA DEGLI STUDI DI ROMA TOR VERGATA (101070908); 2023-04-15 ETHNICON METSOVION POLYTECHNION (101094818).

## Earlier claim
- {"where": "signals/proof/erc-horizon-instruments.md; signals_summary.csv row erc-horizon-instruments", "n_signals": null, "hit_rate": 0.01, "median_lead_days": 196, "baseline": null, "verdict": "PARTIAL", "text": "84 lab-instrument tenders on TED 2023 to 2026 quote a grant number; ERC grants: tender a median 196 days after signature, but only about 1% of ERC grants ever show up on TED. The Spanish equipment-grant part of this family is in the es-eqc-grants files."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
