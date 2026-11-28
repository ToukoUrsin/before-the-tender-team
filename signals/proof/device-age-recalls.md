# Device replacement clocks: age registers, radiation licences, recalls, screening decrees, vendor end-of-service

Written 2026-11-28 12:39-13:10 EET. All TED numbers below were fetched from the TED search API today. URL of any notice: https://ted.europa.eu/en/notice/-/detail/<number>

## Verdict
PARTIAL. Recalls, radiation-licence registers and screening decrees are dead or weak as tender predictors; **vendor end-of-service (EOS) propagation works**: one hospital's tender publicly states "model M is end-of-service on date D", and other owners of model M then tender replacements (Artis zee: 4 later tenders by other buyers within 8-432 days; Allura Xper: 2-3 within 73-219 days).

## Rule
1. Scan every new medical-equipment notice (CPV 331*) for EOS phrases in 10 languages ("end of service/support/life", "abgekündigt", "fin de support", "fuori produzione", ...) next to a model name. The first public notice that states EOS for model M is the signal (date = TED publication date).
2. Pull every earlier notice that names model M (service contracts, spare parts, tube replacements, award notices): those buyers own M. Predict a replacement tender by each owner from the signal date to EOS date + 12 months. Confidence goes up when the owner's own notice gives an install year 12+ years back or buys spare X-ray tubes.

Whom to contact: the owner's medical-technology / biomedical engineering unit (Medizintechnik, ingénierie biomédicale, medicoteknik, dział aparatury medycznej) and the clinical head of the unit named in the service contract (cardiology cath lab, interventional radiology). Organisations only here; no persons were profiled.

## Sources (exact, dated)
- TED search API, POST https://api.ted.europa.eu/v3/notices/search. Date = TED publication-date of the notice. Queries (expert syntax):
  - EOS: `(FT ~ "end of service" OR ... 22 phrases) AND classification-cpv=331* AND publication-date>=20210101` -> 1,230 notices; 379 contain a phrase in title/description; 59 after a strict filter (proof/device-age-recalls/eos_cases.json).
  - Model propagation: `FT ~ "Allura Xper" AND publication-date>=20220101` (141 notices); `(FT ~ "Brilliance iCT" OR FT ~ "artis zee" OR FT ~ "Artis zee") AND publication-date>=20220101` (195).
  - Recalls: `(FT ~ "field safety notice" OR "Rückruf" OR "takaisinveto" OR "återkallelse" OR "Sicherheitsmitteilung" OR "FSCA" OR "avviso di sicurezza" OR "terugroepactie" OR "recall of") AND classification-cpv=33* AND publication-date>=20190101` -> 26 notices, none a recall-driven replacement. `FT ~ "Respironics"` since 2021-06-01: 192 notices, all routine consumables/service naming the brand.
  - Finnish screening: `FT ~ "suolistosyöpä" OR "seulonta" ...` since 2019 -> 302 notices.
