# EU cohesion-fund project registers (Kohesio and national lists of operations)

Researcher: kohesio-eu. Written 2026-11-28. Every number below was measured today unless marked "not checked".

## Verdict

PARTIAL, leaning PROVEN in two countries. Slovakia: ITMS21+ grant approval, exact shared code, 203 projects, median 211 days to the first TED tender. Greece: Diavgeia "inclusion decision" (Ένταξη της Πράξης) naming the MIS code, 5 exact pairs, median 45 days, hospital equipment cases at 29, 93 and 99 days. Kohesio itself is DEAD as a join key for 2021-2027 tenders (0 of 1,733 identifiers found).

## Rule

Slovakia: when a grant application in ITMS21+ (api.itms21.sk) turns to approved ("schvalena": true, "datumSchvalenia" set) and the applicant is a hospital, university, Academy of Sciences institute or other public body, expect a competitive tender quoting the same project code (eForms BT-5010 "EU funds identifier", or in the UVO notice text) in 2 to 11 months: median 211 days, middle half 153 to 324 days (n=203 projects). The tender comes from the applicant itself. Contact: the applicant named in ITMS21+ (field "ziadatel") and its procurement office; the project's budget lines ("polozkyRozpoctu") in the same record name what will be bought.

## Sources

- **ITMS21+ open data API (Slovakia, 2021-2027).** `https://api.itms21.sk/public/v1/zonfp/NFP<code>` (one application), `https://api.itms21.sk/public/v1/zonfp?limit=500&offset=N` (list, 9,468 applications). Manual: https://eurofondy.gov.sk/wp-content/uploads/2025/06/Final_ManualOpenDataAPI_ITMS21.docx . No key. Fields used: `kod` (NFP + 10-char project code, the shape `999999A999` in TED), `datumPredlozenia` (submitted), `datumSchvalenia` (approved), `createdAt` (record created in the open-data system), `ziadatel` (applicant), `sumaSchvalenaCelkova`, `polozkyRozpoctu` (budget lines).
  - How the date is known: `datumSchvalenia` is the managing authority's approval date carried in the public record. We have not proved the API served the record on that day (no archive snapshot). Supporting evidence: `createdAt` (open-data record creation) was before the TED date for 751 of 771 pairs, and before the approval date in most cases, so the application was in the public system before approval. Treat approval date as "public by", with that caveat.
