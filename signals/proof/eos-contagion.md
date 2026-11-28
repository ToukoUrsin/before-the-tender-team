# End-of-service contagion (one hospital states "vendor ends service for model X on date D" -> other owners of X replace it)

Written 2026-11-28 13:08-13:50 EET on the local TED copy (/bulk2/runs/prompthack-viran/ted, every notice 2023-01 to 2026-11). Builds on [device-age-recalls.md](device-age-recalls.md); does not repeat its hand-traced cases.

## Verdict
DEAD as a contagion predictor: owners of a model with a public end-of-service (EOS) statement did NOT tender replacements more often than owners of other models of the same device class (12% vs 24% within 365 days, strict test). The EOS sentence is only useful for the buyer that writes it (its own replacement, already in that notice).

## Rule tested (explicit, no model)
1. Installed base: a buyer owns model X if any TED notice by that buyer names X (vendor/model dictionary, 107 model families; service, spare parts, upgrade, replacement, award notices).
2. Signal: the first TED notice whose text has an EOS phrase (22 patterns, 10 languages: "end of service/support/life", "EoL", "abgekündigt", "fin de support", "fuori produzione", "koniec wsparcia", "ukončení výroby", "tuki päättyy", ...) within 250 characters of the model name. Signal date = TED publication date. Every signal hand-checked (6 kept, 5 rejected as co-mentions).
3. Outcome: the owner (same normalised buyer name) publishes a supply notice (competition, direct-award prenotice or award) whose title matches the model's device class (MRI, CT, angiography, linac ... keyword lists in 10+ languages), excluding maintenance, consumables, catheters, accessories, works.
4. Baseline: owners of models in the same class with no EOS statement, same reference date. Strict version: ownership must be public before the signal date; owners that already bought in the 365 days before are dropped from both groups.

## Sources
- Local TED copy, built from TED bulk packages https://ted.europa.eu/packages/monthly/YYYY-MM; fields title, description, lot_titles, lot_descriptions, all_text, buyer_name, pub_date, kind, contract_nature. Notice URL: https://ted.europa.eu/en/notice/-/detail/<pub_number>. Date = TED publication date (official, OJ S issue).
- Vendor EOS pages: none with per-model dates (Siemens Healthineers end-of-support pages list no models; Philips none found), per device-age-recalls.md. Not re-checked today.

