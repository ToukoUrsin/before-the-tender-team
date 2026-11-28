# Care-queue breach -> purchased-capacity tender (care guarantee / hoitotakuu / vårdgaranti)

Researcher: care-queues. Written 28 Nov 2026. Everything below was checked on 28 Nov 2026 unless marked "not checked".

## Verdict

PARTIAL: the breach orders are public and exactly dated, and fined counties do open purchased-care procedures soon after (best case: 36 days). But counted over all Finnish TED notices, fined counties tendered no more after the fines than before, or than counties that were not fined. So the signal tells you which specialties to watch, not whether a tender will come. Weak for instrument makers; fits imaging, endoscopy and surgery services.

## Rule

1. When the supervisor (FI: Valvira, since 1.1.2026 Lupa- ja valvontavirasto LVV; AVI for primary and dental care) orders a wellbeing county to bring non-urgent care within the legal 6-month limit, especially with a conditional fine (uhkasakko), flag that county's purchased-service procedures (ostopalvelu supplier registers, DPS, voucher rules) in the specialties named in the decision for the next 3-12 months.
2. Raise confidence when the decision names a specialty that still breaches (e.g. eye diseases, surgery, dental) and the county board approves a queue-clearing budget (e.g. Pohde EUR 10m, 4 Nov 2025).

Who to contact: the county's procurement unit (or its procurement company: Tuomi Logistiikka for Pirkanmaa/Kanta-Häme, Hansel, KuntaHankinnat) and the chief medical officer named in the decision (hallintoylilääkäri). For imaging-service providers: the county's imaging unit (kuvantaminen) and its DPS.

## Sources

| Source | URL | Date field / how we know it was public |
|---|---|---|
| Valvira decisions (PDF, Dnro + date in header) | e.g. Keski-Suomi decision Dnro V/14936/2025, dated 8.10.2025: https://hyvaks-d10julk.oncloudos.com/kokous/2025262-8-73056.PDF (copy filed in the county's own minutes) | Decision date printed on page 1; Valvira press coverage the next day (Kaleva 9.10.2025) |
| Valvira / LVV press releases on STT | https://www.sttinfo.fi/uutishuone/69821631/lupa--ja-valvontavirasto (LVV); Valvira publisherId 69818750; AVI 69818103 | STT shows publication timestamp (e.g. "1.7.2026 12:00 EEST") |
| Press (secondary) | Kaleva 9.10.2025 https://www.kaleva.fi/valvira-asetti-kolmen-miljoonan-uhkasakon-pohteell/11804334 ; MTV 21.3.2024 https://www.mtvuutiset.fi/artikkeli/valviralta-sapiskaa-useiden-alueiden-erikoissairaanhoidolle-kiireettomaan-hoitoon-paasy-mattaa/8902576 | Article timestamps |
| Underlying metric (not used yet) | THL hoitoonpääsy statistics, Sotkanet | Not checked today |
| Tenders | TED (API + PDF), Hilma via Viran dataset | Publication date on notice |

Signal register (dated, Finland, specialised care, 6-month limit):

| Date | Body | Action | URL |
|---|---|---|---|
| 2024-03-20 (decision) / 2024-03-21 (press) | Valvira -> 14 counties + HUS (Etelä-Pohjanmaa, Kainuu, Kanta-Häme, Keski-Pohjanmaa, Keski-Suomi, Lappi, Pirkanmaa, Pohjanmaa, Pohjois-Karjala, Pohjois-Pohjanmaa, Pohjois-Savo, Päijät-Häme, Satakunta, Varsinais-Suomi); Etelä-Savo, Kymenlaakso only urged | order, deadline 31.3.2025 | MTV link above; Keski-Suomi Dnro V/25422/2023 cited in V/14936/2025 |
| 2025-10-08 (decision) / 2025-10-09 (press) | Valvira -> 9 counties + HUS with fines: HUS 8.5m, Varsinais-Suomi 3.5m, Pohjois-Pohjanmaa 3m, Keski-Suomi 2m, Pohjois-Karjala 2m, Päijät-Häme 1m, Kainuu 0.25m, also Kanta-Häme, Pohjois-Savo, Satakunta; deadline 30.4.2026 | uhkasakko | Kaleva link; yle 74-20187564 (Kainuu); STT 71519714 (Päijät-Häme) |
| 2025-11-06 | Valvira -> Keski-Pohjanmaa (Soite) 500k, deadline 29.5.2026 | uhkasakko | https://www.sttinfo.fi/tiedote/71586140 |
| 2025-07-04 | Länsi- ja Sisä-Suomen AVI -> Pirkanmaa, adult dental, ~7,700 Tampere residents > 6 months (Feb 2025) | huomautus | https://yle.fi/a/74-20171128 |
| 2025-12-10 | LSAVI -> Pohjanmaa, dental, 800k, deadline 10.8.2026 | uhkasakko | https://www.sttinfo.fi/tiedote/72333207 |
| 2026-07-01 | LVV: fines kept for HUS (3m), Keski-Suomi (650k), Pohjois-Karjala (550k); report by 15.10.2026 | revised uhkasakko | https://www.sttinfo.fi/tiedote/72172450 |
| 2026-07-01 | LVV: Kanta-Häme compliant (from >1,000 to 25 patients), used "palveluseteleitä ja ostopalveluja" | closed | https://www.sttinfo.fi/tiedote/72175545 |
| 2026-07-01 (approx.) | LVV: Pohde compliant, supervision ends | closed | https://www.sttinfo.fi/tiedote/72175412 (not opened) |

