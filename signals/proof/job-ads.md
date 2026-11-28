# Job adverts that reveal a coming purchase — proof on Sweden's open job-ad archive

Written 28 Nov 2026. Everything checked today unless marked "not checked". Organisations only, no personal names.

## Verdict

**PARTIAL.** The signal is real and defensibly dated, but rare. A public hospital's job advert that says equipment "will be procured / will be replaced / a procurement is under way" came before the TED tender in 3 of 5 checkable cases (160, 338 and 492 days ahead). Adverts that say equipment "is being installed / goes live" come after the tender: 5 of 6 lagged, and the 6th led only to a different CT, which is inferred. Coverage is tiny: under 1% of Swedish imaging, radiotherapy and lab tenders had such an advert.

## Rule

1. **Signal.** The employer is public (Swedish organisation number starts with 2). One sentence of the advert names medical or lab equipment (MR, CT, linac, cyclotron, PET, SPECT, lab automation, instruments, microscope, LIMS…), uses a **procurement or replacement verb** ("ska/kommer att upphandlas", "upphandling pågår/på gång", "ska/kommer att bytas ut", "ska ersättas"), and gives a time ("2025", "inom kort", "om några år").
2. **Drop** sentences whose verb is "installeras / tas i bruk / tas i drift". The purchase is already made.
3. **Expect** a TED tender from the **same organisation number** for the same object within about 6 to 18 months. Measured: 3 of 5 led, median 338 days.

**Whom to contact:** the hiring unit named in the advert (for example Laboratoriemedicin Dalarna, clinical chemistry Falun; the radiology clinic at Örebro University Hospital; Karolinska neuroradiology). This is the user group that writes the specification. Also the region's procurement unit. The advert lists contact persons; we do not record them.

Code: `rule_def.py` (regexes) and `scan_full.py` in `hackathon/signals/proof/job-ads/`. The first draft (rule v2) also let "installeras/tas i bruk" through. That is how we measured that those sentences lag.

## Sources

- **Job adverts, Sweden.** Arbetsförmedlingen / JobTech open data. Historical adverts, full yearly dumps: `https://data.jobtechdev.se/annonser/historiska/{2022,2023,2024,2025,2026-Q1,2026-Q2,2026-Q3}.jsonl.zip` (downloaded today, 3,834,020 adverts). Search API: `https://historical.api.jobtechdev.se/search?q=...`. One advert: `https://historical.api.jobtechdev.se/ad/<id>`. Live adverts: `https://jobsearch.api.jobtechdev.se/search`. Fields used: `publication_date`, `employer.organization_number`, `employer.name`, `headline`, `description.text`, `webpage_url`, `removed_date`.
- **How the date is known.** `publication_date` is Arbetsförmedlingen's own timestamp of publication on Platsbanken, kept in the government's archive. Platsbanken pages go offline after the advert closes (`removed_date`), so cite the archive `/ad/<id>` URL.
- **Tenders.** TED, from the local mirror of TED's own monthly and daily XML packages (`/bulk2/runs/prompthack-viran/work/ted-mirror/dl/`, 2023-01 to 2026-11). I extracted Swedish buyers (CPV 33/38/48/72/85, 11,843 notices) with `extract_se.py`, which reuses the mirror's parser. Pre-2023 TED came from the search API (only the first 500 notices before the rate limit). So signals from 2021 to 2022 whose tender would fall before 2023 are mostly **not checked**.
- **Link key.** The Swedish organisation number in the advert (`employer.organization_number`) equals the TED buyer ID (BT-501). This is an exact identifier for the **buyer**. The **object** match is by keyword (MR / CT / automation…) and checked by hand.

## Measured numbers

| Step | Count |
|---|---|
| Adverts in archive 2022-01 to 2026-09 | 3,834,020 |
| From public employers (org no. starting with 2) | 791,406 |
| Hit rule v2 (any future/installation verb) | 61 adverts, 39 distinct sentences |
| About medical or lab equipment (rest: meetings, IT, housing; noise) | about 22 distinct purchases |
| "Installed / goes live" verb, tender visible on TED | 6. Tender came **before** the advert in 5 (−73 to −457 days); Uppsala's advert was followed only by tenders for other CTs (inferred) |
| Procurement or replacement verb ("upphandlas", "upphandling pågår", "bytas ut", "ersättas") | 8 |
|   Led the tender | **3** (Dalarna +160 d, Karolinska +338 d, Örebro +492 d) |
|   Lagged | 2 (Kronoberg −268 d, advert of 2021 from the API sample; Linköping University −72 d) |
|   Open, no tender yet | 1 (Kalmar, below) |
|   Not checkable (tender would be before 2023) | 2 (Gävleborg microbiology 2022, Västmanland linac 2022) |
| Swedish TED competition procedures 2023-2026, imaging (CPV 3311) + radiotherapy (3315) + lab (3851/3852/3854/3869) | 576 |
| Of these, with a leading advert | 3 to 4. **Coverage under 1%** |
| Currently open Platsbanken adverts matching the rule (28 Nov 2026, 1,674 adverts in medtech and lab searches) | 0 |

