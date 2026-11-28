# Market Court annulments -> re-tender (Finland): proof file

Researcher: market-court sub-agent, 28 Nov 2026. All numbers measured today unless marked "not checked".

## Verdict
PARTIAL: the source is public, dated and machine-readable, and same-buyer, same-object re-tenders are real (12 checked pairs, 2025-2026). But only 17% of annulments led to a new EU call (29% when the court found a defect in the call itself). Most annulments end with the buyer re-scoring the same tender. Usable as a short, high-precision watchlist, not a volume source.

## Rule
1. **Watch.** A procurement appeal enters the Market Court's statutory pending list (filing date, buyer, contested decision). Median about 170 days to a ruling (n=35).
2. **Fire.** A ruling annuls an award or bans the contract ("kumoaa ... hankintapäätöksen", "kieltää ... tekemästä hankintasopimusta"), *and* the keywords name a defect in the call itself ("tarjouspyynnön epäselvyys", "vertailuperusteiden hyväksyttävyys/asettaminen", "syrjivä", requirements set wrongly). Then expect a new call from the same buyer for the same object. Median 102 days on TED (range 12-217; 8 of 12 within 120 days).
   If the defect is in the scoring ("tarjousten vertailu", "tarjouspyynnön vastaisuus"), expect a new award on the same tender, not a new call.
   An annulled direct award ("suorahankinta") means the buyer must run a competitive tender if it still needs the item.
- **Whom to contact:** the buyer's procurement unit named in the ruling. For hospital items in Finland this is mostly the wellbeing county's procurement company: Tuomi Logistiikka (Pirkanmaa), Sansia (eastern Finland), HUS Logistiikka/HUS. The losing bidder (the appellant) and the incumbent are named in the ruling. A supplier that did not bid can enter the re-tender.

## Sources (exact)
- **Decision archive.** The full list of published decisions is in the sitemap https://www.markkinaoikeus.fi/ratkaisu-sitemap.xml (797 URLs, 2025-01 to 2026-11-26; 397 Finnish pages, 273 of them procurement). Page pattern: https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao570-2026/
  Fields: Asianosaiset (appellant > buyer), Asiasanat, Diaarinumero, **Antopäivä** (decision date, which is the public date), Asian tausta (original notice date, award decision number), Lopputulos (operative part).
  New decisions arrive by RSS: https://www.markkinaoikeus.fi/feed/rss-feed?post_type=ratkaisu
  The site is WordPress, but its REST API does not expose decisions; parse the HTML. Decisions before 2025 are not on this site; Finlex has them (not checked).
- **Pending list.** https://www.markkinaoikeus.fi/vireilla-olevat-hankinta-asiat/ is statutory (Procurement Act 148 § 3) and updated daily. Fields: VIREILLE (filing date), HANKINTAYKSIKKÖ (buyer), HANKINTAPÄÄTÖS (contested decision, often with the Hilma/TED id). It had 164 entries on 2026-11-28 (oldest filed 21.10.2025).
  Date proof: a Wayback snapshot of 2026-07-21 holds 176 entries: http://web.archive.org/web/20260721171528/https://www.markkinaoikeus.fi/vireilla-olevat-hankinta-asiat/ . Our own copies are in `proof/market-court/pending_2026-11-28.json` and `pending_wayback_20260721.json`.
- **Tenders.** TED search API: all Finnish contract notices (cn-standard, cn-social, cn-desg) from 2025-01-01, cached in /bulk2/runs/prompthack-viran/work/market-court/tedcache/fi_cn25/. Viran's dataset (Hilma and TED, Finland, competition notices, 1,264 rows since 2025) fills the rest.