## Measured numbers

TED API pull: buyer-country=FIN, CPV 85*, published since 2023-01-01: 4,705 notices. Kept contract and change notices from the 18 wellbeing counties or HUS that run specialised care, CPV 851/852, with purchased-care words in the title (ostopalvelu, supplier register, surgery, imaging, eye, endoscopy, dental, specialist): 378 notices (script rate_fi.py).

| Signal | Group | Bodies with at least 1 notice in the 12 months after | Notices in the 12 months after | Notices in the 12 months before |
|---|---|---|---|---|
| Valvira fines 8-9 Oct 2025 (plus Soite 6 Nov 2025) | fined (11) | 10/11 | 54 | 53 |
| same | not fined (7) | 7/7 | 53 | 51 |
| Valvira orders 20 Mar 2024 | ordered (15) | 15/15 | 91 | 81 |
| same | not ordered (3) | 3/3 | 10 | 7 |

Reading: no measurable uplift in the count of TED notices. Every county issues purchased-care notices all the time, so "a tender follows" is near 100% with or without the signal: no lift. The value is in the specialty and the timing (cases 1-3), not the rate. The opposite question (tenders with no signal) is moot for the same reason. Not done: counting by the specialty named in each decision, which would need the 15 decision PDFs.

## Cases

| # | Signal date | Signal URL | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | 2025-10-09 (press date; decision date not checked) Valvira fine EUR 3m on Pohjois-Pohjanmaa (Pohde), deadline 30.4.2026; 2025-11-04 board proposes EUR 10m to clear queues | https://www.kaleva.fi/valvira-asetti-kolmen-miljoonan-uhkasakon-pohteell/11804334 (9.10.2025) ; https://www.kaleva.fi/aluehallitus-esittaa-hoitojonojen-purkamiseen-10-m/12382127 | 2025-11-14 TED contract notice "Somaattisen erikoissairaanhoidon hankinta", supplier register, class 1 surgery: joint replacement, eye, ENT, GI, hernia, urology, spine. Its contract annex is titled "Somaattisen erikoissairaanhoidon hoitojonon purun hankinta 2026 / PPHVADno-2025-764" | https://ted.europa.eu/en/notice/-/detail/754760-2025 ; annex https://pohde.cloudnc.fi/download/noname/{2dcfa73b-2474-4535-8901-37c8babb0ada}/44321 | 36 (10 after the board) | tender documents name the signal ("hoitojonon purku"); same buyer |
| 2 | same fine on Pohde, 2025-10-09 | Kaleva 11804334 | 2025-10-30 TED: reporting service for mammography screening, body CT and X-ray, Oulu area (OYS imaging) | https://ted.europa.eu/en/notice/-/detail/716558-2025 | 21 | inferred (same buyer; imaging not named in the fine) |
| 3 | 2025-10-08 Valvira decision Dnro V/14936/2025 on Keski-Suomi: 1,392 patients over 6 months, "myös silmätaudeissa" (eye diseases too), fine EUR 2m | https://hyvaks-d10julk.oncloudos.com/kokous/2025262-8-73056.PDF | 2026-06-12 change notice to the specialist purchase register (EUR 21.3m): "Lisätty mahdollisiin ostettaviin palveluihin silmätautien erikoislääkärit" (eye specialists added to what can be bought) | https://ted.europa.eu/en/notice/-/detail/402706-2026 | 247 | same buyer, same specialty |
| 4 | 2025-10-09 Valvira fine on Kanta-Häme; Kanta-Häme later says it used vouchers and purchased services | Kaleva 11804334 ; https://www.sttinfo.fi/tiedote/72175545 | 2026-05-06 award notice: imaging DPS call-off "Magneettitutkimuspalvelu" for Pirkanmaa (the DPS is shared with Kanta-Häme), 1,100-1,500 MRI scans a year, EUR 245k | https://ted.europa.eu/en/notice/-/detail/311188-2026 | 209 | inferred |
| 5 | 2025-07-04 AVI reprimand (huomautus) to Pirkanmaa, adult dental care, about 7,700 Tampere residents waiting over 6 months; the county "aikoo kilpailuttaa suun terveydenhuollon ostopalvelut" (plans to tender dental purchased services) | https://yle.fi/a/74-20171128 | 2026-08-24 award decision: 7 dental providers for 4 years from 2027, "hoitotakuun määräajoissa pysymisen varmistamiseksi" (to keep within the care-guarantee deadlines) | https://www.sttinfo.fi/tiedote/72257194 (TED or Hilma notice not found) | 416 to award | same buyer, same object; the tender news names the care guarantee |
| 6 | Sweden: Region Skåne, low compliance with the 90-day care guarantee (vårdgaranti); EY audit Nov 2025 (not opened) | not checked | 2026-05-27 TED notice titled "Vårdgaranti", Region Skåne, CPV 85100000; previous cycle awarded in TED 503222-2024 (2024-08-22) | https://ted.europa.eu/en/notice/-/detail/361428-2026 ; https://ted.europa.eu/en/notice/-/detail/503222-2024 | not measured | the tender title is the legal guarantee itself; recurring |
| 7 | UK: East Suffolk and North Essex NHS FT, DM01 diagnostic 6-week standard. The notice itself says "risking a breach of the DM01 target" and MRI demand grew 23% | DM01 provider data: not checked (england.nhs.uk returned a bot wall, HTTP 202) | 2025-09-08 FTS "Radiology Insourcing", contract value raised from GBP 1.7m by GBP 400k | https://www.find-tender.service.gov.uk/Notice/054679-2025 | n/a | tender text names the signal |
| 8 | UK: York and Scarborough NHS FT, endoscopy backlog | not checked | 2025-09-29 FTS "Provision of Insourced Endoscopy Services", "to assist in backlog clearance and reduction to patient waiting lists" | https://www.find-tender.service.gov.uk/Notice/060533-2025 | n/a | tender text names the signal |
| 9 | UK: Somerset NHS FT, endoscopy waiting list | not checked | 2025-05-14 FTS "Provision of Endoscopy Procedures ... for patients on the endoscopy waiting list" | https://www.find-tender.service.gov.uk/Notice/021128-2025 | n/a | tender text names the signal |

