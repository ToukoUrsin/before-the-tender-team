# PROVEN: Netherlands: national prior notice (type VAK) whose title announces a market consultation, same object

**Idea.** A Dutch buyer publishes a prior notice (vooraankondiging) on TenderNed as a national notice, so it never reaches TED; the contract notice for the same thing follows on TenderNed (and on TED when it is above the threshold).
**Rule.** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title announces a market consultation, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** TenderNed publication list, type VAK with europees=false

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 424 in the file, 332 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 86 of 332 (95% interval 21% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.7% (organisation level; after the signal: 26%; n=332) |
| Baseline 2: matched organisations without the signal | 2.9% (293 control organisations) |
| Same organisations, same length of time just before the signal | 4.3% |
| Lift over random days | 5.33 (95% interval 3.21 to 8.85) |
| Lift over matched organisations | 8.40 (95% interval 4.48 to 15.74) |
| Lead time (signal to tender) | median 143.5 days; middle half 89.2 to 228.2; 95% at least 30 days ahead (n=86) |
| Real tenders in scope | 28822; caught 195 (0.7%); missed 28627 |
| Of those in Viran's dataset | 178 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 381 | 15% (57) | 0.4% (101 of 28822) | 4.21 |
| balanced | 365 | 332 | 26% (86) | 0.7% (195 of 28822) | 5.33 |
| wide | 540 | 287 | 29% (82) | 0.8% (235 of 28822) | 4.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 332 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 21% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.33 (95% interval 3.21 to 8.85) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.40 (95% interval 4.48 to 15.74) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 143.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-05: before 28% (64 of 232), after 22% (22 of 100)

## Leakage
- Signals with any linked tender: 107. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-05: before 28% (64 of 232), after 22% (22 of 100). Holds.

## Organisations
- 146 organisations in the signals, 144 found as buyers in the corpus (144 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-03: Politie, Marktconsultatie Huurvoertuigen Politie (TNVAK-269115). [source](https://www.tenderned.nl/aankondigingen/overzicht/269115)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title announces a market consultation, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2023-08-03.  
  **Happened** 2023-03-08, 217 days later: Politie, Huurvoertuigen 2022. [tenderned:290714](https://www.tenderned.nl/aankondigingen/overzicht/290714)
- **Saw** 2024-01-11: Waterschap Vechtstromen, Marktconsultatie Smart Sensoring en Datagestuurd Zuiveren (TNVAK-322408). [source](https://www.tenderned.nl/aankondigingen/overzicht/322408)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title announces a market consultation, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2025-01-10.  
  **Happened** 2024-06-02, 143 days later: Waterschap Vechtstromen, Smart sensoring en datagestuurd zuiveren. [tenderned:338070](https://www.tenderned.nl/aankondigingen/overzicht/338070)
- **Saw** 2024-03-28: Gemeente Den Haag, Marktconsultatie A0-reclame (TNVAK-330784). [source](https://www.tenderned.nl/aankondigingen/overzicht/330784)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title announces a market consultation, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2025-03-28.  
  **Happened** 2025-01-31, 309 days later: Gemeente Den Haag, Concessieovereenkomst A0-reclame. [ted:68798-2025](https://ted.europa.eu/en/notice/-/detail/68798-2025)
- **Saw** 2024-08-31: Gemeente Nijmegen, Marktconsultatie B1-route en Z-route Regio Rijk van Nijmegen (TNVAK-347499). [source](https://www.tenderned.nl/aankondigingen/overzicht/347499)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title announces a market consultation, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2025-08-31.  
  **Happened** 2024-11-28, 89 days later: Gemeente Nijmegen, Leerroutes B1- en Zelfredzaamheidsroute Wet inburgering 2021. [ted:727430-2024](https://ted.europa.eu/en/notice/-/detail/727430-2024)
- **Saw** 2025-10-15: Gemeente Breda, Marktverkenning 'Uitvoering subsidieregeling woningisolatie 2026 e.v. gemeente Breda' (TNVAK-397115). [source](https://www.tenderned.nl/aankondigingen/overzicht/397115)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title announces a market consultation, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2026-10-15.  
  **Happened** 2025-11-29, 45 days later: Gemeente Breda, Uitvoering subsidieregeling woningisolatie 2026 e.v. gemeente Breda. [tenderned:402961](https://www.tenderned.nl/aankondigingen/overzicht/402961)

Signals with no tender (false alarms): 2021-06-04 Gemeente Oldambt (TNVAK-229561); 2023-12-05 Gemeente Rotterdam (TNVAK-318916); 2024-10-22 Gemeente Rotterdam (TNVAK-354331).
Tenders with no signal (misses): [tenderned:451254](https://www.tenderned.nl/aankondigingen/overzicht/451254) 2026-11-28; [tenderned:451258](https://www.tenderned.nl/aankondigingen/overzicht/451258) 2026-11-28; [ted:824805-2026](https://ted.europa.eu/en/notice/-/detail/824805-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-nl-tenderned-all-calls.jsonl (44890 tenders). Thresholds: lab/bench.py, top of file.
