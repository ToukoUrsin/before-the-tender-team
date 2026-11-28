# Maintenance contract or direct award naming a device → replacement tender

Researcher: maintenance-end. Worked 28 Nov 2026, 12:42–13:20 EET. Data: TED (local mirror of TED bulk packages 2023-01 to 2026-11, plus TED search API pulls back to 2019). Every date below is the TED publication date (OJ S), taken from TED's own XML packages; checked today unless marked.

## Verdict
**PARTIAL.** The signal as briefed (a service contract that says "until replacement / end of life" with an end date, then a replacement tender) is **rare and weak on TED**. Tenders that name the model and install year of the device they replace are the part that works: they give a replacement age per device class, and a few publish a dated plan for replacing *other* units.

## Rule
1. **Clock rule, works.** If a hospital's TED notice (service contract, repair, VEAT or tender) names an MRI, CT, PET/SPECT, angiography unit or linac and its install year, expect a replacement tender at install year + about 16 years for MRI, about 14 for PET/SPECT and angiography, and 16 to 20 for CT and linacs (small samples, see below). Contact: the hospital's radiology or nuclear-medicine department head and the procurement unit named in the notice. For lab instruments, the core facility manager.
2. **Stated-plan rule, best leads.** If a device tender says other units "will be replaced in year X" (e.g. "vervangingsplanning", "kommer att ersättas 2027-2028", "an vervanging toe"), add a forecast for those units in year X with the same buyer.
3. **Original rule (maintenance with end-of-life wording, then a replacement tender): not supported.** Of 2,132 TED direct-award maintenance notices for medical or lab equipment (CPV 5042/5043/5041, procedure without prior call, 2019–2026), 217 name a device and 26 contain any replacement or end-of-life wording. Most of those 26 are repairs or parts, not "until replacement" statements.

## Sources
- TED notices. Signal and tender URLs: `https://ted.europa.eu/en/notice/-/detail/<pub_number>`. Public date = OJ S publication date in TED's XML (field `pub_date` in the mirror, `publication-date` in the API). Every pair below has both URLs on TED.
- Local mirror: `/bulk2/runs/prompthack-viran/ted/notices/*/*/*.parquet`, built from `https://ted.europa.eu/packages/monthly/YYYY-MM`. Fields used: `all_text` (every free-text field, including direct-award justifications), `cpvs`, `form_type`, `procedure_type`, `buyer_name`, `contract_end_dates`.
- TED search API: `classification-cpv IN (50421000 50420000 50433000 50410000 50411000 50412000 50413000) AND procedure-type IN (neg-wo-call) AND publication-date>=20190101` returned 2,132 notices. Notices before 2023 come back from the API without description text, so the full-text work uses 2023+ only.

## Measured numbers
- **Direct-award maintenance (TED API, 2019–2026):** 2,132 notices; 217 name a device class (top countries: ESP 80, DEU 29, POL 24, FRA 16, NLD 14, IRL 12); 26 contain replacement or end-of-life wording. Hand-read: about 3 actually say the device is near end of service.
- **Mirror direct awards and VEATs with device and end-of-life wording (2025-06 to 2026-11):** 133 notices. Most are the *replacement itself*, bought directly from the incumbent maker ("Ersatzbeschaffung" VEATs: neuronavigation, NMR consoles, LC-MS, angiography upgrades). So a direct award usually *is* the purchase. It does not come before one.
- **Pairing test (mirror, 2023-01 to 2026-11):** 2,777 maintenance or service notices naming a device class against 7,518 device supply tenders. Same buyer and same class, tender later: 929 signals had at least one such tender. Hand-checked, nearly all are the same procedure re-published, multi-device service frameworks, or unrelated devices. Strict test (the same model named in both the service notice and the replacement tender): **5 hits, none a true maintenance→replacement pair**. Reverse view: of 292 device tenders worded as a replacement, 34 had an earlier TED service notice from the same buyer and class (12%). The hand-checked true ones are listed below as *inferred*.
- **Replacement age (the mirror image).** 21 tenders state the build or install year of the device they replace. After hand-cleaning (dropped repairs, references, a MEG and a robot-instrument contract):