## Measured numbers
- 273 procurement decisions published (2025-01 to 2026-11): 78 annulled or contract banned (29%), 152 dismissed, 33 inadmissible or lapsed, 5 penalty or ineffectiveness, 5 other. Among the annulments, 28 have a defect in the call by keyword and 50 in the evaluation or other.
- Filing to ruling: median about 170 days (n=35 rulings matched to the pending list by buyer and contested-decision date; one mismatch dropped).
- **Re-tender rate.** Cohort: all annulments (award annulled or contract banned) dated 2025-01-02 to 2026-08-31, n=70. Window: every Finnish TED contract notice from 2025-01-01 to 2026-11-27 (14,519 notices), plus Viran's Hilma sample.
  - Same buyer, same object, new call after the ruling: **12/70 (17%)**. Median **102 days**, range 12-217 (12, 31, 62, 70, 74, 91, 114, 119, 121, 141, 216, 217).
  - Defect in the call, by the court's own keywords: **7/24 (29%)**. Defect elsewhere: 5/46 (11%).
  - Typical other outcome: the buyer re-scores the same tender. Example 1: MAO:1/2025 annulled Itä-Uusimaa's cart-washer award; the new award was appealed again and dismissed (MAO:222/2025, 2025-04-29). No new call. Example 2: Suomenlinnan Liikenne's ferry award was annulled twice (MAO:159/2025 and MAO:176/2026) before a new call came.
  - Misses: below-threshold re-tenders go to Hilma only, so they are not on TED; a buyer may also drop the purchase. Both make the true rate higher than 17%; how much higher is not measured.
  - Trap: the same procurement company runs the same purchase for several counties. Sansia tendered "Välinehuoltokeskuksen vaunupesukoneet" for North Karelia (TED 484509-2026) one week after MAO:344/2026 annulled the North Savo award. That is a sister purchase, not the re-tender, so it is not counted.
- Tenders with no such signal: almost all of them. Only a few percent of Finnish tenders are ever appealed, so this is a niche signal by design.

