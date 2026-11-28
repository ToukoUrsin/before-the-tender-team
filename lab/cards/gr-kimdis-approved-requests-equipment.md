# DEAD: Greece: approved purchase requests for medical and lab equipment in the national register (KIMDIS)

**Idea.** A Greek public body must post its approved purchase request to the national register before it can tender; the tender notice then lists that request by number.
**Rule.** If a body posts an approved equipment request, expect a notice in the national register that lists that request number within 60 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** KIMDIS open data, requests (approved requests with a medical-equipment or laboratory CPV)

**Verdict: DEAD.** not ahead of the tender: 53% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 4473 in the file, 390 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 156 of 390 (95% interval 35% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 99%; n=169) |
| Baseline 2: matched organisations without the signal | 92% (460 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.01 (95% interval 0.98 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.09 (95% interval 1.06 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 890 of 1642 codes ever seen in a notice |
| Lead time (signal to tender) | median 5.0 days; middle half 2.0 to 18.0; 9.0% at least 30 days ahead (n=156) |
| Real tenders in scope | 58920; caught 295 (0.5%); missed 58625 |
| Of those in Viran's dataset | 78 in scope, 2 caught |

## What to tune: smallest request value (EUR, net) that counts
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 140000 | 191 | 47% (90) | 0.3% (174 of 58920) | 1.01 |
| balanced | 30000 | 390 | 40% (156) | 0.5% (295 of 58920) | 1.01 |
| wide | 0 | 4473 | 17% (767) | 1.6% (963 of 58920) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 390 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 35% to 45% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 890 of 1642 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.98 to 1.03) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 53% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 5.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-14: before 42% (117 of 279), after 35% (39 of 111)

## Leakage
- Signals with any linked tender: 1642. Tender on or before the signal (and none after): 864. Same procedure as the signal: 0. Share not ahead: 53%.
- Hits inside 7 days: 88 (56%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1642; already in a notice on or before the signal date: 890; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-05-14: before 42% (117 of 279), after 35% (39 of 111). Holds.

## Organisations
- 369 organisations in the signals, 369 found as buyers in the corpus (243 exact name, 0 by name inside name, 0 by key words, 126 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: ΓΕΝΙΚΟ ΝΟΣΟΚΟΜΕΙΟ «ΕΛΕΝΑ ΒΕΝΙΖΕΛΟΥ-ΑΛΕΞΑΝΔΡΑ» ΥΠΟΚΑΤΑΣΤΗΜΑ ΕΛΕΝΑ ΒΕΝΙΖΕΛΟΥ, Έγκριση διενέργειας ΔΑΗΔ_για την προμήθεια ενός (1) Υπερηχοτομογράφου για την Αίθουσας Τοκετών (26REQ018819171). [source](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request/attachment/26REQ018819171)  
  **Predicted** If a body posts an approved equipment request, expect a notice in the national register that lists that request number within 60 days. Window closes 2026-06-08.  
  **Happened** 2026-04-14, 5 days later: ΓΕΝΙΚΟ ΝΟΣΟΚΟΜΕΙΟ «ΕΛΕΝΑ ΒΕΝΙΖΕΛΟΥ-ΑΛΕΞΑΝΔΡΑ» ΥΠΟΚΑΤΑΣΤΗΜΑ ΕΛΕΝΑ ΒΕΝΙΖΕΛΟΥ, ΔΑΗΔ_6_2026_για την προμήθεια ενός (1) Υπερηχοτομογράφου για την κάλυψη των αναγκών της Αίθ. Τοκετών. [26PROC018824641](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018824641)
- **Saw** 2026-04-09: ΔΗΜΟΣ ΚΑΡΠΑΘΟΥ, Έγκριση  για τη βελτίωση υποδομών προσβασιμότητας κολυμβητικών ακτών Δήμου Καρπάθου για άτο (26REQ018818975). [source](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request/attachment/26REQ018818975)  
  **Predicted** If a body posts an approved equipment request, expect a notice in the national register that lists that request number within 60 days. Window closes 2026-06-08.  
  **Happened** 2026-05-08, 29 days later: ΔΗΜΟΣ ΚΑΡΠΑΘΟΥ, Προκήρυξη ηλ/κού ανοικτού διεθνούς διαγωνισμού Βελτίωση υποδομών για Ατ με κινητικά προβλήματα των κ. [26PROC018971892](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018971892)
- **Saw** 2026-04-15: ΕΛΛΗΝΙΚΗ ΑΡΧΗ ΓΕΩΛΟΓΙΚΩΝ ΚΑΙ ΜΕΤΑΛΛΕΥΤΙΚΩΝ ΕΡΕΥΝΩΝ, ΑΑΥ ΔΑΗΔ Νο. 3/2026 (Τμήμα 1) (26REQ018827480). [source](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request/attachment/26REQ018827480)  
  **Predicted** If a body posts an approved equipment request, expect a notice in the national register that lists that request number within 60 days. Window closes 2026-06-14.  
  **Happened** 2026-04-17, 2 days later: ΕΛΛΗΝΙΚΗ ΑΡΧΗ ΓΕΩΛΟΓΙΚΩΝ ΚΑΙ ΜΕΤΑΛΛΕΥΤΙΚΩΝ ΕΡΕΥΝΩΝ, Διαγωνισμός Νο. 3/2026. [26PROC018840970](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018840970)
- **Saw** 2026-04-17: ΔΗΜΟΣ ΚΑΜΕΝΩΝ ΒΟΥΡΛΩΝ, ΠΡΟΜΗΘΕΙΑ ΓΙΑ ΤΗΝ ΑΝΑΒΑΘΜΗΣΗ ΤΗΣ ΠΡΟΣΒΑΣΙΜΟΤΗΤΑΣ ΣΕ ΚΟΛΥΜΒΗΤΙΚΕΣ ΑΚΤΕΣ ΤΟΥ ΔΗΜΟΥ ΚΑΜΕΝΩΝ ΒΟΥΡΛΩΝ (26REQ018840851). [source](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request/attachment/26REQ018840851)  
  **Predicted** If a body posts an approved equipment request, expect a notice in the national register that lists that request number within 60 days. Window closes 2026-06-16.  
  **Happened** 2026-05-05, 18 days later: ΔΗΜΟΣ ΚΑΜΕΝΩΝ ΒΟΥΡΛΩΝ, ΠΡΟΜΗΘΕΙΑ ΓΙΑ ΤΗΝ ΑΝΑΒΑΘΜΗΣΗ ΤΗΣ ΠΡΟΣΒΑΣΙΜΟΤΗΤΑΣ ΣΕ ΚΟΛΥΜΒΗΤΙΚΕΣ ΑΚΤΕΣ ΤΟΥ ΔΗΜΟΥ ΚΑΜΕΝΩΝ ΒΟΥΡΛΩΝ. [26PROC018946607](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018946607)
- **Saw** 2026-04-22: ΓΕΩΠΟΝΙΚΟ ΠΑΝΕΠΙΣΤΗΜΙΟ ΑΘΗΝΩΝ, ΕΓΚΕΚΙΡΜΕΝΟ ΑΙΤΗΜΑ ΗΛΕΚΤΡΟΝΙΚΟΥ ΔΙΑΓΩΝΙΣΜΟΥ ΚΑΤΩ ΟΡΙΩΝ ΠΡΟΜΗΘΕΙΑΣ ΕΞΟΠΛΙΣΜΟΥ (26REQ018869571). [source](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request/attachment/26REQ018869571)  
  **Predicted** If a body posts an approved equipment request, expect a notice in the national register that lists that request number within 60 days. Window closes 2026-06-21.  
  **Happened** 2026-04-23, 1 days later: ΓΕΩΠΟΝΙΚΟ ΠΑΝΕΠΙΣΤΗΜΙΟ ΑΘΗΝΩΝ, ΗΛΕΚΤΡΟΝΙΚΟΣ ΑΝΟΙΚΤΟΣ ΔΙΑΓΩΝΙΣΜΟΣ ΚΑΤΩ ΟΡΙΩΝ ΠΡΟΜΗΘΕΙΑΣ ΕΞΟΠΛΙΣΜΟΥ . [26PROC018878933](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018878933)

Signals with no tender (false alarms): 2026-04-01 Γ. ΠΑΝΑΡΚΑΔΙΚΟ ΝΟΣ. ΤΡΙΠΟΛΗΣ «Η ΕΥΑΓΓΕΛΙΣΤΡΙΑ» (26REQ018756332); 2026-04-27 ΝΟΜ.ΓΕΝ. ΝΟΣΟΚΟΜΕΙΟ ΧΑΝΙΩΝ 'ΑΓΙΟΣ ΓΕΩΡΓΙΟΣ' (26REQ018895970); 2026-05-13 ΠΕΡ.ΓΕΝ. ΝΟΣΟΚΟΜΕΙΟ ΑΘΗΝΩΝ 'Γ. ΓΕΝΝΗΜΑΤΑΣ' (26REQ018999704).
Tenders with no signal (misses): [ted:596453-2026](https://ted.europa.eu/en/notice/-/detail/596453-2026) 2026-08-31; [ted:596633-2026](https://ted.europa.eu/en/notice/-/detail/596633-2026) 2026-08-31; [ted:596703-2026](https://ted.europa.eu/en/notice/-/detail/596703-2026) 2026-08-31.

## Earlier claim
- {"where": "signals/proof/greece-kimdis.md; signals_summary.csv row greece-kimdis", "n_signals": 341, "hit_rate": 0.63, "median_lead_days": 1, "baseline": null, "verdict": "PROVEN", "text": "approved equipment requests Apr to May 2026 of EUR 30k+: 216 of 341 (63%) got a notice, EUR 140k+ 114 of 163 (70%); median 1 day from approved request to notice (p75 6); the primary request comes a median 7 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2026-04-01 to 2026-08-31; plus lab/corpus_extra/gr-kimdis-notices-2026.jsonl (105403 tenders). Thresholds: lab/bench.py, top of file.
