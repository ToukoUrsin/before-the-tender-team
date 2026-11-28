# PARTIAL: Buyers running SAP ERP ahead of the 2027 end of maintenance

**Idea.** A vendor's published end-of-support date forces every public buyer known to run the product to tender a migration before that date.
**Rule.** If a buyer's TED notice shows it runs SAP ERP, expect a notice from the same buyer naming S/4HANA or ECC at least 400 days before SAP's end of mainstream maintenance on 2027-12-31 (that is, by 2026-11-26).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED search API, full-text 'SAP ERP', notices 2019-01-01 to 2023-12-31 (installed base), with SAP's end-of-maintenance announcement of 2020-02-04

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (lift 0.49 (95% interval 0.40 to 0.61) over a baseline of 81%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 274 in the file, 151 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 60 of 151 (95% interval 32% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 81% (227 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 0.49 (95% interval 0.40 to 0.61) |
| Lead time (signal to tender) | median 625.0 days; middle half 218.8 to 1096.5; 98% at least 30 days ahead (n=60) |
| Real tenders in scope | 470; caught 290 (62%); missed 180 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: latest day we still count, in days relative to 2027-12-31
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | -730 | 151 | 35% (53) | 46% (218 of 470) | n/a |
| balanced | -400 | 151 | 40% (60) | 62% (290 of 470) | n/a |
| wide | 0 | 0 | n/a (0) | 62% (290 of 470) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 151 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 32% to 48% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: lift 0.49 (95% interval 0.40 to 0.61) over a baseline of 81%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 625.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-23: before 40% (42 of 106), after 40% (18 of 45)

## Leakage
- Signals with any linked tender: 103. Tender on or before the signal (and none after): 1. Same procedure as the signal: 2. Share not ahead: 1.0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 274.

## Out of time
- cut 2022-11-23: before 40% (42 of 106), after 40% (18 of 45). Holds.

## Organisations
- 274 organisations in the signals, 267 found as buyers in the corpus (260 exact name, 5 by name inside name, 2 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-06: SWE Service GmbH, First TED notice of this buyer since 2019 whose full text matches 'SAP ERP' (cn-standard); SAP announced on 2020-02-04 that mainstream maintenance of Business Suite 7 / ECC ends 2027-12-31 (622834-2021). [source](https://ted.europa.eu/en/notice/-/detail/622834-2021)  
  **Predicted** If a buyer's TED notice shows it runs SAP ERP, expect a notice from the same buyer naming S/4HANA or ECC at least 400 days before SAP's end of mainstream maintenance on 2027-12-31 (that is, by 2026-11-26). Window closes 2026-11-26.  
  **Happened** 2023-07-04, 575 days later: SWE Service GmbH, Transformation S/4HANA. [ted:400538-2023](https://ted.europa.eu/en/notice/-/detail/400538-2023)
- **Saw** 2021-12-20: ekom21 - Kommunales Gebietsrechenzentrum Hessen, First TED notice of this buyer since 2019 whose full text matches 'SAP ERP' (veat); SAP announced on 2020-02-04 that mainstream maintenance of Business Suite 7 / ECC ends 2027-12-31 (650155-2021). [source](https://ted.europa.eu/en/notice/-/detail/650155-2021)  
  **Predicted** If a buyer's TED notice shows it runs SAP ERP, expect a notice from the same buyer naming S/4HANA or ECC at least 400 days before SAP's end of mainstream maintenance on 2027-12-31 (that is, by 2026-11-26). Window closes 2026-11-26.  
  **Happened** 2025-12-19, 1460 days later: ekom21 – Kommunales Gebietsrechenzentrum Hessen, Beschaffung Premium Engagement Service (erweiterter Support der SAP AG). [ted:846613-2025](https://ted.europa.eu/en/notice/-/detail/846613-2025)
- **Saw** 2022-07-04: Netz Niederösterreich GmbH, First TED notice of this buyer since 2019 whose full text matches 'SAP ERP' (cn-standard); SAP announced on 2020-02-04 that mainstream maintenance of Business Suite 7 / ECC ends 2027-12-31 (359854-2022). [source](https://ted.europa.eu/en/notice/-/detail/359854-2022)  
  **Predicted** If a buyer's TED notice shows it runs SAP ERP, expect a notice from the same buyer naming S/4HANA or ECC at least 400 days before SAP's end of mainstream maintenance on 2027-12-31 (that is, by 2026-11-26). Window closes 2026-11-26.  
  **Happened** 2025-07-02, 1094 days later: Netz Niederösterreich GmbH, Prüfsystem über Betriebsunterstützung im Bereich S/4 HANA. [ted:429330-2025](https://ted.europa.eu/en/notice/-/detail/429330-2025)
- **Saw** 2023-02-03: SEG Stadtentwicklungsgesellschaft Wiesbaden mbH, First TED notice of this buyer since 2019 whose full text matches 'SAP ERP' (cn-standard); SAP announced on 2020-02-04 that mainstream maintenance of Business Suite 7 / ECC ends 2027-12-31 (68597-2023). [source](https://ted.europa.eu/en/notice/-/detail/68597-2023)  
  **Predicted** If a buyer's TED notice shows it runs SAP ERP, expect a notice from the same buyer naming S/4HANA or ECC at least 400 days before SAP's end of mainstream maintenance on 2027-12-31 (that is, by 2026-11-26). Window closes 2026-11-26.  
  **Happened** 2023-05-26, 112 days later: SEG Stadtentwicklungsgesellschaft Wiesbaden mbH, Umstellung der vorhandenen IT-Systeme der Stadtentwicklungsgesellschaft Wiesbaden mbH (SEG) auf SAP-S/4HANA; Unterstützungs- und Beratungsleistungen. [ted:311469-2023](https://ted.europa.eu/en/notice/-/detail/311469-2023)
- **Saw** 2023-10-17: DISTRIBUTIE ENERGIE OLTENIA S.A., First TED notice of this buyer since 2019 whose full text matches 'SAP ERP' (cn-standard); SAP announced on 2020-02-04 that mainstream maintenance of Business Suite 7 / ECC ends 2027-12-31 (627096-2023). [source](https://ted.europa.eu/en/notice/-/detail/627096-2023)  
  **Predicted** If a buyer's TED notice shows it runs SAP ERP, expect a notice from the same buyer naming S/4HANA or ECC at least 400 days before SAP's end of mainstream maintenance on 2027-12-31 (that is, by 2026-11-26). Window closes 2026-11-26.  
  **Happened** 2024-04-22, 188 days later: DISTRIBUTIE ENERGIE OLTENIA S.A., Serviciu pentru dezvoltarea sistemului SAP prin upgrade la versiunea ECC 6.0. EHP8. [ted:238448-2024](https://ted.europa.eu/en/notice/-/detail/238448-2024)

Signals with no tender (false alarms): 2021-01-12 Stadtwerke Saarbrücken GmbH (12681-2021); 2021-10-19 Energie AG Oberösterreich (531573-2021); 2022-11-18 Elektrizitätswerk der Stadt Zürich (ewz) Finanzen und Controlling Projekteinkauf, FEP (637602-2022).
Tenders with no signal (misses): [ted:162941-2025](https://ted.europa.eu/en/notice/-/detail/162941-2025) 2025-03-13; [ted:789411-2023](https://ted.europa.eu/en/notice/-/detail/789411-2023) 2023-12-26; [ted:783559-2023](https://ted.europa.eu/en/notice/-/detail/783559-2023) 2023-12-22.

## Earlier claim
- {"where": "signals/proof/citation-waves.md, 'Backtest (rate) for SAP'", "n_signals": 275, "hit_rate": 0.06, "median_lead_days": 1707, "baseline": null, "verdict": "PARTIAL", "text": "275 buyers with an SAP ERP notice before 2024; 17 (6%) published an S/4HANA or ECC notice on TED by 2026-11-28, median 1,707 days after the first SAP ERP notice. Separately 30 buyers cite the 2027 date in a notice, all before the date, median 839 days ahead (that is a count of citations, not a rate)."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
