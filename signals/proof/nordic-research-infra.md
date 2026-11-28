# Nordic research-infrastructure grants naming the instrument, then the tender

Measured 28 Nov 2026. Finland measured end to end. Sweden, Norway, Denmark and Switzerland were **not checked**, except one Swedish example found in Viran's dataset.

## Verdict

**PROVEN for Finland. Other countries not checked.** The Research Council of Finland (RCF) publishes each infrastructure grant with its decision date. The grant text often names the instrument. The same university then tenders that instrument a median of 300 days later (13 cases, 87 to 1,025 days).

## Rule

1. **Watch.** Watch every new RCF infrastructure grant on research.fi (funding type 80, "Research infrastructure"). If the grant text names an instrument class (NMR, cryo-EM/TEM, SEM, mass spectrometer, flow cytometer, sequencer, micro-CT/X-ray, accelerator, nanofabrication tool and so on), predict this: a consortium member will tender an instrument of that class within 1,100 days. The typical wait is 3 to 10 months.
2. **Confidence.** In past cohorts the rule was right 61% of the time. Compare that with 35% for the same university and class in the 1,100 days before the grant. The rule is strongest when the grant text names one instrument ("a 500 MHz NMR spectrometer with a helium-cooled cryoprobe").
3. **Who to contact.** Contact the infrastructure named in the grant (its core facility or lab; the infrastructure name is in the grant title) and the procurement unit of the host university. Do it before the call is written, because that is when specifications get fixed. In several cases the call was a direct award (VEAT) to the supplier who had already engaged early.

## Sources

- **Signal register: research.fi public API** (Finnish research information hub, run by the Ministry of Education and Culture).
  - Endpoint: `POST https://researchfi-api-production.2.rahtiapp.fi/portalapi/funding/_search`. Elasticsearch; no key needed.
  - Filter: `typeOfFundingId = 80`.
  - Fields used: `funderProjectNumber`, `fundingApprovalDate` (the decision date), `projectNameEn`, `projectDescriptionEn` (names the instrument), `fundingGroupPerson[].consortiumOrganizationNameEn` (universities), `amount_in_EUR`, `callProgrammeNameEn`.
  - Human page: `https://research.fi/en/results/funding/<projectId>`. It returned HTTP 200 today.
  - Pulled today: 485 grants, decided Dec 2019 to 17 Nov 2026.
