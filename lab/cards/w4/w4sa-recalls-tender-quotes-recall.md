# PARTIAL: Purchase notice gives a device recall or safety notice as its reason (cases found by reading)

**Idea.** After a recall, some hospitals buy a replacement and say so in the notice; these are the purchases a competitor could have won.
**Rule.** If a regulator publishes a Class I recall or safety notice for a device a hospital uses, expect a purchase notice from that hospital for the same kind of product that gives the recall as its reason within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** FDA enforcement reports, MHRA Device Safety Information and one city recall letter, matched by reading every medical notice with recall wording (TED 2023-2026: 248,800 notices; TED 2021-2022: 239 notices; UK portals 2021-2026: 37,782 procurements)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (3 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 4.90 (95% interval 0.58 to 41.41) over a baseline of 7.1%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.58 to 43.35) over a baseline of 6.7%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-01-31: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 3 in the file, 3 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 3 of 3 (95% interval 44% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 100%; n=3) |
| Baseline 2: matched organisations without the signal | 6.7% (15 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 4.90 (95% interval 0.58 to 41.41) |
| Lift over matched organisations | 5.00 (95% interval 0.58 to 43.35) |
| Lead time (signal to tender) | median 35.0 days; middle half 28.0 to 339.0; 67% at least 30 days ahead (n=3) |
| Real tenders in scope | 882; caught 6 (0.7%); missed 876 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the purchase
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3 | 67% (2) | 0.3% (3 of 882) | 4.13 |
| balanced | 730 | 3 | 100% (3) | 0.7% (6 of 882) | 4.90 |
| wide | 1095 | 3 | 100% (3) | 0.7% (6 of 882) | 7.00 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 4.90 (95% interval 0.58 to 41.41) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.58 to 43.35) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 35.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-31: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-31: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-25: Behörde für Justiz und Verbraucherschutz, Batch recall of Genrui SARS-CoV-2 antigen self-tests (4.1 million delivered to Hamburg); city letter of 25 Jan 2022. [source](https://www.hamburg.de/resource/blob/35082/6eacffeae8768557fa46474222b2a8d4/2022-01-25-schreiben-eltern-chargenrueckruf-ffp2-maskenpflicht-data.pdf)  
  **Predicted** If a regulator publishes a Class I recall or safety notice for a device a hospital uses, expect a purchase notice from that hospital for the same kind of product that gives the recall as its reason within 730 days. Window closes 2024-01-25.  
  **Happened** 2022-02-15, 21 days later: Behörde für Justiz und Verbraucherschutz, BJV PoC-Lolli-Tests zur Selbstanwendung. [ted:81629-2022](https://ted.europa.eu/en/notice/-/detail/81629-2022)
- **Saw** 2023-01-31: KCH Interventional Facilities Management, MHRA Device Safety Information: Belzer UW Cold Storage Solution, contamination of fluid (DSI/2023/002). [source](https://www.gov.uk/drug-device-alerts/belzer-uw-cold-storage-solution-and-belzer-mps-uw-machine-perfusion-solution-manufactured-by-carnamedica-ukrp-bridge-to-life-contamination-of-fluid-dsi-slash-2023-slash-002)  
  **Predicted** If a regulator publishes a Class I recall or safety notice for a device a hospital uses, expect a purchase notice from that hospital for the same kind of product that gives the recall as its reason within 730 days. Window closes 2025-01-30.  
  **Happened** 2024-11-04, 643 days later: KCH Interventional Facilities Management LLP, Global TS - Servator B. [uk:cf:ocds-b5fd17-dddaa717-1618-4410-9ac7-545ed53fdfd8](https://www.contractsfinder.service.gov.uk/Notice/7fa6a9b8-1fb7-4020-8263-df5930b52e4f)
- **Saw** 2023-10-25: Oslo universitetssykehus HF, FDA Class I recall of the Olympus UHI-4 high flow insufflation unit (Z-0075-2024). [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-0075-2024%22)  
  **Predicted** If a regulator publishes a Class I recall or safety notice for a device a hospital uses, expect a purchase notice from that hospital for the same kind of product that gives the recall as its reason within 730 days. Window closes 2025-10-24.  
  **Happened** 2023-11-29, 35 days later: Oslo Universitetssykehus HF (hovedenhet), 77008 OUS TIK Medical Technology Department, Insufflator (10 units). [ted:725126-2023](https://ted.europa.eu/en/notice/-/detail/725126-2023)
Tenders with no signal (misses): [ted:822466-2026](https://ted.europa.eu/en/notice/-/detail/822466-2026) 2026-11-26; [ted:811656-2026](https://ted.europa.eu/en/notice/-/detail/811656-2026) 2026-11-23; [ted:812466-2026](https://ted.europa.eu/en/notice/-/detail/812466-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-17 to 2026-11-26; plus lab/corpus_extra/w4sa-recalls-uk-health.jsonl (37782 tenders). Thresholds: lab/bench.py, top of file.
