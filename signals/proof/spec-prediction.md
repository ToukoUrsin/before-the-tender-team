# Predicting the tender's requirements and contact from the signal alone

Researcher: spec-prediction. Written 28 Nov 2026, 13:08 to 13:50 EET. Everything below was measured today unless marked "not checked". Builds on the proof files named per row; it does not re-prove the signal-to-tender links, it measures **how much of the eventual tender was readable from the signal**.

## Verdict

**PROVEN (partial coverage).** On 29 hand-checked device pairs, 77 of 82 concrete requirements the signal stated reappeared in the tender (94%); the device type was readable from the signal in 24 of 29. Large-n: Spain's grant amount predicts the tender value exactly (±2%) in 30% of 121 pairs and within 25% in 68%; Japan's draft-spec notices name the tender's contact unit in 92% (185/201) and hand out the whole draft specification a median 56 days before the call (227/227). Re-tenders repeat the buyer's previous text: 72% of consecutive same-buyer same-CPV procedures in Viran's documents share at least half their 5-word shingles. Italy's CUP amount is a poor budget predictor (median tender = 0.59 × CUP).

## Rule

1. **What you can read on day X, by signal type** (see playbook at the end). A signal that names a device line (investment plan, Czech commission opinion, Japanese 04/05 notice, Finnish RCF grant text, Italian CUP *when the CUP title names the device*) predicts device type, key figure (tesla, MHz, kV, biplane), quantity, site and year; a signal that names only a programme (DFG cluster, CUP for a research project, AEI 2024/2025 list) predicts buyer, department and budget but not the device.
2. **Budget rule.** Spain: tender estimate = AEI eligible cost / 1.21 (VAT). Finland wellbeing counties: tender cap = plan-line amount. Italy: use the CUP amount only as an upper bound (tender ≤ CUP in 77%).
3. **Contact rule.** Japan: contact the department named under 提出先 in the 04/05 notice (same unit runs the tender in 92%). Spain: the department in the AEI list (Servicio de Microscopía etc.). Italy: the ward named in the CUP title (S.C. …). Finland/Czech: the buyer's procurement unit or the hospital imaging centre named by site code; the person is not in the signal.
4. **Re-tender rule.** When a buyer's tender fails or is cancelled, the relaunch is mostly the same document (median containment 0.82 within a week, 0.71 within 2 months): read the old specification now.

## Sources

| Signal type | Where (exact) | Fields used for requirements | How the date is known |
|---|---|---|---|
| Finnish RCF infrastructure grant | research.fi funding pages, e.g. https://research.fi/en/results/funding/79803 | grant text (device, figures), amount, consortium | RCF decision date on the page (from nordic-research-infra.md) |
| Finnish wellbeing-county investment plan | board/council PDFs (Varha, Pirha, Pohde), URLs in table | line: device, site/room code, year, EUR | meeting date on the PDF (fi-device-investments.md) |
| Czech MoH device commission opinion | ppo.mzcr.cz PDFs | title: device, tesla, renewal/new capacity, quantity | upload date decoded from file id (installed-base-press.md). **PDF bodies not read today: ppo.mzcr.cz timed out from the box and from the home IP (socks 1084), so 4 of 6 opened through Wayback (web.archive.org/web/2026id_/<url>): they add the clinic, the building, the device being replaced and its year.** |
| Spain AEI EQC lists | https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf ; …Propuesta_Resolucion_provisional_EQC2024_vf.pdf ; …Resoluci%C3%B3n_definitiva_EQC_2025.pdf | code, centre, department, eligible cost (first amount column) | list publication (es-aei-equipment.md) |
| Japan 04 資料提供招請 / 05 意見招請 | JETRO government procurement DB, https://www.jetro.go.jp/gov_procurement/national/articles/… | 04: basic requirements (要求要件), quantity, planned delivery (導入予定時期), submission unit; 05: draft spec handed out (仕様書案の交付), briefing, submission unit | 公示日 on the page (official gazette date) |
| Italy CUP registry | OpenCUP, https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/<CUP> | CUP title (device, quantity, ward), cost | generation date + 8 days (measured.md) |
| Tenders | local TED copy /bulk2/runs/prompthack-viran/ted (title, description, lots, est_value, buyer_email, all_text); JETRO tender pages (入札公告: 納入期限, 問合せ先) | | TED publication date |
| Re-tender specs | Viran /bulk2/runs/prompthack-viran/hf/documents.parquet (5,550 procedures with text) and local TED descriptions 2023–2026 | | |