| Class | n | Median age at replacement tender | Cases (install year → tender) |
|---|---|---|---|
| MRI | 8 | **16 y** (12–25) | Halle 2011→2023 [678973-2023](https://ted.europa.eu/en/notice/-/detail/678973-2023); NÖ Wr. Neustadt 2010→2024 (upgrade) [175463-2024](https://ted.europa.eu/en/notice/-/detail/175463-2024); BG Frankfurt 2009→2025 [465723-2025](https://ted.europa.eu/en/notice/-/detail/465723-2025); kbo-Isar-Amper Ingenia 2013→2025 [555817-2025](https://ted.europa.eu/en/notice/-/detail/555817-2025); Münster Panorama HFO 2009→2025 [592362-2025](https://ted.europa.eu/en/notice/-/detail/592362-2025); Mittelbaden Magnetom Symphony 2000→2025 [857833-2025](https://ted.europa.eu/en/notice/-/detail/857833-2025); Heidelberg intra-op MRI 2009→2026 [78282-2026](https://ted.europa.eu/en/notice/-/detail/78282-2026); Saarbrücken Magnetom Espree 2009→2026 [786266-2026](https://ted.europa.eu/en/notice/-/detail/786266-2026) |
| PET/SPECT | 3 | **14 y** | Regensburg SPECT/CT 2009→2023 [788690-2023](https://ted.europa.eu/en/notice/-/detail/788690-2023); UMC Utrecht PET 2010→2025 [188262-2025](https://ted.europa.eu/en/notice/-/detail/188262-2025); MHH PET/CT and SPECT/CT 2011→2025 [787200-2025](https://ted.europa.eu/en/notice/-/detail/787200-2025) |
| Angiography | 3 | **14 y** (9–16) | Hufeland 2008→2024 [598411-2024](https://ted.europa.eu/en/notice/-/detail/598411-2024); Ludwigshafen 2015→2024 [16935-2024](https://ted.europa.eu/en/notice/-/detail/16935-2024); Siegen Artis zee 2011→2025, "End-of-Service 31.12.2025" [462015-2025](https://ted.europa.eu/en/notice/-/detail/462015-2025) |
| CT | 1 | 16 y | Essen Somatom Sensation Open 2008→2024 [330011-2024](https://ted.europa.eu/en/notice/-/detail/330011-2024) |
| Linac | 1 | 20 y | Sykehusinnkjøp (NO) Elekta Synergy 2004→2024 [325122-2024](https://ted.europa.eu/en/notice/-/detail/325122-2024) |
| Mammography | 1 | 11 y | Halle 2013→2024 [505954-2024](https://ted.europa.eu/en/notice/-/detail/505954-2024) |
| Mass spec | 1 | 18 y | Fraunhofer ICP-MS 2008→2026 [10-2026](https://ted.europa.eu/en/notice/-/detail/10-2026) |
| NMR console | 1 | 15 y | IPB Halle 400 MHz, magnet 2011, console replaced 2026 [333640-2026](https://ted.europa.eu/en/notice/-/detail/333640-2026) |
| SEM | 1 | 28 y | Univ. Eastern Finland LEO 1550, 1997→2025 [211848-2025](https://ted.europa.eu/en/notice/-/detail/211848-2025) |

Small samples. This dates the tender year, not the month. Germany dominates because German notices state "Baujahr".

## Cases
Link types: **same buyer and same object** = same buyer and device class, the later tender replaces that kind of device; **tender text names the signal** = the later notice cites the earlier fact.

| Signal date | Signal | Tender date | Tender | Days | Link type |
|---|---|---|---|---|---|
| 2025-07-29 | EFS Île-de-France, full-service maintenance of BD cytometers [495286-2025](https://ted.europa.eu/en/notice/-/detail/495286-2025) | 2026-09-25 | "Remplacement d'un cytomètre en flux spectral" [660817-2026](https://ted.europa.eu/en/notice/-/detail/660817-2026) | 423 | same buyer and same object, inferred (the replaced unit's make is not stated) |
| 2025-06-04 | Wielkopolskie Centrum Onkologii, service of GE and Siemens CT/MRI [359881-2025](https://ted.europa.eu/en/notice/-/detail/359881-2025) | 2025-09-09 | CT purchase "z demontażem i utylizacją istniejącego aparatu" [585897-2025](https://ted.europa.eu/en/notice/-/detail/585897-2025) | 97 | same buyer and same object, inferred |
| 2024-05-30 | UCK WUM Warsaw, service of imaging equipment (31 lots) [320523-2024](https://ted.europa.eu/en/notice/-/detail/320523-2024) | 2026-09-22 | "Wymiana rezonansu magnetycznego" [652520-2026](https://ted.europa.eu/en/notice/-/detail/652520-2026) | 845 | same buyer and same object, inferred |
| 2024-12-04 | Trinity College Dublin, Zeiss electron microscope service VEAT [739390-2024](https://ted.europa.eu/en/notice/-/detail/739390-2024) | 2025-06-06 | CMOS camera upgrade for the existing TEM [366869-2025](https://ted.europa.eu/en/notice/-/detail/366869-2025) | 184 | same buyer and same object; an upgrade, not a replacement |
| 2025-07-15 | Kreisklinikum Siegen VEAT: Artis zee biplane (Baujahr 2011) reaches End-of-Service 31.12.2025 [462015-2025](https://ted.europa.eu/en/notice/-/detail/462015-2025) | 2025-09-05 | award, upgrade or replacement to the same maker [579992-2025](https://ted.europa.eu/en/notice/-/detail/579992-2025) | 52 | tender text names the signal (same procedure, so a weak lead) |
| 2025-07-07 | Kardinal Schwarzenberg Klinikum (AT) VEAT: fluoroscopy unit "End of Service" [440847-2025](https://ted.europa.eu/en/notice/-/detail/440847-2025) | 2025-08-08 | award [521340-2025](https://ted.europa.eu/en/notice/-/detail/521340-2025) | 32 | same procedure |

Honest count: **0 hard pairs**, **4 inferred pairs**, 2 same-procedure leads. Below the 10-pair target.

## Open predictions
Stated by the buyer in a published TED tender (strongest):
1. **Radboud UMC (NL)**, tender [753717-2026](https://ted.europa.eu/en/notice/-/detail/753717-2026) (2026-10-30) publishes its MRI replacement plan: MR3 (3T) early 2027, MR1 and MR2 (1.5T) in 2030, MR4 (3T) in 2032. Short lead for MR3. Check whether the current framework already covers it.
2. **Västra Götalandsregionen (SE)**, PET/CT tender [660622-2026](https://ted.europa.eu/en/notice/-/detail/660622-2026) (2026-09-25): "2 st befintliga utrustningar på SU kommer att ersättas 2027-2028". Probably call-offs under this tender, so it predicts the delivery more than a new tender.
3. **AZ Turnhout, AZ Herentals, HHZ Mol (BE)**, SPECT-CT framework [857261-2025](https://ted.europa.eu/en/notice/-/detail/857261-2025) (2025-12-23): Turnhout's second SPECT-CT "aan vervanging toe" later; Herentals and Mol "overwegen" a new SPECT-CT. Window: not stated.

Maintenance contracts on a named big device that end in 2027–2028, with no device tender of that class yet from the buyer in the mirror: **33 rows** (`forward.json`), for example VFN Praha, Philips Brilliance iCT SP service to 2027-12-31 [793415-2025](https://ted.europa.eu/en/notice/-/detail/793415-2025); PHI Skopje, GE PETtrace 860 cyclotron service to 2027-03 [70144-2026](https://ted.europa.eu/en/notice/-/detail/70144-2026); Beskidzkie Centrum Onkologii, Flexitron brachytherapy s/n FT00742 service to 2028-07-31 [407713-2026](https://ted.europa.eu/en/notice/-/detail/407713-2026). These are a watchlist. On the evidence above, a service end alone is a poor predictor; it is useful only combined with the install year (clock rule).

## Other countries
- The same text exists in every TED country (EU/EEA, CH, NO, MK). The install year is stated most often in DE and AT ("Baujahr", "seit … in Betrieb"), then NL, PL ("wyprodukowano w roku") and the Nordics.
- Not checked: US SAM.gov sole-source justifications for service on named imaging systems (VA hospitals); Japan's government procurement 保守 (maintenance) notices; Singapore GeBIZ.
- Fleet-age registers that would feed the clock rule are catalogued in assets.md (IAEA DIRAC for radiotherapy machines, national imaging inventories). Not checked here.

## Limits
- The mirror holds 2023-01 to 2026-11 only. The API gives no text before 2023, so a 2019–2022 cohort was not possible.
- Buyer matching is by normalised name. Central purchasing bodies and hospital groups break it.
- The device-class regexes are loose ("scanner", "Artis", "PET"). All numbers in the cases tables were hand-read; the 929 automatic pairs are mostly noise.
- Many replacements are bought by direct award from the incumbent maker (VEAT), so the competitive tender never comes.
- Replacement ages are from 21 tenders, German-heavy.

## How to rerun
```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/maintenance-end
PY=/bulk2/runs/prompthack-viran/venv/bin/python
$PY -I tedq.py maint_negwo 'classification-cpv IN (50421000 50420000 50433000 50410000 50411000 50412000 50413000) AND procedure-type IN (neg-wo-call) AND publication-date>=20190101' 3000
$PY -I mirror_scan.py sig   # direct awards with device + end-of-life wording -> work/maintenance-end/mirror_sig.json
$PY -I mirror_scan.py rep   # device tenders with replacement wording -> mirror_rep.json
$PY -I join.py              # service notice -> same-buyer same-class tender pairs -> join.json
$PY -I stats.py             # rates, strict pairs -> strict.json
$PY -I show.py              # print replacement-worded pairs for hand-check
$PY -I age.py               # replacement age per class -> age.json
$PY -I fwd.py               # forward list, service ending 2027-2028 -> forward.json
```
Outputs: `/bulk2/runs/prompthack-viran/work/maintenance-end/`. The TED API cache is in `tedcache/`, rate-limited through `/tmp/ted_rate.lock`.
