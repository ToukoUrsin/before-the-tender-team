# Finland: 10 % ownership rule for in-house companies (hankintalaki 519/2026) -> forced tenders

Written 28.11.2026 (research sub-agent, ~40 min). Builds on [inhouse-loss.md](inhouse-loss.md) (Numera/Sarastia case); does not repeat it.
Everything marked "checked" was read today from the source named.

## Verdict
PARTIAL, close to PROVEN for the source: the law fixes the dates, and the State Treasury publishes a machine-readable register of 3,313 in-house contracts (buyer, in-house company, buyer's ownership share, value, end date, buyer's own planned replacement and target date). 15 dated TED pairs follow the law (text names the law or the in-house incumbent, or same buyer + same object as a register row), median ~130 days. Weak for Viran's clients so far: only 6 lab/imaging rows and a handful of medtech rows; no lab/medtech tender has followed yet (health-care in-house companies have until 1.7.2029).

## Rule
1. A Finnish buyer that holds < 10 % of an in-house limited company (osakeyhtiömuotoinen sidosyksikkö) must stop buying from it without a tender: contracts end by 30.6.2027 (health-care in-house: rule applies from 1.7.2029), or by 30.6.2030 if the buyer filed an extension notice with the State Treasury by 30.9.2026. Flag every buyer-company pair under 10 %; the tender window closes at the legal date minus ~6 months.
2. In the State Treasury register, a row whose planned replacement is "Kilpailutus" (tender) carries the buyer's own target date: expect a market consultation or contract notice from that buyer for that service before the target date.