## Measured numbers

**A. Hand-checked pairs (29; table below).**
- Items the signal stated that reappeared in the tender: **77 of 82 (94%)**. Misses: Motol angiograph (opinion: children's cardiocentre cath lab; tender: EP room of the cardiology department, so possibly a different unit); sv. Anny biplane angiograph became biplane + single-plane; Lodi CUP did not name the CT and was 3.5× off; GSSI CUP budget 0.45×.
- Device type readable from the signal: **24/29**. Not readable: DFG cluster (1), AEI 2025 list (2), CUP for a research programme or a generic regional grant (2).
- Key performance figure (tesla, MHz, MV, biplane, cryoprobe) stated in the signal: 10/29; reappeared in all 10.
- Budget checkable against a published tender value: 7 pairs. Ratio tender/signal: Varha TG2 CT 1.00 (tender quotes the plan amount); CNIO cryo-TEM 1.00 (992,000 × 1.21 = 1,200,320 grant); Oulu NMR 1.10 (cap 964k vs grant 875k); UPV optoacoustic 1.15 (net of VAT); Sassari 1.18; GSSI 0.45; Lodi 3.46. Finnish county and Czech notices mostly publish no value, so plan budgets could not be scored there.
- Contact unit named in the signal: Japan 3/3 (procurement section), Czech opinions 4/4 opened (the clinic: Radiological Clinic FN HK, Motol Oncology Centre, Children's Cardiocentre, Clinic of Radiation Oncology MOÚ), Spain AEI 2024/25 department 1/1 checked (UPV "Servicio de Microscopía Electrónica" reappears in the tender), CUP ward 1 of 3 (Sassari); Finland RCF names a consortium and a person (not used), Finnish plans name a site/room code.

**B. Large-n, automatic.**

| Signal type | n pairs | What was measured | Result |
|---|---|---|---|
| Spain AEI grant → TED (single and multi-grant tenders) | 121 with both amounts | tender est. value / (eligible cost / 1.21) | median **1.00**; within 2%: **30%** (33 within 0.5%); within 10%: 41%; within 25%: 68%. Ratios 2–4 are tenders that bundle several grants. |
| Japan 05 draft-spec notice → tender | 227 | draft spec handed out; contact unit; quantity | draft spec public **227/227**, median **56 days** before the tender; briefing held 169/227; same contact unit **185/201 (92%)**; same quantity 161/165 (98%) |
| Japan 04 request for materials → tender | 64 | requirements, unit, quantity, delivery | basic requirements listed **62/64**; same contact unit 37/55 (67%; parser noise, e.g. JETRO footer read as unit); quantity 49/49; planned delivery stated 26, tender delivery within 3 months of it 12/22, never earlier 21/22; median 132 days |
| Italy CUP → TED | 2,397 rows (2,368 with value) | tender est. value / CUP cost; quantity; word recall | median **0.59**; within 25%: 24%; tender ≤ CUP 77%. Supplies: median 0.71, within 25% 33%. Medical/lab CPVs: median 0.19 (CUP covers a whole programme). CUP quantity "N. x" reappears 43/199. Median share of CUP title words found in the tender 0.44. |
| Poland EU-fund list row → TED (poland-ids.md proof table) | 180 rows found in the lists | list amount vs tender value; tender-title words in the list row | amounts on both sides only 9: median 0.10 (list amount is the whole project); tender-title words found in the list row median 0.21, ≥ half in 58/178 (33%). The list predicts buyer and timing, rarely the device. |
| Re-tender, Viran documents (same buyer, same first CPV, consecutive procedures) | 541 pairs (216 medical/lab) | 5-word-shingle containment of the specification text | median **0.72**; ≥0.5 in **72%**; medical/lab ≥0.5 in 155/216. By gap: <7 d 0.82 (n=126), 7–60 d 0.71 (276), ≥60 d 0.58 (139). Median gap 21 days: mostly relaunches after a failed or cancelled call. |
| Re-tender, TED notice text, ≥180 days apart | 5,489 pairs (1,149 capital equipment) | 3-word Jaccard of description + lot descriptions | median 0.11; ≥0.5 in 15.8% (capital equipment 12.6%); highest in Romania (27%) and Poland (18%). Notice summaries are short; the real specification is in the documents, which TED does not carry. |

## Cases

Signal → tender; R = requirements the signal stated; ✓ reappeared, ✗ changed, n/a = not published in the tender notice. Link types are those proven in the named proof file.

| # | Signal date | Signal URL | Stated in signal | Tender date | Tender URL | In tender | Score | Days | Link |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 2023-12-04 | https://research.fi/en/results/funding/79803 | 500 MHz NMR, broadband He-cooled cryoprobe, EUR 875k, Univ. Oulu | 2024-05-14 | https://ted.europa.eu/en/notice/-/detail/283072-2024 | 500 MHz ✓, 5 mm broadband He cryoprobe ✓, cap EUR 964k (1.10) ✓ | 4/4 | 162 | same buyer + object |
| R2 | 2022-12-13 | https://research.fi/en/results/funding/71145 | cryo-TEM, Oulu 3D single-particle facility | 2023-10-09 | https://ted.europa.eu/en/notice/-/detail/608911-2023 | cryo-TEM 100 kV FEG ✓ facility ✓ | 2/2 | 300 | same buyer + object |
| R3 | 2022-01-31 | https://research.fi/en/results/funding/69224 | 3 MV electrostatic accelerator, Accelerator Laboratory, EUR 1.32m | 2024-11-21 | https://ted.europa.eu/en/notice/-/detail/709420-2024 | 3 MV tandem ✓, Accelerator Lab target hall ✓, value n/a | 3/3 | 1025 | tender names funding |
| R4 | 2025-11-20 | https://research.fi/en/results/funding/86344 | X-ray microtomography, Tampere | 2026-07-07 | https://ted.europa.eu/en/notice/-/detail/467158-2026 | Micro-CT ✓ | 1/1 | 229 | same buyer + object |
| R5 | 2022-12-13 | https://research.fi/en/results/funding/71136 | flow cytometry unit, UH | 2023-09-29 | https://ted.europa.eu/en/notice/-/detail/589852-2023 | image-enabled cell sorter ✓ (class) | 1/1 | 290 | same buyer + object |
| V1 | 2022-12-27 | https://www.varha.fi/sites/default/files/2022-12/Investointisuunnitelma%202024-2027.pdf | CT K147, Loimaa, 2024, EUR 1.04m | 2024-04-17 | https://ted.europa.eu/en/notice/-/detail/228181-2024 | CT ✓ Loimaa ✓ 2024 ✓ value n/a | 3/3 | 477 | same buyer, object, site |
| V2 | 2022-12-27 | https://www.varha.fi/sites/default/files/2024-01/talousarvio_2023_ja_taloussuunnitelma_2023-2025.pdf | CT K942 (TG2), 2024, EUR 1.5m | 2024-04-18 | https://ted.europa.eu/en/notice/-/detail/230111-2024 | CT ✓ TG2 ✓ 2024 ✓ "määräraha 1 500 000 €" (1.00) ✓ | 4/4 | 478 | tender cites the plan |
| V3 | 2024-11-26 | https://varha-julkaisu.triplancloud.fi/ktwebscr/fileshow?doctype=3&docid=478661&version=3 | MRI 3T replacing K940 Skyra (room AD2), 2025, EUR 2.2m | 2025-08-11 | https://ted.europa.eu/en/notice/-/detail/523060-2025 | 3T ✓ AD2 room ✓ replacement ✓ 2025 ✓ device ✓ | 5/5 | 258 | same room code |
| V4 | 2024-04-29 | https://pirha.cloudnc.fi/download/noname/%7B70509f36-72b8-4f84-a047-f182dc3a7c17%7D/54331 | angiography, 2025, EUR 1.2m | 2025-01-28 | https://ted.europa.eu/en/notice/-/detail/58622-2025 | angio ✓ 2025 ✓ (single-plane ceiling 3D: not in signal) | 2/2 | 274 | same buyer + object |
| V5 | 2024-04-29 | same Pirha PDF | MRI 1.5T, 2025, EUR 2.0m | 2025-03-06 | https://ted.europa.eu/en/notice/-/detail/146582-2025 | 1.5T ✓ 2025 ✓ device ✓ | 3/3 | 311 | same buyer + object |
| V6 | 2024-11-11 | https://pirha.cloudnc.fi/download/noname/%7B2b144181-512b-4346-aba9-b54254394329%7D/58393 | linac "Säde5" replacement, 2025, EUR 3.9m | 2025-01-20 | https://ted.europa.eu/en/notice/-/detail/39768-2025 | linac ✓ Säde 5 ✓ replacement ✓ 2025 ✓ | 4/4 | 70 | names same unit |
| V7 | 2025-11-05 | https://pirha.cloudnc.fi/download/noname/%7B61ae82bb-d9e8-4496-9402-3ac0c6033be3%7D/68521 | two 3T MRI lines, 2026 | 2026-08-27 | https://ted.europa.eu/en/notice/-/detail/592906-2026 | 3T ✓ two units ✓ 2026 ✓ device ✓ | 4/4 | 295 | same buyer + object |
| V8 | 2025-12-15 | https://pohde.fi/wp-content/uploads/2025/12/Pohteen-investointisuunnitelma-2027-2030.pdf | soft-tissue surgical robot, 2026, EUR 3.28m | 2026-04-08 | https://ted.europa.eu/en/notice/-/detail/237340-2026 | robot ✓ 2026 ✓ value n/a | 2/2 | 114 | same buyer + object |
| C1 | 2026-05-21 | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-27-stanovisko-pk-krajska-nemocnice-t-bati-a-s-mr-1-5t-6a0f169b6b5a4.pdf | MR 1.5T renewal, Zlín | 2026-06-19 | https://ted.europa.eu/en/notice/-/detail/421822-2026 | 1.5T ✓ modernise the 2015 unit (new also accepted) ✓ MR ✓ | 3/3 | 29 | names same unit |
| C2 | 2025-04-28 | https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-23-stanovisko-pk-fakultni-nemocnice-hradec-kralove-mr-1-5t-680f162dad8fc.pdf | MR 1.5T: upgrade of the existing unit with acceleration methods, Radiological Clinic, building 15 | 2025-07-25 | https://ted.europa.eu/en/notice/-/detail/487886-2025 | MR ✓ 1.5T ✓ software upgrade ✓ Radiological Clinic ✓ | 4/4 | 88 | same buyer + object |
| C3 | 2025-07-02 | https://ppo.mzcr.cz/upload/files/jednani-11-cervna-2025-nove-kapacity-6-stanovisko-pk-fakultni-nemocnice-v-motole-2x-ct-6864e8608b3fd.pdf | 2× CT, new capacity, for Motol Oncology Centre (MOC), incl. interventional use | 2025-11-12 | https://ted.europa.eu/en/notice/-/detail/748392-2025 | CT ✓ "2 ks" ✓ new ✓ MOC ✓; CZK 99.3m | 4/4 | 133 | same buyer + object |
| C4 | 2025-04-28 | https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-31-stanovisko-pk-fakultni-nemocnice-v-motole-angiograficky-pristroj-680f16a5deab1.pdf | angiograph renewal: replaces Toshiba Infinix VF-i BP (2011), children's cardiocentre cath lab, 6th floor | 2026-02-16 | https://ted.europa.eu/en/notice/-/detail/107037-2026 | angio ✓ "Obnova" ✓ site ✗ (EP room, cardiology dept.); CZK 31.5m | 2/3 | 294 | same buyer + object |
| C5 | 2025-10-29 | https://ppo.mzcr.cz/upload/files/jednani-8-rijna-2025-obnovy-41-stanovisko-pk-fakultni-nemocnice-u-sv-anny-v-brne-angiograficky-dvourovinny-pristroj-6902146d25445.pdf | biplane angiograph renewal, 1 unit | 2026-10-12 | https://ted.europa.eu/en/notice/-/detail/703256-2026 | angio ✓ biplane ✓ quantity ✗ (plus a single-plane unit); CZK 95m | 2/3 | 348 | same buyer + object |
| C6 | 2023-03-22 | https://ppo.mzcr.cz/upload/files/jednani-22-2-2023-nove-kapacity-obnovy-stanovisko-masarykuv-onkologicky-ustav-linearni-urychlovac-lu-nova-kapacita-641abef610d23.pdf | one mono-energetic linac, new capacity, into the former RT-simulator bunker, Clinic of Radiation Oncology | 2024-04-18 | https://ted.europa.eu/en/notice/-/detail/230680-2024 | linac ✓ 1 unit ✓ (mono-energetic, bunker: in documents, not checked); CZK 120.5m | 2/2 | 393 | same buyer + object |
| E1 | 2021-10-25 | https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf | EQC2021-006797-P CNIO: small-animal 3T MRI, helium-free superconducting magnet, EUR 899,030 | 2024-01-26 | https://ted.europa.eu/en/notice/-/detail/54580-2024 | MRI ✓ 3T ✓ small animal ✓ (helium-free: in documents, not checked); prior information notice, no value | 3/3 | 823 | exact identifier |
| E2 | 2026-04-17 | https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf | EQC2025-009177-P CNIO, eligible cost EUR 1,200,320 (no device) | 2026-09-15 | https://ted.europa.eu/en/notice/-/detail/634093-2026 | value EUR 992,000 = 1,200,320/1.21 ✓ centre ✓; device (cryo-TEM) not predictable | 2/2 | 151 | exact identifier |
| E3 | 2026-04-17 | same list | EQC2025-009632-P UPV, Servicio de Microscopía Electrónica, EUR 508,252.90 | 2026-10-27 | https://ted.europa.eu/en/notice/-/detail/742554-2026 | department named in tender ✓ value 480,970 (1.15 net) ✓; device (optoacoustic tomograph) not predictable | 2/2 | 193 | exact identifier |
| I1 | 2024-06-11 | https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H84E24000080006 | 2 intraoperative 2D/3D imaging systems, S.C. Traumatologia e Ortopedia + Clinica Ortopedica, EUR 1,159,000 | 2026-10-08 | https://ted.europa.eu/en/notice/-/detail/693051-2026 | device ✓ n. 2 ✓ both wards ✓ value 1,370,500 (1.18) ✓ | 4/4 | 849 | exact identifier |
| I2 | 2026-07-10 | https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F14E26000190002 | "high-tech electromedical equipment", EUR 605,000 | 2026-10-20 | https://ted.europa.eu/en/notice/-/detail/725357-2026 | CT for the emergency department ✗ value 2,095,238 (3.46) ✗ | 0/2 | 102 | exact identifier |
| I3 | 2025-04-16 | https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D53C25000780001 | research programme, EUR 1,651,793 | 2026-09-16 | https://ted.europa.eu/en/notice/-/detail/636592-2026 | dilution cryostat (not named); value 750,840 (0.45) ✗ | 0/1 | 518 | exact identifier |
| J1 | 2026-01-05 | https://www.jetro.go.jp/gov_procurement/national/articles/377168/2026010500940001.html | 04: neurosurgery navigation set: optical + magnetic tracking, intra-op CT link, auto-registration, ultrasound with 2 micro-convex + 1 linear probe, workstation; delivery Nov 2026; Finance Dept. (財務部) | 2026-05-18 | https://www.jetro.go.jp/gov_procurement/national/articles/392030/2026051800230001.html | device ✓ 一式 ✓ delivery by 30 Nov 2026 ✓ 財務部経理課 ✓ (detailed spec in 入札説明書, not checked) | 4/4 | 133 | same buyer + item |
| J2 | 2026-07-27 | https://www.jetro.go.jp/gov_procurement/national/articles/399111/2026072700660001.html | 05: CT system, draft spec handed out until 27 Aug, briefing 6 Aug; Tokushima Univ. Hospital procurement section (経理調達課) | 2026-09-24 | https://www.jetro.go.jp/gov_procurement/national/articles/403156/2026092400410001.html | CT ✓ 一式 ✓ 経理調達課 ✓ | 3/3 | 59 | same buyer + item |
| J3 | 2026-05-07 | https://www.jetro.go.jp/gov_procurement/national/articles/390899/2026050700270001.html | 05: patient monitoring system, draft spec, briefing 14 May; Niigata Univ. Hospital administration section (管理運営課) | 2026-06-26 | https://www.jetro.go.jp/gov_procurement/national/articles/396834/2026062600440001.html | device ✓ 一式 ✓ same section ✓ | 3/3 | 50 | same buyer + item |
| G1 | 2025-05-22 | https://www.dfg.de/en/service/press/press-releases/2025/press-release-no-10 | EXC 3099 cluster (no device) | 2026-05-26 | https://ted.europa.eu/en/notice/-/detail/357198-2026 | confocal LSM for Univ. Hohenheim, Institute of Biology: device ✗ | 1/1 (host only) | 369 | exact identifier |

Re-tender examples (spec repeats, local TED, ≥ 2 years apart): Romania 3T MRI 639532-2023 (2023-10-20) → 67383-2026 (2026-01-29), Jaccard 1.00; Czech UPOL flow cytometer 693455-2023 (2023-11-15) → 827862-2025 (2025-12-12), 0.80; Poland XRF spectrometer 509232-2024 → 436593-2026, 0.84. Full lists: /bulk2/runs/prompthack-viran/work/spec-prediction/misc/spec_repeat.json and viran_spec_repeat.json.

## Open predictions (requirements and contact already readable)

- **Japan, 60 open medical 04/05 notices** with no tender yet (from us-japan-identifiers/out/jp_open.csv). Short-lead (05: tender median 56 days after the notice): whole-body X-ray CT system 1, national univ. (Niigata pref.), 05 of 2026-11-06, https://www.jetro.go.jp/gov_procurement/national/articles/407418/2026110600500001.html, tender expected ~Jan 2027; endoscopic surgery support system, NHO (Hyogo pref.), 05 of 2026-11-11, https://www.jetro.go.jp/gov_procurement/national/articles/407659/2026111100620001.html; heart-lung machine, NHO, 05 of 2026-11-24, https://www.jetro.go.jp/gov_procurement/national/articles/408821/2026112400840001.html; research multi-parameter haematology analyser, 05 of 2026-11-02. 04 (median 132 days, requirements listed): MRI system, national univ. (pref. 22), 2026-11-26, https://www.jetro.go.jp/gov_procurement/national/articles/409260/2026112600500001.html; high-precision radiotherapy system, 2026-11-26, https://www.jetro.go.jp/gov_procurement/national/articles/409259/2026112600490000.html; cardiovascular angiography + mobile C-arm, 2026-11-24; mammography unit, 2026-11-02; intra-op 3D imaging, NHO, 2026-10-26. Contact unit: the 提出先 in each notice (not opened one by one today).
- **Spain, 258 granted EQC2025 codes** with department and eligible cost (es-aei-equipment/open_predictions_2025.csv). Predicted tender value = cost / 1.21, e.g. EQC2025-009818-P UAB Servicio de Microscopía Electrónica EUR 1,999,880 → ~EUR 1.65m; EQC2025-009564-P CRG genomics EUR 1,826,707 → ~EUR 1.51m; EQC2025-009722-P Univ. Murcia microscopy service EUR 1,458,219 → ~EUR 1.21m. Device not named in the list; contact = the named service.
- **Italy CUP** (from measured.md): Novara 3T MRI replacement, EUR 2.695m (tender value predicted ≤ CUP; supplies median 0.71 → ~EUR 1.9m), Bolzano 1 biplane angiograph EUR 1.2m, Valtellina 3 mammographs EUR 588k: device, quantity and site readable now.

## Other countries

Draft-specification publication before the call (the strongest spec signal): Japan (意見招請, WTO GPA buyers); the same GPA mechanism exists in Korea and Taiwan (not checked). In Europe the nearest equivalent is the preliminary market consultation (Viran already sees these). Budget-exact grant lists: Spain (AEI), Poland (FENG/KPO lists with amounts, not scored today), Germany Förderkatalog amounts (de-fkz.md). Device-line plans with site codes: Finland (3 counties), Czech commission (national). Re-tender spec repeat works wherever documents are public (all 32 Viran countries).

## Limits

- Hand scoring of 29 pairs is by one researcher; "reappeared" was judged from the tender notice, not the full specification, except where the notice carries it.
- ppo.mzcr.cz timed out from the box and the home IP today; 4 of 6 opinions were read from Wayback copies, 2 (Zlín, sv. Anny) only by title.
- Japan unit matching is a regex over page text; 16 of 201 05 mismatches include parser errors (e.g. footer text). Spain budget: tenders that bundle several grants inflate the ratio. CUP word recall is a crude word overlap.
- Viran re-tender pairs are mostly short-gap relaunches (median 21 days); long-gap re-tenders on TED show low notice-text similarity because TED carries summaries, not the specification.
- Named persons in the sources are deliberately not used; contacts are units.

## How to rerun

```
P=/bulk2/runs/prompthack-viran/venv/bin/python; D=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/spec-prediction; W=/bulk2/runs/prompthack-viran/work/spec-prediction
$P -I $D/pull_tenders.py $D/tenders.txt $W/misc/tenders.json      # tender fields for the 29 hand pairs (local TED)
$P -I $D/cup_req.py $W/misc/cup_req.json                          # Italy CUP budget/quantity/word recall
$P -I $D/es_budget.py                                             # Spain grant amount vs tender value
# Japan: fetch every signal_url/tender_url of us-japan-identifiers/out/jp_pairs.csv into $W/jpall/ (curl, 4 parallel), then
$P -I $D/jp_parse.py $W/misc/jp_parse.json                        # unit, quantity, delivery, draft-spec
$P -I $D/viran_spec_repeat.py $W/misc/viran_spec_repeat.json      # re-tender spec repeat, Viran documents
$P -I $D/pl_budget.py $W/misc/pl_budget.json                      # Poland (needs pdftotext of poland-ids/reg/docs into $W/pl)
$P -I $D/spec_repeat.py $W/misc/spec_repeat.json; $P -I $D/misc_stats.py   # TED re-tender text, subsets
```

## Playbook: what the supplier knows on day X and what to do

| Signal type (country) | Lead to tender | Known on day X | Not known | Do |
|---|---|---|---|---|
| Draft-spec notice 05 (Japan) | median 56 d | full draft spec, quantity, briefing date, contact section (92%) | budget | Collect the draft spec, attend the briefing, file comments before the deadline (this is where specs are shaped) |
| Request for materials 04 (Japan) | median 132 d | basic requirements (97%), quantity, planned delivery (tender never earlier), contact section | budget, final spec | Submit product materials so the spec is written around your device |
| Investment-plan line (Finland counties) | median ~400 d | device, field strength, site/room, year, cap (Varha TG2 exact) | detailed spec | Visit the imaging centre at the named site; check the installed unit's age; budget = plan line |
| Device commission opinion (Czech) | 14–755 d (20 cases, installed-base-press.md) | device, tesla/biplane, renewal vs new capacity, quantity, the clinic, the unit being replaced and its year | value (until notice) | Contact the named clinic; offer upgrade vs replacement (3 of 6 became an upgrade or a mixed lot) |
| Research-infrastructure grant naming the device (Finland RCF, Spain 2021) | 87–1025 d | device class and key figure (500 MHz, 3 MV, 3T), consortium, grant amount (Oulu cap within 10%) | timing | Approach the facility named in the grant; demo early |
| Grant list with department and amount (Spain AEI 2024/25) | median 6–12 months | buyer, department, tender value (±2% in 30%, ±25% in 68%) | device | Call the named service, ask what they buy; price to cost/1.21 |
| CUP project code (Italy) | median 190 d (2024+) | buyer; device, quantity and ward only when the CUP title names them | budget (tender is 0.59× CUP median) | Read the CUP title; if it names a device, contact the ward; treat the amount as a ceiling |
| EU-fund project list (Poland KPO/FENX/FENG) | 29–420 d | buyer, project title (device in a third of rows), project total | tender value (median 0.10 of project) | Ask the hospital which purchases the project contains |
| Programme-only grant (DFG cluster, Italian research CUP) | ~1 year | host university, institute | device, budget | Watch the cluster's institutes; low spec value |
| Failed or cancelled tender (all countries) | median 21–32 d | the next specification (containment 0.82 within a week) | — | Read the failed call's documents now; fix the clause that excluded you; ask for clarification before relaunch |
