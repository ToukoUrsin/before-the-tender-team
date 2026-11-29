# PROVEN: Greece: Public Investment Programme project code (ενάριθμος) in the Finance Ministry collective decisions

**Idea.** When the Greek Ministry of Finance enters a project in the Public Investment Programme, the collective decision with the new programme code is posted on Diavgeia; the later tender quotes the same code.
**Rule.** If the Greek Ministry of Finance lists a new Public Investment Programme project code in a collective decision (ΣΑ) posted on Diavgeia, expect a tender notice of any procedure quoting the same code in the national register KIMDIS or on TED within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Diavgeia, collective decisions (ΣΑ) of the Ministry of National Economy and Finance, type Α.2

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4700 in the file, 1385 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 497 of 1385 (95% interval 33% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 57 of 1512 codes ever seen in a notice |
| Lead time (signal to tender) | median 117.0 days; middle half 51.0 to 226.0; 86% at least 30 days ahead (n=497) |
| Real tenders in scope | 35; caught 0 (0%); missed 35 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2792 | 24% (659) | 0% (0 of 35) | 1.00 |
| balanced | 365 | 1385 | 36% (497) | 0% (0 of 35) | n/a |
| wide | 540 | 459 | 43% (196) | 0% (0 of 35) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1385 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 33% to 38% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 57 of 1511 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 117.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-26: before 37% (365 of 998), after 34% (132 of 387)

## Leakage
- Signals with any linked tender: 1511. Tender on or before the signal (and none after): 30. Same procedure as the signal: 0. Share not ahead: 2.0%.
- Hits inside 7 days: 9 (1.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1512; already in a notice on or before the signal date: 57; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2025-08-26: before 37% (365 of 998), after 34% (132 of 387). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-26: Υπουργείο Εθνικής Οικονομίας και Οικονομικών, 2651 ΠΡΟΕΓΚΡΙΣΗ ΜΕΤΑ ΑΠΟ ΑΡΧΙΚΗ ΣΑ ΝΑ355 ΕΤΟΥΣ 2025 (2025ΝΑ35500004). [source](https://diavgeia.gov.gr/doc/9ΙΛΜΗ-ΠΗ2)  
  **Predicted** If the Greek Ministry of Finance lists a new Public Investment Programme project code in a collective decision (ΣΑ) posted on Diavgeia, expect a tender notice of any procedure quoting the same code in the national register KIMDIS or on TED within 365 days. Window closes 2026-03-26.  
  **Happened** 2025-05-16, 51 days later: ΔΗΜΟΣ ΝΕΣΤΟΥ, Ανάπτυξη και επέκταση δικτύων υποδομής για τη βελτίωση των συνθηκών διαβίωσης των Ρομά στο Δήμο Νέστ. [kimdis:25PROC016832287](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/25PROC016832287)
- **Saw** 2025-07-09: Υπουργείο Εθνικής Οικονομίας και Οικονομικών, 4118 ΠΡΟΕΓΚΡΙΣΗ ΜΕΤΑ ΑΠΟ ΑΡΧΙΚΗ ΣΑ ΕΠ0067 ΕΤΟΥΣ 2025 (2025ΕΠ00670035). [source](https://diavgeia.gov.gr/doc/9ΧΘΙΗ-ΙΣ4)  
  **Predicted** If the Greek Ministry of Finance lists a new Public Investment Programme project code in a collective decision (ΣΑ) posted on Diavgeia, expect a tender notice of any procedure quoting the same code in the national register KIMDIS or on TED within 365 days. Window closes 2026-07-09.  
  **Happened** 2026-02-20, 226 days later: ΠΑΝΕΠΙΣΤΗΜΙΟ ΘΕΣΣΑΛΙΑΣ, TEYXOΣ ΔΙΑΚΗΡΥΞΗΣ ΠΡΟΜΗΘΕΙΑΣ ΕΞΟΠΛΙΣΜΟΥ. [kimdis:26PROC018520679](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018520679)
- **Saw** 2025-08-21: Υπουργείο Εθνικής Οικονομίας και Οικονομικών, 4509 ΠΡΟΕΓΚΡΙΣΗ ΜΕΤΑ ΑΠΟ ΑΡΧΙΚΗ ΣΑ ΝΑ346 ΕΤΟΥΣ 2025 (2025ΝΑ34600087). [source](https://diavgeia.gov.gr/doc/9ΚΒΠΗ-ΗΚΘ)  
  **Predicted** If the Greek Ministry of Finance lists a new Public Investment Programme project code in a collective decision (ΣΑ) posted on Diavgeia, expect a tender notice of any procedure quoting the same code in the national register KIMDIS or on TED within 365 days. Window closes 2026-08-21.  
  **Happened** 2025-09-12, 22 days later: ΠΑΝΕΠΙΣΤΗΜΙΟ ΠΑΤΡΩΝ, ΠΡΟΚΗΡΥΞΗ ΓΙΑ ΔΙΑΜΟΡΦΩΣΗ ΚΑΙ ΦΥΤΕΥΣΗ ΠΕΡΙΒ. ΧΩΡΟΥ ΤΗΣ ΦΟΙΤΗΤΙΚΗΣ ΕΣΤΙΑΣ ΤΟΥ ΠΑΝΕΠΙΣΤΗΜΙΟΥ ΠΑΤΡΩΝ. [kimdis:25PROC017537452](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/25PROC017537452)
- **Saw** 2025-09-24: Υπουργείο Εθνικής Οικονομίας και Οικονομικών, 4796 ΠΡΟΕΓΚΡΙΣΗ ΜΕΤΑ ΑΠΟ ΑΡΧΙΚΗ ΣΑ ΝΑ514 ΕΤΟΥΣ 2025 (2025ΝΑ51400005). [source](https://diavgeia.gov.gr/doc/6ΦΛΜΗ-ΨΒΦ)  
  **Predicted** If the Greek Ministry of Finance lists a new Public Investment Programme project code in a collective decision (ΣΑ) posted on Diavgeia, expect a tender notice of any procedure quoting the same code in the national register KIMDIS or on TED within 365 days. Window closes 2026-09-24.  
  **Happened** 2026-01-19, 117 days later: ΑΝΑΠΛΑΣΗ ΔΗΜΟΣΙΩΝ ΧΩΡΩΝ ΑΝΩΝΥΜΗ ΕΤΑΙΡΕΙΑ, Ανάθεση μελέτης αρχιτεκτονικής και μορφολογικής αποκατάστασης μνημειακού συνόλου.. [kimdis:26PROC018355942](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018355942)
- **Saw** 2025-09-26: Υπουργείο Εθνικής Οικονομίας και Οικονομικών, 4656 ΠΡΟΕΓΚΡΙΣΗ ΜΕΤΑ ΑΠΟ ΑΡΧΙΚΗ ΣΑ ΕΠ0067 ΕΤΟΥΣ 2025 (2025ΕΠ00670078). [source](https://diavgeia.gov.gr/doc/9ΙΣΔΗ-ΖΑΖ)  
  **Predicted** If the Greek Ministry of Finance lists a new Public Investment Programme project code in a collective decision (ΣΑ) posted on Diavgeia, expect a tender notice of any procedure quoting the same code in the national register KIMDIS or on TED within 365 days. Window closes 2026-09-26.  
  **Happened** 2026-07-27, 304 days later: ΔΗΜΟΣ ΛΙΜΝΗΣ ΠΛΑΣΤΗΡΑ, Διακήρυξη για Διαγωνισμό «ΜΕΤΑΚΙΝΗΣΕΙΣ ΚΑΙ ΑΜΟΙΒΕΣ ΚΑΛΛΙΤΕΧΝΩΝ» της Πράξης «ΔΙΕΘΝΗ ΣΥΜΠΟΣΙΑ ΓΛΥΠΤΙΚΗ. [kimdis:26PROC019519712](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC019519712)

Signals with no tender (false alarms): 2025-02-14 Υπουργείο Εθνικής Οικονομίας και Οικονομικών (2025ΝΑ25500007); 2025-09-24 Υπουργείο Εθνικής Οικονομίας και Οικονομικών (2025ΝΑ48900012); 2025-07-09 Υπουργείο Εθνικής Οικονομίας και Οικονομικών (2025ΕΠ00670022).
Tenders with no signal (misses): [ted:806563-2026](https://ted.europa.eu/en/notice/-/detail/806563-2026) 2026-11-19; [ted:782788-2026](https://ted.europa.eu/en/notice/-/detail/782788-2026) 2026-11-10; [ted:756230-2026](https://ted.europa.eu/en/notice/-/detail/756230-2026) 2026-10-30.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Greece second register", "n_signals": 1385, "hit_rate": 0.352, "median_lead_days": 140.5, "baseline": 0.016, "verdict": "PROVEN", "text": "2025 codes: 487 of 1,385 followed by a national notice within 365 days; 22 of 1,385 already in a notice on or before the decision day; 2026 codes 255 of 935"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-03 to 2026-11-27; plus lab/corpus_extra/w4ca-gr-pde.jsonl (20402 tenders). Thresholds: lab/bench.py, top of file.
