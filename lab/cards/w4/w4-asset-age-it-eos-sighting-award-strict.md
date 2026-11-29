# PARTIAL: IT end of support: product version seen in a buyer's TED notice while its end date is already published (clock from the sighting, sighting-award-strict)

**Idea.** A buyer's notice shows it runs a product whose end-of-support day the vendor has already published. Expect an IT tender from that buyer that names the old product within two years of the sighting.
**Rule.** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices naming a product version + vendor lifecycle pages

**Verdict: PARTIAL.** fails: hit rate (7.2%, 95% interval 4.7% to 11% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.18 (95% interval 1.01 to 4.72) over a baseline of 3.6%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-05-22: before 9.8% (20 of 205), after 1.1% (1 of 88))

| | |
|---|---|
| Signals | 349 in the file, 293 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.2%: 21 of 293 (95% interval 4.7% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.6% (organisation level; after the signal: 8.1%; n=235) |
| Baseline 2: matched organisations without the signal | 0.6% (1032 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 2.18 (95% interval 1.01 to 4.72) |
| Lift over matched organisations | 9.35 (95% interval 2.42 to 36.06) |
| Lead time (signal to tender) | median 248.0 days; middle half 108.0 to 441.0; 90% at least 30 days ahead (n=21) |
| Real tenders in scope | 12810; caught 26 (0.2%); missed 12784 |
| Of those in Viran's dataset | 130 in scope, 0 caught |

## What to tune: how long we wait after the sighting
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 328 | 4.0% (13) | 0.1% (15 of 12810) | 1.89 |
| balanced | 730 | 293 | 7.2% (21) | 0.2% (26 of 12810) | 2.18 |
| wide | 1095 | 245 | 11% (28) | 0.3% (34 of 12810) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 293 scoreable signals (need 30)
- FAIL **hit rate**: 7.2%, 95% interval 4.7% to 11% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.18 (95% interval 1.01 to 4.72) over a baseline of 3.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.35 (95% interval 2.42 to 36.06) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 248.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-22: before 9.8% (20 of 205), after 1.1% (1 of 88)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 349.

## Out of time
- cut 2023-05-22: before 9.8% (20 of 205), after 1.1% (1 of 88). Does not hold.

## Organisations
- 302 organisations in the signals, 302 found as buyers in the corpus (151 exact name, 0 by name inside name, 0 by key words, 151 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-05: Agenția Națională a Medicamentului și a Dispozitivelor Medicale din România, result notice 2546-2021 names Windows 10: "...e de data-limita de depunere a ofertelor. Imprimante multifuncționale de mare volum – 4 buc. | Sistem PC (UC, monitor, tastatură, mouse) – 142 buc. | Licențe Windows 10 P...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/2546-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2023-01-05.  
  **Happened** 2021-04-23, 108 days later: Agenția Națională a Medicamentului și a Dispozitivelor Medicale din România, „Furnizare echipamente informatice și licențe software”. [ted:200082-2021](https://ted.europa.eu/en/notice/-/detail/200082-2021)
- **Saw** 2021-01-29: Všeobecná zdravotní pojišťovna České republiky, result notice 44982-2021 names Windows 10: "...Rámcová dohoda na nákup počítačů a notebooků včetně souvisejícího příslušenství s podporou OS Windows 10 Předmětem veřejné zakázky bylo uzavření rámcové dohody na dobu 36...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/44982-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2023-01-29.  
  **Happened** 2021-03-30, 60 days later: Všeobecná zdravotní pojišťovna České republiky, Rámcová dohoda na nákup počítačů, notebooků a souvisejícího příslušenství. [ted:156653-2021](https://ted.europa.eu/en/notice/-/detail/156653-2021)
- **Saw** 2021-02-02: Magistrat der Stadt Wien – Magistratsabteilung 01, result notice 52136-2021 names Office 2019: "...s Auftrags ist die Lieferung (bzw. Lizenzübertragung) von 31 357 Stück gebrauchten Microsoft Office 2016 Professional Plus Volumenlizenzen oder neuen Microsoft Office 201...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/52136-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2023-02-02.  
  **Happened** 2022-08-03, 547 days later: Magistrat der Stadt Wien - Magistratsabteilung 01, MA 01 – AUS22E017 – Microsoft Lizenzen. [ted:423112-2022](https://ted.europa.eu/en/notice/-/detail/423112-2022)
- **Saw** 2021-04-30: Ministerul Fondurilor Europene, result notice 214775-2021 names Office 2019: "...i noi cerințe ale utilizatorilor, precum şi pentru a asigura securitatea sistemu Lot 1 – Sisteme Pc all-in-one (+ licente windows 10 pro 64 bits și microsoft office 2019 ...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/214775-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2023-04-30.  
  **Happened** 2022-07-15, 441 days later: Ministerul Investitiilor si Proiectelor Europene, Echipamente IT si software licentiat pentru desfasurarea activitatii in cadrul MIPE 2022. [ted:383117-2022](https://ted.europa.eu/en/notice/-/detail/383117-2022)
- **Saw** 2021-12-14: Landeshauptstadt Düsseldorf, Der Oberbürgermeister, Rechtsamt, result notice 83038-2021 names IBM/HCL Notes Domino (9.0.x / 10.0.x and Lotus-era): "...Wartungsverlängerung HCL Domino Lizenzen Wartungsverlängerung vorhandener HCL Domino Lizenzen der Firma HCL GmbH vom 1.1.2021 bis 30.12.2021 für die Umgebung der IT-Koope...". Vendor end of support 2024-06-01.. [source](https://ted.europa.eu/en/notice/-/detail/83038-2021)  
  **Predicted** If a buyer's award-type TED notice names a product version whose end-of-support day the vendor has published and not yet reached, expect from the same buyer an IT tender that names the old product within 730 days of that notice. Window closes 2023-12-14.  
  **Happened** 2022-08-19, 248 days later: Landeshauptstadt Düsseldorf, Der Oberbürgermeister, Rechtsamt, Wartungverlängerung HCL Notes Lizenzen. [ted:453596-2022](https://ted.europa.eu/en/notice/-/detail/453596-2022)

Signals with no tender (false alarms): 2021-01-04 Szegedi Tudományegyetem; 2022-03-22 Provincie Noord-Brabant; 2023-04-21 Bezirk Niederbayern.
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:825033-2026](https://ted.europa.eu/en/notice/-/detail/825033-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
