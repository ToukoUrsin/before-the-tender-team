# PROVEN: Greece: EU-fund project code (MIS / Κωδικός ΟΠΣ) in inclusion decisions on Diavgeia

**Idea.** When a Greek managing authority admits a project to an EU-funded programme, the decision with the project code is posted on Diavgeia; the later tender quotes the same code.
**Rule.** If a Greek managing authority posts an inclusion decision with a project code (MIS / Κωδικός ΟΠΣ) on Diavgeia, expect a competitive tender notice quoting the same code on TED or in the national register KIMDIS within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Diavgeia, inclusion decisions (Ένταξη της Πράξης) of the managing authorities

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 11423 in the file, 6218 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 1437 of 6218 (95% interval 22% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=2527) |
| Baseline 2: matched organisations without the signal | 97% (211 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.02 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 63 of 4061 codes ever seen in a notice |
| Lead time (signal to tender) | median 160.0 days; middle half 82.0 to 289.0; 92% at least 30 days ahead (n=1437) |
| Real tenders in scope | 9207; caught 2674 (29%); missed 6533 |
| Of those in Viran's dataset | 49 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 7709 | 21% (1655) | 26% (2396 of 9207) | 1.00 |
| balanced | 540 | 6218 | 23% (1437) | 29% (2674 of 9207) | 1.00 |
| wide | 730 | 4674 | 23% (1089) | 32% (2938 of 9207) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6218 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 22% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 27 of 3067 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 160.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-07: before 20% (888 of 4361), after 30% (549 of 1857)

## Leakage
- Signals with any linked tender: 3067. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 0.4%.
- Hits inside 7 days: 14 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4061; already in a notice on or before the signal date: 63; only ever in awards, direct awards or prior notices (no call): 994.

## Out of time
- cut 2024-10-07: before 20% (888 of 4361), after 30% (549 of 1857). Holds.

## Organisations
- 82 organisations in the signals, 77 found as buyers in the corpus (76 exact name, 0 by name inside name, 1 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-06: ΠΕΡΙΦΕΡΕΙΑ ΠΕΛΟΠΟΝΝΗΣΟΥ, ΣΥΜΒΟΥΛΟΙ ΥΠΟΣΤΗΡΙΞΗΣ Ε.Υ.Δ. ΠΡΟΓΡΑΜΜΑΤΟΣ ΠΕΛΟΠΟΝΝΗΣΟΣ ΓΙΑ ΤΗΝ ΕΚΠΟΝΗΣΗ ΣΤΡΑΤΗΓΙΚΩΝ ΟΛΟΚΛΗΡΩΜΕΝΩΝ ΧΩΡΙΚΩΝ ΕΠΕΝΔΥΣΕΩΝ (Ο.Χ.Ε.) ΚΑΙ ΤΗΝ ΕΦΑΡΜΟΓΗ ΤΗΣ ΠΡΟΤΕΡΑΙΟΤΗΤΑΣ 6 ΤΟΥ Π. ΠΕΛΟΠΟΝΝΗΣΟΣ 2021-2027 (MIS 5204379). [source](https://diavgeia.gov.gr/doc/Ψ3ΡΘ7Λ1-ΒΞΧ)  
  **Predicted** If a Greek managing authority posts an inclusion decision with a project code (MIS / Κωδικός ΟΠΣ) on Diavgeia, expect a competitive tender notice quoting the same code on TED or in the national register KIMDIS within 540 days. Window closes 2024-09-27.  
  **Happened** 2023-06-27, 82 days later: ΠΕΡΙΦΕΡΕΙΑ ΠΕΛΟΠΟΝΝΗΣΟΥ, Πρόσκληση Εκδήλωσης Ενδιαφέροντος ανάθεση με ΕΣΗΔΗΣ Υπ1«ΣΥΜΒΟΥΛΟΣ ΟΧΕ ΞΥΛΟΚ.ΣΙΚΥΩΝ.ΝΕΜΕΑΣ ΟΠΣ5204379. [kimdis:23PROC012957612](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/23PROC012957612)
- **Saw** 2023-09-08: ΠΕΡΙΦΕΡΕΙΑ ΣΤΕΡΕΑΣ ΕΛΛΑΔΑΣ, ΕΝΕΡΓΕΙΑΚΗ ΑΝΑΒΑΘΜΙΣΗ ΚΑΙ ΑΝΤΙΚΑΤΑΣΤΑΣΗ ΣΥΣΤΗΜΑΤΟΣ ΘΕΡΜΑΝΣΗΣ ΣΧΟΛΙΚΗΣ ΜΟΝΑΔΑΣ ΓΙΑ ΣΥΝΔΕΣΗ ΜΕ ΦΥΣΙΚΟ ΑΕΡΙΟ (MIS 6001756). [source](https://diavgeia.gov.gr/doc/69Ξ77ΛΗ-ΗΒΤ)  
  **Predicted** If a Greek managing authority posts an inclusion decision with a project code (MIS / Κωδικός ΟΠΣ) on Diavgeia, expect a competitive tender notice quoting the same code on TED or in the national register KIMDIS within 540 days. Window closes 2025-03-01.  
  **Happened** 2024-10-31, 419 days later: ΔΗΜΟΣ ΧΑΛΚΙΔΕΩΝ, Έγκριση όρων διακήρυξης για το έργο "Ενεργειακή Αναβάθμιση 1ου Λυκείου Χαλκίδας (ΚΑ ΕΣ. 1321.0040)". [kimdis:24PROC015690851](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/24PROC015690851)
- **Saw** 2024-05-30: ΥΠΟΥΡΓΕΙΟ ΜΕΤΑΝΑΣΤΕΥΣΗΣ ΚΑΙ ΑΣΥΛΟΥ, Επιχορήγηση Ν.Π. ΕΚΠΕΘΕ- Ευρωπαϊκή Έκφραση για την υλοποίηση του Έργου "Λειτουργία μίας Μονάδας πέντε (5) Εποπτευόμενων Διαμερισμάτων στην Αθήνα για Ασυνόδευτους Ανήλικους 16 ετών και άνω "ΚΦ16+" ΜΟΝΑ (MIS 6011241). [source](https://diavgeia.gov.gr/doc/ΡΨ8Μ46ΜΔΨΟ-ΣΜΓ)  
  **Predicted** If a Greek managing authority posts an inclusion decision with a project code (MIS / Κωδικός ΟΠΣ) on Diavgeia, expect a competitive tender notice quoting the same code on TED or in the national register KIMDIS within 540 days. Window closes 2025-11-21.  
  **Happened** 2024-07-04, 35 days later: ΕΥΡΩΠΑΙΚΗ ΚΟΙΝΩΝΙΑ ΠΟΛΙΤΙΚΗ ΕΚΦΡΑΣΗ ΘΕΣΜΟΙ ΕΚΠΕΘΕ, ΠΡΟΚΗΡΥΞΗ ΠΡΟΜΗΘΕΙΑΣ ΚΑΘΑΡΙΣΤΙΚΩΝ ΠΡΟΪΟΝΤΩΝ ΓΙΑ ΜΟΝΑΔΑ Α' ΤΩΝ ΕΔΗΔ ΚΦ16+. [kimdis:24PROC015061110](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/24PROC015061110)
- **Saw** 2024-11-05: ΠΕΡΙΦΕΡΕΙΑ ΑΝΑΤΟΛΙΚΗΣ ΜΑΚΕΔΟΝΙΑΣ - ΘΡΑΚΗΣ, Υποστήριξη Λειτουργίας του Περιφερειακού Παρατηρητηρίου Κοινωνικής Ένταξης (ν.4445/2016) (MIS 6017384). [source](https://diavgeia.gov.gr/doc/63ΡΔ7ΛΒ-ΓΤΚ)  
  **Predicted** If a Greek managing authority posts an inclusion decision with a project code (MIS / Κωδικός ΟΠΣ) on Diavgeia, expect a competitive tender notice quoting the same code on TED or in the national register KIMDIS within 540 days. Window closes 2026-04-29.  
  **Happened** 2025-04-14, 160 days later: ΠΕΡΙΦΕΡΕΙΑ ΑΝΑΤΟΛΙΚΗΣ ΜΑΚΕΔΟΝΙΑΣ - ΘΡΑΚΗΣ, ΥΠΟΣΤΗΡΙΞΗ ΛΕΙΤΟΥΡΓΙΑΣ ΤΟΥ ΠΕΡΙΦΕΡΕΙΑΚΟΥ ΠΑΡΑΤΗΡΗΤΗΡΙΟΥ ΚΟΙΝΩΝΙΚΗΣ ΕΝΤΑΞΗΣ ΤΗΣ ΠΑΜΘ. [kimdis:25PROC016655163](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/25PROC016655163)
- **Saw** 2025-04-02: ΥΠΟΥΡΓΕΙΟ ΟΙΚΟΝΟΜΙΚΩΝ, Ενεργειακή αναβάθμιση Παναρκαδικού Γενικού Νοσοκομείου Τρίπολης - Β' ΦΑΣΗ (MIS 6018486). [source](https://diavgeia.gov.gr/doc/9Ο1ΥΗ-847)  
  **Predicted** If a Greek managing authority posts an inclusion decision with a project code (MIS / Κωδικός ΟΠΣ) on Diavgeia, expect a competitive tender notice quoting the same code on TED or in the national register KIMDIS within 540 days. Window closes 2026-09-24.  
  **Happened** 2026-01-16, 289 days later: ΠΕΡΙΦΕΡΕΙΑ ΠΕΛΟΠΟΝΝΗΣΟΥ, ΕΝΕΡΓΕΙΑΚΗ ΑΝΑΒΑΘΜΙΣΗ ΣΥΣΤΗΜΑΤΩΝ ΘΕΡΜΑΝΣΕΩΣ/ΨΥΞΕΩΣ/ΑΕΡΙΣΜΟΥ...ΠΑΝΑΡΚΑΔΙΚΟ ΝΟΣΟΚΟΜΕΙΟΥ ΤΡΙΠΟΛΗΣ. [kimdis:26PROC018348122](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018348122)

Signals with no tender (false alarms): 2023-01-03 4Η ΔΥΠΕ ΜΑΚΕΔΟΝΙΑΣ ΚΑΙ ΘΡΑΚΗΣ (MIS 5035311); 2023-08-09 ΠΕΡΙΦΕΡΕΙΑ ΑΤΤΙΚΗΣ (MIS 6001854); 2024-10-09 ΠΕΡΙΦΕΡΕΙΑ ΔΥΤΙΚΗΣ ΜΑΚΕΔΟΝΙΑΣ (MIS 6016584).
Tenders with no signal (misses): [ted:824743-2026](https://ted.europa.eu/en/notice/-/detail/824743-2026) 2026-11-27; [ted:825086-2026](https://ted.europa.eu/en/notice/-/detail/825086-2026) 2026-11-27; [ted:825608-2026](https://ted.europa.eu/en/notice/-/detail/825608-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Greece first register", "n_signals": 2680, "hit_rate": 0.334, "median_lead_days": 195, "baseline": null, "verdict": "PROVEN", "text": "KIMDIS cohort 2025-07-01..2026-05-31: 895 of 2,680 followed by a live national notice; TED only 412 of 7,089"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-27; plus lab/corpus_extra/w4ca-gr-mis.jsonl (38183 tenders). Thresholds: lab/bench.py, top of file.