Who to contact: the buyer named in the row (its procurement unit and the owner of the service: ICT director, finance/HR director; for lab rows the county's laboratory director; for device maintenance the medical-technology unit). Also the in-house company itself when the row says "Omistusjärjestelyn muutos" (ownership change: often a sale of the company or of a business, e.g. Esko Systems, Keski-Uudenmaan Työterveys).

## Sources (exact, how the date is known)
- **Statute** 519/2026, Finlex PDF https://www.finlex.fi/api/media/statute/1071424/mainPdf/main.pdf (checked; header "Julkaistu Helsingissä 18 päivänä kesäkuuta 2026", signed 16.6.2026). Quoted text:
  - 15 § 2 mom.: "Sen lisäksi, mitä 1 momentissa säädetään, edellytyksenä osakeyhtiömuotoisen sidosyksikön käytölle on, että hankintayksiköllä on vähintään kymmenen prosentin suora omistusosuus sidosyksiköstä." Exception (15 § 4 mom.): in-house units set up for a limited statutory service, turnover ≤ EUR 1m/year, contract ≤ 4 years.
  - Voimaantulo: "Tämä laki tulee voimaan 18 päivänä kesäkuuta 2026." "Tämän lain 15 §:n 2 momenttia sovelletaan 1 päivästä heinäkuuta 2027. Mainittua momenttia sovelletaan kuitenkin vasta 1 päivästä heinäkuuta 2029 sellaisiin sidosyksiköihin, joiden pääasiallisena tarkoituksena on tuottaa lakisääteisiä välittömästi henkeä ja terveyttä ylläpitäviä terveydenhuollon palveluja tai terveydenhuoltolaissa (1326/2010) tarkoitettuja terveydenhuollon keskitetyn erikoisosaamisen palveluja taikka näiden palvelujen tuottamiseen tarkoitettuja tietojärjestelmiä."
  - "... hankintayksikkö voi tehdä uusia ... määräaikaisia sopimuksia sidosyksikkönsä kanssa 30 päivään syyskuuta 2026. Näiden sopimusten voimassaoloaika voi olla korkeintaan yksi vuosi."
  - "Jos 15 §:n 2 momentissa säädetty edellytys ... ei täyty, hankintayksikkö voi hyödyntää ennen tämän lain voimaantuloa sidosyksikkönsä kanssa tekemää sopimusta 30 päivään kesäkuuta 2027 asti. Hankintayksikön tulee irtisanoa tällaiset sopimukset päättymään viimeistään mainittuna päivänä. Jos sopimuksen irtisanomisesta olisi poikkeuksellisesti kohtuuttomia seurauksia tai ... merkittäviä taloudellisia riskejä, voidaan ... sopimus kuitenkin irtisanoa päättymään viimeistään 30 päivänä kesäkuuta 2030. Hankintayksikön tulee tehdä ilmoitus tällaisesta sopimuksesta Valtiokonttorille viimeistään 30 päivänä syyskuuta 2026. Valtiokonttori julkaisee tiedot ilmoituksista verkkosivuillaan."
  - So: no fixed 30.6.2027 date for health-care companies in the text read; for them the rule applies from 1.7.2029.
- **State Treasury register (the signal source, new)**: "Poikkeuksellisesti jatkettavat sidosyksikkösopimukset", https://www.tutkihallintoa.fi/julkiset-hankinnat/poikkeuksellisesti-jatkettavat-sidosyksikkosopimukset/ (checked). Announced 25.8.2026 (https://www.tutkihallintoa.fi/uutinen/tutustu-hankintayksikoiden-ilmoituksiin-poikkeuksellisesti-jatkettavat-sidosyksikkosopimukset/ : notices "käsitellään ja julkaistaan automaattisesti"); filing closed 30.9.2026; dataset last refreshed 23.11.2026 (Power BI model LastRefreshTime). It is a public Power BI embed; the page hands out an anonymous embed token, and the table can be read row by row (script below). Table `JatkettavatSidosyksikkösopimukset`, fields: hankintayksikon_nimi/_ytunnus (buyer, business ID), sidosyksikon_nimi/_ytunnus (in-house company), omistusosuus (buyer's share, %), sopimuksen_nimi, sopimuksen_kohde, palvelu_tai_hankintaluokka (service class with CPV), sopimuksen_arvo, sopimuksen_alkupäivä, hyödyntämispäivä (last day of use), perusteet, julkinen_perustelu, suunniteltu_korvaava_ratkaisu (planned replacement: Kilpailutus / Omistusjärjestelyn muutos / Oma tuotanto / Muu), korvaavan_ratkaisun_tarkenne, korvaavan_ratkaisun_tavoiteaikataulu (target date). Date defence: every row was public at the latest on 30.9.2026 (filing deadline, auto-publication); per-row publication dates are not exposed, so for pairs I use the statute date (18.6.2026) and report the register row as the confirmation.
  - Limit of the source: it lists only contracts the buyer chose to extend to 2030. Contracts that simply end 30.6.2027 are NOT in it; for those the owner lists come from each in-house company's annual report or each owner's council papers (example: Savonlinna council paper lists Tiera 0.30 % and Sansia 0.07 % as under 10 %, https://savonlinna.oncloudos.com/kokous/2026874-7.PDF, from search snippet, not opened).
- **Notices**: local TED copy /bulk2/runs/prompthack-viran/ted (all notices 2023 to 27.11.2026, full text); URLs https://ted.europa.eu/en/notice/-/detail/<pub_number>.
- **Fimlab ownership**: Fimlab annual report 2025 https://fimlab.fi/wp-content/uploads/2026/03/Fimlab_Vuosikertomus_2025.pdf (checked): Pirkanmaa county holds 45.72 %; main customers Pirkanmaa, Kanta-Häme, Keski-Suomi, Pohjanmaa, Päijät-Häme; 2025 the company tendered laboratory automation equipment. Other owners' shares: from the register (Satakunta 0.44 %, Varsinais-Suomi 0.9 %, NordLab 0.9 %); the five main counties' exact shares not found (not checked).

## Measured numbers (register downloaded 28.11.2026)
- 3,313 contracts, 483 buyers, 156 in-house companies (distinct business IDs). Buyer share < 10 %: 3,080 rows; ≥ 10 %: 178; missing: 55.
- Last day of use: 30.6.2030 for 2,783 rows; earlier dates for the rest; 325 blank.
- Planned replacement: Kilpailutus 819 rows, Omistusjärjestelyn muutos 871, Oma tuotanto 57, Muu 1,566.
- Service class: ICT 2,440; other 364; finance 203; waste 81; HR 78; food 46; laundry 41; property 25; cleaning 18; logistics 11; **laboratory and imaging 6** (4 buyers; 5 are Fimlab cancer-screening contracts, 1 is occupational health).
- Largest in-house companies by rows: LapIT 867 (28 buyers), Tiera 463 (164 buyers, median share 0.13 %), Istekki 326 (42 buyers), Joki ICT 268, Monetra Oulu 155 (106 buyers), DigiFinland 128 (22 counties, 2.9 % each), Meita 89, UNA 63.
- Kilpailutus with a target date by 30.6.2028: 100 rows, 41 buyers, 19 in-house companies, EUR 46.3m. By quarter of target: 2027 Q1 6, Q2 4, Q3 8, Q4 41; 2028 Q1 13, Q2 28.
- Rate (forward, since 18.6.2026, TED only): of 291 buyer-x-service pairs planning Kilpailutus, 63 (21.6 %) already have a TED competition/planning/consultation/VEAT notice from the same buyer in the same CPV family; ICT 41/149 (27.5 %). Baselines: all 903 Finnish buyers on TED in 2025, ICT notice in the same window 15.6 %; register buyers overall (any plan) 23.3 %. So the "Kilpailutus" flag adds only ~4 points over buyer size; the family match is loose (many hits are unrelated systems). Honest reading: the register is a target list, not yet a proven trigger; the extended contracts run to 2030, so most tenders are not due yet.
- Notices on TED since 18.6.2026 whose own text cites the reform or the end of in-house status (strict regex, scripts/law_cites.py): 6 (Päijät-Häme x2, HSL, Kouvola, Tuomi; one false positive from Defence Forces). Plus notices that name an in-house incumbent: 17 (scripts/incumbent.py), several unrelated.
- Tenders with no such signal: not measured (would need all small-owner tenders on Hilma, which needs an API key; not used).

## Cases (signal = statute 519/2026 public 18.6.2026, https://www.finlex.fi/api/media/statute/1071424/mainPdf/main.pdf, unless noted; register row = State Treasury table, public by 30.9.2026)
| # | Signal date | Signal | Tender date | Tender (TED) | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | 18.6.2026 | law | 26.6.2026 | Päijät-Häme county VEAT, finance planning system bought from Meita "sidosyksikköasemaan perustuen. Hankintalain uudistuksen myötä sidosyksikköasema lakkaa." [439202-2026](https://ted.europa.eu/en/notice/-/detail/439202-2026); award [567402-2026](https://ted.europa.eu/en/notice/-/detail/567402-2026) 17.8.2026 | 8 | text names signal |
| 2 | 18.6.2026 | law; register: Sastamala holds 0.077 % of Tiera, plan Kilpailutus | 6.10.2026 | Sastamala + Punkalaidun basic IT services, text: "tällä hetkellä käytössä Tiera Oy:n ... palvelut" [688870-2026](https://ted.europa.eu/en/notice/-/detail/688870-2026) | 110 | same buyer, same object; register confirms share < 10 % |
| 3 | 18.6.2026 | law (Numera case, see inhouse-loss.md) | 26.10.2026 | Kouvola bridge VEAT finance/payroll "Hankintalain uudistamisen myötä sidosyksikköasema on päättynyt" [740280-2026](https://ted.europa.eu/en/notice/-/detail/740280-2026) | 130 | text names signal |
| 4 | 18.6.2026 | law; register: Taivassalo 0.05331 % of Tiera, Kilpailutus, target 7.1.2027 | 2.11.2026 | Taivassalo ICT basic services: "hankintalainsäädännön muuttuessa, Taivassalon on haettava itselleen uusi palveluntuottaja. Nykyinen palvelusopimus Tieran kanssa on irtisanottu, ja sopimus päättyy 30.6.2027." [757560-2026](https://ted.europa.eu/en/notice/-/detail/757560-2026) | 137 | text names signal; register row matches |
| 5 | 18.6.2026 | law; register: Jätekukko 1.0 % of Monetra Pohjois-Savo, finance, Kilpailutus by 31.12.2027 | 2.11.2026 | Jätekukko RFI, finance and payroll services [759439-2026](https://ted.europa.eu/en/notice/-/detail/759439-2026) | 137 | same buyer, same object (register) |
| 6 | 18.6.2026 | law; register: Salpaus 2.85 % of Provincia, Kilpailutus by 30.9.2027 | 6.11.2026 | Salpaus payroll services, "Nykyinen palkanlaskentapalvelujen tuottaja on Provincia Oy" [774305-2026](https://ted.europa.eu/en/notice/-/detail/774305-2026) | 141 | text names in-house incumbent; register row matches |
| 7 | 18.6.2026 | law | 10.11.2026 | Tuomi Logistiikka (hospital supplies company of several counties), cleaning supplies: "Hankintalain uudistuksesta johtuen hankinnan arvo voi sopimuskauden aikana muuttua" [782418-2026](https://ted.europa.eu/en/notice/-/detail/782418-2026) | 145 | text names signal (effect on volume, owners may leave) |
| 8 | 18.6.2026 | law; register: Sansia 0.097 % of Monetra Pohjois-Savo, finance, Kilpailutus | 17.11.2026 | Sansia DPS finance, payroll and HR services [799204-2026](https://ted.europa.eu/en/notice/-/detail/799204-2026) | 152 | same buyer, same object (register) |
| 9 | 18.6.2026 | law; register: Jyväskylä 0.4375 % of Tiera, "Tiera ICT Palvelusopimus" EUR 15.7m, use until 4.1.2028 (plan "Muu"; 7 Tiera contracts EUR 21.1m) | 20.11.2026 | Jyväskylä basic IT services, call for participation [809167-2026](https://ted.europa.eu/en/notice/-/detail/809167-2026) | 155 | same buyer, same object (register) |
| 10 | 18.6.2026 | law; register: Leppävirta 0.00335 % of Tiera, ICT | 19.11.2026 | Leppävirta IT services [804989-2026](https://ted.europa.eu/en/notice/-/detail/804989-2026) | 154 | same buyer, same object (register) |
| 11 | 18.6.2026 | law; register: Suonenjoki 1.94 % of Monetra Pohjois-Savo, finance, Kilpailutus | 23.11.2026 | Suonenjoki finance, HR and payroll services ("UUSI ILMOITUS") [811866-2026](https://ted.europa.eu/en/notice/-/detail/811866-2026) | 158 | same buyer, same object (register) |
| 12 | 18.6.2026 | law; register: Kaiku24 0.0009 % of 2M-IT, ICT, Kilpailutus by 31.12.2027 | 23.10.2026 | Kaiku24 basic IT services [733642-2026](https://ted.europa.eu/en/notice/-/detail/733642-2026) | 127 | same buyer, same object (register) |
| 13 | 18.6.2026 | law; register: Business Tampere ↔ Monetra Pirkanmaa, only a debt-collection contract (share blank), Kilpailutus by 31.12.2027 | 12.10.2026 | Business Tampere finance and HR services [702362-2026](https://ted.europa.eu/en/notice/-/detail/702362-2026) | 116 | weak: same buyer and family, the register row is collections only |
| 14 | 18.6.2026 | law; register: Pohjois-Pohjanmaa county; Esko Systems owners at 0.02 % (Etelä-Pohjanmaa, Keski-Pohjanmaa), Kainuu 0.019 % "Omistusjärjestelyn muutos" | 20.11.2026 | Sale of Esko Systems Oy (in-house patient record company) shares + client/patient information system contract [810228-2026](https://ted.europa.eu/en/notice/-/detail/810228-2026) | 155 | inferred (text calls Esko an in-house company; reason not stated in fields read) |
| 15 | 18.6.2026 | law; register: Seinäjoki education consortium 0.0031 % of Monetra Pirkanmaa, payroll software, Kilpailutus by 5.1.2027 | 19.6.2026 | HR, payroll and travel system [422458-2026](https://ted.europa.eu/en/notice/-/detail/422458-2026) | 1 | same buyer, same object; prepared under the bill (HE 2/2026), so lead from the law is not real |
| 16 | 18.6.2026 | law | 1.7.2026 | Porvoo, Lohja, Nurmijärvi, Tuusula, Vihti and others: occupational health, buyer of Keski-Uudenmaan Työterveys Oy shares chosen by tender [451170-2026](https://ted.europa.eu/en/notice/-/detail/451170-2026) | 13 | inferred (Porvoo holds 17.7 % per register; other owners' shares and reason not read) |
Numera/Sarastia pairs (HSL 656353-2026, Satakunta 678402-2026, Pori, Kerava, Riihimäki, Espoo) are in inhouse-loss.md.
Median lead of rows 2-14 from the law: 141 days (rows 1, 15, 16 left out as doubtful).

## Open predictions (public now, no tender found on TED yet)
Full list: /bulk2/runs/prompthack-viran/work/inhouse-10pct/open_predictions.csv (100 Kilpailutus rows with target ≤ 30.6.2028; column ted_notice_same_family empty = nothing yet). Short-lead examples (target in the next months):
- Kemi (Tiera 0.067 %), Microsoft CSP products, target 9.1.2027. Lopen kunta (Tiera 0.02 %), Tiera Vesseli, 12.1.2027. Hollola (Tiera 0.755 %), RPA, 30.6.2027. Kangasniemi (Tiera 0.19 %), M365 and secure mail, 30.6.2027; data management 31.12.2027. Hattula (Tiera 0.03 %), infra services EUR 1.45m, 31.12.2027. Kaskinen (Stöd Botnia 1.8 %), cleaning, 30.4.2027.
- Hirvensalmi (Monetra Keski-Suomi 0.01 %), finance and HR, 31.12.2027. Kuopio (Monetra Oulu 0.06 %), EUR 0.72m, 31.12.2027. Ähtäri (Järvinet 0.376 %), bookkeeping, 31.12.2027. Länsirannikon Työterveys (2M-IT 0.07 %), 6 ICT contracts EUR 0.94m, 31.12.2027. Järviseudun Työterveys (Istekki 0.05 %), 31.12.2027. Tuusula (Monetra Oulu 0.06 %), finance and HR EUR 4.4m, 31.12.2028.
- Heinola-led joint tender of Provincia's minority owners (from inhouse-loss.md; market dialogue 25.11.2026, tender spring 2027).
- Turku (Tiera 5.59 %), 7 Tiera ICT contracts EUR 15.0m, target 30.9.2027: TED shows a Turku ICT notice (786570-2026) but it is a municipal information system, so not counted.
Medtech and lab (window 2028-2030; these matter most to Viran's clients):
- NordLab (0.9 % of Fimlab): cervical-cancer screening (EUR 2.33m) and colorectal-cancer screening (EUR 3.49m) bought from Fimlab, plan "Oma tuotanto", "Aloitetaan seulontojen toteuttamisen suunnittelu" -> NordLab must set up HPV and FIT testing itself by 30.6.2030: expect tenders for HPV PCR / FIT analysers and reagents.
- Varsinais-Suomi county (0.9 % of Fimlab): colorectal screening EUR 2.20m, replacement not chosen. Satakunta (0.44 %): cervical EUR 0.82m and colorectal EUR 1.08m, "possible outsourcing or ownership change".
- Etelä-Savo county (0.46 % of Istekki): "Lääkintäteknologian ylläpitopalvelut" (medical device maintenance) EUR 6.5m to 30.6.2030 -> medical-technology maintenance tender (multi-vendor or OEM service).
- Etelä-Pohjanmaa county (0.04 % of Sarastia/Numera): "Lääkeautomaatit" (automated medication dispensing, SaaS) EUR 5.8m, Kilpailutus, target 9.11.2028.
- NordLab (0.2 % of Istekki): laboratory information system full service EUR 1.44m ("uusinnassa"); ISLAB (0.2 % of Istekki): laboratory system service EUR 0.34m, Kilpailutus; ISLAB (0.07 % of Servica): framework service contract EUR 3.06m, plan Muu. Servica (0.2 % of Istekki): T-DOC sterile-processing management system, Kilpailutus.
- Pohjois-Pohjanmaa county (0.63 % of LapIT): 179 ICT contracts EUR 51.7m incl. clinical system annexes (e.g. "Liite 1.179 Merivaara kuvantamisjärjestelmä", "LKS Effica Laboratorio laadunvalvonta"; the same two are also under Lapland county at 10 %), plan ownership change.
- Fimlab itself must keep >= 10 % owners only from 1.7.2029; its smaller owners (above) decide by then.

## Other countries
- No other country found with a fixed minimum ownership share for in-house awards. Sweden: LOU 3 kap. 12-17 §§ (Teckal, no minimum share); search for a 2026 Swedish proposal found none. Denmark (udbudsloven §§ 11-15), Germany (§ 108 GWB), Italy (art. 7 d.lgs. 36/2023): no minimum share as far as known; not checked today. EU Commission presented a proposal for a new procurement regulation on 9.9.2026 (from search summary); whether it changes in-house rules: not checked.
- Transferable part: any public list of in-house contracts at risk. Spain publishes "encargos a medios propios" on PLACSP; Italy's ANAC kept an in-house register under the old code. Not checked.

## Limits
- The register holds only contracts extended to 2030 (the buyer's choice). The bigger group, contracts ending 30.6.2027, has no central list; it needs owner lists per company (annual reports, council papers).
- Per-row publication date is not exposed; 30.9.2026 is the safe "public by" date.
- TED only. Small municipalities publish below EU thresholds on Hilma (API needs a key; not used), so the rate undercounts.
- Lab/imaging: 6 rows only, all Fimlab screening. ISLAB and NordLab are joint authorities (not limited companies), so the 10 % rule does not hit them as in-house providers.
- The "same family CPV" join is loose; table rows 5, 8-13 are same buyer + same service class + register plan, not text-linked.

## How to rerun
```
PY=/bulk2/runs/prompthack-viran/venv/bin/python
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/inhouse-10pct
W=/bulk2/runs/prompthack-viran/work/inhouse-10pct
mkdir -p $W/pbi
# 1. anonymous embed token from the public page, then all rows
curl -sL -A 'Mozilla/5.0' -H 'Referer: https://www.tutkihallintoa.fi/julkiset-hankinnat/poikkeuksellisesti-jatkettavat-sidosyksikkosopimukset/' \
 'https://www.tutkihallintoa.fi/wp-json/wp/v2/powerbi/ext/getReportToken?embed_type=report&group_id=60aed8b2-ec4c-4202-86e1-9531ef389f47&id=b4633140-ab6f-453d-bf4a-53e81866fa6f&dashboard_id=' > $W/pbi/token.json
$PY -I $S/pbi_models.py $W/pbi && $PY -I $S/pbi_schema.py $W/pbi   # model id, table schema
$PY -I $S/pbi_rows.py $W/pbi                                         # rows.json, rows.csv (3,313 rows)
$PY -I $S/analyze2.py $W/pbi                                         # register.parquet + summaries
# 2. TED joins (local TED copy)
$PY -I $S/ted_scan.py $W/pbi/register.parquet $W/ted_hits.parquet    # FI notices naming in-house companies
$PY -I $S/pairs.py $W/pbi/register.parquet $W/ted_hits.parquet $W/pairs.csv
$PY -I $S/law_cites.py $W/law_cites.csv                              # notices citing the reform
$PY -I $S/incumbent.py $W/ted_hits.parquet $W/pbi/register.parquet $W/incumbent.csv
$PY -I $S/rate.py $W/pbi/register.parquet                            # rate vs baseline, writes rate_hits.csv
$PY -I $S/open_preds.py $W/pbi/register.parquet $W/pbi/rate_hits.csv $W/open_predictions.csv
$PY -I $S/snip.py 757560-2026,774305-2026 'sidosyksik|Tiera|Provincia' 2   # read the text
```
