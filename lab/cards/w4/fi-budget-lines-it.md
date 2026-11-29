# PARTIAL: Finland: IT systems named in county budgets and investment plans

**Idea.** A county budget or investment plan that names an IT system for a year tells a supplier, a year ahead, which county will tender it.
**Rule.** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Adopted budgets and investment plans of Finnish wellbeing counties (council meeting systems and county sites)

**Verdict: PARTIAL.** fails: enough signals (18 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.57 (95% interval 0.49 to 5.06) over a baseline of 18%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.41 (95% interval 0.46 to 4.37) over a baseline of 19%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-05-02: before 17% (2 of 12), after 50% (3 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 37 in the file, 18 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 5 of 18 (95% interval 12% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 29%; n=17) |
| Baseline 2: matched organisations without the signal | 19% (9 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.57 (95% interval 0.49 to 5.06) |
| Lift over matched organisations | 1.41 (95% interval 0.46 to 4.37) |
| Lead time (signal to tender) | median 209.0 days; middle half 77.0 to 331.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 341; caught 12 (3.5%); missed 329 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the end of the budget year we still wait (days)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 18 | 22% (4) | 3.5% (12 of 341) | 3.38 |
| balanced | 183 | 18 | 28% (5) | 3.5% (12 of 341) | 1.57 |
| wide | 365 | 5 | 20% (1) | 3.5% (12 of 341) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 18 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 12% to 51% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.57 (95% interval 0.49 to 5.06) over a baseline of 18%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.41 (95% interval 0.46 to 4.37) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5 of 37 dates are estimates; scored 45 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 209.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-05-02: before 17% (2 of 12), after 50% (3 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 5. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-02: before 17% (2 of 12), after 50% (3 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-10: Varsinais-Suomen hyvinvointialue, 2023: Asiakas- ja potilastietojärjestelmien konsolidointi / Asiakas- ja potilastietojärjestelmien päivitys (G3-yhteistyössä). [source](https://www.varha.fi/sites/default/files/2024-01/talousarvio_2023_ja_taloussuunnitelma_2023-2025.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2024-07-01.  
  **Happened** 2023-04-28, 77 days later: Varsinais-Suomen hyvinvointialue, Varsinais-Suomen hyvinvointialueen sosiaalihuollon asiakastietojärjestelmän käyttöoikeuden ja siihen liittyvien palveluiden hankinta. [hilma:2023-126968](https://www.hankintailmoitukset.fi/fi/public/procurement/87049/notice/126968/overview)
- **Saw** 2023-12-21: Keski-Uudenmaan hyvinvointialue, 2025: Tietoallas ja tiedolla johtaminen. [source](https://keuh.cloudnc.fi/download/noname/%7Bb7e43a2f-741c-4896-960d-6e4be5e33bf3%7D/43210)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2026-01-20, 761 days later: Keski-Uudenmaan hyvinvointialue, KEUHDno-2025-5300 / Tiedolla johtamisen asiantuntijapalvelut, AI-avusteiset asiantuntijapalvelut ja AI-agenttikirjasto Keusoten asiantuntijaresursseille | Osa-alue 2: AI-avustetut asiantuntijapalvelut ja AI agenttikirjasto Keusoten asiantuntijaresursseille | Osa-alue 1: Tiedolla johtamisen asiantuntijapalvelut. [hilma:2026-038496](https://www.hankintailmoitukset.fi/fi/public/procedure/25666/enotice/38496/)
- **Saw** 2024-12-17: Pohjois-Pohjanmaan hyvinvointialue, 2025: Sähköisen arkiston laajennus ja siirrot. [source](https://pohde.fi/wp-content/uploads/2024/12/Taloussuunnitelma_2025-2027_aluevaltuuston-hyvaksyma-16.12.2024.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2025-11-13, 331 days later: Pohjois-Pohjanmaan hyvinvointialue, Buildercom sähköinen arkisto- ja projektipankkisovellus (BEM-rakennuttamisen kohdepalvelu). [hilma:2025-033930](https://www.hankintailmoitukset.fi/fi/public/procedure/22743/enotice/33930/)
- **Saw** 2025-01-23: Lapin hyvinvointialue, 2025: hoitajakutsu ja henkilöturvajärjestelmien uusimiseksi on varattu vuodelle 2025. [source](https://lapha.fi/documents/594637/716511/Lapin+hyvinvointialueen+investointisuunnitelma+2025-2028.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2025-08-20, 209 days later: Lapin hyvinvointialue, Lapin hyvinvointialueen kameravalvontajärjestelmä. [hilma:2025-028471](https://www.hankintailmoitukset.fi/fi/public/procedure/18942/enotice/28471/)
- **Saw** 2025-01-23: Lapin hyvinvointialue, 2025: Tokka-hanke (APTJ-hankinta ja käyttöönotto). [source](https://lapha.fi/documents/594637/716511/Lapin+hyvinvointialueen+investointisuunnitelma+2025-2028.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2025-03-26, 62 days later: Lapin hyvinvointialue, Pegasos-OMNI360-potilastietojärjestelmien yhdistäminen sekä tietovaraston ja käyttöpalvelun hankinta. [hilma:2025-022380](https://www.hankintailmoitukset.fi/fi/public/procedure/15210/enotice/22380/)

Signals with no tender (false alarms): 2022-12-27 Varsinais-Suomen hyvinvointialue; 2023-12-21 Keski-Uudenmaan hyvinvointialue; 2024-04-29 Pirkanmaan hyvinvointialue.
Tenders with no signal (misses): [hilma:2026-062894](https://www.hankintailmoitukset.fi/fi/public/procedure/40717/enotice/62894/) 2026-11-24; [hilma:2026-062529](https://www.hankintailmoitukset.fi/fi/public/procedure/40498/enotice/62529/) 2026-11-20; [hilma:2026-062607](https://www.hankintailmoitukset.fi/fi/public/procedure/40543/enotice/62607/) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-06-01 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-fi-hilma.jsonl (66687 tenders). Thresholds: lab/bench.py, top of file.
