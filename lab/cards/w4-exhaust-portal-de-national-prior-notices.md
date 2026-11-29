# PARTIAL: Germany: national prior notices below the EU threshold (never on TED)

**Idea.** A German public builder must announce an intended restricted works tender on a portal before it invites firms; that notice never reaches TED, so whoever reads it can ask to be invited.
**Rule.** If a German buyer publishes a national prior notice (not on TED), expect its call for competition for the same object (same CPV division and the two most distinctive title words) on the national notice service or TED within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Bekanntmachungsservice open data (oeffentlichevergabe.de), monthly CSV exports, planning notices with a national legal basis

**Verdict: PARTIAL.** fails: hit rate (8.3%, 95% interval 6.2% to 11% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.49 (95% interval 0.96 to 2.32) over a baseline of 5.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 829 in the file, 545 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.3%: 45 of 545 (95% interval 6.2% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.5% (organisation level; after the signal: 8.3%; n=544) |
| Baseline 2: matched organisations without the signal | 2.5% (439 control organisations) |
| Same organisations, same length of time just before the signal | 7.5% |
| Lift over random days | 1.49 (95% interval 0.96 to 2.32) |
| Lift over matched organisations | 3.23 (95% interval 1.80 to 5.80) |
| Lead time (signal to tender) | median 62.0 days; middle half 17.0 to 223.0; 64% at least 30 days ahead (n=45) |
| Real tenders in scope | 14169; caught 123 (0.9%); missed 14046 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 785 | 4.3% (34) | 0.4% (50 of 14169) | 1.66 |
| balanced | 365 | 545 | 8.3% (45) | 0.9% (123 of 14169) | 1.49 |
| wide | 540 | 422 | 10% (44) | 1.1% (163 of 14169) | 1.20 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 545 scoreable signals (need 30)
- FAIL **hit rate**: 8.3%, 95% interval 6.2% to 11% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.49 (95% interval 0.96 to 2.32) over a baseline of 5.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.23 (95% interval 1.80 to 5.80) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-25: before 9.2% (35 of 381), after 6.1% (10 of 164)

## Leakage
- Signals with any linked tender: 72. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-25: before 9.2% (35 of 381), after 6.1% (10 of 164). Holds.

## Organisations
- 114 organisations in the signals, 112 found as buyers in the corpus (90 exact name, 22 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-17: Landesbetrieb Bau- und Liegenschaftsmanagement Sachsen-Anhalt (BLSA), Direktion, Zentrale Vergabestelle, Amtsgericht Bitterfeld - Lieferung und Montage MSR - Technik Neu- (1.BA) und Altbau (2.BA) (SDL 184-23-23) (4EE1C67C-3B00-4C7C-A6D6-028808F028B5). [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=4ee1c67c-3b00-4c7c-a6d6-028808f028b5)  
  **Predicted** If a German buyer publishes a national prior notice (not on TED), expect its call for competition for the same object (same CPV division and the two most distinctive title words) on the national notice service or TED within 365 days. Window closes 2024-05-16.  
  **Happened** 2023-12-26, 223 days later: Landesbetrieb Bau- und Liegenschaftsmanagement Sachsen-Anhalt (BLSA), GNUE Amtsgericht Bitterfeld-Wolfen, Lindenstr. 9, 06749 Bitterfeld-Wolfen - Sanierung und Erweiterungsbau (SDL 629-23). [ted:788364-2023](https://ted.europa.eu/en/notice/-/detail/788364-2023)
- **Saw** 2023-07-21: Bau- und Liegenschaftsmanagement Sachsen-Anhalt (-BLSA-), Zentrale Vergabestelle, NHL 380-23, IT-Verkabelung (B6A4B955-19C2-43A8-863D-421253A8CBCD). [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=b6a4b955-19c2-43a8-863d-421253a8cbcd)  
  **Predicted** If a German buyer publishes a national prior notice (not on TED), expect its call for competition for the same object (same CPV division and the two most distinctive title words) on the national notice service or TED within 365 days. Window closes 2024-07-20.  
  **Happened** 2023-09-21, 62 days later: Landesbetrieb Bau- und Liegenschaftsmanagement Sachsen-Anhalt (BLSA), Zentrale Vergabestelle, Direktion, Umsetzung ITN-XT L0125 Amt für Landwirtschaft, Flurneuordnung und Forsten Altmark, LAN - Elektroinstallation (NSL 502-23). [debkms:0ab769e4-4dae-472b-afda-0b1ede16ca8a](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=0ab769e4-4dae-472b-afda-0b1ede16ca8a)
- **Saw** 2023-08-25: Bau- und Liegenschaftsmanagement Sachsen-Anhalt (-BLSA-), Zentrale Vergabestelle, SDL 440-23, Zaunanlage (E3F79153-3E6A-46C9-86EE-8CC0063DC9D1). [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=e3f79153-3e6a-46c9-86ee-8cc0063dc9d1)  
  **Predicted** If a German buyer publishes a national prior notice (not on TED), expect its call for competition for the same object (same CPV division and the two most distinctive title words) on the national notice service or TED within 365 days. Window closes 2024-08-24.  
  **Happened** 2024-06-12, 292 days later: Landesbetrieb Bau- und Liegenschaftsmanagement Sachsen-Anhalt (BLSA), Zentrale Vergabestelle, Direktion, Neubau Munitionsbunker - Munitionslager und Zerlegebetrieb Hottendorf (Gardelegen, OT Hottendorf) - Zaunanlage (NSL 309-24). [debkms:89f27757-9180-4b68-909e-7401f4c18591](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=89f27757-9180-4b68-909e-7401f4c18591)
- **Saw** 2025-05-06: Maya mare GmbH & Co. KG, Maya mare, Sanierung Wellenbecken (6ABF985E-07A6-421A-809E-EF8BBFE96AAF). [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=6abf985e-07a6-421a-809e-ef8bbfe96aaf)  
  **Predicted** If a German buyer publishes a national prior notice (not on TED), expect its call for competition for the same object (same CPV division and the two most distinctive title words) on the national notice service or TED within 365 days. Window closes 2026-05-06.  
  **Happened** 2025-05-23, 17 days later: Maya mare GmbH & Co. KG, Abbruch - Rohbau - Innenputz - Sanitärbereich im Erlebnisbad Maya mare in Halle (Saale). [debkms:a3004bda-efb4-4743-a384-198c6e6f0f6c](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=a3004bda-efb4-4743-a384-198c6e6f0f6c)
- **Saw** 2025-05-23: Performa Nord - Eigenbetrieb des Landes Bremen, Geschäftsbereich Bundesbau, Bodenbelagsarbeiten (5095021C-9472-46BA-98B0-A54777D55741). [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=5095021c-9472-46ba-98b0-a54777d55741)  
  **Predicted** If a German buyer publishes a national prior notice (not on TED), expect its call for competition for the same object (same CPV division and the two most distinctive title words) on the national notice service or TED within 365 days. Window closes 2026-05-23.  
  **Happened** 2025-05-28, 5 days later: Performa Nord - Eigenbetrieb des Landes Bremen, Geschäftsbereich Bundesbau, Bodenbelagsarbeiten. [debkms:4dfadab5-cf91-43ba-bc18-2cd06b303f57](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=4dfadab5-cf91-43ba-bc18-2cd06b303f57)

Signals with no tender (false alarms): 2025-07-11 Immobilien Bremen, Eigenbetrieb der Stadtgemeinde Bremen (9238159E-E802-409E-BB32-973D43222FF4); 2025-08-12 Performa Nord - Eigenbetrieb des Landes Bremen, Geschäftsbereich Bundesbau (FE2A773A-9709-42E3-A4C4-A86015C14DA6); 2025-02-24 Stadt Weißenfels, Rechtsamt, Vergabestelle (80FEFFB6-BF32-4C5B-A87C-64734C9E5E6A).
Tenders with no signal (misses): [ted:824988-2026](https://ted.europa.eu/en/notice/-/detail/824988-2026) 2026-11-27; [ted:826695-2026](https://ted.europa.eu/en/notice/-/detail/826695-2026) 2026-11-27; [ted:826941-2026](https://ted.europa.eu/en/notice/-/detail/826941-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-portal-de-national-competitions.jsonl (415793 tenders). Thresholds: lab/bench.py, top of file.
