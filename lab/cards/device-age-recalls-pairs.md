# PARTIAL: End-of-service statements, recalls and device age (matched pairs)

**Idea.** A dated statement that a device model is end of service, recalled or past its age predicts a replacement tender.
**Rule.** If a notice states a device model is end of service, expect replacement competitions from other owners within 540 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices stating end of service for a model; recall and regulator registers

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (3 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.24 (95% interval 0.60 to 2.56) over a baseline of 78%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.06 (95% interval 0.59 to 1.90) over a baseline of 93%; need 1.5 with the lower end above 1.2); fails: lead time (median 6.0 days (need 30)); fails: holds after the cut date (cut 2024-08-13: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 8 in the file, 3 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 3 of 3 (95% interval 44% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 78% (organisation level; after the signal: 100%; n=3) |
| Baseline 2: matched organisations without the signal | 93% (40 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.24 (95% interval 0.60 to 2.56) |
| Lift over matched organisations | 1.06 (95% interval 0.59 to 1.90) |
| Lead time (signal to tender) | median 6.0 days; middle half 4.5 to 7.0; 0% at least 30 days ahead (n=3) |
| Real tenders in scope | 970; caught 646 (67%); missed 324 |
| Of those in Viran's dataset | 55 in scope, 36 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 8 | 100% (8) | 32% (314 of 970) | 1.61 |
| balanced | 540 | 3 | 100% (3) | 67% (646 of 970) | 1.24 |
| wide | 1080 | 0 | n/a (0) | 91% (886 of 970) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.24 (95% interval 0.60 to 2.56) over a baseline of 78%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.06 (95% interval 0.59 to 1.90) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 6.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-13: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (67%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 8.

## Out of time
- cut 2024-08-13: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 8 organisations in the signals, 8 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-13: Caritas Gesundheit Berlin gGmbH, 2024-08-13 | [485779-2024](https://ted.europa.eu/en/notice/-/detail/485779-2024) OUH: Allura Xper FD20 EOS 1.1.2025 | object: Erweiterung Linksherzkathetermessplatz 1. [source](https://ted.europa.eu/en/notice/-/detail/485779-2024)  
  **Predicted** If a notice states a device model is end of service, expect replacement competitions from other owners within 540 days. Window closes 2026-02-04.  
  **Happened** 2024-08-19, 6 days later: Caritas Gesundheit Berlin gGmbH, Volumen-CT. [ted:494271-2024](https://ted.europa.eu/en/notice/-/detail/494271-2024)
- **Saw** 2024-08-13: Centre Hospitalier Universitaire Dinant Godinne Sainte-Elisabeth - UCL Namur, 2024-08-13 | [485779-2024](https://ted.europa.eu/en/notice/-/detail/485779-2024) | object: La fourniture, la livraison, l’installation, la mise en service, la formation et la maintenance d’une salle de radiologie interventionnelle à détecteur plan destinée aux examens diagnostiques et interventionne. [source](https://ted.europa.eu/en/notice/-/detail/485779-2024)  
  **Predicted** If a notice states a device model is end of service, expect replacement competitions from other owners within 540 days. Window closes 2026-02-04.  
  **Happened** 2024-08-16, 3 days later: Centre Hospitalier Universitaire Dinant Godinne Sainte-Elisabeth - UCL Namur, Accord cadre pour l'acquisition, l'installation et la maintenance d'arceaux chirurgicaux. [ted:494067-2024](https://ted.europa.eu/en/notice/-/detail/494067-2024)
- **Saw** 2024-08-13: sihtasutus Tartu Ülikooli Kliinikum, 2024-08-13 | [485779-2024](https://ted.europa.eu/en/notice/-/detail/485779-2024) | object: Angiograafi ostmine. [source](https://ted.europa.eu/en/notice/-/detail/485779-2024)  
  **Predicted** If a notice states a device model is end of service, expect replacement competitions from other owners within 540 days. Window closes 2026-02-04.  
  **Happened** 2024-08-21, 8 days later: sihtasutus Tartu Ülikooli Kliinikum, Diagnostikumide ostmine hingamisteede nakkustekitajate ning nahaseente paneelide
teostamiseks NAT testsüsteemiga koos teostamisvõimaluse ning hooldus- ja remonttööde tellimisega. [ted:502486-2024](https://ted.europa.eu/en/notice/-/detail/502486-2024)
Tenders with no signal (misses): [ted:821109-2026](https://ted.europa.eu/en/notice/-/detail/821109-2026) 2026-11-26; [ted:818573-2026](https://ted.europa.eu/en/notice/-/detail/818573-2026) 2026-11-25; [v:rhr:EE:d2b383c0-b324-4706-a000-c35fc8d1e80c](https://riigihanked.riik.ee/rhr-web/#/procurement/11106924/general-info) 2026-11-24.

## Earlier claim
- {"where": "signals/proof/device-age-recalls.md", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "recalls, radiation-licence registers and screening decrees dead or weak; EOS propagation 'works': Artis zee 4 later tenders by other buyers within 8-432 days, Allura Xper 2-3 within 73-219 days (8 pairs)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
