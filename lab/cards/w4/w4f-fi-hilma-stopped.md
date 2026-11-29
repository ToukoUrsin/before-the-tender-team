# PARTIAL: Finland: a procurement is stopped on Hilma without an award, and the same object comes back

**Idea.** A Finnish tender that is suspended or ends with no winner (no offers, all offers rejected, too little money, an error in the procedure) leaves the need in place, so the buyer comes back with a new call.
**Rule.** If a Finnish buyer's procurement is stopped on Hilma without an award (call cancelled, or a result notice with no winner in any lot), expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Hilma (hankintailmoitukset.fi): calls flagged cancelled and result notices in which no lot got a winner, EU-level and national

**Verdict: PARTIAL.** fails: lead time (median 12.0 days (need 30))

| | |
|---|---|
| Signals | 5720 in the file, 5119 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 2315 of 5119 (95% interval 44% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 45%; n=5119) |
| Baseline 2: matched organisations without the signal | 0.1% (270 control organisations) |
| Same organisations, same length of time just before the signal | 64% |
| Lift over random days | 8.93 (95% interval 7.90 to 10.09) |
| Lift over matched organisations | 593.72 (95% interval 220.05 to 1601.94) |
| Lead time (signal to tender) | median 12.0 days; middle half 3.0 to 33.0; 27% at least 30 days ahead (n=2315) |
| Real tenders in scope | 99529; caught 4327 (4.3%); missed 95202 |
| Of those in Viran's dataset | 1503 in scope, 146 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 5379 | 41% (2221) | 3.9% (3853 of 99529) | 11.23 |
| balanced | 180 | 5119 | 45% (2315) | 4.3% (4327 of 99529) | 8.93 |
| wide | 365 | 4436 | 48% (2125) | 4.9% (4828 of 99529) | 6.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5119 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 44% to 47% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.93 (95% interval 7.90 to 10.09) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 593.72 (95% interval 220.05 to 1601.94) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 12.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-30: before 44% (1594 of 3585), after 47% (721 of 1534)

## Leakage
- Signals with any linked tender: 2834. Tender on or before the signal (and none after): 0. Same procedure as the signal: 36. Share not ahead: 1.1%.
- Hits inside 7 days: 852 (37%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-30: before 44% (1594 of 3585), after 47% (721 of 1534). Holds.

## Organisations
- 1045 organisations in the signals, 1044 found as buyers in the corpus (380 exact name, 0 by name inside name, 0 by key words, 664 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-03: Pohjois-Pohjanmaan sairaanhoitopiirin kuntayhtymä, Hilma result notice with no winner (form 300, procedure discontinued): KESKEYTYSILMOITUS SARS-CoV-2 viruksen antigeenitestikitti. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/67224/notice/107528/overview)  
  **Predicted** If a Finnish buyer's procurement is stopped on Hilma without an award (call cancelled, or a result notice with no winner in any lot), expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2023-03-02.  
  **Happened** 2022-10-06, 33 days later: Pohjois-Pohjanmaan sairaanhoitopiirin kuntayhtymä, SARS-CoV-2 viruksen antigeenitestikitti . [hilma:O76109](https://www.hankintailmoitukset.fi/fi/public/procurement/76109/notice/109762/overview)
- **Saw** 2023-12-01: Istekki Oy, Hilma result notice with no winner (form 29, no tenders received): Red Hat -ohjelmistotuotteiden käyttöoikeudet ja niihin liittyvät palvelut. [source](https://www.hankintailmoitukset.fi/fi/public/procedure/1000/enotice/2586/)  
  **Predicted** If a Finnish buyer's procurement is stopped on Hilma without an award (call cancelled, or a result notice with no winner in any lot), expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-05-29.  
  **Happened** 2024-02-18, 79 days later: Istekki Oy, Red Hat -ohjelmistotuotteiden käyttöoikeudet ja niihin liittyvät palvelut. [hilma:P4607](https://www.hankintailmoitukset.fi/fi/public/procedure/4607/enotice/5706/)
- **Saw** 2024-05-24: Lapin hyvinvointialue, Hilma result notice with no winner (form 29, error in the procedure): keskeytysilmoitus: Autojen leasingpalvelut 2024-2026 (2028). [source](https://www.hankintailmoitukset.fi/fi/public/procedure/7669/enotice/10134/)  
  **Predicted** If a Finnish buyer's procurement is stopped on Hilma without an award (call cancelled, or a result notice with no winner in any lot), expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-11-20.  
  **Happened** 2024-06-05, 12 days later: Lapin hyvinvointialue, Autojen leasingpalvelut 2024-2026 (2028). [ted:330293-2024](https://ted.europa.eu/en/notice/-/detail/330293-2024)
- **Saw** 2025-08-30: Huoltovarmuuskeskus, Hilma result notice with no winner (form 29, error in the procedure): Teknisen harjoitusympäristön toimitusprojektit sekä harjoitusalustan ylläpito. [source](https://www.hankintailmoitukset.fi/fi/public/procedure/17572/enotice/28973/)  
  **Predicted** If a Finnish buyer's procurement is stopped on Hilma without an award (call cancelled, or a result notice with no winner in any lot), expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-02-26.  
  **Happened** 2025-08-31, 1 days later: Huoltovarmuuskeskus, Teknisen harjoitusympäristön toimitusprojektit sekä harjoitusalustan ylläpito. [hilma:P19319](https://www.hankintailmoitukset.fi/fi/public/procedure/19319/enotice/29042/)
- **Saw** 2026-02-14: Kansaneläkelaitos, Hilma result notice with no winner (form 33, error in the procedure): Keskeytysilmoitus: Länsi-Suomen yhteistyöalueen puheterapian tarjouspyyntö. [source](https://www.hankintailmoitukset.fi/fi/public/procedure/26495/enotice/40893/)  
  **Predicted** If a Finnish buyer's procurement is stopped on Hilma without an award (call cancelled, or a result notice with no winner in any lot), expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-08-13.  
  **Happened** 2026-02-17, 3 days later: Kansaneläkelaitos, Länsi-Suomen yhteistyöalueen psykoterapian tarjouspyyntö. [ted:113369-2026](https://ted.europa.eu/en/notice/-/detail/113369-2026)

Signals with no tender (false alarms): 2021-01-01 HUS-yhtymä; 2023-03-08 Lempäälän kunta; 2024-11-08 Puro Tekstiilihuoltopalvelut Oy.
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:825186-2026](https://ted.europa.eu/en/notice/-/detail/825186-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/fi-hilma-calls-first-2021.jsonl (70288 tenders). Thresholds: lab/bench.py, top of file.
