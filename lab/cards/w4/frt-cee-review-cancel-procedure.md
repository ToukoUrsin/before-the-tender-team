# PARTIAL: Central Europe (PL, SK, HU, SI): the review body cancels the whole procedure

**Idea.** When a review body cancels the whole procedure or the call itself, the purchase is still needed, so the same buyer publishes a new call for the same object.
**Rule.** If the national review body orders a procedure cancelled or annuls the call itself (Poland, Slovakia, Hungary, Slovenia), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Review-body decisions of four countries: Poland (KIO rulings, orzeczenia.uzp.gov.pl), Slovakia (UVO decisions on objections, uvo.gov.sk), Hungary (Arbitration Board decisions, dontobizottsag.kozbeszerzes.hu), Slovenia (review commission decisions, dkom.si)

**Verdict: PARTIAL.** fails: lead time (median 24.0 days (need 30))

| | |
|---|---|
| Signals | 88 in the file, 81 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 34 of 81 (95% interval 32% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 42%; n=81) |
| Baseline 2: matched organisations without the signal | 2.0% (253 control organisations) |
| Same organisations, same length of time just before the signal | 61% |
| Lift over random days | 2.16 (95% interval 1.30 to 3.60) |
| Lift over matched organisations | 16.43 (95% interval 4.22 to 63.95) |
| Lead time (signal to tender) | median 24.0 days; middle half 14.2 to 66.0; 44% at least 30 days ahead (n=34) |
| Real tenders in scope | 16844; caught 95 (0.6%); missed 16749 |
| Of those in Viran's dataset | 119 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 85 | 34% (29) | 0.4% (71 of 16844) | 2.98 |
| balanced | 240 | 81 | 42% (34) | 0.6% (95 of 16844) | 2.16 |
| wide | 365 | 72 | 51% (37) | 0.7% (113 of 16844) | 2.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 81 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 32% to 53% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.16 (95% interval 1.30 to 3.60) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.43 (95% interval 4.22 to 63.95) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 88 of 88 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 4.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 24.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-24: before 44% (25 of 57), after 38% (9 of 24)

## Leakage
- Signals with any linked tender: 47. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 4.3%.
- Hits inside 7 days: 4 (12%). Signals dated by an archive copy or an estimate: 88. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-24: before 44% (25 of 57), after 38% (9 of 24). Holds.

## Organisations
- 81 organisations in the signals, 81 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 57 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-14: Východoslovenský ústav srdcových a cievnych chorôb, a.s., UVO orders the buyer to cancel the procedure | challenged notice 617683-2022: Zber a zhodnotenie alebo zneškodnenie vybraných odpadov v kategórií nebezpečný (SVK 15104-6000/2022-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/12926?cHash=bfce57f5a7531df59ef0a787d6cd908f)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Poland, Slovakia, Hungary, Slovenia), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2023-11-09.  
  **Happened** 2023-05-10, 57 days later: Východoslovenský ústav srdcových a cievnych chorôb, a.s., Zber a zhodnotenie alebo zneškodnenie vybraných odpadov v kategórií nebezpečný. [ted:277383-2023](https://ted.europa.eu/en/notice/-/detail/277383-2023)
- **Saw** 2024-01-16: Érd Megyei Jogú Város Önkormányzata, The Arbitration Board annuls the call for competition | challenged notice 512937-2023: Közös IT beszerzés II. (HUN D.489/2023). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/13574/reszletek/)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Poland, Slovakia, Hungary, Slovenia), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2024-09-12.  
  **Happened** 2024-05-30, 135 days later: Érd Megyei Jogú Város Önkormányzata, Közös informatikai eszközbeszerzés. [ted:319695-2024](https://ted.europa.eu/en/notice/-/detail/319695-2024)
- **Saw** 2024-04-29: ELEKTRO LJUBLJANA, podjetje za distribucijo električne energije, d.d., The review commission annuls the whole procedure | challenged notice 102447-2024: Dobava števcev električne energije s PLC komunikacijskim vmesnikom (SVN 018-030/2024). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2024042218512317/)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Poland, Slovakia, Hungary, Slovenia), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2024-12-25.  
  **Happened** 2024-05-13, 14 days later: ELEKTRO LJUBLJANA, podjetje za distribucijo električne energije, d.d., Dobava števcev električne energije s PLC komunikacijskim vmesnikom. [ted:278629-2024](https://ted.europa.eu/en/notice/-/detail/278629-2024)
- **Saw** 2024-11-06: MIASTO WĘGRÓW, KIO orders the procedure annulled | challenged notice 357684-2024: Odbiór i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych z terenu Miasta Węgrowa w latach 2025-2026 (POL KIO 3006/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/20291)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Poland, Slovakia, Hungary, Slovenia), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2025-07-04.  
  **Happened** 2024-11-29, 23 days later: Miasto Węgrów, Odbiór i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych z terenu Miasta Węgrowa w latach 2025-2026 (II podejście). [ted:729438-2024](https://ted.europa.eu/en/notice/-/detail/729438-2024)
- **Saw** 2025-09-10: OBČINA BREŽICE, The review commission annuls the whole procedure | challenged notice 418477-2025: SONČNE ELEKTRARNE NA JAVNIH OBJEKTIH V LASTI OBČINE BREŽICE – 2. faza (SVN 018-091/2025). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2025090308562253/)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Poland, Slovakia, Hungary, Slovenia), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2026-05-08.  
  **Happened** 2025-09-16, 6 days later: OBČINA BREŽICE, Postavitev sončnih elektrarn na javnih objektih v lasti Občine Brežice - 2. faza. [ted:604884-2025](https://ted.europa.eu/en/notice/-/detail/604884-2025)

Signals with no tender (false alarms): 2021-05-03 Ministrstvo za izobraževanje, znanost in šport (SVN 018-051/2021); 2022-10-24 Občina Kamnik (SVN 018-092/2022); 2024-12-25 Budapest Főváros XIII. Kerületi Önkormányzat (HUN D.680/2024).
Tenders with no signal (misses): [ted:825029-2026](https://ted.europa.eu/en/notice/-/detail/825029-2026) 2026-11-27; [ted:825199-2026](https://ted.europa.eu/en/notice/-/detail/825199-2026) 2026-11-27; [ted:825575-2026](https://ted.europa.eu/en/notice/-/detail/825575-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
