# PARTIAL: Latvia: every bid at the opening is above the buyer's planned price

**Idea.** On opening day EIS publishes every bid price; when the lowest bid is above the planned contract price the buyer often cannot sign, cancels and calls again.
**Rule.** If every bid in the EIS opening summary is above the planned contract price, expect a new call from the same buyer with the same title words within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Latvia EIS e-tendering: system-generated opening summary of financial offers (document on each procedure page)

**Verdict: PARTIAL.** fails: lead time (median 23.0 days (need 30))

| | |
|---|---|
| Signals | 266 in the file, 266 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 65 of 266 (95% interval 20% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.0% (organisation level; after the signal: 24%; n=266) |
| Baseline 2: matched organisations without the signal | 0.1% (235 control organisations) |
| Same organisations, same length of time just before the signal | 44% |
| Lift over random days | 5.87 (95% interval 3.19 to 10.83) |
| Lift over matched organisations | 72.78 (95% interval 9.15 to 578.62) |
| Lead time (signal to tender) | median 23.0 days; middle half 15.0 to 41.0; 40% at least 30 days ahead (n=65) |
| Real tenders in scope | 20363; caught 99 (0.5%); missed 20264 |
| Of those in Viran's dataset | 104 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 266 | 15% (39) | 0.2% (50 of 20363) | 6.15 |
| balanced | 90 | 266 | 24% (65) | 0.5% (99 of 20363) | 5.87 |
| wide | 180 | 266 | 27% (72) | 0.6% (130 of 20363) | 3.75 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 266 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 20% to 30% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.87 (95% interval 3.19 to 10.83) over a baseline of 4.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 72.78 (95% interval 9.15 to 578.62) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 23.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-13: before 24% (44 of 186), after 26% (21 of 80)

## Leakage
- Signals with any linked tender: 78. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (6.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-13: before 24% (44 of 186), after 26% (21 of 80). Holds.

## Organisations
- 108 organisations in the signals, 108 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 93 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-30: Siguldas novada pašvaldība, Every bid over the planned price (lowest bid 80000 EUR, planned 41322 EUR, 94% over): Autoostas ēkas pārbūves būvprojekta izstrāde un tā ietvaros autoruzraudzības veikšana Raiņa ielā 3, Siguldā. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/145981)  
  **Predicted** If every bid in the EIS opening summary is above the planned contract price, expect a new call from the same buyer with the same title words within 180 days. Window closes 2025-08-28.  
  **Happened** 2025-07-25, 56 days later: Siguldas novada pašvaldība, Autoostas ēkas pārbūves būvprojekta izstrāde un tā ietvaros autoruzraudzības veikšana Raiņa ielā 3, Siguldā. [lveis:151467](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/151467)
- **Saw** 2026-03-26: ''NAUJENES PAKALPOJUMU SERVISS'' SIA, Every bid over the planned price (lowest bid 84446 EUR, planned 50000 EUR, 69% over): „Daudzdzīvokļu dzīvojamas mājas Daugavas ielā 32, Kraujā, Naujenes pagastā, Augšdaugavas novadā, jumta seguma nomaiņa un bēniņu pārseguma siltināšana saskaņā ar projektu''. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/168023)  
  **Predicted** If every bid in the EIS opening summary is above the planned contract price, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-06-24.  
  **Happened** 2026-04-10, 15 days later: ''NAUJENES PAKALPOJUMU SERVISS'' SIA, „Daudzdzīvokļu dzīvojamas mājas Daugavas ielā 32, Kraujā, Naujenes pagastā, Augšdaugavas novadā, jumta seguma nomaiņa un bēniņu pārseguma siltināšana saskaņā ar projektu''. [lveis:170439](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/170439)
- **Saw** 2026-03-26: ''Latvijas dzelzceļš'' VAS, Every bid over the planned price (lowest bid 161167 EUR, planned 135000 EUR, 19% over): Asfalbetona seguma nomaiņa Rīgas Centrālās stacijas laukumā. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/167448)  
  **Predicted** If every bid in the EIS opening summary is above the planned contract price, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-06-24.  
  **Happened** 2026-05-06, 41 days later: ''Latvijas dzelzceļš'' VAS, Asfalbetona seguma nomaiņa Rīgas Centrālās stacijas laukumā. [lveis:172319](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/172319)
- **Saw** 2026-05-11: Siguldas novada pašvaldība, Every bid over the planned price (lowest bid 90870 EUR, planned 49587 EUR, 83% over): Katlumājas projektēšanas un pārbūves darbi ēkai Emiļa Melngaiļa ielā 6, Lēdurgā, Lēdurgas pagastā, Siguldas novadā. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/171156)  
  **Predicted** If every bid in the EIS opening summary is above the planned contract price, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-08-09.  
  **Happened** 2026-06-03, 23 days later: Siguldas novada pašvaldība, Katlumājas projektēšanas un pārbūves darbi ēkai Emiļa Melngaiļa ielā 6, Lēdurgā, Lēdurgas pagastā, Siguldas novadā. [lveis:174400](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/174400)
- **Saw** 2026-05-18: Tukuma novada pašvaldība, Every bid over the planned price (lowest bid 75574 EUR, planned 70000 EUR, 8% over): ''Dārznieka mājas'' ar terasi izbūve un teritorijas labiekārtošana Mālkalnā, Tukumā. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/171948)  
  **Predicted** If every bid in the EIS opening summary is above the planned contract price, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-08-16.  
  **Happened** 2026-05-27, 9 days later: Tukuma novada pašvaldība, ''Dārznieka mājas'' ar terasi izbūve un teritorijas labiekārtošana Mālkalnā, Tukumā. [lveis:173923](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/173923)

Signals with no tender (false alarms): 2025-01-06 Dobeles novada pašvaldība; 2025-07-02 ''Daugavpils dzīvokļu un komunālās saimniecības uzņēmums'', SIA; 2025-12-18 RD iestāde: IKSD Pašvaldības kultūras iestāde ''Ziemeļrīgas kultūras apvienība'' RD iestādes kods: 21055.
Tenders with no signal (misses): [ted:824700-2026](https://ted.europa.eu/en/notice/-/detail/824700-2026) 2026-11-27; [ted:824896-2026](https://ted.europa.eu/en/notice/-/detail/824896-2026) 2026-11-27; [ted:825584-2026](https://ted.europa.eu/en/notice/-/detail/825584-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-28; plus lab/corpus_extra/w4cd-baltbg-lv-eis-calls.jsonl (71868 tenders). Thresholds: lab/bench.py, top of file.
