# Cyber shocks: an attack on a public body forces purchases (TED proof)

Written 28 Nov 2026, about 40 minutes of work. Everything was checked today unless marked "not checked".

## Verdict

PARTIAL. The sequence is real and public: 12 of 16 attacked bodies later published TED notices that name the attack, and the hit body buys on a timeline you can predict. But the first purchases are direct awards nobody can bid for, and without a baseline the later competitive IT tenders cannot be told apart from normal buying. Fires and floods were not tested (one flood case only).

## Rule

Day 0: a public body (hospital, municipality, research centre) confirms a ransomware or cyber attack in the press. Within days it buys incident response, EDR, crisis communication and replacement of broken systems by direct award (a VEAT notice can come before the contract; most award notices appear on TED 1 to 3 months later, median 49 days in the cleanest cases). From month 2 to 7 open tenders follow for security operations, backup, network and client hardware. In months 12 to 24 come licence, framework and data-rebuild tenders. A side effect: other tenders of the same body (even medical equipment) are delayed or rushed and say so.

Who to contact: within the first two weeks, the attacked body's IT director or CISO and its procurement unit, plus the regional IT provider or ministry (the Südwestfalen attack triggered purchases at the NRW ministry and at member towns). For medtech suppliers: the hospital's medical-technology or imaging unit when a clinical system (PACS) is named as destroyed.

## Sources

- **Signal (date X):** a news article or the body's own press release about the attack. The date is the article date, or the incident date the TED notice itself states ("Cyberangriffs am 15.03.2023", "w nocy z 7 na 8 marca 2026"). Each URL is in the cases table; the article dates were checked by fetching the pages today for Caritas (kma-online 31.01.2024), Seine-et-Marne (France 3, 08.11.2022), ÚGKK (touchit.sk, 09.01.2025), Greiz (borncity 16.11.2026), CHU Guadeloupe (Clubic 23.11.2026), AZ Monica (Wikipedia). The others come from the date in the URL or the TED notice text; their pages were not fetched (not checked).
- **Tender (date Y):** TED search API, `POST https://api.ted.europa.eu/v3/notices/search`, expert query `FT ~ (term)` (full text, one term per FT clause; `FT ~ (a OR b)` returns 0, so use `FT ~ (a) OR FT ~ (b)`). Fields used: publication-number, publication-date, notice-type, procedure-type, buyer-name, classification-cpv, direct-award-justification-text-proc, procedure-justification. The date is the TED publication date.
- **Terms searched, 2021 to today:** fr cyberattaque, cyber-attaque, attaque informatique, rançongiciel; de Cyberangriff(s), Hackerangriff(s), Cyber-Angriff, Cybervorfall; es ciberataque(s), ataque informático, ciberincidente; it attacco informatico, attacco hacker; en cyber attack, cyberattack, cyber incident; fi/sv/no/da kyberhyökkäys, tietomurto, cyberattacken, IT-attack, dataangrep, cyberangreb; nl cyberaanval; pl/cs/hu/ro cyberatak, atak hakerski, kybernetický útok, kibertámadás. Plus buyer-name queries per incident.

## Measured numbers

