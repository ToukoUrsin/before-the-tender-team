# PARTIAL: Finland and Denmark: national audit office report names a system or building that is old, being replaced or being built

**Idea.** The national audit offices of Finland (VTV), Sweden (Riksrevisionen) and Denmark (Rigsrevisionen) publish performance audits. When a report names a specific IT system or building of a specific body as legacy, vendor-locked, to be replaced or under construction, the owner should tender for that named object.
**Rule.** If a Nordic national audit office report names a specific system or building of a public body as legacy, vendor-locked, to be replaced or under construction, that body publishes a tender, prior notice or market consultation naming the same object within 730 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** VTV reports 2021-2026 (275 Finnish-language reports), Riksrevisionen granskningsrapporter 2021-2026 (177), Rigsrevisionen beretninger 2021-2026 (128), Riksrevisjonen reports of sessions 2020-21 to 2026-27 (173)

**Verdict: PARTIAL.** fails: enough signals (13 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.18 (95% interval 0.50 to 2.79) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 9.29 (95% interval 0.88 to 97.53) over a baseline of 1.5%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-11-21: before 56% (5 of 9), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 15 in the file, 13 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 6 of 13 (95% interval 23% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 46%; n=13) |
| Baseline 2: matched organisations without the signal | 1.5% (67 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 1.18 (95% interval 0.50 to 2.79) |
| Lift over matched organisations | 9.29 (95% interval 0.88 to 97.53) |
| Lead time (signal to tender) | median 230.0 days; middle half 176.5 to 355.5; 100% at least 30 days ahead (n=6) |
| Real tenders in scope | 6374; caught 50 (0.8%); missed 6324 |
| Of those in Viran's dataset | 258 in scope, 3 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 14 | 29% (4) | 0.2% (16 of 6374) | 0.81 |
| balanced | 730 | 13 | 46% (6) | 0.8% (50 of 6374) | 1.18 |
| wide | 1095 | 9 | 56% (5) | 1.1% (70 of 6374) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 13 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 23% to 71% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 0.50 to 2.79) over a baseline of 38%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 9.29 (95% interval 0.88 to 97.53) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 230.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-21: before 56% (5 of 9), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-21: before 56% (5 of 9), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 15 organisations in the signals, 15 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-22: Direktoratet for e-helse, One citizen - one record, common municipal record | Det er svakheter ved helsemyndighetenes styring og kontroll av IT-satsingen Én innbygger - én journal. (RRNO-JOURNAL). [source](https://www.riksrevisjonen.no/rapporter-mappe/no-2020-2021/undersokelser-av-en-innbygger---en-journal-styring-og-anskaffelser/)  
  **Predicted** If a Nordic national audit office report names a specific system or building of a public body as legacy, vendor-locked, to be replaced or under construction, that body publishes a tender, prior notice or market consultation naming the same object within 730 days. Window closes 2023-06-22.  
  **Happened** 2022-01-31, 223 days later: Felles Kommunal Journal Interim AS, Request for information - Digital data platform for the health sector.. [ted:53488-2022](https://ted.europa.eu/en/notice/-/detail/53488-2022)
- **Saw** 2022-10-04: Forsvarsmateriell, Armed forces ICT programme Mime | Det er vesentlig risiko knyttet til den pågående IKT-satsingen i Mime og MAST. (RRNO-MIME). [source](https://www.riksrevisjonen.no/rapporter-mappe/no-2022-2023/undersokelse-av-forsvarets-informasjonssystemer-informasjonssystemer-til-bruk-i-operasjoner/)  
  **Predicted** If a Nordic national audit office report names a specific system or building of a public body as legacy, vendor-locked, to be replaced or under construction, that body publishes a tender, prior notice or market consultation naming the same object within 730 days. Window closes 2024-10-03.  
  **Happened** 2023-03-14, 161 days later: FORSVARSMATERIELL, Tactical Mobile Broadband Link - Market survey (RFI). [ted:153144-2023](https://ted.europa.eu/en/notice/-/detail/153144-2023)
- **Saw** 2023-05-17: Ulosottolaitos, Enforcement system Uljas (legacy, vendor lock-in) | Ulosoton Uljas-järjestelmässä ongelmana on oikeudellinen riippuvuus toimittajasta. (VTV-ULJAS). [source](https://vtv.fi/raportti/vanhat-tietojarjestelmat/)  
  **Predicted** If a Nordic national audit office report names a specific system or building of a public body as legacy, vendor-locked, to be replaced or under construction, that body publishes a tender, prior notice or market consultation naming the same object within 730 days. Window closes 2025-05-16.  
  **Happened** 2024-01-09, 237 days later: Oikeusrekisterikeskus, Tietopyyntö - Ulosoton toiminnanohjausjärjestelmän toimittajariippuvuuden ratkaiseminen. [ted:12766-2024](https://ted.europa.eu/en/notice/-/detail/12766-2024)
- **Saw** 2023-06-26: Statsbygg, New government quarter, building stage 1 | Det er per februar 2023 uvisst om byggetrinn 1 blir gjennomført innenfor gjeldende kostnadsramme. (RRNO-REGJ). [source](https://www.riksrevisjonen.no/rapporter-mappe/no-2022-2023/gjennomforingen-av-byggetrinn-1-nytt-regjeringskvartal/)  
  **Predicted** If a Nordic national audit office report names a specific system or building of a public body as legacy, vendor-locked, to be replaced or under construction, that body publishes a tender, prior notice or market consultation naming the same object within 730 days. Window closes 2025-06-25.  
  **Happened** 2023-09-08, 74 days later: STATSBYGG, Project 1004910 New Government Quarter - H176 ITB and test manager. [ted:540603-2023](https://ted.europa.eu/en/notice/-/detail/540603-2023)
- **Saw** 2023-11-06: Region Hovedstaden, New hospital Nordsjælland construction (RIGS-NHN). [source](https://www.rigsrevisionen.dk/revisionssager-arkiv/2023/nov/beretning-om-byggeriet-af-nyt-hospital-nordsjaelland)  
  **Predicted** If a Nordic national audit office report names a specific system or building of a public body as legacy, vendor-locked, to be replaced or under construction, that body publishes a tender, prior notice or market consultation naming the same object within 730 days. Window closes 2025-11-05.  
  **Happened** 2024-12-05, 395 days later: Region Hovedstaden, Transport robots for New Hospital North Zealand. [ted:743943-2024](https://ted.europa.eu/en/notice/-/detail/743943-2024)

Signals with no tender (false alarms): 2023-05-17 Liikenne- ja viestintävirasto Traficom (VTV-VERO); 2024-06-14 Poliisihallitus (VTV-VITJA); 2024-06-14 Rikosseuraamuslaitos (VTV-ROTI).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27; [ted:825106-2026](https://ted.europa.eu/en/notice/-/detail/825106-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
