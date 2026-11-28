# PARTIAL: Germany: DFG large-instrument grants (GEPRIS, programme Forschungsgroßgeräte)

**Idea.** When the German Research Foundation approves a large instrument for a university, the university or its hospital tenders that instrument.
**Rule.** If GEPRIS lists a large-instrument grant for a university, expect a TED notice (contract notice or notice of a planned direct award) from that university naming the instrument within 540 days of 1 January of the funding year.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** GEPRIS, the project register of the Deutsche Forschungsgemeinschaft, programme Forschungsgroßgeräte (FUGG)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.18 (95% interval 0.89 to 1.55) over a baseline of 28%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-12-31: before 33% (76 of 230), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 927 in the file, 230 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 76 of 230 (95% interval 27% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 33%; n=230) |
| Baseline 2: matched organisations without the signal | 12% (193 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 1.18 (95% interval 0.89 to 1.55) |
| Lift over matched organisations | 2.65 (95% interval 1.80 to 3.90) |
| Lead time (signal to tender) | median 182.5 days; middle half 84.0 to 348.5; 88% at least 30 days ahead (n=76) |
| Real tenders in scope | 4129; caught 230 (5.6%); missed 3899 |
| Of those in Viran's dataset | 35 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 230 | 25% (58) | 4.6% (191 of 4129) | 1.16 |
| balanced | 540 | 230 | 33% (76) | 5.6% (230 of 4129) | 1.18 |
| wide | 730 | 0 | n/a (0) | 6.1% (252 of 4129) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 230 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 27% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 0.89 to 1.55) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.65 (95% interval 1.80 to 3.90) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 927 of 927 dates are estimates; scored 365 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 182.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-12-31: before 33% (76 of 230), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 166. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 927. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-31: before 33% (76 of 230), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 111 organisations in the signals, 96 found as buyers in the corpus (89 exact name, 6 by name inside name, 1 by key words, 0 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-31: Universität zu Köln, Durchflusszytometer für große und komplexe Probentypen (FUGG) | Large-Particle Flow Cytometer (FUGG) | Universität zu Köln Köln; Cluster of Excellence: Cellular Stress Responses in Aging-Associated Diseases Köln (544252229). [source](https://gepris.dfg.de/gepris/projekt/544252229)  
  **Predicted** If GEPRIS lists a large-instrument grant for a university, expect a TED notice (contract notice or notice of a planned direct award) from that university naming the instrument within 540 days of 1 January of the funding year. Window closes 2026-06-24.  
  **Happened** 2025-07-01, 182 days later: Universität zu Köln Vergabestelle Bau, UzK, Geb. 330, Neubau Chemie, Planung Elektrotechnik (Anl. Gr. 440 + 450) LPH6. [ted:422205-2025](https://ted.europa.eu/en/notice/-/detail/422205-2025)
- **Saw** 2024-12-31: Universität Ulm, Phasenrausch- und Jitter-Messplatz für Millimeterwellen-Systeme (FUGG) | Phase noise and jitter measurement equipment for millimeter wave systems (FUGG) | Universität Ulm Ulm; Institut für Mikrowellentechnik (MWT) Ulm (550790947). [source](https://gepris.dfg.de/gepris/projekt/550790947)  
  **Predicted** If GEPRIS lists a large-instrument grant for a university, expect a TED notice (contract notice or notice of a planned direct award) from that university naming the instrument within 540 days of 1 January of the funding year. Window closes 2026-06-24.  
  **Happened** 2025-03-25, 84 days later: Institut für Lasertechnologien in der Medizin und Meßtechnik an der Universität Ulm, Beschaffung eines Rasterelektronenmikroskops - ILM Ulm. [ted:190442-2025](https://ted.europa.eu/en/notice/-/detail/190442-2025)
- **Saw** 2024-12-31: Universität Duisburg-Essen, Zeitaufgelöstes Terahertz Nahfeld-Mikroskop (FUGG) | Time-resolved terahertz near-field microscope (FUGG) | Universität Duisburg-Essen Duisburg; Forschungsgruppe Experimentalphysik Duisburg (537610356). [source](https://gepris.dfg.de/gepris/projekt/537610356)  
  **Predicted** If GEPRIS lists a large-instrument grant for a university, expect a TED notice (contract notice or notice of a planned direct award) from that university naming the instrument within 540 days of 1 January of the funding year. Window closes 2026-06-24.  
  **Happened** 2025-12-12, 346 days later: Universität Duisburg-Essen, Lieferung eines SPM Rastersondenmikroskop. [ted:827713-2025](https://ted.europa.eu/en/notice/-/detail/827713-2025)
- **Saw** 2024-12-31: Universität Siegen, STimulated Emission Depletion (STED) – Mikroskop (FUGG) | STimulated Emission Depletion (STED) – Microscope (FUGG) | Universität Siegen Siegen; Arbeitsgruppe Physikalische Chemie I Siegen (547559178). [source](https://gepris.dfg.de/gepris/projekt/547559178)  
  **Predicted** If GEPRIS lists a large-instrument grant for a university, expect a TED notice (contract notice or notice of a planned direct award) from that university naming the instrument within 540 days of 1 January of the funding year. Window closes 2026-06-24.  
  **Happened** 2025-01-21, 21 days later: Universität Siegen, Rasterkraftmikroskop (AFM). [ted:40368-2025](https://ted.europa.eu/en/notice/-/detail/40368-2025)
- **Saw** 2024-12-31: Ludwig-Maximilians-Universität München, Geschlossenes transportables Fluoreszenzmikroskop (FUGG) | Closed transportable fluorescence microscope (FUGG) | Ludwig-Maximilians-Universität München München; Arbeitsgruppe Zoomorphologie Planegg (553503612). [source](https://gepris.dfg.de/gepris/projekt/553503612)  
  **Predicted** If GEPRIS lists a large-instrument grant for a university, expect a TED notice (contract notice or notice of a planned direct award) from that university naming the instrument within 540 days of 1 January of the funding year. Window closes 2026-06-24.  
  **Happened** 2026-05-26, 511 days later: LMU Klinikum (Klinikum der Ludwig-Maximilians-Universität München), Vollservicevertrag für 3 Geräte der Carto-3-Serie von Biosense Webster/Johnson & Johnson Medical GmbH. [ted:357856-2026](https://ted.europa.eu/en/notice/-/detail/357856-2026)

Signals with no tender (false alarms): 2024-12-31 Technische Universität München (523488380); 2024-12-31 Universität Stuttgart (538872077); 2024-12-31 Humboldt-Universität zu Berlin (546593285).
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:825768-2026](https://ted.europa.eu/en/notice/-/detail/825768-2026) 2026-11-27; [ted:825774-2026](https://ted.europa.eu/en/notice/-/detail/825774-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/dfg-instruments.md; signals_summary.csv row dfg-instruments", "n_signals": 927, "hit_rate": 0.17, "median_lead_days": 351, "baseline": null, "verdict": "PARTIAL", "text": "2024 grants: 40 of 236 (17%) have a matched TED notice, median 351 days after 1 Jan of the grant year; 2025: 56 of 278 (20%), 5 before 1 Jan, median 291 days; 2026: 47 of 413 so far. The register gives only the funding year, so the lead cannot be proven per case"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