- Full-text sweep: 2,222 TED notices (2021 to Nov 2026) contain an attack word in 8 language groups. Most are ordinary security purchases. 143 also contain an urgency or incident phrase; about 15 bodies' notices name a specific attack on themselves (or on their IT provider).
- 16 incidents followed by buyer (15 historical plus AZ Monica as a forward check):
  - **A TED notice names the attack: 12 of 16** (HSE, Südwestfalen-IT, Helmholtz Munich, Caritas Dominikus, Bezirkskliniken Mittelfranken, Klinikum Lippe, Sevilla, Elche, Seine-et-Marne, La Réunion, Szczecin SPWSZ, ÚGKK). Not found: Anhalt-Bitterfeld 2021, Hospital Clínic Barcelona 2023, Kalix 2024, AZ Monica 2026.
  - Days from incident to the first TED notice naming it: 36, 44, 49, 51, 65, 68, 198, 211, 587, 638, 716, 1073. **6 of 12 within 70 days**; median 133. The long ones are rebuild work (Seine-et-Marne building surveys at +716 days) or award notices published late (La Réunion +638).
  - Direct or negotiated award without a call (IT CPV) by the hit body within 180 days: 11 of 16, some unrelated to the attack (Seine-et-Marne +64 was photocopiers) (HSE +49, Caritas +36, Südwestfalen +38, Helmholtz +19, Mittelfranken +59, Lippe +129, Seine-et-Marne +64, Szczecin +11, ÚGKK +164, Clínic +106, Kalix +61; Sevilla only at +240, Elche, Réunion, Anhalt, AZ Monica none in that window).
  - A competitive IT tender (open, restricted or negotiated with a call) by the hit body within 12 months: 11 of 16. **No baseline was measured**, so this is not shown to be caused by the attack; big bodies tender IT all the time. Only 4 of those calls name the attack in their text (Helmholtz, Caritas, Szczecin, Sevilla's award).
- Ripple effect, one case: the Südwestfalen-IT attack (over 100 municipalities hit, per borncity) led to a VEAT by the NRW ministry (+80 days) and a VEAT by member town Arnsberg (+119 days), both naming it.

## Cases

Signal URL = attack report; tender URL = TED. Days = tender publication minus incident date.

| Body | Signal date | Signal URL | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|
| HSE Ireland, health service (Conti ransomware) | 2021-05-14 | https://en.wikipedia.org/wiki/Health_Service_Executive_ransomware_attack | 2021-07-02 | https://ted.europa.eu/en/notice/-/detail/332359-2021 | 49 | tender text names the signal ("Cyber Attack Measure"; text describes the 14 May 2021 attack); direct award |
| HSE Ireland | 2021-05-14 | https://en.wikipedia.org/wiki/Health_Service_Executive_ransomware_attack | 2021-07-09 | https://ted.europa.eu/en/notice/-/detail/348438-2021 | 56 | tender text names the signal (data-security software, direct award) |
| Südwestfalen-IT, municipal IT provider for 72 municipalities | 2023-10-30 | https://borncity.com/blog/2023/11/06/cyberangriff-auf-sdwestfalen-it-trifft-mindestens-103-kommunen/ | 2023-12-13 | https://ted.europa.eu/en/notice/-/detail/755867-2023 | 44 | tender text names the signal (crisis communication, direct award) |
| Südwestfalen-IT | 2023-10-30 | https://borncity.com/blog/2023/11/06/cyberangriff-auf-sdwestfalen-it-trifft-mindestens-103-kommunen/ | 2023-12-26 | https://ted.europa.eu/en/notice/-/detail/788511-2023 | 57 | tender text names the signal (EDR platform service, direct award) |
| Südwestfalen-IT | 2023-10-30 | https://borncity.com/blog/2023/11/06/cyberangriff-auf-sdwestfalen-it-trifft-mindestens-103-kommunen/ | 2024-02-02 | https://ted.europa.eu/en/notice/-/detail/71770-2024 | 95 | tender text names the signal (incident response, direct award) |
| NRW ministry MHKBD (ripple: buys for municipalities after SIT attack) | 2023-10-30 | https://borncity.com/blog/2023/11/06/cyberangriff-auf-sdwestfalen-it-trifft-mindestens-103-kommunen/ | 2024-01-18 | https://ted.europa.eu/en/notice/-/detail/34356-2024 | 80 | tender text names the signal (VEAT, published BEFORE contract: "angesichts des Ransomware-Angriffs auf die Südwestfalen-IT") |
| Stadt Arnsberg (ripple, SIT member) | 2023-10-30 | https://borncity.com/blog/2023/11/06/cyberangriff-auf-sdwestfalen-it-trifft-mindestens-103-kommunen/ | 2024-02-26 | https://ted.europa.eu/en/notice/-/detail/116161-2024 | 119 | tender text names the signal (VEAT security software; cites ministry letter of 15.11.2023) |
| Helmholtz Munich (research centre, labs) | 2023-03-15 | https://borncity.com/blog/2023/03/25/mnchener-helmholtz-zentrum-durch-cyberangriff-lahm-gelegt/ | 2023-05-22 | https://ted.europa.eu/en/notice/-/detail/302701-2023 | 68 | tender text names the signal (hardware, "Aufgrund eines Cyberangriffs am 15.03.2023") |
| Helmholtz Munich | 2023-03-15 | https://borncity.com/blog/2023/03/25/mnchener-helmholtz-zentrum-durch-cyberangriff-lahm-gelegt/ | 2023-11-29 | https://ted.europa.eu/en/notice/-/detail/725419-2023 | 259 | tender text names the signal (M365 post-cyberattack support, award of open procedure) |
| Helmholtz Munich | 2023-03-15 | https://borncity.com/blog/2023/03/25/mnchener-helmholtz-zentrum-durch-cyberangriff-lahm-gelegt/ | 2024-04-18 | https://ted.europa.eu/en/notice/-/detail/230701-2024 | 400 | tender text names the signal (competitive call: first-level support) |
| Caritas-Klinik Dominikus Berlin (hospital) | 2024-01-31 | https://www.kma-online.de/aktuelles/it-digital-health/detail/cyberangriff-auf-caritas-klinik-dominikus-in-berlin-51460 | 2024-03-07 | https://ted.europa.eu/en/notice/-/detail/138886-2024 | 36 | tender text names the signal (PACS imaging archive replaced by direct award: "bisherige PACS unbrauchbar") |
| Caritas-Klinik Dominikus Berlin | 2024-01-31 | https://www.kma-online.de/aktuelles/it-digital-health/detail/cyberangriff-auf-caritas-klinik-dominikus-in-berlin-51460 | 2024-07-01 | https://ted.europa.eu/en/notice/-/detail/389973-2024 | 152 | tender text names the signal (open call: client hardware framework) |
| Bezirkskliniken Mittelfranken (psychiatric hospitals) | 2024-01-27 | https://borncity.com/blog/2024/01/30/cyberangriff-auf-bezirkskliniken-mittelfranken-daten-abgezogen-it-seit-27-1-2024-offline/ | 2025-07-09 | https://ted.europa.eu/en/notice/-/detail/447443-2025 | 529 | same buyer and same object (open call: Palo Alto network security extension); inferred |
| Bezirkskliniken Mittelfranken | 2024-01-27 | https://borncity.com/blog/2024/01/30/cyberangriff-auf-bezirkskliniken-mittelfranken-daten-abgezogen-it-seit-27-1-2024-offline/ | 2025-09-05 | https://ted.europa.eu/en/notice/-/detail/579629-2025 | 587 | tender text names the signal (VEAT Microsoft EA, "Hackerangriffs am 27.01.2024") |
| Klinikum Lippe (hospital) | 2022-11-29 | https://www.klinikum-lippe.de/teilausfall-der-it-systeme/ | 2023-04-11 | https://ted.europa.eu/en/notice/-/detail/218493-2023 | 133 | same buyer and same object (open call: network infrastructure); inferred |
| Klinikum Lippe | 2022-11-29 | https://www.klinikum-lippe.de/teilausfall-der-it-systeme/ | 2025-11-06 | https://ted.europa.eu/en/notice/-/detail/735160-2025 | 1073 | tender text names the signal (patient portal delayed: systems "vollständig neu aufgesetzt") |
| Ayuntamiento de Sevilla | 2023-09-05 | https://www.andaluciainformacion.es/articulo/sevilla/nuevo-ataque-informatico-al-ayuntamiento-de-sevilla/202309051409522530101.html | 2023-11-10 | https://ted.europa.eu/en/notice/-/detail/684193-2023 | 66 | same buyer and same object (open call: PCs and monitors); its award 171293-2024 names the attack |
| Ayuntamiento de Sevilla | 2023-09-05 | https://www.andaluciainformacion.es/articulo/sevilla/nuevo-ataque-informatico-al-ayuntamiento-de-sevilla/202309051409522530101.html | 2024-03-21 | https://ted.europa.eu/en/notice/-/detail/171293-2024 | 198 | tender text names the signal ("Como consecuencia del ciberataque sufrido ... 05 de septiembre") |
| Ayuntamiento de Elche | 2025-08-25 | https://teleelx.es/2025/08/25/el-ayuntamiento-de-elche-sufre-un-ataque-informatico-y-continua-su-atencion-de-forma-presencial/ | 2025-10-29 | https://ted.europa.eu/en/notice/-/detail/714700-2025 | 65 | tender text names the signal (urgent procedure: liability insurance, not IT) |
| Département de Seine-et-Marne | 2022-11-06 | https://france3-regions.franceinfo.fr/paris-ile-de-france/seine-et-marne/cyberattaque-le-departement-de-seine-et-marne-victime-d-une-attaque-informatique-2650740.html | 2024-10-22 | https://ted.europa.eu/en/notice/-/detail/639542-2024 | 716 | tender text names the signal (building surveys to rebuild the plans database "suite à la cyberattaque") |
| Département de La Réunion | 2024-11-14 | https://www.memento.fr/article_14-11-2024-le-departement-de-la-reunion-touche-par-une-cyberattaque-des-mesures-prises-pour-limiter-les-impacts | 2026-08-14 | https://ted.europa.eu/en/notice/-/detail/564626-2026 | 638 | tender text names the signal (EDR antivirus, urgent direct order; award notice published late) |
| SPWSZ Szczecin regional hospital | 2026-03-08 | https://crn.pl/aktualnosci/cyberatak-na-szpital-wojewodzki-w-szczecinie/ | 2026-04-28 | https://ted.europa.eu/en/notice/-/detail/290460-2026 | 51 | tender text names the signal (medical furniture and equipment tender, attack cited as cause of delay) |
| SPWSZ Szczecin regional hospital | 2026-03-08 | https://crn.pl/aktualnosci/cyberatak-na-szpital-wojewodzki-w-szczecinie/ | 2026-05-28 | https://ted.europa.eu/en/notice/-/detail/366570-2026 | 81 | tender text names the signal (open call: IT hardware and software) |
| SPWSZ Szczecin regional hospital | 2026-03-08 | https://crn.pl/aktualnosci/cyberatak-na-szpital-wojewodzki-w-szczecinie/ | 2026-06-03 | https://ted.europa.eu/en/notice/-/detail/379534-2026 | 87 | tender text names the signal (direct award: EDR plus backup "cyber bunker") |
| ÚGKK Slovak land registry | 2025-01-05 | https://touchit.sk/kyberneticky-utok-na-kataster-udaje-obnovime-ale-kedy-to-nevieme/682598/ | 2025-06-18 | https://ted.europa.eu/en/notice/-/detail/394628-2025 | 164 | same buyer and same object (direct award: restoring IS services); inferred |
| ÚGKK Slovak land registry | 2025-01-05 | https://touchit.sk/kyberneticky-utok-na-kataster-udaje-obnovime-ale-kedy-to-nevieme/682598/ | 2025-08-04 | https://ted.europa.eu/en/notice/-/detail/508539-2025 | 211 | tender text names the signal ("závažného kybernetického bezpečnostného incidentu", direct award) |
| Hospital Clínic Barcelona | 2023-03-05 | https://www.redseguridad.com/actualidad/clinic-barcelona-sufre-ciberataque-que-impide-atender-urgencias_20230306.html | 2023-06-19 | https://ted.europa.eu/en/notice/-/detail/363320-2023 | 106 | same buyer and same object (direct award: backup or recovery software); inferred, text not checked |

Best three for Viran's clients:
1. **Caritas-Klinik Dominikus, Berlin**: attack reported 31 Jan 2024; the hospital's PACS imaging archive was destroyed and replaced by a direct award to Phönix-PACS, TED 138886-2024 on 7 Mar 2024 (+36 days); open call for client hardware followed, TED 389973-2024 (+152), both naming the attack.
2. **SPWSZ Szczecin regional hospital**: attack 7/8 Mar 2026; the hospital's medical furniture and equipment tender TED 290460-2026 (+51) and 14 more tenders cite the attack as force majeure for delays; direct award for EDR plus backup bunker TED 379534-2026 (+87).
3. **Helmholtz Munich (research labs)**: attack 15 Mar 2023; hardware award TED 302701-2023 (+68), post-attack M365 rebuild TED 725419-2023 (+259) and support call TED 230701-2024 (+400) all name the attack date.

## Open predictions

| Body | Incident (public) | Source | TED so far | Expected |
|---|---|---|---|---|
| Kreiskrankenhaus Greiz-Ronneburg, Thuringia (hospital, emergency department closed, ransom letter) | 15 Nov 2026 (published 16 Nov) | https://borncity.com/blog/2026/11/16/cyberangriff-auf-kreiskrankenhaus-greiz-ronneburg-nov-2026/ | 1 notice for the buyer since Jan 2026 (content not checked) | Emergency direct awards now (incident response, EDR, backup, client hardware). On TED as award notices or VEAT by about Dec 2026 to Feb 2027 (+35 to +95 days). Competitive security, network or hardware call Jan to Jun 2027. |
| CHU de Guadeloupe (university hospital, white plan, entry via an IT supplier) | about 21 Nov 2026 (Clubic, 23 Nov) | https://www.clubic.com/actualite-640504-guadeloupe-le-chu-frappe-par-une-cyberattaque-massive-le-plan-blanc-declenche.html | buyer query for "Guadeloupe" since Jun 2026 returned nothing matching the CHU (not checked further) | Same windows. French rule: urgent direct order (R2122-1) first, award notice published late (La Réunion took 21 months). |
| AZ Monica, Antwerp (hospital) | 13 Jan 2026 | https://en.wikipedia.org/wiki/2026_Belgian_hospital_cyberattack | 8 notices since, all medical supplies; no IT or security tender in 10 months | Currently a miss. Keep as a test: if no IT call by Jan 2027, the 12-month window fails for it. |
| SPWSZ Szczecin | 7/8 Mar 2026 | https://crn.pl/aktualnosci/cyberatak-na-szpital-wojewodzki-w-szczecinie/ | 15+ notices name the attack | Delayed KPO equipment tenders keep coming (last one TED 808054-2026 on 20 Nov 2026). |

4 open predictions; 2 short-lead (Greiz, Guadeloupe).

## Other countries

- The same text pattern exists wherever award notices carry a free-text justification: all of TED (EU, EEA, Switzerland, North Macedonia). Found in DE, IE, ES, FR, PL, SK, AT in this sweep.
- Incident sources by country (not checked unless stated): Germany konbriefing.com list and borncity.com (used here); France lemagit.fr weekly "Cyberhebdo", cyberattaque.org; Poland cyberdefence24.pl; UK: Find a Tender (British Library Oct 2023, Synnovis Jun 2024) not checked; US: the HHS OCR breach portal is a dated official register of hospital breaches, a better signal source than news (not checked); Japan: hospital ransomware (for example Osaka General Medical Center 2022) not checked.

## Limits

- Signal date is news, not a register. Collecting it automatically needs a news feed (konbriefing, lemagit, borncity) per country; I did it by hand for 16.
- The fastest purchases are direct awards. A supplier sees them on TED 1 to 3 months after the money is spent. The supplier value is in the call within days, or in the open tenders 2 to 7 months later.
- No baseline for "competitive IT tender within 12 months" (attacked bodies were not compared with similar bodies). Rates above are descriptive.
- Buyer-name matching is fuzzy: "Hospital Clínic" also matched Valencia's Hospital Clínico; "Seine-et-Marne" was filtered to "Département".
- Fires, floods and building closures were not tested. One flood example: Stadt Altena tenders TED 703860-2023 and 706576-2023 (Nov 2023) cite the July 2021 floods, 28 months later.
- Instrument and medtech link is thin: one PACS replacement (Caritas) and delayed equipment tenders (Szczecin). Not a lab-instrument signal.

## How to rerun

```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/cyber-shocks
PY=/bulk2/runs/prompthack-viran/venv/bin/python
$PY -I q.py 'FT ~ (cyberattaque) OR FT ~ ("attaque informatique")' 3000      # cached in /bulk2/runs/prompthack-viran/work/cyber-shocks/ted-cache
$PY -I load.py                                                                  # merges cache -> /bulk2/runs/prompthack-viran/work/cyber-shocks/rows.json
$PY -I buyers.py '[["Kreiskrankenhaus Greiz","20260101"]]'                      # buyer-name query
$PY -I timeline.py                                                              # incidents.json -> timeline.json, prints days to first IT / direct award / call
$PY -I show.py 'buyer-name ~ ("AZ Monica") AND publication-date >= 20250101'
```
