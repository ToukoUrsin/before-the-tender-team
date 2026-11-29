# PARTIAL: Latvia: the final report of a tender that ended with no contract

**Idea.** When EIS publishes the final report of a procedure that was discontinued or ended without result, the buyer usually comes back with the same call.
**Rule.** If EIS publishes the final report of a procedure that ended with no contract, expect a new call from the same buyer with the same title words within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Latvia EIS procurement pages: document list (final report publish date)

**Verdict: PARTIAL.** fails: lead time (median 14.0 days (need 30))

| | |
|---|---|
| Signals | 1479 in the file, 1467 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 812 of 1467 (95% interval 53% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.4% (organisation level; after the signal: 55%; n=1467) |
| Baseline 2: matched organisations without the signal | 0.0% (231 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 8.67 (95% interval 7.09 to 10.60) |
| Lift over matched organisations | 902.78 (95% interval 114.39 to 7125.07) |
| Lead time (signal to tender) | median 14.0 days; middle half 5.0 to 31.0; 26% at least 30 days ahead (n=812) |
| Real tenders in scope | 52235; caught 1348 (2.6%); missed 50887 |
| Of those in Viran's dataset | 185 in scope, 7 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1478 | 41% (610) | 1.6% (849 of 52235) | 13.25 |
| balanced | 90 | 1467 | 55% (812) | 2.6% (1348 of 52235) | 8.67 |
| wide | 180 | 1382 | 60% (826) | 3.1% (1625 of 52235) | 5.68 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1467 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 53% to 58% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.67 (95% interval 7.09 to 10.60) over a baseline of 6.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 902.78 (95% interval 114.39 to 7125.07) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 14.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-08: before 56% (578 of 1029), after 53% (234 of 438)

## Leakage
- Signals with any linked tender: 908. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 242 (30%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-08: before 56% (578 of 1029), after 53% (234 of 438). Holds.

## Organisations
- 298 organisations in the signals, 298 found as buyers in the corpus (58 exact name, 0 by name inside name, 0 by key words, 240 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-30: Nacionālais psihiskās veselības centrs, Valsts SIA, Ended with no contract (Pārtraukts), final report published: Metadona izdales transportlīdzekļa iegāde (2). [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/120437)  
  **Predicted** If EIS publishes the final report of a procedure that ended with no contract, expect a new call from the same buyer with the same title words within 180 days. Window closes 2024-07-29.  
  **Happened** 2024-05-31, 31 days later: Nacionālais psihiskās veselības centrs, Valsts SIA, Metadona izdales transportlīdzekļa iegāde (3). [lveis:124802](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/124802)
- **Saw** 2024-12-11: Cēsu novada pašvaldība, Ended with no contract (Izbeigts), final report published: Latvāņu ierobežošanas pasākumu īstenošana Cēsīs un Vaives pagastā, Cēsu novadā. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/132179)  
  **Predicted** If EIS publishes the final report of a procedure that ended with no contract, expect a new call from the same buyer with the same title words within 180 days. Window closes 2025-03-11.  
  **Happened** 2024-12-13, 2 days later: Cēsu novada pašvaldība, Latvāņu ierobežošanas pasākumu īstenošana Cēsīs un Vaives pagastā, Cēsu novadā. [lveis:137168](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/137168)
- **Saw** 2025-09-23: ''ZAAO'', SIA, Ended with no contract (Pārtraukts), final report published: Sadzīves atkritumu dalītās vākšanas punkta izveide. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/154981)  
  **Predicted** If EIS publishes the final report of a procedure that ended with no contract, expect a new call from the same buyer with the same title words within 180 days. Window closes 2025-12-22.  
  **Happened** 2025-10-07, 14 days later: ''ZAAO'', SIA, Sadzīves atkritumu dalītās vākšanas punkta izveide. [lveis:157890](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/157890)
- **Saw** 2025-11-11: Gulbenes novada pašvaldība, Ended with no contract (Pārtraukts), final report published: Paskaidrojuma raksta izstrāde un elektroenerģijas pieslēguma izbūve O.Kalpaka ielā 60, Gulbenē. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/159770)  
  **Predicted** If EIS publishes the final report of a procedure that ended with no contract, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-02-09.  
  **Happened** 2025-11-16, 5 days later: Gulbenes novada pašvaldība, Paskaidrojuma raksta izstrāde un elektroenerģijas pieslēguma izbūve O.Kalpaka ielā 60, Gulbenē. [lveis:160682](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/160682)
- **Saw** 2026-07-13: ''Rīgas Stradiņa universitātes Stomatoloģijas institūts'' SIA, Ended with no contract (Pārtraukts), final report published: Medicīnas darbinieku darba apģērba izgatavošana un piegāde. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/170231)  
  **Predicted** If EIS publishes the final report of a procedure that ended with no contract, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-10-11.  
  **Happened** 2026-09-07, 56 days later: ''Rīgas Stradiņa universitātes Stomatoloģijas institūts'' SIA, Medicīnas darbinieku darba apģērba izgatavošana un piegāde. [lveis:180962](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/180962)

Signals with no tender (false alarms): 2024-01-10 RD iestāde: Rīgas valstspilsētas pašvaldības Pilsētas attīstības departaments. RD iestādes kods: 207; 2024-11-15 Rēzeknes valstspilsētas pašvaldība; 2025-09-23 Valmieras novada pašvaldība.
Tenders with no signal (misses): [lveis:183588](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/183588) 2026-11-28; [ted:824700-2026](https://ted.europa.eu/en/notice/-/detail/824700-2026) 2026-11-27; [ted:824863-2026](https://ted.europa.eu/en/notice/-/detail/824863-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-28; plus lab/corpus_extra/w4cd-baltbg-lv-eis-calls.jsonl (71868 tenders). Thresholds: lab/bench.py, top of file.