Rate per year in Sweden: about 1 to 2 leading signals. Too rare to be a product on its own. It is worth adding as a cheap rule because each hit names the object and the year.

## Cases

Advert date = JobTech `publication_date`. Tender = TED publication date. Days = tender minus advert.

| Advert date | Advert URL | Buyer and what the advert says | Tender date | Tender URL | Days | Link type | Lead/lag |
|---|---|---|---|---|---|---|---|
| 2025-11-07 | https://historical.api.jobtechdev.se/ad/8428f70de360d757fdbcc969491934d0ab67feb2 | Region Dalarna (2321000180): clinical chemistry automation and immunochemistry/general chemistry instruments "will be replaced", "a procurement is under way" | 2026-04-16 | https://ted.europa.eu/en/notice/-/detail/261716-2026 | 160 | same buyer (org no.) + same object; ad says procurement under way | LEAD |
| 2024-10-02 | https://historical.api.jobtechdev.se/ad/155284aaa06041522009ff6d1194f60e6eaae01f | Region Örebro län (2321000164): "a new 1.5T camera will be procured in 2025" (radiology ad) | 2026-02-06 | https://ted.europa.eu/en/notice/-/detail/87996-2026 | 492 | same buyer + same object; ad names the procurement and year | LEAD |
| 2023-09-25 | https://historical.api.jobtechdev.se/ad/71aff2b7d764089f46dbe437797480ad9858b071 | Region Stockholm, Karolinska neuroradiology (2321000016): "whole CT fleet will be replaced soon" | 2024-08-28 | https://ted.europa.eu/en/notice/-/detail/515825-2024 | 338 | same buyer + same object (Karolinska CT "DT33"); which CT room is inferred | LEAD |
| 2023-09-25 | https://historical.api.jobtechdev.se/ad/71aff2b7d764089f46dbe437797480ad9858b071 | same ad | 2024-11-14 | https://ted.europa.eu/en/notice/-/detail/694593-2024 | 416 | same buyer + same object (mobile CT); inferred | LEAD |
| 2023-05-22 | https://historical.api.jobtechdev.se/ad/28ace6552cdfec546a9b39597ed021f5a26cd433 | Region Uppsala (2321000024): two photon-counting CTs to be installed this year | 2024-02-02 | https://ted.europa.eu/en/notice/-/detail/71109-2024 | 256 | same buyer + object class; different CT (standard exams), inferred. CT RFI 384042-2023 came 2023-06-27 (+36 d) | LEAD (inferred) |
| 2021-03-04 | https://historical.api.jobtechdev.se/ad/d8b16e5863979fb20603042fc184f7ba6c452af4 | Region Kronoberg (2321000065): "the two MR cameras in Växjö will be replaced during 2021" | 2020-06-09 | https://ted.europa.eu/en/notice/-/detail/266256-2020 | -268 | same buyer + same object | LAG |
| 2023-08-28 | https://historical.api.jobtechdev.se/ad/69ed16d4b97b5ea4388f70590f9b1b13ec200772 | Region Skåne: new Da Vinci robot in use late summer | 2023-03-13 | https://ted.europa.eu/en/notice/-/detail/149507-2023 | -168 | same buyer + same object | LAG |
| 2023-09-15 | https://historical.api.jobtechdev.se/ad/cd5ea0562e09bbfa7ea3ee8ba544b9b7f62327ef | Västra Götalandsregionen: two photon-counting CTs installed 2023 | 2023-07-04 | https://ted.europa.eu/en/notice/-/detail/400903-2023 | -73 | same buyer + same object | LAG |
| 2024-03-08 | https://historical.api.jobtechdev.se/ad/f42c6b6a04f1e903b61aa5c2533b130fecea6c78 | Region Värmland: a CT will be installed at the clinic in 2024 | 2023-08-23 | https://ted.europa.eu/en/notice/-/detail/511047-2023 | -198 | same buyer + object (CT framework, call-off) | LAG |
| 2024-03-27 | https://historical.api.jobtechdev.se/ad/7a6d962a6d6be8d48a7c4acd0e5b9a23f0e1994f | Linköping University (2021003096): Titan3 TEM "will be replaced with a state-of-the-art instrument in 2025" | 2024-01-15 | https://ted.europa.eu/en/notice/-/detail/26536-2024 | -72 | same buyer + same object (STEM) | LAG |
| 2024-12-16 | https://historical.api.jobtechdev.se/ad/58f32bb1837356299fec5de4ea645f2f2338618d | Region Skåne: "decided to buy an MR-Linac", on site Jan 2026 | 2023-12-18 | https://ted.europa.eu/en/notice/-/detail/765276-2023 | -364 | same buyer + same object | LAG |
| 2025-09-19 | https://historical.api.jobtechdev.se/ad/a647db0a66189732130bf291fa48bc7fc3132fbd | Region Jönköpings län: dedicated cardiac camera installed this autumn | 2024-06-19 | https://ted.europa.eu/en/notice/-/detail/363747-2024 | -457 | same buyer + same object | LAG |