## Measured numbers
- 183,351 TED notices pre-filtered by literal model names; 15,547 name a model in the dictionary (after regex), 107 families, about 5,000 distinct buyers.
- EOS phrase within 250 chars of a model: 11 families; 6 true model statements after hand check:
  - Philips Allura Xper: [91700-2023](https://ted.europa.eu/en/notice/-/detail/91700-2023) 2023-02-13, Jessa Ziekenhuis (BE): "Allura Xper FD10, functioneel sinds 2007 ... end of service per 31/12/2023" (earlier than the OUH 2024 signal used in device-age-recalls.md).
  - Siemens Artis zee: [392156-2025](https://ted.europa.eu/en/notice/-/detail/392156-2025) 2025-06-18, Altenburg (DE), EOS 01.07.2025.
  - Philips Ingenia 3.0T: [392277-2026](https://ted.europa.eu/en/notice/-/detail/392277-2026) 2026-06-09, AOU Padova (IT), EOS end 2027.
  - Siemens Somatom Emotion: [266998-2023](https://ted.europa.eu/en/notice/-/detail/266998-2023) 2023-05-05, Odisee (BE), "End-of-life".
  - Varian Clinac iX: [17712-2024](https://ted.europa.eu/en/notice/-/detail/17712-2024) 2024-01-11, Szeged University (HU), "EoL: 2024.07.31".
  - Philips Brilliance iCT 256: [442608-2026](https://ted.europa.eu/en/notice/-/detail/442608-2026) 2026-06-29, Mainz (DE), EOL end 2024, EOS end 2027.
  - Rejected (co-mention, not the EOS model): Azurion, TrueBeam, VitalBeam (same Szeged sentence), Atellica (water purifier), Artis Q (Siegen text is Artis zee biplane).
- The test (owners, class-matched outcome):

| Version | Window | EOS-model owners: n, tendered | Control owners: n, tendered |
|---|---|---|---|
| Strict (ownership public before signal) | 180 d | 50, 3 (6%) | 93, 18 (19%) |
| Strict | 365 d | 50, 6 (12%) | 93, 22 (24%) |
| Strict | 540 d | 22, 6 (27%) | 52, 17 (33%) |
| Loose (ownership any date) | 365 d | 169, 31 (18%) | 478, 117 (24%) |

  Per family, loose, 365 d: Allura Xper 23/80 vs control 27/74; Artis zee 4/42 vs 7/55; Clinac 3/42 vs 14/81. No family shows a lift. 52 of 173 strict owners (30%) had already bought in the year before the signal: replacements run on each hospital's own clock, not on the first public EOS sentence.
- Ingenia and Brilliance signals are too recent (June 2026) for a 365-day window; 5 of 81 Ingenia owners published an MRI tender within 168 days (below, inferred).

## Cases (same buyer and same device class after the signal; link type "inferred" unless marked)
| Signal date | Signal | Tender date | Tender | Days | Link |
|---|---|---|---|---|---|
| 2025-06-18 | [392156-2025](https://ted.europa.eu/en/notice/-/detail/392156-2025) Artis zee EOS | 2025-06-25 | [409666-2025](https://ted.europa.eu/en/notice/-/detail/409666-2025) SCJU Târgu Mureș biplane angiograph (owned Artis zee, [572472-2024](https://ted.europa.eu/en/notice/-/detail/572472-2024)) | 7 | inferred (too fast to be caused by the signal) |
| 2025-06-18 | same | 2026-07-15 | [488042-2026](https://ted.europa.eu/en/notice/-/detail/488042-2026) Region Hovedstaden, biplane for Rigshospitalet (owner evidence [382994-2023](https://ted.europa.eu/en/notice/-/detail/382994-2023)) | 392 | inferred |
| 2025-06-18 | same | 2026-10-12 | [703256-2026](https://ted.europa.eu/en/notice/-/detail/703256-2026) FN u sv. Anny Brno, single and biplane angiographs (Artis zee service [87359-2025](https://ted.europa.eu/en/notice/-/detail/87359-2025); was an open prediction in device-age-recalls.md) | 481 | same buyer, same object |
| 2026-06-09 | [392277-2026](https://ted.europa.eu/en/notice/-/detail/392277-2026) Ingenia EOS | 2026-07-17 | [496510-2026](https://ted.europa.eu/en/notice/-/detail/496510-2026) Kielce, MRI purchase (Ingenia evidence [320483-2025](https://ted.europa.eu/en/notice/-/detail/320483-2025)) | 38 | inferred |
| 2026-06-09 | same | 2026-07-17 | [494912-2026](https://ted.europa.eu/en/notice/-/detail/494912-2026) H.U. Fuenlabrada, 3T MRI ([294868-2025](https://ted.europa.eu/en/notice/-/detail/294868-2025)) | 38 | inferred |
| 2026-06-09 | same | 2026-10-02 | [681238-2026](https://ted.europa.eu/en/notice/-/detail/681238-2026) Białystok Oncology Centre, 1.5T MRI ([7597-2023](https://ted.europa.eu/en/notice/-/detail/7597-2023)) | 115 | inferred |
| 2026-06-09 | same | 2026-11-24 | [815430-2026](https://ted.europa.eu/en/notice/-/detail/815430-2026) Region Syddanmark, MR upgrades Sygehus Lillebælt, direct award ([332423-2025](https://ted.europa.eu/en/notice/-/detail/332423-2025)) | 168 | inferred |
| 2026-06-09 | same | 2026-11-24 | [814304-2026](https://ted.europa.eu/en/notice/-/detail/814304-2026) Fraternidad Muprespa, MRI supply ([212380-2024](https://ted.europa.eu/en/notice/-/detail/212380-2024)) | 168 | inferred |
| 2024-01-11 | [17712-2024](https://ted.europa.eu/en/notice/-/detail/17712-2024) Clinac iX EoL 2024-07-31 | 2024-08-23 | [506190-2024](https://ted.europa.eu/en/notice/-/detail/506190-2024) Bielsko-Biała oncology, high-energy linac ([564215-2023](https://ted.europa.eu/en/notice/-/detail/564215-2023)) | 225 | inferred |
| 2024-01-11 | same | 2025-03-31 | [206286-2025](https://ted.europa.eu/en/notice/-/detail/206286-2025) SCJ Mureș radiotherapy equipment ([61172-2023](https://ted.europa.eu/en/notice/-/detail/61172-2023)) | 445 | inferred |
| 2023-02-13 | [91700-2023](https://ted.europa.eu/en/notice/-/detail/91700-2023) Allura Xper FD10 EOS 31/12/2023 | 2023-05-17 | [293227-2023](https://ted.europa.eu/en/notice/-/detail/293227-2023) Tarnów, angiography system ([6412-2023](https://ted.europa.eu/en/notice/-/detail/6412-2023)) | 93 | inferred |

These pairs exist, but the control group produced pairs at the same or higher rate, so they are not evidence of contagion.

## Open predictions
105 strict owners of the 6 models with no class-matched tender since the signal: [open_predictions.csv](eos-contagion/open_predictions.csv) (Ingenia 54, Artis zee 25, Brilliance 12, Clinac 10, Allura Xper 4). Because the test shows no lift, give them no extra confidence over any ageing-device list. Known noise: "allura" also matches "Gallura" (2 Sardinian non-hospital rows), buyer-name matching misses central purchasing bodies.

## Variant worth keeping (not a new signal, a requirement predictor)
The EOS notice itself is a tender for the writing hospital and states install year, model and EOS date (Padova Ingenia 2012 -> 2027 as a market consultation 2026-06-09; Mainz Brilliance EOL 2024 / EOS 2027). Those give bonus "what the next tender will require" facts (field strength, room, existing vendor), but Viran already reads those notices.

## Other countries
TED covers EU/EEA; the same EOS wording appears in BE, DE, IT, HU, CZ, DK notices. US SAM.gov/VA, Japan, SE Asia: not checked.

## Limits
- TED copy starts 2023-01, so ownership before the 2023 signals is thin (Allura strict n=10).
- Family-level model match (Allura Xper FD10 vs FD20 not split); the EOS applies to a variant, so some "owners" have a newer variant. This dilutes the treated group but the control is diluted the same way.
- Outcome matched by title keywords and normalised buyer name; misses replacements bought through regional purchasing bodies and tenders not on TED.

## How to rerun
```
P=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/eos-contagion; W=/bulk2/runs/prompthack-viran/work/eos-contagion; PY=/bulk2/runs/prompthack-viran/venv/bin/python
rg -j4 -i -F -f $W/rg/pats.txt --no-filename /bulk2/runs/prompthack-viran/ted/text/ > $W/rg/hits2.jsonl     # 40 s
for i in 0 1 2 3; do (cd $P && $PY -I extract.py $W/rg/hits2.jsonl $W/models.$i.jsonl $i 4) & done; wait   # ~10 min
cd $P && $PY -I stage1.py $W && $PY -I tenders.py $W/medtenders.parquet
EX='Roche cobas|Siemens Luminos|Philips Intera|Hitachi Aperto/Echelon|Siemens Somatom (other)|Siemens Magnetom (other)|Philips Azurion|Varian TrueBeam|Varian VitalBeam|Siemens Atellica|Siemens Artis Q'
$PY -I stage2.py $W "$EX"; $PY -I stage2.py $W "$EX" strict
```