## Cases (same buyer and same object; TED titles checked by hand)
| Ruling (signal) | Date X | Buyer and object | New call (tender) | Date Y | Days | Link type |
|---|---|---|---|---|---|---|
| [MAO:182/2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao182-2026/) | 2026-04-09 | Port of Hanko, RoRo-5 quay renovation (unclear call) | [TED 272636-2026](https://ted.europa.eu/en/notice/-/detail/272636-2026) | 2026-04-21 | 12 | same buyer, same object (identical title) |
| [MAO:70/2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao70-2026/) | 2026-02-17 | Iisalmi, culture centre renovation works (unclear call, criteria) | [TED 194722-2026](https://ted.europa.eu/en/notice/-/detail/194722-2026) | 2026-03-20 | 31 | same buyer, same object |
| [MAO:154/2025](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao154-2025/) | 2025-03-18 | Central Finland wellbeing county, residents' textile laundry | [TED 321187-2025](https://ted.europa.eu/en/notice/-/detail/321187-2025) | 2025-05-19 | 62 | same buyer, same object |
| [MAO:512/2025](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao512-2025/) | 2025-09-29 | University of Turku, cleaning | [TED 812026-2025](https://ted.europa.eu/en/notice/-/detail/812026-2025) (re-issued as 820581-2025) | 2025-12-08 | 70 | same buyer, same object |
| [MAO:542/2025](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao542-2025/) | 2025-10-09 | Kruunupyy, Teerijärvi pre-school and school, design-and-build | [TED 851080-2025](https://ted.europa.eu/en/notice/-/detail/851080-2025) | 2025-12-22 | 74 | same buyer, same object (title names the school) |
| [MAO:97/2025](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao97-2025/) | 2025-02-18 | Merijärvi, Koivupuhto school, design-and-build | [TED 323161-2025](https://ted.europa.eu/en/notice/-/detail/323161-2025) | 2025-05-20 | 91 | same buyer, same object (title names the school) |
| [MAO:37/2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao37-2026/) | 2026-02-04 | HSY, tension-resistant tolerance couplings DN 50-1000 | [TED 370149-2026](https://ted.europa.eu/en/notice/-/detail/370149-2026) | 2026-05-29 | 114 | same buyer, same object |
| [MAO:33/2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao33-2026/) | 2026-02-02 | Raisio, technical-work machines and equipment for a school | [TED 371823-2026](https://ted.europa.eu/en/notice/-/detail/371823-2026) (Hilma 50358, 2026-05-31) | 2026-06-01 | 119 | same buyer, same object |
| [MAO:81/2025](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao81-2025/) | 2025-02-11 | HUS, clinical supervision services (lots 1-3 annulled) | [TED 379904-2025](https://ted.europa.eu/en/notice/-/detail/379904-2025) | 2025-06-12 | 121 | same buyer, same object |
| [MAO:176/2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao176-2026/) | 2026-04-08 | Suomenlinnan Liikenne, Kruunuvuorenranta ferry operation | [TED 591119-2026](https://ted.europa.eu/en/notice/-/detail/591119-2026) (winter-season contract) | 2026-08-27 | 141 | same buyer, same object |
| [MAO:664/2025](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao664-2025/) | 2025-11-25 | Pääkaupunkiseudun Kaupunkiliikenne, Helsinki region city bikes | [TED 443627-2026](https://ted.europa.eu/en/notice/-/detail/443627-2026) | 2026-06-29 | 216 | same buyer, same object |
| [MAO:200/2025](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao200-2025/) | 2025-04-14 | Satakunta wellbeing county, recruitment system | [TED 760085-2025](https://ted.europa.eu/en/notice/-/detail/760085-2025) | 2025-11-17 | 217 | same buyer, same object |
| [MAO:733/2025](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao733-2025/) | 2025-12-18 | Lapland wellbeing county, security services | [TED 381340-2026](https://ted.europa.eu/en/notice/-/detail/381340-2026) (central hospital and Rovaniemi sites) | 2026-06-03 | 167 | inferred (may be a part of the original); not counted |
| Sipoo (from the brief, not checked today) | 2026-03-20 appeal | Sipoo | TED 354659-2026 interim award, then TED 606069-2026 | 2026-09-03 | 167 | same buyer, same object |

Medical and lab rulings with no new EU call found (TED to 2026-11-27): MAO:17/2025 (Sansia, patient clothing), MAO:203/2025 (Sansia, urology supplies), MAO:389/2025 (National Emergency Supply Agency, field analysers), MAO:572/2025 (South Ostrobothnia, insulin pumps), MAO:520/2025 (HUS, incontinence products). Each was re-scored, dropped, or tendered below the EU threshold; which of these is not checked.

## Open predictions (annulled, no new call found as of 2026-11-28)
Short lead (expected within about 60-120 days of the ruling):
- **MAO:570/2026, 2026-11-23.** Tuomi Logistiikka for Pirkanmaa wellbeing county, Istekki and Coxa: patient monitors and supplies, 6 lots, EUR 9.0m. The award to GE Healthcare and Philips is annulled because the trade-in credit scheme discriminated. Defect in the call, so a **new call is expected about Feb-Mar 2027**. Contact Tuomi Logistiikka's procurement services. Original notice TED 232217-2026. On the pending list since 29.4.2026, in the Wayback snapshot of 2026-07-21.
- **MAO:491/2026, 2026-10-08.** Tuomi Logistiikka: breast prostheses and fitting service (medical rehabilitation; original TED 636079-2025). Defect in the call; new call expected by about Jan 2027.
- **MAO:344/2026, 2026-07-07.** Sansia for North Savo: washer-disinfector cart washers for a central sterile services department (original TED 748347-2025). The court found the object definition faulty. No North Savo re-tender on TED by 2026-11-27, so it is overdue against the median. The North Karelia sister purchase is TED 484509-2026.
- **MAO:127/2026, 2026-03-13.** North Savo wellbeing county: the direct award to Philips for central monitoring life-cycle service is annulled, so a competitive tender is needed. Not in Viran's Hilma sample.
- **MAO:71/2026, 2026-02-17.** HUS: medium-risk pressure-ulcer mattresses (original TED 162946-2025). No new call by 2026-11-27.
- **MAO:682/2025, 2025-11-27.** Häme University of Applied Sciences: binder-jet 3D printer (a lab instrument).
- Non-medical: MAO:533/2026 (Finnish Transport Infrastructure Agency, Uusimaa track maintenance alliance 2027-2032, defect in the call, original TED 126285-2026), MAO:517/2026 (Sulkava school), MAO:474/2026 (Finnish Institute of Occupational Health, cleaning), MAO:400/2026 (Port of Helsinki P1 tunnel), MAO:395/2026 (Lakeuden Keskuspuhdistamo works), MAO:450/2026 (Turku bus lines), MAO:486/2026 (Lapland transport DPS).

Live watchlist: medical and lab appeals pending today (a ruling may annul):
- HUS, mammography units for the HUS Diagnostic Centre 2026-2028 (filed 26.6.2026)
- Helsinki, rental of electric beds and pressure mattresses, lot 5 (filed 25.11.2026)
- Länsirannikon Työterveys, laboratory and imaging services (filed 28.10.2026)
- Fimlab, screening sample kits (filed 16.9.2026)
- Tuomi Logistiikka, operating tables (filed 7.5.2026 and 12.6.2026)
Etelä-Savo's coronary angiography unit appeal was decided as dismissed (MAO:542/2026, 2026-11-06), so no re-tender is expected.

## Other countries (machine-readability)
- **Norway, KOFA.** Lists incoming and decided cases with filters (status Innkommet/Avgjort; "Saken gjelder", e.g. Avlysning, Ulovlig direkte anskaffelse): https://www.klagenemndssekretariatet.no/klagenemda-for-offentlige-anskaffelser-kofa/innkomne-avgjorte-saker?status=Innkommet . Case pages are /sak/YYYY-NNNN and sit behind Cloudflare. KOFA rulings are advisory. Same live-feed model as Finland; not measured.
- **Denmark, Klagenævnet for Udbud.** Decision portal https://klfu.naevneneshus.dk/ (a JavaScript app; JSON endpoint not identified). Annual reports and practice overviews are PDFs. Pending list not found (not checked).
- **Poland, KIO.** Searchable judgment database https://orzeczenia.uzp.gov.pl/ (HTML). KIO publishes a hearing schedule ("wokanda"); old PDFs are at uzp.gov.pl/kio/archiwum-kio/wokanda/... The current format is not checked. This is the biggest volume in the EU (thousands of appeals a year): a strong candidate.
- **Sweden.** No review body: appeals go to the administrative courts (förvaltningsrätt), with no central open list; Konkurrensverket and Upphandlingsmyndigheten publish statistics only. Not machine-readable.
- **Germany.** Vergabekammern of the federal government and the states publish a selection of decisions and no pending list (not checked).
- **EU-wide.** eForms has review fields (BT-783 to BT-796: review request, decision and remedy), but whether any country fills them is not checked.

## Limits
- The court site publishes about 270 procurement decisions in 23 months. Whether that is all of them is not checked; the court's statistics page would tell.
- Re-tender matching uses the TED title and buyer name, checked by hand, and searches only TED plus Viran's Hilma sample. Hilma-only re-tenders (below the EU threshold) are missed.
- The TED pull covers 2025-01-01 to 2026-11-27. Rulings after 2026-08 are left out of the rate (window too short) and are listed as open predictions.
- Keyword tagging of "defect in the call" is a regex on the court's own keyword line, not a legal reading.

## How to rerun
```
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/market-court
W=/bulk2/runs/prompthack-viran/work/market-court
# 1 decisions: sitemap -> pages (fetched with curl into $W/dec/)
python3 -I $S/parse.py $W/dec $S/decisions_raw.json
python3 -I $S/classify.py $S/decisions_raw.json $S/decisions.json $S/decisions.csv
# 2 TED Finnish contract notices since 2025 (rate-limited, cached per page)
(cd /tmp && python3 -I $S/fetch_ted.py $W/tedcache/fi_cn25 "buyer-country=FIN AND notice-type IN (cn-standard cn-social cn-desg) AND publication-date>=20250101")
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/hf_export.py $S/hf_fi_competition.json
# 3 candidate matches (then check by hand)
python3 -I $S/match.py $S/decisions.json $W/tedcache/fi_cn25 $S/matches.json $S/hf_fi_competition.json
```