Not usable or unclear: Region Dalarna radiology "another robotic X-ray lab will be installed in 2024" (advert 2023-09-26). Keyword matching found the microbiology "Utodlingsrobot" tender 325127-2025, which is a **false match** (different department). The likely real purchase is the "Digital röntgen" award 35020-2024 of 2024-01-18, not checked. Region Örebro "cyclotron premises under construction, in use spring 2024" (advert 2022-08-24). The only visible TED notice is the award "LIMS till cyklotronverksamheten" 263392-2023 (2023-05-03); the cyclotron tender itself was not found. Region Uppsala new cyclotron (adverts 2024-10 to 2026-01): no TED tender found in 2023-2026.

## Open predictions

- **Region Kalmar län, radiotherapy CT (CT simulator for treatment planning), Kalmar county hospital.** Advert of 2026-05-11 (medical physicist, radiotherapy): "CT för bildtagning … kommer bytas ut inom kort" (the CT will be replaced shortly). https://historical.api.jobtechdev.se/ad/b58565c4a924cdf6c73311cfaaec9ef2102a7ea6. No Kalmar CT tender on TED up to the 2026-11 daily packages. Expected window: Dec 2026 to Nov 2027. The same region bought 3 linacs in 2024 (TED 360838-2024), so the CT may come as a call-off or a direct award; confidence low to medium.
- No other live hits: the rule found 0 matches among currently open adverts (checked 28 Nov 2026).

## Other countries (not checked unless stated)

- **Sweden:** multi-year open archive with organisation numbers. Checked; it is the only one we found with history and an exact buyer ID.
- **Norway:** NAV arbeidsplassen public feed API (pam-stilling-feed), current adverts, organisation number included. Not checked; history would need our own daily capture.
- **Finland:** Työmarkkinatori open API, kuntarekry.fi and valtiolle.fi (current only). Not checked.
- **Germany:** Bundesagentur Jobsuche API (current), interamt.de. Not checked.
- **UK:** NHS Jobs and Civil Service Jobs (current; history only through the Wayback Machine). Not checked.
- **EU:** EURES aggregates the national feeds. Not checked.
- Everywhere except Sweden, the signal needs our own daily scraper to build history. No backtest is possible today.

## Limits

- Very low coverage (<1% of relevant tenders). Most medtech purchases are never mentioned in an advert.
- The object match is by keyword and checked by hand. "Same CT" (Karolinska, Uppsala) is inferred; the advert does not give a tender ID.
- Regional central purchasing (for example "Varuförsörjningen", a joint body for Uppsala and Västmanland) and framework call-offs mean some purchases never appear as a TED call from the advertising region.
- TED before 2023 was not fully available (API rate limit), so 2021 to 2022 signals are mostly not checked.
- Search terms limited the first API sample. The full-archive scan (`scan_full.py`) has no search bias, but its regex rule has false positives (13 of 39 sentences were noise) and surely misses phrasings.

## How to rerun

```bash
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/job-ads
W=/bulk2/runs/prompthack-viran/work/job-ads
# 1. full archive (downloads into $W/hist)
mkdir -p $W/hist; for y in 2022 2023 2024 2025 2026-Q1 2026-Q2 2026-Q3; do curl -sfo $W/hist/$y.jsonl.zip https://data.jobtechdev.se/annonser/historiska/$y.jsonl.zip; done
for y in 2022 2023 2024 2025 2026-Q1 2026-Q2 2026-Q3; do python3 -I scan_full.py $W/full_sig_$y.jsonl $W/hist/$y.jsonl.zip & done; wait
# 2. Swedish TED notices from the TED mirror packages
/bulk2/runs/prompthack-viran/venv/bin/python -I extract_se.py $W/ted_se_2023_2026.jsonl /bulk2/runs/prompthack-viran/work/ted-mirror/dl/monthly/*.tar.gz /bulk2/runs/prompthack-viran/work/ted-mirror/dl/daily/*.tar.gz
# 3. dedupe signals (org + sentence) into $W/full_sig_u.json, then match by org number + object keyword
python3 -I match.py $W/full_sig_u.json $W/ted_se_2023_2026.jsonl > $W/match_full.txt
# live adverts (open predictions)
JOBAPI=https://jobsearch.api.jobtechdev.se/search python3 -I harvest_se.py $W/se_ads_current.jsonl terms_now2.txt
python3 -I rules_se3.py $W/se_ads_current.jsonl $W/se_sig_current.json
```
Other scripts: `harvest_se.py` + `terms_se*.txt` (keyword sample via the historical search API), `rules_se2.py` (first broad rule; it showed that generic duty lines like "take part in procurement of new equipment" are noise).
