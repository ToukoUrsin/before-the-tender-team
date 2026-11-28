# PARTIAL: A contract is extended 'until the new tender'

**Idea.** A modification notice that stretches a running contract until a new procurement is finished says the new call is coming.
**Rule.** If a buyer publishes a modification notice that extends a contract until a new tender, expect a competition notice from the same buyer in the same CPV group (4 digits) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract modification notices 2024-01 to 2026-06 whose text has new-tender wording (TED search API full text, keyword lists in German, Polish, Italian, Nordic languages, English, French)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (69%, 95% interval 65% to 74% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.10 (95% interval 1.00 to 1.22) over a baseline of 63%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 467 in the file, 397 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 69%: 275 of 397 (95% interval 65% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 63% (organisation level; after the signal: 69%; n=397) |
| Baseline 2: matched organisations without the signal | 36% (782 control organisations) |
| Same organisations, same length of time just before the signal | 70% |
| Lift over random days | 1.10 (95% interval 1.00 to 1.22) |
| Lift over matched organisations | 1.93 (95% interval 1.66 to 2.23) |
| Lead time (signal to tender) | median 32.0 days; middle half 8.0 to 141.0; 52% at least 30 days ahead (n=275) |
| Real tenders in scope | 42257; caught 4336 (10%); missed 37921 |
| Of those in Viran's dataset | 356 in scope, 12 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 459 | 54% (249) | 5.5% (2332 of 42257) | 1.07 |
| balanced | 365 | 397 | 69% (275) | 10% (4336 of 42257) | 1.10 |
| wide | 730 | 260 | 83% (215) | 15% (6199 of 42257) | 1.04 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 397 scoreable signals (need 30)
- FAIL **hit rate**: 69%, 95% interval 65% to 74% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.10 (95% interval 1.00 to 1.22) over a baseline of 63%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.93 (95% interval 1.66 to 2.23) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 32.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 76% (213 of 279), after 53% (62 of 118)

## Leakage
- Signals with any linked tender: 331. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 51 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 467.

## Out of time
- cut 2025-01-07: before 76% (213 of 279), after 53% (62 of 118). Holds.

## Organisations
- 216 organisations in the signals, 216 found as buyers in the corpus (71 exact name, 0 by name inside name, 0 by key words, 145 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-25: Land Berlin – Sondervermögen Immobilien des Landes Berlin (SILB) c/o BIM Berliner Immobilienmanagement GmbH, Contract modification notice with new-tender wording ("Neuausschreibung"): Charlottenburger Chaussee 67,75_Tischlerarbeiten_Tischler- und Fensterarbeiten_LOS 48 (246482-2024). [source](https://ted.europa.eu/en/notice/-/detail/246482-2024)  
  **Predicted** If a buyer publishes a modification notice that extends a contract until a new tender, expect a competition notice from the same buyer in the same CPV group (4 digits) within 365 days. Window closes 2025-04-25.  
  **Happened** 2024-04-29, 4 days later: Land Berlin – Sondervermögen Immobilien des Landes Berlin (SILB) c/o BIM Berliner Immobilienmanagement GmbH, Friesenstr. 16_Tischlerarbeiten_Fenster Überarbeitung. [ted:253698-2024](https://ted.europa.eu/en/notice/-/detail/253698-2024)
- **Saw** 2024-06-24: Deutsches Museum von Meisterwerken der Naturwissenschaft und Technik (AdöR), Contract modification notice with new-tender wording ("Neuausschreibung"): RA1.311.03 Restleistungen Rohbauarbeiten (NV67-NA69 und 69.01) (373847-2024). [source](https://ted.europa.eu/en/notice/-/detail/373847-2024)  
  **Predicted** If a buyer publishes a modification notice that extends a contract until a new tender, expect a competition notice from the same buyer in the same CPV group (4 digits) within 365 days. Window closes 2025-06-24.  
  **Happened** 2025-01-29, 219 days later: Deutsches Museum von Meisterwerken der Naturwissenschaft und Technik (AdöR), TPB.335.03 Schlosser III - Treppen. [ted:61049-2025](https://ted.europa.eu/en/notice/-/detail/61049-2025)
- **Saw** 2024-10-14: Miasto Białystok, Contract modification notice with new-tender wording ("nowego wykonawcy"): Rozbudowa układu komunikacyjnego na osiedlu Bagnówka – budowa ul. 1KD-L w Białymstoku na odcinku od ul. 42 Pułku Piechoty do ul. W. Wołkowa (620377-2024). [source](https://ted.europa.eu/en/notice/-/detail/620377-2024)  
  **Predicted** If a buyer publishes a modification notice that extends a contract until a new tender, expect a competition notice from the same buyer in the same CPV group (4 digits) within 365 days. Window closes 2025-10-14.  
  **Happened** 2024-11-15, 32 days later: Miasto Białystok, Poprawa infrastruktury przystankowej poprzez przebudowę zatok i peronów autobusowych w Białymstoku w formule „zaprojektuj i buduj”. [ted:696439-2024](https://ted.europa.eu/en/notice/-/detail/696439-2024)
- **Saw** 2025-01-07: Miasto Stołeczne Warszawa, Contract modification notice with new-tender wording ("nowego wykonawcy"): Budowa budynku szkoły podstawowej przy ul. Hennela/Silnikowej w Warszawie. (6069-2025). [source](https://ted.europa.eu/en/notice/-/detail/6069-2025)  
  **Predicted** If a buyer publishes a modification notice that extends a contract until a new tender, expect a competition notice from the same buyer in the same CPV group (4 digits) within 365 days. Window closes 2026-01-07.  
  **Happened** 2025-01-15, 8 days later: Miasto Stołeczne Warszawa - Stołeczny Zarząd Rozbudowy Miasta, Rozbudowa ul. Grzybowskiej na odc. ul. Jana Pawła II – ul. Siedmiogrodzka.. [ted:28377-2025](https://ted.europa.eu/en/notice/-/detail/28377-2025)
- **Saw** 2025-06-24: Magistrat der Stadt Wien - Magistratsabteilung 19, Contract modification notice with new-tender wording ("neue Ausschreibung"): Neubau GTVS Dreyhausenstraße 19-25,1140 Wien (401992-2025). [source](https://ted.europa.eu/en/notice/-/detail/401992-2025)  
  **Predicted** If a buyer publishes a modification notice that extends a contract until a new tender, expect a competition notice from the same buyer in the same CPV group (4 digits) within 365 days. Window closes 2026-06-24.  
  **Happened** 2025-11-10, 139 days later: Magistrat der Stadt Wien - Magistratsabteilung 19, Generalplanungsleistungen - Amtshaus 08., Friedrich-Schmidt-Platz 3 und Amtshaus 08., Friedrich-Schmidt-Platz 5. [ted:742878-2025](https://ted.europa.eu/en/notice/-/detail/742878-2025)

Signals with no tender (false alarms): 2024-01-02 Skarb Państwa Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Gryfino (306-2024); 2024-10-17 Fraunhofer-Gesellschaft, SG V Rahmenvereinbarungen (630609-2024); 2025-04-02 CC DU MASSIF DU VERCORS (210804-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/measured.md, 'Bridge extensions'; /tmp/viran-b-scripts/bridge.py", "n_signals": 467, "hit_rate": 0.385, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "only 5 to 15% come before the new call; needs a 'no call from this buyer in the prior 365 days' filter. Saved outputs: 180 of 467 have a same-buyer same-CPV4 call on or after the notice (160 within 365 days), 296 had one in the 365 days before, 42 have one after and none before. One named case: Turku 393610-2024, new call 199 days later."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