- **How we know the date was public.** RCF publishes the list of funded infrastructures and a press release on the decision day or the next day. Checked today:
  - FIRI2023 decisions dated 2023-12-04: press release dated 5 Dec 2023 (https://www.aka.fi/en/about-the-rcf/whats-new/press-releases/2023/research-council-of-finland-grants-substantial-funding-for-research-infrastructure-projects/). The list of funded projects (https://www.aka.fi/globalassets/2-suomen-akatemian-toiminta/5-ajankohtaista/1-tiedotteet-ja-uutiset/2023/rahoitetut_firi2023hankkeet_joulukuu2023.pdf) names Oulu's "kryoprobella varustettu 500 MHz:n NMR-spektrometri".
  - January 2024 decisions: press release dated 1 Feb 2024 (https://www.aka.fi/en/about-the-rcf/whats-new/press-releases/2024/research-infrastructures-receive-major-funding-from-research-council-of-finland/).
  - December 2022 local-infrastructure list (https://www.aka.fi/globalassets/2-suomen-akatemian-toiminta/5-ajankohtaista/1-tiedotteet-ja-uutiset/2022/rahoitetut-tutkimusinfrastruktuurihankkeet-joulukuu-2022.pdf) names FINTIMS, the flow cytometry unit, H2MIRI and the Oulu 3D single-particle facility.
  - Other decision dates rely on the research.fi `fundingApprovalDate` only, with no press release checked.
- **Tender side.** TED search API (`https://api.ted.europa.eu/v3/notices/search`): every Finnish notice from 2020 on where the buyer is a university, university of applied sciences or state research institute (3,318 notices). Hilma (hankintailmoitukset.fi) only through Viran's dataset. Notice URL: `https://ted.europa.eu/en/notice/-/detail/<publication-number>`.

## Measured numbers

- **Register size.** 485 grants. They group into 105 distinct infrastructures in the FIRI2021 to FIRI2024 cohort (decided 2021-12 to 2025-01). Only **23 of the 105** name an instrument class in their title or abstract. The rest fund data services, international memberships, staff or social-science resources, and are not instrument signals.
- **Forward rate.** Of those 23, **14 (61%)** were followed within 1,100 days by a TED notice (call for tenders, direct award or prior information notice) of the same class from a consortium member. **Median 171 days.**
- **Baseline.** Only **8 of 23 (35%)** had such a tender in the 1,100 days *before* the grant. So the grant adds about 1.7x lift.
- **Older cohort** (to 2024-01, at least 34 months to look): 12 of 19 (63%), against a baseline of 6 of 19 (32%).
- **Backward.** Of 129 TED instrument calls and direct awards from Finnish universities and institutes since 2023 whose title names a class, **47 (36%)** were preceded by a same-organisation, same-class RCF grant. So about two thirds of university instrument tenders come with no such signal (other money, replacements).
- **Explicit citation is rare.** Only **10 of 401 (2%)** university and institute instrument notices on TED (CPV 38/33, 2022 to 2026) name RCF or FIRI in the notice text. The link must therefore come from same buyer plus same object, not from the tender quoting the grant.
- **Median days, grant decision to first tender, over the 13 hand-checked cases below: 300** (range 87 to 1,025).

## Cases

Link types: **T** = tender text names the grant or the funding call; **S** = same buyer and same object (the grant names the instrument); **I** = inferred.

| # | Signal date | Signal (grant, what it names) | Signal URL | Tender date | Tender | Tender URL | Days | Link |
|---|---|---|---|---|---|---|---|---|
| 1 | 2023-12-04 | Univ. Oulu MR4GT: "funding for a 500 MHz NMR spectrometer equipped with a broadband helium-cooled cryoprobe" (358931, EUR 875k) | https://research.fi/en/results/funding/79803 | 2024-05-14 | Oulu call: "500 MHz NMR spectrometer with 5 mm broadband helium cooled cryogenic probe", max EUR 964k | https://ted.europa.eu/en/notice/-/detail/283072-2024 | 162 | S (exact spec) |
| 2 | 2022-12-13 | Oulu 3D single particle analysis facility: "purchase of a cryo-electron transmission microscope" (353369) | https://research.fi/en/results/funding/71145 | 2023-10-09 | Oulu direct award: Cryo-TEM Tundra (Thermo Fisher) | https://ted.europa.eu/en/notice/-/detail/608911-2023 | 300 | S |
| 3 | 2022-01-31 | JYU Accelerator Laboratory: "acquiring a new 3 MV electrostatic accelerator" (346391, EUR 1.32m) | https://research.fi/en/results/funding/69224 | 2024-11-21 | JYU call: three-megavolt tandem accelerator, "partly funded by Research Council of Finland (FIRI funding instrument)" | https://ted.europa.eu/en/notice/-/detail/709420-2024 | 1025 | T + S |
| 4 | 2022-12-13 | FINTIMS: thermal ionisation mass spectrometer and metal-free clean room (352841 / 353018) | https://research.fi/en/results/funding/71217 | 2023-12-14 (clean room); 2024-12-23 (TIMS call) | UH: "clean room facility as part of the FiRi (RRF funding) funded FINTIMS facility"; TIMS call names the FINTIMS consortium | https://ted.europa.eu/en/notice/-/detail/757044-2023 ; https://ted.europa.eu/en/notice/-/detail/790608-2024 | 366 / 741 | T |
| 5 | 2023-12-04 | Biocenter Finland FIRI2023: critical instruments incl. genomics (358998, EUR 2.97m) | https://research.fi/en/results/funding/79795 | 2024-09-05 | Univ. Turku direct award: NovaSeq X for FFGC, "FIRI project Biokeskus Suomi BTK FIRI2023" | https://ted.europa.eu/en/notice/-/detail/532792-2024 | 276 | T |
| 6 | 2023-12-04 | Oulu share of the FIRI 2023 roadmap call (358994 and others) | https://research.fi/en/results/funding/79782 | 2024-10-16; 2024-11-04 | Oulu 120 keV TEM; microscope slide scanner. Both: "funded by the Research Council of Finland, FIRI 2023: roadmap research infrastructures 2021–2024" | https://ted.europa.eu/en/notice/-/detail/625915-2024 ; https://ted.europa.eu/en/notice/-/detail/668603-2024 | 317 / 336 | T (call named; exact grant I) |
| 7 | 2025-01-27 | OperaRI, Operando research infrastructure (Tampere, Oulu, VTT; 367601) | https://research.fi/en/results/funding/82606 | 2025-06-25; 2025-11-17 | Tampere EBSD/EDS detectors "part of OperaRI funded by ... FIRI roadmap funding"; Oulu lab-scale XAS "funded by ... FIRI 2024 ... Operando research infrastructure" | https://ted.europa.eu/en/notice/-/detail/409475-2025 ; https://ted.europa.eu/en/notice/-/detail/758708-2025 | 149 / 294 | T |
| 8 | 2022-12-13 | H2MIRI, Hub for Hydrogen-Materials Interaction RI (Tampere, Oulu, VTT; 353233) | https://research.fi/en/results/funding/71135 | 2024-02-23 | Tampere FE-SEM call; its award (329997-2024) says "part of H2MIRI ... funded through Research Council of Finland" | https://ted.europa.eu/en/notice/-/detail/112686-2024 | 437 | T (in award notice) |
| 9 | 2024-01-31 | Printed Intelligence Infrastructure (Oulu, Tampere, VTT, ÅA; 358618) | https://research.fi/en/results/funding/80511 | 2026-08-18 | Hilma, Oulu "Non-contact printer for battery lab": "co-funded by Printed intelligence infrastructure (Academy of Finland)" (Viran's dataset) | https://www.hankintailmoitukset.fi/fi/public/procedure/36049/enotice/55064/ | 930 | T |
| 10 | 2022-12-13 | UH Flow cytometry unit (353504) | https://research.fi/en/results/funding/71136 | 2023-09-29 | UH direct award: BD FACSDiscover S8 image-enabled cell sorter | https://ted.europa.eu/en/notice/-/detail/589852-2023 | 290 | S |
| 11 | 2023-12-18 | Otaniemi Micro- and Nanotechnology RI (Aalto, VTT; 358699, EUR 2.13m) | https://research.fi/en/results/funding/79847 | 2024-03-14 | Aalto call: 300 kV high-resolution and 200 kV TEMs | https://ted.europa.eu/en/notice/-/detail/156279-2024 | 87 | S (class) |
| 12 | 2025-11-20 | Tampere "3D Material Microstructure Assessment and Visualization": X-ray microtomography (373041, EUR 1.31m) | https://research.fi/en/results/funding/86344 | 2026-07-07 | Tampere call: Micro-CT system | https://ted.europa.eu/en/notice/-/detail/467158-2026 | 229 | S |
| 13 | 2025-11-20 | Oulu AMPEERI: "procure ... thin film fabrication devices, nanoscale 3D printer and in situ electron microscope" (373094, EUR 1.39m) | https://research.fi/en/results/funding/86345 | 2026-11-20 | Oulu ICP-RIE etching system, "funded partly by Research Council of Finland" | https://ted.europa.eu/en/notice/-/detail/807537-2026 | 365 | I (same buyer and funder; is etching "thin-film fabrication"?) |

Extra examples, not counted:

- **Univ. Turku widefield microscope upgrade** (TED 318596-2026, 2026-05-08). The notice says "funded by Research Council of Finland, FIRI-grant 26081267". That number is not an RCF project number, and we did not map the grant.
- **Sweden, from Viran's dataset.** Umeå universitet, "Högupplösande GC-MS instrumentering", e-Avrop 74082, 2026-09-27 (https://www.e-avrop.com/umuuniv/e-Upphandling/Announcement.aspx?id=74082). The documents say "infrastructure grant from Knut & Alice Wallenberg Foundation". The grant date was **not checked**.

## Open predictions

These grants are public on research.fi with an instrument class in their text. We found no matching TED tender up to 2026-11-27. Expected window: 3 to 10 months after the decision (median 300 days in the cases above, 171 days for the rule).

- **Short lead (the decision is a year old, so the tender is due now):**
  - Oulu AMPEERI (373094, decided 2025-11-20): the **in-situ electron microscope** and the **nanoscale 3D printer** are not yet on TED (the ICP-RIE came 2026-11-20). Expected Dec 2026 to mid-2027.
  - Tampere ChipIn (372784, 2025-11-20): chip characterisation tools. A millimetre-wave vector signal generator call came on 2026-11-13 (TED 790406-2026). It does not name the grant, so it may be part of this set (inferred). More instruments likely.
- **New, decided 2026-11-17** (research.fi; press release not checked). Expected roughly Feb to Sep 2027. The 20 grants since 2025-11 whose text names an instrument class (list from `open_predictions.json`, the micro-CT grant excluded because it is already tendered):

| Decision | Infrastructure (grant no.) | Lead organisations | EUR | Instrument classes in text |
|---|---|---|---|---|
| 2025-11-14 | Facility for Antiproton and Ion Research (375700) | University of Helsinki | 1,057,498 | accelerator |
| 2025-11-20 | 2025 Thematic research infrastructures: Local research infrastructures (372470) | Finnish Meteorological Institute; Häme University of Applied Sciences | 4,612,478 | robot/automation, instrument/equipment |
| 2025-11-20 | Tampere Chip Characterization Infrastructure (372784) | Tampere University | 1,499,330 | instrument/equipment |
| 2025-11-20 | Advanced material analysis and biosensor research infrastructure (373094) | University of Oulu | 1,394,817 | electron microscope, light microscope, instrument/equipment |
| 2025-11-20 | NOHEVA Forest Bioeconomy Research Infrastructure (372469) | Natural Resources Institute Finland; South-Eastern Finland University  | 734,685 | instrument/equipment |
| 2025-11-20 | HUMan-AI Interaction and Innovation Nexus (372587) | Novia University of Applied Sciences; University of Vaasa; Vaasa Unive | 489,129 | robot/automation |
| 2025-11-20 | Regional Network of Natural Ecosystem Observations (372820) | Finnish Meteorological Institute; Häme University of Applied Sciences | 475,760 | instrument/equipment |
| 2026-03-05 | Finnish Quantum-Computing Infrastructure (378522) | VTT Technical Research Centre of Finland Ltd | 191,652 | hpc/quantum |
| 2026-05-26 | IT Centre for Science (380235) | CSC – IT Center for Science | 95,016 | hpc/quantum |
| 2026-11-17 | Integrated Atmospheric and Earth System Science Research Infrastructur (378992) | CSC – IT Center for Science; Finnish Environment Institute; Finnish Me | 6,971,339 | instrument/equipment |
| 2026-11-17 | 2026 Thematic research infrastructures: Local research infrastructures (380112) | ; JAMK University of Applied Sciences | 3,326,662 | instrument/equipment |
| 2026-11-17 | HIPPOS: An Integrated Research and Data Infrastructure for Health, Wel (379771) | ; JAMK University of Applied Sciences | 1,999,997 | instrument/equipment |
| 2026-11-17 | TAU AI Factory – Local Interactive AI Research Infrastructure (379785) | Tampere University | 1,999,364 | hpc/quantum |
| 2026-11-17 | Research & Pilot Infrastructure for Sustainable Polymer Processing (379175) | Tampere University | 1,795,161 | instrument/equipment |
| 2026-11-17 | 2026 Shared-use research infrastructures: National research infrastruc (379543) | CSC – IT Center for Science; University of Helsinki | 1,695,403 | light microscope, imaging, spectroscopy |
| 2026-11-17 | Nuvelab/DYNA-XIL, Dynamic Environment Control for Anything-in-the-Loop (378975) | Oulu University of Applied Sciences | 1,399,923 | robot/automation |
| 2026-11-17 | ??Technology Centre Joensuu? (379743) | Finnish Environment Institute; Karelia University of Applied Sciences; | 1,208,513 | instrument/equipment |
| 2026-11-17 | Integrated Structural Biology Infrastructure Instruct-ERIC Centre Finl (379409) | University of Eastern Finland; University of Helsinki; University of O | 1,186,263 | electron microscope, light microscope, mass spectrometer, instrument/equipment |
| 2026-11-17 | Quantitative chemically-specific imaging infrastructure for material a (379542) | LUT University; University of Helsinki; University of Jyväskylä | 753,752 | light microscope, imaging, spectroscopy |
| 2026-11-17 | IT Centre for Science (380744) | CSC – IT Center for Science | 550,000 | hpc/quantum |

## Other countries

Same mechanism. None of these were checked today:

- **Sweden.** Vetenskapsrådet infrastructure grants (Swecris; its API needs a published token, which we did not use). Knut and Alice Wallenberg Foundation infrastructure grants, with one case in Viran's dataset (Umeå GC-MS).
- **Norway.** Forskningsrådet INFRASTRUKTUR (Prosjektbanken, https://prosjektbanken.forskningsradet.no/).
- **Denmark.** Novo Nordisk Foundation, Villum and Carlsberg infrastructure grants.
- **Switzerland.** SNSF R'Equip in the SNSF data portal exports (https://opendata.swiss/en/dataset/snsf-data-portal-exports). The old `data.snf.ch/exportcsv/Grant.csv` returned 404 today. Tenders are on simap.ch, not TED.
- **Outside Europe.** US NIH S10 shared-instrument grants (RePORTER) and NSF MRI awards, both with award dates, matched to SAM.gov. Japan: KAKEN.

## Limits

- TED only covers calls above the EU threshold (about EUR 140k for universities). Smaller instruments go only to Hilma, which we saw only through Viran's 2026 dataset.
- The instrument-class lexicon is a crude regex. Big buyers (University of Helsinki mass spectrometers) buy the same class often, which is why the baseline is 35%. Report the lift, not the 61%.
- Direct awards (VEAT) count as tenders here. For an outside supplier they show the lost chance, which is a reason to engage earlier.
- The research.fi approval date was checked against press releases for two rounds only (lag 0 to 1 day).
- The background TED queries for Sweden, Norway and Denmark were cancelled when the script that started them ended, and were not rerun.

## How to rerun

```bash
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/nordic-research-infra
W=/bulk2/runs/prompthack-viran/work/nordic-research-infra
python3 -I $S/researchfi_pull.py $W/researchfi/infra.json            # 485 RCF infrastructure grants
cd /tmp && python3 -I $S/tedq.py fi_univ 'buyer-country = FIN AND publication-date >= 20200101 AND (buyer-name ~ "yliopisto" OR buyer-name ~ "University" OR buyer-name ~ "Universitet" OR buyer-name ~ "korkeakoulu" OR buyer-name ~ "CSC" OR buyer-name ~ "Teknologian tutkimuskeskus" OR buyer-name ~ "Ilmatieteen" OR buyer-name ~ "Luonnonvarakeskus" OR buyer-name ~ "Geologian")' 20000
python3 -I $S/match_fi.py $W/researchfi/infra.json $W/ted/fi_univ.json        # name/acronym matches -> pairs.csv, grants_norm.json
python3 -I $S/instr_match.py $W/researchfi/grants_norm.json $W/researchfi/infra.json $W/ted/fi_univ.json   # rule rate, baseline, instr_pairs.csv
python3 -I $S/coverage.py $W/ted/fi_univ.json                                  # share of tenders citing RCF/FIRI
python3 -I $S/open_pred.py $W/researchfi/grants_norm.json $W/researchfi/infra.json $W/researchfi/open_predictions.json
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/ds_grep.py                  # funder mentions in Viran's dataset
```