- **TED** search API, contract notices (cn-standard, cn-social, cn-desg) with BT-5010 filled, buyer country SVK, since 2024-01-01: 2,558 notices. Cached at `/bulk2/runs/prompthack-viran/work/kohesio-eu/ted/SVK.jsonl`.
- **Viran's dataset** `/bulk2/runs/prompthack-viran/hf/notices.parquet`, country SK, notice_type competition: 209 procedures; 47 quote an ITMS21+ code in raw/ted_fields, including national below-threshold UVO notices (`uvo:SK:...`).
- **Kohesio** (https://kohesio.ec.europa.eu, API `/api/projects`, SPARQL https://query.linkedopendata.eu/bigdata/namespace/wdq/sparql). Blocks datacenter IPs (HTTP 403); reached through a home-IP proxy. The national operation code is property **P375514** (e.g. Q3105436 has `311071X430`, an ITMS2014+ code); P20 = start date, P33 = end date, P474 = budget, P841 = beneficiary. No publication date in Kohesio.

## Measured numbers

- TED Slovakia, contract notices with BT-5010 since 2024: 2,558; with an ITMS21+ code: 757 notices, 213 distinct projects; 771 of 796 notice-code pairs found in ITMS21+.
- Lead from approval to tender, per notice: median 280 days (n=735 notices); 34 notices (4.6%) were published before approval.
- **Lead from approval to the first TED tender, per project: median 211 days, p25 153, p75 324 (n=203). 15 within 90 days, 71 within 180 days, 11 tendered before approval.**
- Lead from submission to tender: median 442 days per pair (all positive).
- Viran's dataset: 45 code-procedure pairs (44 procedures, 47 with a code), median 313 days from approval, 1 before approval. 22% of Slovak competition procedures in the dataset carry a code (47/209).
- Medical, lab and instrument subset (CPV 33*, 38*, or hospital/university/academy buyer): 128 notices.
- Kohesio join: 0 hits for 1,733 distinct identifier tokens looked up, taken from TED contract notices of GRC, SVK, BGR, HRV, LTU and part of HUN (2024 onward; the second run stopped after 900 of its 1,518 tokens). Direct probes for 401101B413, 02-022-P-0007, TOP_PLUSZ-1.1.3-21-VS1-2022-00004 and a 2014-20 Bulgarian code also returned nothing, and no P375514 value starts with "4011". Kohesio carries 2014-2020 codes (e.g. ITMS2014+ 311071X430) but not the 2021-2027 codes that current tenders quote. Dead as a join key today.
- Conversion rate (of N approved projects, how many tendered on TED): ITMS21+ list (9,468 applications, 5,379 approved). Share of approved applications whose code later appears in a TED contract notice or Viran's dataset: submitted 2024: 95/1,812 (5%), EUR 1m+: 41/401 (10%). Submitted 2025 H1: 78/1,406 (6%), EUR 1m+: 48/463 (10%); **health/research applicants EUR 1m+: 17/57 (30%)**. So most approved grants never show a coded tender: many fund staff, small purchases, or tenders that omit BT-5010. The register is a watchlist; filter to large grants of hospitals and universities for a usable hit rate.

## Cases

Signal = ITMS21+ approval date. Link type for all: exact shared identifier (the project code is in the tender's BT-5010 field or notice text).

| Signal date (approved) | Signal URL | Buyer and object | Tender date | Tender URL | Days | Link |
|---|---|---|---|---|---|---|
| 2026-07-16 | [ITMS21+ NFP401101C543](https://api.itms21.sk/public/v1/zonfp/NFP401101C543) | FN AGEL Košice-Šaca (hospital), Raman microscope | 2026-11-24 | [TED 814613-2026](https://ted.europa.eu/en/notice/-/detail/814613-2026) | 131 | exact shared identifier (BT-5010 / tender text) |
| 2025-07-16 | [ITMS21+ NFP401405B399](https://api.itms21.sk/public/v1/zonfp/NFP401405B399) | Mestská poliklinika Senica, digital X-ray | 2026-05-18 | [TED 334612-2026](https://ted.europa.eu/en/notice/-/detail/334612-2026) | 306 | exact shared identifier (BT-5010 / tender text) |
| 2025-08-20 | [ITMS21+ NFP401101C030](https://api.itms21.sk/public/v1/zonfp/NFP401101C030) | UPJŠ Košice, integrated lab equipment for gut-microbiome analysis | 2026-05-11 | [TED 321689-2026](https://ted.europa.eu/en/notice/-/detail/321689-2026) | 264 | exact shared identifier (BT-5010 / tender text) |
| 2025-05-26 | [ITMS21+ NFP401101B754](https://api.itms21.sk/public/v1/zonfp/NFP401101B754) | Comenius Univ., devices and trainers for the Martin medical-faculty simulation centre | 2026-08-18 | [TED 571486-2026](https://ted.europa.eu/en/notice/-/detail/571486-2026) | 449 | exact shared identifier (BT-5010 / tender text) |
| 2026-04-30 | [ITMS21+ NFP401103H278](https://api.itms21.sk/public/v1/zonfp/NFP401103H278) | Slovak Academy of Sciences, measuring instruments | 2026-07-09 | [TED 473013-2026](https://ted.europa.eu/en/notice/-/detail/473013-2026) | 70 | exact shared identifier (BT-5010 / tender text) |
| 2026-04-30 | [ITMS21+ NFP401103H278](https://api.itms21.sk/public/v1/zonfp/NFP401103H278) | Slovak Academy of Sciences, lab of natural and anthropogenic materials | 2026-08-12 | [TED 560022-2026](https://ted.europa.eu/en/notice/-/detail/560022-2026) | 104 | exact shared identifier (BT-5010 / tender text) |
| 2025-05-26 | [ITMS21+ NFP401101B343](https://api.itms21.sk/public/v1/zonfp/NFP401101B343) | Comenius Univ., scientific instruments | 2025-07-24 | [TED 485783-2025](https://ted.europa.eu/en/notice/-/detail/485783-2025) | 59 | exact shared identifier (BT-5010 / tender text) |
| 2025-10-02 | [ITMS21+ NFP404101C565](https://api.itms21.sk/public/v1/zonfp/NFP404101C565) | National Agricultural and Food Centre, lab instruments II | 2025-12-19 | [TED 846420-2025](https://ted.europa.eu/en/notice/-/detail/846420-2025) | 78 | exact shared identifier (BT-5010 / tender text) |
| 2025-03-11 | [ITMS21+ NFP401202B367](https://api.itms21.sk/public/v1/zonfp/NFP401202B367) | Slovak Water Management Enterprise, lab instruments | 2025-08-19 | [TED 539668-2025](https://ted.europa.eu/en/notice/-/detail/539668-2025) | 161 | exact shared identifier (BT-5010 / tender text) |
| 2025-08-20 | [ITMS21+ NFP401101C648](https://api.itms21.sk/public/v1/zonfp/NFP401101C648) | Comenius Univ., instruments for project INPORES | 2026-07-13 | [TED 482794-2026](https://ted.europa.eu/en/notice/-/detail/482794-2026) | 327 | exact shared identifier (BT-5010 / tender text) |
| 2025-08-15 | [ITMS21+ NFP401202D409](https://api.itms21.sk/public/v1/zonfp/NFP401202D409) | Slovak Hydrometeorological Inst., calibration laboratory | 2026-05-27 | [TED 363277-2026](https://ted.europa.eu/en/notice/-/detail/363277-2026) | 285 | exact shared identifier (BT-5010 / tender text) |
| 2025-01-10 | [ITMS21+ NFP401402A927](https://api.itms21.sk/public/v1/zonfp/NFP401402A927) | Banská Bystrica region, analyzers for the secondary health school | 2026-09-22 | [TED 652768-2026](https://ted.europa.eu/en/notice/-/detail/652768-2026) | 620 | exact shared identifier (BT-5010 / tender text) |
| 2025-05-26 | [ITMS21+ NFP401101B920](https://api.itms21.sk/public/v1/zonfp/NFP401101B920) | Trenčín Univ., nursing-skills simulation centre (repeat purchase) | 2026-08-31 | [UVO 1415970](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1415970) | 462 | exact shared identifier (BT-5010 / tender text) |
| 2024-12-05 | [ITMS21+ NFP401202B307](https://api.itms21.sk/public/v1/zonfp/NFP401202B307) | Slovak Hydrometeorological Inst., groundwater sampling instruments | 2026-06-24 | [UVO 1406541](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1406541) | 566 | exact shared identifier (BT-5010 / tender text) |

Full list: `/bulk2/runs/prompthack-viran/work/kohesio-eu/svk_pairs.json` (TED) and `hf_svk.json` (dataset).

## Greece: Diavgeia inclusion decisions (added at the end of the time box)

Source: Diavgeia open-data search API `https://diavgeia.gov.gr/luminapi/opendata/search/advanced?q=subject:"<MIS>"`. Every Greek public decision is valid only once posted on Diavgeia, so `publishTimestamp` is a legally defined public date. The managing authority's inclusion decision ("Ένταξη της Πράξης «...» με Κωδικό ΟΠΣ <MIS> στο Πρόγραμμα ...") names the project, the beneficiary and the MIS code that the tender later quotes in BT-5010.

Measured: 128 distinct MIS codes in 352 TED GRC contract notices with BT-5010 (2024 onward); 72 MIS have at least one Diavgeia decision with the code in the subject; 5 have an inclusion decision found this way (subject search only, so a low lower bound). All 5 inclusion decisions came before the tender: median 45 days (values 29, 38, 45, 93, 99).

Rule (Greece): when Diavgeia publishes an inclusion decision whose subject starts "Ένταξη της Πράξης «Προμήθεια ...»" for a hospital or university, expect that body's tender quoting the same MIS within about 1 to 4 months. Contact: the hospital named in the decision (its procurement office, "Γραφείο Προμηθειών"); the decision PDF lists the budget and sub-projects.

| Signal date (Diavgeia publish) | Signal URL | Buyer and object | Tender date | Tender URL | Days | Link |
|---|---|---|---|---|---|---|
| 2026-06-04 | [Diavgeia ΡΣΦΓ7Λ7-ΔΕ2](https://diavgeia.gov.gr/doc/ΡΣΦΓ7Λ7-ΔΕ2) (MIS 6056557) | Γενικό Νοσοκομείο Αθηνών «ΙΠΠΟΚΡΑΤΕΙΟ»: ρομήθεια ιατροτεχνολογικού εξοπλισμού για την κάλυψη αναγκών του Γενικού Νοσοκομείου Αθηνών «ΙΠΠΟΚΡΑΤΕΙΟ»» με  | 2026-07-03 | [TED 458235-2026](https://ted.europa.eu/en/notice/-/detail/458235-2026) | 29 | exact shared identifier (MIS in BT-5010 and in decision subject) |
| 2026-10-05 | [Diavgeia ΡΘΞΩ6-3ΕΕ](https://diavgeia.gov.gr/doc/ΡΘΞΩ6-3ΕΕ) (MIS 5230232) | Ανώτατη Στρατιωτική Διοίκηση Υποστήριξης Στρατού (ΑΣΔΥΣ) / Διεύθυνση Προμηθειών (ΔΠΜ): νεργειακή Αναβάθμιση και Εκσυγχρονισμός των Υποδομών των Στρατιωτικών Εργοστασίων / Επισκευαστικών Συγκροτημάτ | 2026-11-12 | [TED 786874-2026](https://ted.europa.eu/en/notice/-/detail/786874-2026) | 38 | exact shared identifier (MIS in BT-5010 and in decision subject) |
| 2026-09-21 | [Diavgeia 6ΧΛΒ7ΛΗ-9ΚΜ](https://diavgeia.gov.gr/doc/6ΧΛΒ7ΛΗ-9ΚΜ) (MIS 5230408) | ΠΕΡΙΦΕΡΕΙΑ ΣΤΕΡΕΑΣ ΕΛΛΑΔΑΣ (Π.Ε. ΒΟΙΩΤΙΑΣ): ΞΑΣΦΑΛΙΣΗ ΒΑΤΟΤΗΤΑΣ ΕΘΝΙΚΟΥ ΚΑΙ ΕΠΑΡΧΙΑΚΟΥ ΔΙΚΤΥΟΥ Π.Ε. ΒΟΙΩΤΙΑΣ ΑΠΟ ΧΙΟΝΟΠΤΩΣΕΙΣ ΚΑΙ ΛΟΙΠΑ ΚΑΙΡΙΚΑ ΦΑΙΝΟΜΕΝΑ  | 2026-11-05 | [TED 771111-2026](https://ted.europa.eu/en/notice/-/detail/771111-2026) | 45 | exact shared identifier (MIS in BT-5010 and in decision subject) |
| 2026-06-08 | [Diavgeia Ρ7Β57ΛΗ-ΡΛΝ](https://diavgeia.gov.gr/doc/Ρ7Β57ΛΗ-ΡΛΝ) (MIS 6049948) | Γ.Ν. - Κ.Υ. ΚΑΡΥΣΤΟΥ «ΔΙΟΚΛΕΙΟΝ»: ρομήθεια ιατροτεχνολογικού εξοπλισμού της νέας Μονάδας Τεχνητού Νεφρού και λοιπού εξοπλισμού ΠΦΥ, στο Γ.Ν. - Κ | 2026-09-09 | [TED 620140-2026](https://ted.europa.eu/en/notice/-/detail/620140-2026) | 93 | exact shared identifier (MIS in BT-5010 and in decision subject) |
| 2026-06-22 | [Diavgeia Ψ6ΓΨ7ΛΗ-4Ψ2](https://diavgeia.gov.gr/doc/Ψ6ΓΨ7ΛΗ-4Ψ2) (MIS 6049938) | ΓΕΝΙΚΟ ΝΟΣΟΚΟΜΕΙΟ ΛΑΜΙΑΣ: ρομήθεια Αξονικού Τομογράφου 128 τομών από το Γ.Ν. Λαμίας για την κάλυψη αναγκών της Πρωτοβάθμιας Φροντίδας Υγ | 2026-09-29 | [TED 668779-2026](https://ted.europa.eu/en/notice/-/detail/668779-2026) | 99 | exact shared identifier (MIS in BT-5010 and in decision subject) |

Greek open predictions: 21 inclusion (or acceptance-of-inclusion) decisions for hospital equipment published 2026-08-07 to 2026-11-20 whose MIS is not in our TED set (TED set only covers notices that fill BT-5010, so some may already be tendered: not checked). Expected window: publish date + 1 to 4 months. Short-lead, on target for medtech:

| Published | Diavgeia | MIS | Subject |
|---|---|---|---|
| 2026-11-20 | [9ΟΥΚ46906Η-Μ1Μ](https://diavgeia.gov.gr/doc/9ΟΥΚ46906Η-Μ1Μ) | 5231256 | Έγκριση-Αποδοχή της Ένταξης της Πράξης «Προμήθεια απινιδωτών και βηματοδοτών για τις ανάγκες του Πανεπιστημιακού Γενικού Νοσοκομείου Ιωαννίνων» με Κωδ |
| 2026-11-16 | [ΨΦΝ97Λ9-Π0Ζ](https://diavgeia.gov.gr/doc/ΨΦΝ97Λ9-Π0Ζ) | 5231256 | Ένταξη της Πράξης «Προμήθεια απινιδωτών και βηματοδοτών για τις ανάγκες του Πανεπιστημιακού Γενικού Νοσοκομείου Ιωαννίνων» με Κωδικό ΟΠΣ 5231256 στο « |
| 2026-11-03 | [ΡΒ4Α7ΛΗ-2ΕΑ](https://diavgeia.gov.gr/doc/ΡΒ4Α7ΛΗ-2ΕΑ) | 6057404 | Ένταξη της Πράξης «Προμήθεια ιατροτεχνολογικού εξοπλισμού για την κάλυψη αναγκών του ΓΝ Χαλκίδας - 2βάθμια ΦΥ» με Κωδικό ΟΠΣ 6057404 στο Πρόγραμμα «ΣΤ |
| 2026-11-03 | [Ψ8Γ17ΛΡ-0Ι8](https://diavgeia.gov.gr/doc/Ψ8Γ17ΛΡ-0Ι8) | 5230257 | Ένταξη της Πράξης «Προμήθεια Ιατροτεχνικού εξοπλισμού για τις επιχειρησιακές ανάγκες του Αχιλλοπούλειου Γενικού Νοσοκομείου Βόλου» με Κωδικό ΟΠΣ 52302 |
| 2026-10-27 | [95ΧΕΗ-0ΞΑ](https://diavgeia.gov.gr/doc/95ΧΕΗ-0ΞΑ) | 6061969 | Ένταξη της Πράξης «Προμήθεια Νοσοκομείου Πεδίου διττής χρήσης» με Κωδικό ΟΠΣ 6061969 στο Πρόγραμμα «Πολιτική Προστασία 2021-2027» |
| 2026-10-27 | [Ψ9Γ17ΛΡ-ΡΩΡ](https://diavgeia.gov.gr/doc/Ψ9Γ17ΛΡ-ΡΩΡ) | 5230423 | Ένταξη της Πράξης «Προμήθεια αγγειοχειρουργικών ειδών για τις ανάγκες της αγγειοχειρουργικής κλινικής του Πανεπιστημιακού Γενικού Νοσοκομείου Λάρισας» |
| 2026-09-30 | [Ρ2ΥΟ7Λ9-4Η1](https://diavgeia.gov.gr/doc/Ρ2ΥΟ7Λ9-4Η1) | 6050590 | Ένταξη της Πράξης «Προμήθεια ιατροτεχνολογικού εξοπλισμού ΓΝ-ΚΥ Φιλιατών» με Κωδικό ΟΠΣ 6050590 στο Πρόγραμμα «Ήπειρος 2021-2027» |
| 2026-09-30 | [9ΤΞΑ7ΛΗ-ΨΩ0](https://diavgeia.gov.gr/doc/9ΤΞΑ7ΛΗ-ΨΩ0) | 6038792 | Ένταξη της Πράξης «ΠΡΟΜΗΘΕΙΑ ΙΑΤΡΟΤΕΧΝΟΛΟΓΙΚΟΥ ΕΞΟΠΛΙΣΜΟΥ ΓΙΑ ΤΙΣ ΑΝΑΓΚΕΣ ΤΟΥ Γ. Ν. ΑΜΦΙΣΣΑΣ - 2βάθμιαΦΥ» με Κωδικό ΟΠΣ 6038792 στο Πρόγραμμα «ΣΤΕΡΕΑ  |
| 2026-09-23 | [ΨΕΤΚ465ΦΥΟ-7ΡΚ](https://diavgeia.gov.gr/doc/ΨΕΤΚ465ΦΥΟ-7ΡΚ) | 5230311 | Ένταξη της Πράξης «Προμήθεια και εγκατάσταση πρωτεύοντος και δευτερεύοντος ιατρικού εξοπλισμού, καθώς και ξενοδοχειακού, γραφειακού και λοιπού ιατροτε |
| 2026-09-23 | [9ΘΘΡ7ΛΡ-8ΝΝ](https://diavgeia.gov.gr/doc/9ΘΘΡ7ΛΡ-8ΝΝ) | 5230401 | Ένταξη της Πράξης «Προμήθεια ιατροτεχνικού εξοπλισμού για τις επιχειρησιακές ανάγκες της Στοματοχειρουργικής Κλινικής του Πανεπιστημιακού Γενικού Νοσο |
| 2026-09-14 | [Ψ28Υ4690ΒΒ-Δ69](https://diavgeia.gov.gr/doc/Ψ28Υ4690ΒΒ-Δ69) | 6038753 | Αποδοχή ένταξης της Πράξης «Προμήθεια Ιατροτεχνολογικού Εξοπλισμού στο ΓΝ Αρτας» με Κωδικό ΟΠΣ 6038753 στο Πρόγραμμα «Ήπειρος 2021-2027» και συγκρότησ |
| 2026-09-08 | [6ΧΕ17Λ7-ΝΣΟ](https://diavgeia.gov.gr/doc/6ΧΕ17Λ7-ΝΣΟ) | 6057259 | Ένταξη της Πράξης «ΠΡΟΜΗΘΕΙΑ ΙΑΤΡΟΤΕΧΝΟΛΟΓΙΚΟΥ ΕΞΟΠΛΙΣΜΟΥ ΤΟΥ ΑΡΕΤΑΙΕΙΟΥ ΝΟΣΟΚΟΜΕΙΟΥ» με Κωδικό ΟΠΣ 6057259 στο Πρόγραμμα «Αττική 2021-2027» |
| 2026-08-31 | [ΡΒΣΥ7Λ9-ΙΧΑ](https://diavgeia.gov.gr/doc/ΡΒΣΥ7Λ9-ΙΧΑ) | 6038753 | Ένταξη της Πράξης «Προμήθεια Ιατροτεχνολογικού Εξοπλισμού στο ΓΝ Αρτας» με Κωδικό ΟΠΣ 6038753 στο Πρόγραμμα «Ήπειρος 2021-2027» |
| 2026-08-28 | [9ΡΠ77ΛΩ-Η6Ξ](https://diavgeia.gov.gr/doc/9ΡΠ77ΛΩ-Η6Ξ) | 5229608 | Ένταξη της Πράξης «ΠΡΟΜΗΘΕΙΑ ΝΟΣΟΚΟΜΕΙΑΚΟΥ ΙΑΤΡΟΤΕΧΝΟΛΟΓΙΚΟΥ ΕΞΟΠΛΙΣΜΟΥ» με Κωδικό MIS 5229608 στο «ΠΠΑ Περιφέρειας Βορείου Αιγαίου 2026-2030» |
| 2026-08-24 | [Ψ2ΘΛ7ΛΒ-Θ4Μ](https://diavgeia.gov.gr/doc/Ψ2ΘΛ7ΛΒ-Θ4Μ) | 6053521 | Ένταξη της Πράξης «ΠΡΟΜΗΘΕΙΑ ΙΑΤΡΟΤΕΧΝΟΛΟΓΙΚΟΥ ΕΞΟΠΛΙΣΜΟΥ Α΄ ΒΑΘΜΙΑΣ ΚΑΙ Β΄ ΒΑΘΜΙΑΣ ΦΡΟΝΤΙΔΑΣ ΥΓΕΙΑΣ ΓΙΑ ΤΟ ΓΕΝΙΚΟ ΝΟΣΟΚΟΜΕΙΟ ΚΑΒΑΛΑΣ» με Κωδικό ΟΠΣ 6 |
| 2026-08-24 | [ΡΠΤ57ΛΡ-4ΩΑ](https://diavgeia.gov.gr/doc/ΡΠΤ57ΛΡ-4ΩΑ) | 5230039 | Ένταξη της Πράξης «Προμήθεια απεικονιστικού καρδιολογικού συστήματος CZT για τις ανάγκες του Εργαστηρίου Πυρηνικής Ιατρικής του Πανεπιστημιακού Γενικο |
| 2026-08-20 | [ΨΓΠ87ΛΩ-ΓΔΜ](https://diavgeia.gov.gr/doc/ΨΓΠ87ΛΩ-ΓΔΜ) | 5228862 | Ένταξη της Πράξης «Προμήθεια νοσοκομειακού ιατροτεχνολογικού εξοπλισμού, για τις ανάγκες του Γ.Ν.Μ. ‘Βοστάνειο» με Κωδικό MIS 5228862 στο «ΠΠΑ Περιφέρ |
| 2026-08-17 | [9Γ457ΛΒ-ΔΩΤ](https://diavgeia.gov.gr/doc/9Γ457ΛΒ-ΔΩΤ) | 6056829 | Ένταξη της Πράξης «ΠΡΟΜΗΘΕΙΑ ΙΑΤΡΟΤΕΧΝΟΛΟΓΙΚΟΥ, ΗΛΕΚΤΡΟΜΗΧΑΝΟΛΟΓΙΚΟΥ & ΞΕΝΟΔΟΧΕΙΑΚΟΥ ΕΞΟΠΛΙΣΜΟΥ ΓΕΝΙΚΟΥ ΝΟΣΟΚΟΜΕΙΟΥ ΔΙΔΥΜΟΤΕΙΧΟΥ» με Κωδικό ΟΠΣ 605682 |
| 2026-08-07 | [91ΠΞ7ΛΗ-90Π](https://diavgeia.gov.gr/doc/91ΠΞ7ΛΗ-90Π) | 6053994 | Ένταξη της Πράξης «Προμήθεια ιατροτεχνολογικού εξοπλισμού υγειονομικής περίθαλψης για την κάλυψη αναγκών του Γ.Ν. ΘΗΒΑΣ (ΠΦΥ)» με Κωδικό ΟΠΣ 6053994 σ |
| 2026-08-06 | [Ψ1Ρ67ΛΗ-ΨΛ8](https://diavgeia.gov.gr/doc/Ψ1Ρ67ΛΗ-ΨΛ8) | 6051697 | Ένταξη της Πράξης «Προμήθεια ιατροτεχνολογικού εξοπλισμού υγειονομικής περίθαλψης για την κάλυψη αναγκών του Γ.Ν. ΛΙΒΑΔΕΙΑΣ (ΠΦΥ)» με Κωδικό ΟΠΣ 60516 |
| 2026-08-05 | [ΨΗΖΔ7Λ7-ΘΒΚ](https://diavgeia.gov.gr/doc/ΨΗΖΔ7Λ7-ΘΒΚ) | 6050593 | Ένταξη της Πράξης «Προμήθεια ιατροτεχνολογικού εξοπλισμού του Κωνσταντοπούλειου Γ.Ν. Νέας Ιωνίας - Πατησίων» με Κωδικό ΟΠΣ 6050593 στο Πρόγραμμα «Αττι |

## Open predictions

Slovak hospitals, universities and Academy of Sciences institutes with an approved ITMS21+ grant of at least EUR 200,000, submitted since 2025-01-01, and no tender quoting the code yet (TED since 2024 and Viran's dataset). Window = approval + 153 to 324 days (middle half of past leads). Full list with budget lines: `/bulk2/runs/prompthack-viran/work/kohesio-eu/svk_predictions.json`.

**Open (window not yet over): 19.** Whether each turns into a tender is uncertain: for health/research applicants with grants of EUR 1m or more, 17 of 57 (30%) in the 2025 H1 cohort got a coded tender so far.

| Approved | Signal URL | Applicant | Project | EUR | Expected tender window |
|---|---|---|---|---|---|
| 2026-08-17 | [NFP401101H414](https://api.itms21.sk/public/v1/zonfp/NFP401101H414) | Univerzita Pavla Jozefa Šafárika v Košiciach | Centrá excelentnosti klinického výskumu (CoRE) | 17,523,019 | 2027-01-17 .. 2027-07-07 |
| 2026-11-17 | [NFP401103K161](https://api.itms21.sk/public/v1/zonfp/NFP401103K161) | Univerzita Pavla Jozefa Šafárika v Košiciach | Reach-to-Practice — národná klinická infraštruktúra pre kritické biomedicínske technológie platformy STEP | 9,998,676 | 2027-04-19 .. 2027-10-07 |
| 2026-07-15 | [NFP401101C371](https://api.itms21.sk/public/v1/zonfp/NFP401101C371) | Univerzita Komenského v Bratislave | „Cutting edge“  AI lekársky diagnostický prístroj na neinvazívnu a včasnú diagnostiku karcinómu pankreasu | 6,529,192 | 2026-12-15 .. 2027-06-04 |
| 2026-07-15 | [NFP401101C273](https://api.itms21.sk/public/v1/zonfp/NFP401101C273) | Univerzita sv. Cyrila a Metoda v Trnave vysoká škola | Multidisciplinárny výskum výskytu, toxicity a prediktívneho modelovania mikro- a nanoplastov v ľudskom organiz | 6,297,707 | 2026-12-15 .. 2027-06-04 |
| 2026-07-15 | [NFP401101C289](https://api.itms21.sk/public/v1/zonfp/NFP401101C289) | Univerzita Komenského v Bratislave | Inteligentné zdravotníctvo: Výskum a vývoj AI pre lepšiu starostlivosť | 6,153,259 | 2026-12-15 .. 2027-06-04 |
| 2026-07-15 | [NFP401101C372](https://api.itms21.sk/public/v1/zonfp/NFP401101C372) | Univerzita Komenského v Bratislave | Precízna fokálna liečba karcinómu prostaty s použitím poróznej ihly | 5,997,495 | 2026-12-15 .. 2027-06-04 |
| 2026-07-15 | [NFP401101C462](https://api.itms21.sk/public/v1/zonfp/NFP401101C462) | Trnavská univerzita v Trnave | Inovatívne použitie imunomodulačnej terapie na ovplyvnenie dysbiózy ženského reprodukčného traktu a dysfunkcii | 2,594,345 | 2026-12-15 .. 2027-06-04 |
| 2026-09-16 | [NFP404101G909](https://api.itms21.sk/public/v1/zonfp/NFP404101G909) | Slovenská technická univerzita v Bratislave | GreenTechInnovation-Hub – Junior Group Stage | 1,590,396 | 2027-02-16 .. 2027-08-06 |
| 2026-02-01 | [NFP401201D441](https://api.itms21.sk/public/v1/zonfp/NFP401201D441) | Nemocnica AGEL Bánovce s.r.o. | Zvýšenie energetickej efektívnosti Nemocnice AGEL Bánovce s.r.o. | 1,559,624 | 2026-07-04 .. 2026-12-22 |
| 2026-06-03 | [NFP401101F893](https://api.itms21.sk/public/v1/zonfp/NFP401101F893) | Univerzita Pavla Jozefa Šafárika v Košiciach | Úloha hyaluronanov v endometriu maternice: zloženie a interakcie v procese ženskej plodnosti a neplodnosti | 1,199,695 | 2026-11-03 .. 2027-04-23 |
| 2026-06-03 | [NFP401101D345](https://api.itms21.sk/public/v1/zonfp/NFP401101D345) | Slovenská technická univerzita v Bratislave | Pokročilé domáce monitorovanie spánku pre včasnú diagnostiku neurodegeneratívnych chorení | 999,840 | 2026-11-03 .. 2027-04-23 |
| 2026-06-03 | [NFP401101F618](https://api.itms21.sk/public/v1/zonfp/NFP401101F618) | Univerzita Pavla Jozefa Šafárika v Košiciach | Pokročilé zobrazovanie v skorej diagnostike nádorov esofágu | 998,015 | 2026-11-03 .. 2027-04-23 |
| 2026-06-03 | [NFP401101F614](https://api.itms21.sk/public/v1/zonfp/NFP401101F614) | Univerzita Pavla Jozefa Šafárika v Košiciach | Slovak GRIPonMASH | 983,607 | 2026-11-03 .. 2027-04-23 |
| 2026-06-03 | [NFP401101D384](https://api.itms21.sk/public/v1/zonfp/NFP401101D384) | Univerzita Pavla Jozefa Šafárika v Košiciach | Integrácia ultrarýchlej PCR detekcie a sekvenovania do systému prípravy na pandémiu v Európe | 955,646 | 2026-11-03 .. 2027-04-23 |
| 2026-06-01 | [NFP401801D039](https://api.itms21.sk/public/v1/zonfp/NFP401801D039) | Žilinská univerzita v Žiline | Ekologický prístup k stabilizácii nespevnených ciest a plôch na Slovensku | 767,139 | 2026-11-01 .. 2027-04-21 |
| 2026-06-03 | [NFP403601G158](https://api.itms21.sk/public/v1/zonfp/NFP403601G158) | Mendelova univerzita v Brně | Rozvoj digitálních kompetencí a technologického sebevědomí nové generace v česko-slovenském pohraničí | 464,068 | 2026-11-03 .. 2027-04-23 |
| 2026-06-03 | [NFP403601G393](https://api.itms21.sk/public/v1/zonfp/NFP403601G393) | Masarykova univerzita | REVITAL | 354,885 | 2026-11-03 .. 2027-04-23 |
| 2026-02-02 | [NFP401201F194](https://api.itms21.sk/public/v1/zonfp/NFP401201F194) | Psychiatrická nemocnica Michalovce,n. o. | Podpora OZE v Psychiatrickej nemocnici Michalovce, n.o. | 349,497 | 2026-07-05 .. 2026-12-23 |
| 2026-06-03 | [NFP403601G190](https://api.itms21.sk/public/v1/zonfp/NFP403601G190) | Žilinská univerzita v Žiline | Informačné modelovanie ako nástroj efektívnej verejnej správy | 348,841 | 2026-11-03 .. 2027-04-23 |

**Overdue (window passed, no coded tender seen; either tendered without the code, below our sources, or late; not checked):** 13, e.g.

| Approved | Signal URL | Applicant | Project | EUR | Window |
|---|---|---|---|---|---|
| 2025-05-25 | [NFP401101C274](https://api.itms21.sk/public/v1/zonfp/NFP401101C274) | Katolícka univerzita v Ružomberku | Simulačné výučbové centrum Fakulty zdravotníctva Katolíckej univerzity v Ružomberku | 9,997,484 | 2025-10-25 .. 2026-04-14 |
| 2025-05-25 | [NFP401101C029](https://api.itms21.sk/public/v1/zonfp/NFP401101C029) | Univerzita Pavla Jozefa Šafárika v Košiciach | CSVM UPJŠ LF - Budovanie a rozvoj odborných zručností a kompetencií študentov lekárskych a zdravotníckych vied | 9,996,823 | 2025-10-25 .. 2026-04-14 |
| 2025-05-25 | [NFP401101C215](https://api.itms21.sk/public/v1/zonfp/NFP401101C215) | Prešovská univerzita v Prešove | Simulačné výučbové centrum Fakulty zdravotníckych odborov Prešovskej univerzity v Prešove | 9,968,603 | 2025-10-25 .. 2026-04-14 |
| 2025-06-04 | [NFP401101B990](https://api.itms21.sk/public/v1/zonfp/NFP401101B990) | Univerzita Komenského v Bratislave | Systémová verejná výskumná infraštruktúra - biobanka pre nádorové a zriedkavé ochorenia, II. fáza | 9,963,460 | 2025-11-04 .. 2026-04-24 |
| 2025-05-25 | [NFP401101B483](https://api.itms21.sk/public/v1/zonfp/NFP401101B483) | Univerzita sv. Cyrila a Metoda v Trnave vysoká škola | Simulačné výučbové centrum Fakulty zdravotníckych vied Univerzity sv. Cyrila a Metoda v Trnave | 5,151,139 | 2025-10-25 .. 2026-04-14 |
| 2025-10-20 | [NFP401405C920](https://api.itms21.sk/public/v1/zonfp/NFP401405C920) | Nemocnica AGEL Zlaté Moravce a.s. | Nemocnica AGEL Zlaté Moravce Poliklinika - RCIS | 3,150,420 | 2026-03-22 .. 2026-09-09 |
| 2025-07-15 | [NFP401405B589](https://api.itms21.sk/public/v1/zonfp/NFP401405B589) | Mestská poliklinika | RCIS Šurany | 3,150,420 | 2025-12-15 .. 2026-06-04 |
| 2025-07-16 | [NFP401405B395](https://api.itms21.sk/public/v1/zonfp/NFP401405B395) | Nemocnica AGEL Bánovce s.r.o. | Nemocnica AGEL Bánovce - RCIS | 3,150,420 | 2025-12-16 .. 2026-06-05 |
| 2025-10-20 | [NFP401405B389](https://api.itms21.sk/public/v1/zonfp/NFP401405B389) | Nemocnica AGEL Levoča a.s. | Nemocnica AGEL Levoča - RCIS | 3,150,420 | 2026-03-22 .. 2026-09-09 |
| 2025-10-20 | [NFP401405B867](https://api.itms21.sk/public/v1/zonfp/NFP401405B867) | Nemocnica s poliklinikou, n.o. Revúca | Regionálne centrum integrovanej starostlivosti Revúca | 3,138,941 | 2026-03-22 .. 2026-09-09 |

## Other countries

| Country | Identifier shape | Register URL | Has a date | Pairs found | Median lead |
|---|---|---|---|---|---|
| Slovakia 2021-27 | `999999A999` (NFP + code, e.g. 401101B413) | https://api.itms21.sk/public/v1/zonfp/NFP401101B413 | yes (submitted, approved) | 771 TED pairs / 203 projects; 45 dataset pairs | 211 d per project (first tender), 280 d per notice |
| Slovakia 2014-20 | `999999A999` (3xxxxx) | https://opendata.itms2014.sk (returned an infrastructure error page today) | yes (not checked) | not checked | not checked |
| EU-wide | national code in P375514 | Kohesio SPARQL (above) | start date only, no publication date | 0 of 1,733 tokens | n/a |
| Greece | `9999999` MIS (ΟΠΣ) | https://diavgeia.gov.gr/luminapi/opendata/search/advanced (inclusion decisions); not in Kohesio | yes (Diavgeia publishTimestamp) | 5 (lower bound) | 45 d |
| Bulgaria | `AA99AAAA999-9.999-9999` | UMIS https://2020.eufunds.bg (project search did not resolve codes from this box) | not checked | 0 | not checked |
| Croatia | `NPOO.C3.1.R1-I2.01-V1.0087` | not found in time (NPOO = recovery plan, not cohesion) | not checked | 0 | not checked |
| Hungary | `TOP_PLUSZ-1.1.3-21-VS1-2022-00004` | palyazat.gov.hu (not checked) | not checked | 0 | not checked |
| Lithuania | `99-999-A-9999` | esinvesticijos.lt (code not indexed by search) | not checked | 0 | not checked |

The method transfers wherever the managing authority runs an open register keyed on the code the beneficiary must quote: Czechia (MS2021+ open data, not checked), Poland (already measured, see measured.md), Italy (CUP, built).

## Limits

- Approval date is a register field, not a proven first-public date; no archive snapshot.
- 11 of 203 projects tendered before approval (applicants may tender at own risk), so the rule misses those.
- The applicant is not always the buyer of record when a central purchasing body runs the tender (not measured).
- Only tenders that quote the code are matched; tenders without BT-5010 are invisible, so "tenders with no signal" is not measured.
- Multiple TED notices per project (lots, re-launches) inflate per-notice counts; per-project numbers are the honest ones.
- Kohesio lags and is 403 from datacenter IPs.

## How to rerun

```
P=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/kohesio-eu
W=/bulk2/runs/prompthack-viran/work/kohesio-eu
PY="/bulk2/runs/prompthack-viran/venv/bin/python -I"
$PY $P/harvest_ted.py $W/ted GRC,SVK,BGR,LTU,HRV,HUN 20240101      # TED, cached, 2.2 s between pages
$PY $P/svk_join.py $W/ted/SVK.jsonl $W/itms $W/svk_pairs.json        # ITMS21+ join and lead stats
$PY $P/hf_svk.py $W/hf_svk.json                                       # codes in Viran's dataset
$PY $P/itms_list.py $W/itms_zonfp_list.json                           # all 9,468 applications
SOCKS=socks5h://127.0.0.1:1084 $PY $P/kohesio_join.py $W/ted $W/kcache $W/kohesio.json   # needs a non-datacenter IP
```