Only cases 1-5 are full dated pairs. In 6-9 the tender text names the waiting-time problem, but the dated statistic was not fetched.

## Open predictions

Short lead (weeks): LVV must now decide whether to impose the fines. The counties' reports were due 15.10.2026 (STT 72172450, 1.7.2026). A decision to impose, or a new order, is the next dated signal.
- HUS: fine EUR 3m still pending; 1,760 joint-replacement patients over 6 months at end Nov 2025 (STT 71727895). HUS chose an in-house route (Tekonivelsairaala Orton from 1.4.2026), so a new tender is not certain. Watch HUS purchased surgery and imaging until Q2 2027.
- Keski-Suomi: fine EUR 650k pending; eye diseases still the biggest backlog (173 patients over 6 months in June 2026, STT 72174790), bought "palveluseteliostoilla ja ostoilla muista sairaloista" (with service vouchers and from other hospitals). Expect eye-care vouchers or register call-offs, Dec 2026 to Mar 2027.
- Pohjois-Karjala (Siun sote): fine EUR 550k pending; 2026-10-26 TED 737846-2026 buys a surgery management system (not capacity). Expect purchased specialised care, Dec 2026 to Q2 2027.

## Other countries

- Sweden: vårdgaranti (90 days); data at SKR "Väntetider i vården"; regions tender "Vårdgaranti" contracts (Region Skåne example above).
- UK England: RTT 18-week and DM01 6-week diagnostic standards, monthly by trust (NHS England statistics, fixed release calendar); trusts buy insourcing / mobile MRI and endoscopy on Find a Tender (e.g. FTS 054679-2025, 063463-2025, 021128-2025; not paired yet).
- Norway, Denmark: legal waiting-time rights (pasientrettigheter, udredningsret); not checked.

## Limits

- Most Finnish follow-up purchases are vouchers or call-offs under existing registers/DPS, invisible as new contract notices; TED catches only the register setup and change notices.
- The signal is regional and broad (whole specialised care), the tender is specialty-specific; linking needs the specialty named in the decision.
- Services, not equipment: for Viran's instrument clients only imaging/lab services fit.

## How to rerun

- python -I /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/care-queues/ted_fi.py fi_health85 'buyer-country=FIN AND classification-cpv=85* AND publication-date>=20230101'  (TED API, about 20 pages at 2 s each, back off on 429)
- python -I /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/care-queues/rate_fi.py  (the rate table)
- python -I /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/care-queues/show.py <pub numbers>  (descriptions)
- Scripts: /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/care-queues/ (q2.py dataset keyword scan; fi_ds.py Finnish health purchases in Viran dataset; ted_fi.py TED API pull, cached to /bulk2/runs/prompthack-viran/work/care-queues/ted/).
- Run: /bulk2/runs/prompthack-viran/venv/bin/python -I <script>