- Vendor EOS pages: Siemens Healthineers has public EOS landing pages per modality (https://www.siemens-healthineers.com/en-us/medical-imaging/end-of-support/advanced-therapies etc., checked today) but they list no models or dates; Philips: no public per-model EOS list found. So the tender text is the first dated public record of the EOS date.
- Finnish screening decree: STM press release 222/2021, 12 Aug 2021, in force 1.1.2022 (https://stm.fi/-/muutos-seulonta-asetukseen-syopaseulontoja-laajennetaan), colorectal screening 60-68 in 2022, widening to 56-74 by 2031.

## Measured numbers
- Allura Xper (signal: OUH PIN [485779-2024](https://ted.europa.eu/en/notice/-/detail/485779-2024), 2024-08-13, "two Philips Allura Xper FD20 ... end of service from 1 January 2025"): 18 public buyers name an Allura Xper in TED notices 2022-2026. 2 replaced it before the signal (misses: Region Midtjylland [80691-2024](https://ted.europa.eu/en/notice/-/detail/80691-2024) 2024-02-07, FD10 from 2010; Konstanz [242521-2024](https://ted.europa.eu/en/notice/-/detail/242521-2024) 2024-04-24, FD10 from 2011). 2 replaced after (Caritas Berlin 73 days, CHU Dinant Godinne 213 days) + 1 inferred (Tartu 219 days). 13 owners have no replacement tender on TED yet (open predictions).
- Artis zee (signal: Klinikum Altenburger Land VEAT [392156-2025](https://ted.europa.eu/en/notice/-/detail/392156-2025), 2025-06-18, "Artis zee dMPL ... zum 01.07.2025 auf End-of-service"): later replacement/upgrade tenders by other buyers: 4 named + 1 inferred, 8 to 432 days later, median 266 days. One earlier replacement without signal (St. Pölten [529429-2024](https://ted.europa.eu/en/notice/-/detail/529429-2024) 2024-09-04).
- EOS phrase notices: 59 strict hits since 2021 in CPV 331*, of which about 20 are imaging/lab replacements stating the vendor EOS date (table below). Typical stated install-to-EOS: 12-20 years (Ingenia 3T 2012->2027; Artis zee biplane 2011->2025; Allura 2005->2023, 2009->2024).
- Recalls: 0 of 26 recall-term notices and 0 of 192 Respironics notices are recall-triggered tenders. DEAD.
- Finnish screening: decree 12.8.2021; first colorectal-screening tenders on TED are Fimlab invitation/sampling kits [400463-2026](https://ted.europa.eu/en/notice/-/detail/400463-2026) (2026-06-11) and Keusote colonoscopy services [433101-2026](https://ted.europa.eu/en/notice/-/detail/433101-2026) (2026-06-25): 1,764 and 1,778 days later. Mammography screening tenders 2023-2025 (about 20) follow the 2023 wellbeing-area reform, not a decree. WEAK.

## Cases
Link types: T = tender text names the signal (EOS of that exact model); O = same object (model) at a different buyer after the signal was public; I = inferred.

| Signal date | Signal (TED) | Tender date | Tender (TED) | Days | Link |
|---|---|---|---|---|---|
| 2025-06-18 | [392156-2025](https://ted.europa.eu/en/notice/-/detail/392156-2025) Altenburg: Artis zee EOS 01.07.2025 | 2025-06-26 | [413160-2025](https://ted.europa.eu/en/notice/-/detail/413160-2025) Kaufbeuren: Artis Zee MP replacement (Ersatzbeschaffung) | 8 | O |
| 2025-06-18 | [392156-2025](https://ted.europa.eu/en/notice/-/detail/392156-2025) | 2025-07-15 | [462015-2025](https://ted.europa.eu/en/notice/-/detail/462015-2025) Siegen: Artis zee biplane (installed 2011, EOS 31.12.2025); award [579992-2025](https://ted.europa.eu/en/notice/-/detail/579992-2025) | 27 | O + T |
| 2025-06-18 | [392156-2025](https://ted.europa.eu/en/notice/-/detail/392156-2025) | 2026-03-11 | [167696-2026](https://ted.europa.eu/en/notice/-/detail/167696-2026) Päijät-Häme (FI): new angiography "korvaa nykyisen Siemens Artis Zee"; award [564133-2026](https://ted.europa.eu/en/notice/-/detail/564133-2026) | 266 | O |
| 2025-06-18 | [392156-2025](https://ted.europa.eu/en/notice/-/detail/392156-2025) | 2026-07-02 | [453071-2026](https://ted.europa.eu/en/notice/-/detail/453071-2026) Bottrop: Artis zee MP eco | 379 | I |
| 2025-06-18 | [392156-2025](https://ted.europa.eu/en/notice/-/detail/392156-2025) | 2026-08-24 | [582581-2026](https://ted.europa.eu/en/notice/-/detail/582581-2026) Unimedizin Mainz: artis.zee "end of life" and "end of service" | 432 | O + T |
| 2024-08-13 | [485779-2024](https://ted.europa.eu/en/notice/-/detail/485779-2024) OUH: Allura Xper FD20 EOS 1.1.2025 | 2024-10-25 | [649652-2024](https://ted.europa.eu/en/notice/-/detail/649652-2024) Caritas Berlin: Allura Xper (2009), service ending | 73 | O + T |
| 2024-08-13 | [485779-2024](https://ted.europa.eu/en/notice/-/detail/485779-2024) | 2025-03-14 | [167159-2025](https://ted.europa.eu/en/notice/-/detail/167159-2025) CHU Dinant Godinne: removal of Allura Xper FD20 (award; CN date not checked) | 213 | O |
| 2024-08-13 | [485779-2024](https://ted.europa.eu/en/notice/-/detail/485779-2024) | 2025-03-20 | [181708-2025](https://ted.europa.eu/en/notice/-/detail/181708-2025) Tartu: new angiograph, existing Allura Xper relocated | 219 | I |
| 2024-12 (EOL per text) | [442608-2026](https://ted.europa.eu/en/notice/-/detail/442608-2026) Mainz: Brilliance iCT 256 EOL end 2024, EOS end 2027 | 2026-06-29 | same notice (replacement CT) | n/a | T |
| 2027-12 (EOS per text) | [392277-2026](https://ted.europa.eu/en/notice/-/detail/392277-2026) AOU Padova: Ingenia 3.0T accepted 20/12/2012, EOS end 2027 | 2026-06-09 | same (prior market consultation) | n/a | T |

Further EOS-stated replacements (T, tender text names the vendor EOS): Ludwigshafen cath labs [16935-2024](https://ted.europa.eu/en/notice/-/detail/16935-2024) (Philips service ended 31.12.2023); Würzburg X-ray [309860-2024](https://ted.europa.eu/en/notice/-/detail/309860-2024); Emmaus mammograph [628563-2024](https://ted.europa.eu/en/notice/-/detail/628563-2024) (EOS end 2024); Jan Yperman CT [226071-2025](https://ted.europa.eu/en/notice/-/detail/226071-2025); Heidelberg Getinge [160267-2025](https://ted.europa.eu/en/notice/-/detail/160267-2025); Augsburg afterloader [757162-2025](https://ted.europa.eu/en/notice/-/detail/757162-2025); Karolinska Institutet lab tube sorters [766701-2025](https://ted.europa.eu/en/notice/-/detail/766701-2025); ZOL C-arm [659937-2026](https://ted.europa.eu/en/notice/-/detail/659937-2026); Saint-Luc robot [632863-2023](https://ted.europa.eu/en/notice/-/detail/632863-2023) (EOS 31/12/2024) and lithotripter [193359-2024](https://ted.europa.eu/en/notice/-/detail/193359-2024); Częstochowa [27526-2024](https://ted.europa.eu/en/notice/-/detail/27526-2024) (EoS 30.06.2025); Region Kalmar biplane [123406-2025](https://ted.europa.eu/en/notice/-/detail/123406-2025); LUMC lung function [599976-2025](https://ted.europa.eu/en/notice/-/detail/599976-2025).

## Open predictions (owners of a model with a public EOS statement, no replacement tender found on TED as of 2026-11-28)
Allura Xper (EOS 1.1.2025 for FD20; window now open, until about end 2026):
- Wojewódzki Szpital Zespolony w Kielcach (PL): 2 x Allura Xper FD10 under service [682473-2024](https://ted.europa.eu/en/notice/-/detail/682473-2024); also Artis zee ceiling.
- UCK WUM Warszawa (PL): new X-ray tube for Allura Xper FD20/20 [89664-2025](https://ted.europa.eu/en/notice/-/detail/89664-2025) (tube bought for an EOS unit: strong).
- Narodowy Instytut Kardiologii (PL): Allura Xper FD20 s/n 425 [73240-2025](https://ted.europa.eu/en/notice/-/detail/73240-2025).
- SPZOZ MSWiA Rzeszów (PL): Allura Xper FD20C [52707-2025](https://ted.europa.eu/en/notice/-/detail/52707-2025).
- Universitätsmedizin Greifswald (DE): Allura Xper FD20 biplane [530547-2024](https://ted.europa.eu/en/notice/-/detail/530547-2024).
- SCJU Craiova (RO): spare parts for Allura Xper FD20 [192622-2024](https://ted.europa.eu/en/notice/-/detail/192622-2024); SCJU Timișoara (RO) [140458-2024](https://ted.europa.eu/en/notice/-/detail/140458-2024); SCJU Brașov (RO) (2025-08-12).
- MBAL Dr Stefan Cherkezov (BG): Allura Xper FD20 service [66432-2026](https://ted.europa.eu/en/notice/-/detail/66432-2026).
- Aretaieio, Athens (GR) [406118-2025](https://ted.europa.eu/en/notice/-/detail/406118-2025); PGN Larissa (GR) (2025-08-28); Nemocnice Jablonec nad Nisou (CZ) (2025-11-04); Śląskie Centrum Chorób Serca, Zabrze (PL).
Artis zee (EOS mid/end 2025 for MP/dMPL/biplane variants):
- Śląskie Centrum Chorób Serca, Zabrze (PL): Artis zee floor service [865745-2025](https://ted.europa.eu/en/notice/-/detail/865745-2025) (2025-12-29).
- FN u sv. Anny, Brno (CZ): Artis zee multi-purpose full service [87359-2025](https://ted.europa.eu/en/notice/-/detail/87359-2025).
- WSS Biegańskiego, Łódź (PL): Artis zee floor [439842-2024](https://ted.europa.eu/en/notice/-/detail/439842-2024).
- Kielce (PL): Artis zee ceiling [682473-2024](https://ted.europa.eu/en/notice/-/detail/682473-2024).
Brilliance iCT (EOL end 2024, EOS end 2027 per Mainz): VFN Praha (CZ) service contract [793415-2025](https://ted.europa.eu/en/notice/-/detail/793415-2025) -> replacement expected 2027.
Ingenia 3.0T (2012 vintage, EOS end 2027 per Padova): Padova itself (prior market consultation published 2026-06-09; tender expected).
Total: 20 open predictions (15 Allura/Artis/Brilliance owners + Padova + Kielce counted once). No short-lead (days) case.

## Other countries
- The method runs on any portal with full text: TED covers all EU/EEA. Same EOS phrasing seen in DE, BE, DK, SE, PL, IT, NL, CH, FI, AT notices.
- US: SAM.gov and VA notices often state "end of life/end of support" for imaging (not checked today). Japan/SEA: not checked.
- Radiation-licence registers: STUK (FI) register available only by information request (not open); not checked for SSM (SE). Installed-base age registers: IAEA DIRAC (radiotherapy machines per centre, worldwide) exists, not checked today.

## Limits
- Replacement tenders that do not name the old model are invisible to step 2, so the hit rate is a floor. Model names are spelled many ways (Artis Zee, ARTIS ZEE, artis.zee).
- The EOS signal is the first TED mention, not the vendor letter (letters are not public). Vendors (Philips, Siemens) publish no dated per-model EOS list.
- Some later tenders are upgrades (Kaufbeuren, Siegen), still a sale for the incumbent and a competitive opening for others.
- n is small (2 models fully traced). Recalls and screening decrees produced no usable pairs.

## How to rerun
```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/device-age-recalls
PY=/bulk2/runs/prompthack-viran/venv/bin/python
$PY -I tedq.py eos33 '(FT ~ "end of service" OR FT ~ "end of support" OR FT ~ "end of life" OR FT ~ "abgekündigt" OR FT ~ "fin de support" OR FT ~ "fuori produzione") AND classification-cpv=331* AND publication-date>=20210101' 5000
$PY -I tedq.py m_allura 'FT ~ "Allura Xper" AND publication-date>=20220101'
$PY -I tedq.py m_ict '(FT ~ "Brilliance iCT" OR FT ~ "artis zee" OR FT ~ "Artis zee") AND publication-date>=20220101'
$PY -I ctx.py /bulk2/runs/prompthack-viran/work/device-age-recalls/m_allura.json 'Allura'
```
tedq.py caches every response in /bulk2/runs/prompthack-viran/work/device-age-recalls/tedcache and spaces requests 2.2 s apart (shared lock /tmp/ted_rate.lock).
