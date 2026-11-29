# PROVEN: Netherlands: market consultations on TenderNed, then the contract notice for the same object

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5182 in the file, 3762 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 901 of 3762 (95% interval 23% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.0% (organisation level; after the signal: 24%; n=3762) |
| Baseline 2: matched organisations without the signal | 2.4% (391 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 4.74 (95% interval 4.08 to 5.50) |
| Lift over matched organisations | 9.83 (95% interval 7.97 to 12.13) |
| Lead time (signal to tender) | median 145.0 days; middle half 96.0 to 214.0; 97% at least 30 days ahead (n=901) |
| Real tenders in scope | 68828; caught 2049 (3.0%); missed 66779 |
| Of those in Viran's dataset | 284 in scope, 30 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4435 | 16% (729) | 1.7% (1175 of 68828) | 4.57 |
| balanced | 365 | 3762 | 24% (901) | 3.0% (2049 of 68828) | 4.74 |
| wide | 540 | 3193 | 25% (808) | 3.4% (2335 of 68828) | 4.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3762 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 23% to 25% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.74 (95% interval 4.08 to 5.50) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.83 (95% interval 7.97 to 12.13) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 145.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-06: before 19% (503 of 2637), after 35% (398 of 1125)

## Leakage
- Signals with any linked tender: 1715. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-06: before 19% (503 of 2637), after 35% (398 of 1125). Holds.

## Organisations
- 732 organisations in the signals, 718 found as buyers in the corpus (716 exact name, 2 by name inside name, 0 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-08: Ministerie van Economische Zaken en Klimaat, Rijksdienst voor Ondernemend Nederland (RVO), Youth Employment KRI | CPV 98000000 80000000 85300000 98000000 (TN-415283). [source](https://www.tenderned.nl/aankondigingen/overzicht/300047)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2024-06-07.  
  **Happened** 2023-10-31, 145 days later: Ministerie van Economische Zaken en Klimaat, Rijksdienst voor Ondernemend Nederland (RVO), Procurement of experts for the execution of the IT outsourcing programme in Morocco of CBI. [ted:665657-2023](https://ted.europa.eu/en/notice/-/detail/665657-2023)
- **Saw** 2024-02-08: Gemeente Leiden, A10.09.2023 Marktconsultatie Wmo Hulpmiddelen Leidse regio | CPV 33196000 (TN-451750). [source](https://www.tenderned.nl/aankondigingen/overzicht/325618)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2025-02-07.  
  **Happened** 2024-09-09, 214 days later: Gemeente Leiden, A10.09.2023 Wmo Hulpmiddelen Leidse regio. [ted:539108-2024](https://ted.europa.eu/en/notice/-/detail/539108-2024)
- **Saw** 2025-01-15: ProRail B.V., Marktconsultatie - Monitoring baanstabiliteit PHS | CPV 51200000 71700000 (TN-505929). [source](https://www.tenderned.nl/aankondigingen/overzicht/363850)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2026-01-15.  
  **Happened** 2025-03-18, 62 days later: ProRail B.V., Gebied Oost - Monitoring baanstabiliteit d.m.v. glasvezelkabels t.b.v. Versnellen IC Berlijn. [ted:174202-2025](https://ted.europa.eu/en/notice/-/detail/174202-2025)
- **Saw** 2025-08-28: Vereniging PO-raad, Adviseurs Goed Worden, Goed Blijven (+) | CPV 80100000 (TN-541997). [source](https://www.tenderned.nl/aankondigingen/overzicht/390480)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2026-08-28.  
  **Happened** 2025-12-02, 96 days later: Vereniging PO-raad, Adviseurs Goed Worden, Goed Blijven (+). [ted:798255-2025](https://ted.europa.eu/en/notice/-/detail/798255-2025)
- **Saw** 2025-11-26: Gemeente Utrecht, Marktconsultatie Onderhoud Elementenverharding | CPV 45000000 45233210 45233220 45233250 45233260 (TN-559364). [source](https://www.tenderned.nl/aankondigingen/overzicht/402785)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect its contract notice whose title or description contains the two rarest words of the consultation's title, on TenderNed or TED within 365 days. Window closes 2026-11-26.  
  **Happened** 2026-09-02, 280 days later: Gemeente Utrecht, Raamovereenkomst voor onderhoud aan elementenverharding 2027-2030. [ted:604095-2026](https://ted.europa.eu/en/notice/-/detail/604095-2026)

Signals with no tender (false alarms): 2021-01-04 Rijkswaterstaat Programma's, Projecten en Onderhoud (TN-294052); 2022-10-31 Servicepunt71 (TN-384336); 2024-07-25 Ministerie van Economische Zaken, Rijksdienst voor Ondernemend Nederland (RVO) (TN-478832).
Tenders with no signal (misses): [tenderned:451207](https://www.tenderned.nl/aankondigingen/overzicht/451207) 2026-11-28; [tenderned:451220](https://www.tenderned.nl/aankondigingen/overzicht/451220) 2026-11-28; [tenderned:451238](https://www.tenderned.nl/aankondigingen/overzicht/451238) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-nl-tenderned-all-calls.jsonl (44890 tenders). Thresholds: lab/bench.py, top of file.
