# PARTIAL: Slovakia: the procurement office (UVO) orders a procedure cancelled

**Idea.** When the Slovak review body orders the buyer to cancel the procedure, the purchase is still needed, so the same buyer publishes a new call for the same object.
**Rule.** If UVO orders a buyer to cancel the procedure used (section 175(1)(b)), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** UVO list of decisions on objections, general agenda, outcome 'upheld' (uvo.gov.sk)

**Verdict: PARTIAL.** fails: enough signals (12 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 2.34 (95% interval 0.63 to 8.77) over a baseline of 15%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 11.00 (95% interval 0.67 to 179.30) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (25% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 16.0 days (need 30)); fails: holds after the cut date (cut 2023-11-03: before 50% (4 of 8), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 13 in the file, 12 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 5 of 12 (95% interval 19% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 42%; n=12) |
| Baseline 2: matched organisations without the signal | 0% (56 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 2.34 (95% interval 0.63 to 8.77) |
| Lift over matched organisations | 11.00 (95% interval 0.67 to 179.30) |
| Lead time (signal to tender) | median 16.0 days; middle half 14.0 to 37.0; 40% at least 30 days ahead (n=5) |
| Real tenders in scope | 774; caught 11 (1.4%); missed 763 |
| Of those in Viran's dataset | 8 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 12 | 42% (5) | 1.4% (11 of 774) | 3.88 |
| balanced | 240 | 12 | 42% (5) | 1.4% (11 of 774) | 2.34 |
| wide | 365 | 10 | 50% (5) | 1.4% (11 of 774) | 2.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 12 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 19% to 68% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.34 (95% interval 0.63 to 8.77) over a baseline of 15%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 11.00 (95% interval 0.67 to 179.30) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 13 of 13 dates are estimates; scored 5 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 25% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 16.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-03: before 50% (4 of 8), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 25%.
- Hits inside 7 days: 1 (20%). Signals dated by an archive copy or an estimate: 13. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-03: before 50% (4 of 8), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 12 organisations in the signals, 12 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 11 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-03: Západoslovenská vodárenská spoločnosť, a.s., UVO orders the buyer to cancel the procedure | challenged notice 363748-2022: Dodávka motorových vozidiel  pre ZsVS, a.s. (14075-6000/2022-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/12712?cHash=dd2d06d516065093d392ace43fd1f23b)  
  **Predicted** If UVO orders a buyer to cancel the procedure used (section 175(1)(b)), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final. Window closes 2023-08-31.  
  **Happened** 2023-01-06, 3 days later: Západoslovenská vodárenská spoločnosť, a.s., Dodávka motorových vozidiel  pre ZsVS, a.s._časť 3. [ted:11359-2023](https://ted.europa.eu/en/notice/-/detail/11359-2023)
- **Saw** 2023-01-07: Národný ústav detských chorôb, UVO orders the buyer to cancel the procedure | challenged notice 631766-2021: Upratovacie a čistiace služby (13892-6000/2022-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/12724?cHash=24fe6a9b5303d8af0e9c06ecbe0df131)  
  **Predicted** If UVO orders a buyer to cancel the procedure used (section 175(1)(b)), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final. Window closes 2023-09-04.  
  **Happened** 2023-01-23, 16 days later: Národný ústav detských chorôb, Upratovacie a čistiace služby. [ted:42910-2023](https://ted.europa.eu/en/notice/-/detail/42910-2023)
- **Saw** 2023-03-12: Východoslovenský ústav srdcových a cievnych chorôb, a.s., UVO orders the buyer to cancel the procedure | challenged notice 617683-2022: Zber a zhodnotenie alebo zneškodnenie vybraných odpadov v kategórií nebezpečný (15104-6000/2022-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/12926?cHash=bfce57f5a7531df59ef0a787d6cd908f)  
  **Predicted** If UVO orders a buyer to cancel the procedure used (section 175(1)(b)), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final. Window closes 2023-11-07.  
  **Happened** 2023-05-10, 59 days later: Východoslovenský ústav srdcových a cievnych chorôb, a.s., Zber a zhodnotenie alebo zneškodnenie vybraných odpadov v kategórií nebezpečný. [ted:277383-2023](https://ted.europa.eu/en/notice/-/detail/277383-2023)
- **Saw** 2023-11-03: Univerzitná nemocnica Bratislava, UVO orders the buyer to cancel the procedure | challenged notice 472656-2023: Komplexné upratovacie, čistiace a dezinfekčné služby (14036-6000/2023-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/13587?cHash=b386ad012dcdf24fd25c7d1b6593ba07)  
  **Predicted** If UVO orders a buyer to cancel the procedure used (section 175(1)(b)), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final. Window closes 2024-06-30.  
  **Happened** 2023-11-17, 14 days later: Univerzitná nemocnica Bratislava, Komplexné upratovacie, čistiace a dezinfekčné služby. [ted:701280-2023](https://ted.europa.eu/en/notice/-/detail/701280-2023)
- **Saw** 2024-04-28: Ministerstvo zdravotníctva Slovenskej republiky, UVO orders the buyer to cancel the procedure | challenged notice 672946-2023: Stacionárny angiografický röntgenový systém a USG prístroj pre TTE/TEE a ICE s príslušenstvom a SW pre EP procedúry s integráciou do angiografického systému (5896-6000/2024-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/14017?cHash=c9a394905ea90c1f51dde60f9d895279)  
  **Predicted** If UVO orders a buyer to cancel the procedure used (section 175(1)(b)), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision becoming final. Window closes 2024-12-24.  
  **Happened** 2024-06-04, 37 days later: Ministerstvo zdravotníctva Slovenskej republiky, „Stacionárny angiografický röntgenový systém a USG prístroj pre TTE/TEE a ICE s príslušenstvom a SW pre EP procedúry s integráciou do angiografického systému II“. [ted:327597-2024](https://ted.europa.eu/en/notice/-/detail/327597-2024)

Signals with no tender (false alarms): 2023-02-01 Železnice Slovenskej republiky (15102-6000/2022-OD); 2023-07-15 DataCentrum elektronizácie územnej samosprávy Slovenska (7646-6000/2023-OD); 2025-10-04 Slovenské národné múzeum (10656-6000/2025).
Tenders with no signal (misses): [ted:818093-2026](https://ted.europa.eu/en/notice/-/detail/818093-2026) 2026-11-25; [ted:816559-2026](https://ted.europa.eu/en/notice/-/detail/816559-2026) 2026-11-24; [ted:812635-2026](https://ted.europa.eu/en/notice/-/detail/812635-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
