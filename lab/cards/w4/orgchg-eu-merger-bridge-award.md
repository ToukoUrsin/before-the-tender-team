# PARTIAL: A direct award or contract change that gives the buyer's own merger as the reason

**Idea.** A merged body that prolongs an inherited contract 'because of the merger' has told the market that the joint tender is still to come.
**Rule.** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices: direct-award notices, award notices without prior call and contract modifications whose justification names the buyer's merger or founding

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.90 (95% interval 1.18 to 3.05) over a baseline of 29%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 170 in the file, 63 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 37 of 63 (95% interval 46% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 56%; n=54) |
| Baseline 2: matched organisations without the signal | 22% (102 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 1.90 (95% interval 1.18 to 3.05) |
| Lift over matched organisations | 2.66 (95% interval 1.61 to 4.41) |
| Lead time (signal to tender) | median 256.0 days; middle half 138.0 to 343.0; 92% at least 30 days ahead (n=37) |
| Real tenders in scope | 11134; caught 114 (1.0%); missed 11020 |
| Of those in Viran's dataset | 454 in scope, 1 caught |

## What to tune: what kind of contract was prolonged or topped up
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["service or maintenance contract"] | 49 | 61% (30) | 0.8% (87 of 11134) | 2.49 |
| balanced | ["service or maintenance contract", "supply contract"] | 63 | 59% (37) | 1.0% (114 of 11134) | 1.90 |
| wide | ["service or maintenance contract", "supply contract", "IT system"] | 134 | 43% (57) | 1.4% (152 of 11134) | 1.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 63 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 46% to 70% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.90 (95% interval 1.18 to 3.05) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.66 (95% interval 1.61 to 4.41) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 256.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-14: before 57% (25 of 44), after 63% (12 of 19)

## Leakage
- Signals with any linked tender: 69. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 50.

## Out of time
- cut 2024-02-14: before 57% (25 of 44), after 63% (12 of 19). Holds.

## Organisations
- 47 organisations in the signals, 47 found as buyers in the corpus (23 exact name, 0 by name inside name, 0 by key words, 24 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-15: Etelä-Pohjanmaan hyvinvointialue, Direct award or contract change justified by the buyer's own merger, founding or take-over of another body: Regional telecommunications network, extension for the time of re-tendering [notice buyer: Etelä-Pohjanmaan Sairaanhoitopiirin kuntayhtymä (0243096-0); the successor county is the one that ten (HILMA:112364;TED:701187-2022). [source](https://www.hankintailmoitukset.fi/fi/public/procurement/77799/notice/112364/overview)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2024-12-14.  
  **Happened** 2023-08-28, 256 days later: Etelä-Pohjanmaan hyvinvointialue, Etelä-Pohjanmaan hyvinvointialueen tietoliikennepalvelut. [ted:517958-2023](https://ted.europa.eu/en/notice/-/detail/517958-2023)
- **Saw** 2023-02-22: Länsi-Uudenmaan hyvinvointialue, Direct award or contract change justified by the buyer's own merger, founding or take-over of another body: Housing services for people with intellectual disabilities, contract change (additional purchase until the new tender) (HILMA:120835;TED:116443-2023). [source](https://www.hankintailmoitukset.fi/fi/public/procurement/12538/notice/120835/overview)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2025-02-21.  
  **Happened** 2023-07-10, 138 days later: Länsi-Uudenmaan hyvinvointialue, Vammaisten pitkäaikaisen ympärivuorokautisen asumisen tuen hankinta. [ted:415858-2023](https://ted.europa.eu/en/notice/-/detail/415858-2023)
- **Saw** 2023-09-20: VALDEVY, Direct award or contract change justified by the buyer's own merger or founding: Cleaning of buildings and agency offices (Prestations de nettoyage des immeubles et bureau - Agence Valdevy de Villejuif) (566430-2023). [source](https://ted.europa.eu/en/notice/-/detail/566430-2023)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2025-09-19.  
  **Happened** 2023-10-31, 41 days later: VALDEVY, Nettoyage et entretien des parties communes et privatives de divers immeubles et locaux administratifs de Valdevy. [ted:662769-2023](https://ted.europa.eu/en/notice/-/detail/662769-2023)
- **Saw** 2023-10-12: Keski-Uudenmaan hyvinvointialue, Direct award or contract change justified by the buyer's own merger or founding: Breast cancer screening by mammography (Sopimus muutos ilmoitus koskien rintasyövän seulontojen hankintaa (mammografiaseulontapalv) (615939-2023). [source](https://ted.europa.eu/en/notice/-/detail/615939-2023)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2025-10-11.  
  **Happened** 2024-09-19, 343 days later: Keski-Uudenmaan hyvinvointialue, Mammografiaan perustuvien rintasyövän seulontapalveluiden kilpailutus. [ted:562741-2024](https://ted.europa.eu/en/notice/-/detail/562741-2024)
- **Saw** 2023-11-29: Etelä-Savon hyvinvointialue, Direct award or contract change justified by the buyer's own merger, founding or take-over of another body: Housing services for mental-health rehabilitees [notice buyer written as: Etelä-Savon Hyvinvointialue] (HILMA:2470;TED:725875-2023). [source](https://www.hankintailmoitukset.fi/fi/public/procedure/2145/enotice/2470/)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2025-11-28.  
  **Happened** 2025-02-14, 443 days later: Etelä-Savon hyvinvointialue, Etelä-Savon hyvinvointialueen Mielenterveys- ja päihdeasiakkaiden asumispalvelut 1.6.2025-31.5.2029 (DPS). [ted:101143-2025](https://ted.europa.eu/en/notice/-/detail/101143-2025)

Signals with no tender (false alarms): 2023-03-17 Keski-Suomen hyvinvointialue (162383-2023); 2024-03-20 Szegedi Tudományegyetem (166530-2024); 2023-05-17 Etelä-Pohjanmaan hyvinvointialue (HILMA:128923).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825029-2026](https://ted.europa.eu/en/notice/-/detail/825029-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
