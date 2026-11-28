# Central purchasing bodies' own tender calendars (Italy: Consip, Intercent-ER)

Researcher: cpb-calendars, 28 Nov 2026. Measured today unless marked "not checked". Time box 40 min, so only 2 bodies were measured in depth.

## Verdict
**PROVEN for Italy (Consip national + Intercent-ER regional); other countries not checked.** Consip's "Piano Gare" named 14 medical/health framework tenders a median 197 days before the TED contract notice (2025 and 2026 plans, 15 of 16 planned health rows became a notice, 3 still open and due in Q4 2026). In 9 of 14 pairs Consip filed no prior information notice at all, and where it did, the plan came a median ~120 days before the PIN. Intercent-ER's quarterly "Programmazione gare" (March 2026 version): 30 of 58 rows due by Q3 were published by 21 Oct, median 97 days after the plan, median 14 days after the planned quarter end; 10 checked TED pairs below.

## Rule
1. A row in a central purchasing body's published tender plan (Consip Piano Gare, Intercent-ER Programmazione gare) with status P/"Programmata" and a planned quarter Q means: a contract notice from that body for that object in quarter Q, or one quarter later (Consip: 9 of 14 on time or early, 5 slipped about one quarter; Intercent-ER: 12 of 30 on time, median slip 14 days). Each quarterly update that turns "P" into a date is the confirmation; a row that disappears is dead (9 of 58 at Intercent-ER).
2. Read the plan as a diff: rows that keep the same quarter across two updates are high confidence; rows pushed twice (Intercent-ER "Sistemi infusionali 3": Q2 -> Q4) are lower.

**Who to contact:** in Italy the hospital does not tender these devices itself. For a national framework (CT, MRI, PET/CT, gamma camera, ultrasound, angiography, mammography) the contact is Consip's Sanità/Medical Devices category team and the market consultations ("Market Day", "Tavoli operativi") Consip lists in the same plan; the specification is written between the plan row and the PIN. For Emilia-Romagna, Intercent-ER's Area Dispositivi medici e tecnologie (the RUP per row is printed in the plan; organisations only here) plus the clinical users at the Area Vasta hospitals named in the Masterplan.

## Sources
| Body | URL | Fields | How the date is known |
|---|---|---|---|
| Consip, Piano Gare 2025 (first version) | https://www.consip.it/sites/default/files/documenti/Piano%20gare%202025.pdf (archive: https://web.archive.org/web/20250127220215/https://www.consip.it/sites/default/files/documenti/Piano%20gare%202025.pdf) | per filiera: initiative, column of the planned quarter with P (bando) / Pre (prior information) / A (activation); later updates replace P with the actual date dd-mm | PDF CreationDate 2025-01-27 and an Internet Archive capture of the same day (2025-01-27 22:02 UTC) |
| Consip updates 2025 | ..._aggiornamento%2031%20marzo.pdf (archive 2025-04-02), Pubblicazione%20Piano%20gare%202025%20al%2010%20luglio_0.pdf (archive 2025-07-11), Pubblicazione%20Piano%20gare%202025%20al%2010%20ottobre.pdf (PDF 2025-10-13) | same | PDF date + archive capture |
| Consip, Piano Gare 2026 + Q1/Q2/Q3 updates | https://www.consip.it/sites/default/files/documenti/Piano%20Gare%202026_1.pdf (PDF 2026-02-16); ...%20-%20aggiornamento%20al%20I%20trimestre_0.pdf (PDF 2026-04-29, archived 2026-08-12); ...%20-%20aggiornamento%20al%20II%20trimestre.pdf (PDF 2026-07-27, archived 2026-08-12); ...%20-%20aggiornamento%20al%20III%20trimestre_20261022.pdf (PDF 2026-10-23, archived 2026-11-14) | same; Medical Devices and Digital Healthcare pages | PDF CreationDate (document date; the 2026 base file itself is not in the archive, so 2026-02-16 is a document date, not an archive date) |
| Intercent-ER (Emilia-Romagna soggetto aggregatore), Programmazione gare 2026 | page https://intercenter.regione.emilia-romagna.it/agenzia/programmazione-attivita/programmazione-gare ; March version https://web.archive.org/web/20260420070259/https://intercenter.regione.emilia-romagna.it/agenzia/programmazione-attivita/programmazione-gare/ic-programmazione-2026_20260312.pdf/@@download/file ; live (Oct 2026) same path without archive | Id IC, title, Stato (Programmata/Bandita/Aggiudicata/Attivata), Indizione (planned quarter or actual date), aggiudicazione, attivazione, DPCM flag, RUP | Plan approved by Determina 141 of 2026-02-26; file name 20260312; PDF CreationDate 2026-03-20; archive capture 2026-04-20. Lead below counts from 2026-03-20 (document date); the archive-proven lower bound is 31 days less |
| Emilia-Romagna health Masterplan 2026-2028 (all health tenders: Intercent-ER, Area Vasta, single hospital) | https://intercenter.regione.emilia-romagna.it/agenzia/programmazione-attivita/programmazione-gare/dd_5378_2026_approvazione_masterplan.pdf/@@download/file ; previous: dd-20221_2025-aggiornamento-masterplan.pdf (PDF 2025-10-22, archived 2026-01-27) | code (e.g. AUSL BO-66), object, Forniture/Servizi, level AS/AV, buyer, year, value | Regional Determina 5378 of 2026-03-18 (signed act) |
| Tenders | local TED copy /bulk2/runs/prompthack-viran/ted (buyer_name ~ consip / intercent, kind competition/planning) | pub_number, pub_date, notice_type | TED publication date |

## Measured numbers
- **Consip, health rows.** 2025 plan: 9 health rows; 8 became a TED contract notice in the planned year, 1 ("Gestione magazzino farmaceutico") has no clear notice (possibly renamed into micro-logistica, inferred). 2026 plan: 10 health rows not yet published at plan date; 7 published by 27 Nov 2026, 3 open (due Q4 2026). Lead plan -> contract notice: n=14, median 197 days (range 56 to 323). On time or early vs the planned quarter: 9 of 14; the other 5 slipped 10 to 92 days.
- **Against Viran's baseline (PINs).** 9 of the 14 Consip pairs had **no** TED prior information notice from Consip (PET/CT, gamma camera/CT, mobile clinics, data governance, HTA, clinical records+LIS, enterprise imaging+digital pathology, health management systems, ...). For the 5 with a PIN, the plan was earlier by 78 to 186 days.
- **Intercent-ER, March 2026 plan.** 108 rows, 74 "Programmata". 58 were due by Q3 2026: 30 published by the 21 Oct update (52%), 19 pushed to Q4 (at least 5 of those then appeared on TED in Oct-Nov: 755870, 774873, 793834, 805406, and Servizi postali 818890), 9 dropped from the list. Lead from document date: median 97 days (n=30; 2 were published before the document date, so the plan does not always lead). Slip vs planned quarter end: median +14 days, 12 of 30 on time.
- **Masterplan.** 1,316 coded rows in the 2026-2028 Masterplan; 41 name an instrument (angiograph, NGS sequencer, flow cytometer, mass spectrometer, linear accelerator, surgical microscope, ultrasound, MRI injectors...). Matching to TED was started but not finished in the time box: **not checked**.

## Cases
Link type for all: same buyer and same object (the plan row title equals the TED notice title, Consip adds the same initiative ID in later documents). Tender URL: https://ted.europa.eu/en/notice/-/detail/<number>.

| # | Body | Plan row (planned quarter) | Signal date | Signal URL | Tender (TED) | Tender date | Days | PIN on TED? |
|---|---|---|---|---|---|---|---|---|
| 1 | Consip | AQ PET/TC (Q4 2025) | 2025-01-27 | Piano gare 2025 (archive 20250127220215) | 740249-2025 "AQ PET/TC ID 2888" | 2025-11-07 | 284 | no |
| 2 | Consip | AQ Gamma Camere e Gamma Camere/TC (Q4 2025) | 2025-01-27 | same | 720856-2025 "AQ Sistemi Gamma Camera/TC ID 2889" | 2025-10-31 | 277 | no |
| 3 | Consip | AQ Apparecchiature di Radiologia (Q2 2025, slipped) | 2025-01-27 | same | 637597-2025 (PIN 503523-2025, 2025-08-01) | 2025-09-30 | 246 | yes, 60 d before CN |
| 4 | Consip | AQ Sistemi e strumenti per la gestione del diabete (Q2 2025) | 2025-01-27 | same | 448521-2025 (PIN 341713-2025, 2025-05-27) | 2025-07-10 | 164 | yes |
| 5 | Consip | AQ Ambulatori mobili (Q1 2025) | 2025-01-27 | same | 187857-2025 | 2025-03-24 | 56 | no |
| 6 | Consip | AQ Sanità digitale – data governance ed AI (Q2 2025) | 2025-01-27 | same | 410339-2025 | 2025-06-25 | 149 | no |
| 7 | Consip | AQ Sanità digitale – supporto strategico (HTA) (Q4 2025) | 2025-01-27 | same | 836758-2025 | 2025-12-16 | 323 | no |
| 8 | Consip | Ecotomografi (Pre-P Q2 2026, slipped) | 2026-02-16 | Piano Gare 2026_1.pdf | 668138-2026 (PIN 536644-2026, 2026-08-03) | 2026-09-29 | 225 | yes |
| 9 | Consip | Angiografi fissi (Pre-P Q2 2026) | 2026-02-16 | same | 389015-2026 (PIN 306589-2026, 2026-05-05) | 2026-06-08 | 112 | yes |
| 10 | Consip | Mammografi con tomosintesi / Breast Health (Pre-P Q2 2026) | 2026-02-16 | same | 450655-2026 (PIN 407142-2026, 2026-06-15) | 2026-07-01 | 135 | yes |
| 11 | Consip | Servizi di gestione innovativa delle apparecchiature sanitarie (Q2 2026) | 2026-02-16 | same | 535132-2026 (PIN 457696-2026, 2026-07-03) | 2026-08-03 | 168 | yes |
| 12 | Consip | Sanità digitale – cartella clinica elettronica e LIS (Q4 2026, came early) | 2026-02-16 | same | 670003-2026 | 2026-09-29 | 225 | no |
| 13 | Consip | Sanità digitale – enterprise imaging e anatomia patologica (Q4 2026) | 2026-02-16 | same | 801033-2026 "Enterprise Imaging e Digital Pathology ID 2989" | 2026-11-18 | 275 | no |
| 14 | Consip | Sanità digitale – sistemi gestionali e logistica integrata (Q2 2026) | 2026-02-16 | same | 417757-2026 | 2026-06-18 | 122 | no |
| – | Consip | AQ chirurgia robotica (Q1 2025) | 2025-01-27 | same | 72001-2025, 2025-02-03 | | 7 | PIN 767912-2024 came **before** the plan: plan not first, excluded |
| 15 | Intercent-ER | 781 Sistemi analitici per FIT 4 (Q1 2026) | 2026-03-20 | IC programmazione 2026 (archive 20260420070259) | 232262-2026 | 2026-04-03 | 14 | |
| 16 | Intercent-ER | 865 Aghi e siringhe 5, 2nd tranche (Q1) | 2026-03-20 | same | 311736-2026 | 2026-05-06 | 47 | |
| 17 | Intercent-ER | 893 Manutenzioni sistemi radiologici fissi DR (Q2) | 2026-03-20 | same | 393545-2026 | 2026-06-09 | 81 | |
| 18 | Intercent-ER | 840 Sistemi di trasporto e prelievo campioni cervico-vaginali HPV-DNA (Q1, slipped) | 2026-03-20 | same | 490484-2026 | 2026-07-15 | 117 | |
| 19 | Intercent-ER | 845 Tesoreria aziende sanitarie 3 (Q2) | 2026-03-20 | same | 550572-2026 | 2026-08-10 | 143 | |
| 20 | Intercent-ER | 849 Abbonamenti a riviste 5 (Q3) | 2026-03-20 | same | 677995-2026 | 2026-10-02 | 196 | |
| 21 | Intercent-ER | 863 Analisi di laboratorio DG Agricoltura (Q2, slipped) | 2026-03-20 | same | 755870-2026 | 2026-10-30 | 224 | |
| 22 | Intercent-ER | 872 Miscele per nutrizione enterale 4 (Q3) | 2026-03-20 | same | 774873-2026 | 2026-11-06 | 231 | |
| 23 | Intercent-ER | 847 Lavanoleggio AUSL Romagna 2 (Q3) | 2026-03-20 | same | 793834-2026 | 2026-11-16 | 241 | |
| 24 | Intercent-ER | 873 Aghi per anestesia 2 (Q2, slipped) | 2026-03-20 | same | 805406-2026 | 2026-11-19 | 244 | |

## Open predictions (public now, no TED notice by 27 Nov 2026)
Short lead first: all are planned for **Q4 2026**, i.e. within about 5 weeks, or Q1 2027 if they slip like a third of past rows.
- Consip (Q3 update of 2026-10-22, still "P" in Q4 2026, no PIN yet): **Stent coronarici e palloni medicati** (ed. 2; ed. 1 was TED 312084-2024), **Valvole cardiache**, **Macro-logistica in ambito sanitario**.
- Intercent-ER (21 Oct 2026 version, "Programmata", IV Trim 2026, not on TED by 27 Nov): **Sistemi diagnostici per HPV-DNA 3** (lab diagnostics), **Pacemaker e defibrillatori 4**, **Elettrocateteri da cardioablazione**, **DM per emodinamica 3**, **Consumabili per navigazione chirurgica (Stealthstation)**, **Manutenzioni sistemi radiologici fissi, tavoli telecomandati**, Sistemi infusionali 3 (pushed twice), Circuiti respiratori e umidificatori, Software gestione DM monouso, Suture 2, Sonde/cateteri 4, Busta antibatterica, Ossigeno e gas medicali, Antisettici 2, Lavori pronto soccorso Ospedale di Sassuolo, plus non-health rows. 17 health rows in total with Consip.
- Masterplan 2026-2028 (hospital level, not matched): e.g. AUSL BO-66 Angiografo 2026 EUR 800,000; AOU PR-43 Angiografo per Emodinamica 2027 EUR 900,000; AOU BO-153 noleggio acceleratore lineare 2027 EUR 6.0m; AVEN-108 citofluorimetria a flusso 2026 EUR 878,400; AUSL RE-63 Sequenziatore 2026; AOU PR-34 Microscopio neurochirurgia 2026 EUR 1.1m. Not checked against TED.

## Other countries
Not measured today. Same kind of source exists (found, not analysed): Sweden Adda "Upphandlingsplan 2026" (https://www.adda.se/globalassets/2.-upphandling-ramavtal/8.-upphandlingsplan-2026/adda_upphandlingsplan_2026_a4_webb_ny.pdf, PDF 2025-11-03; municipal, little medtech). Italy's other soggetti aggregatori (ARIA, ESTAR, SO.RE.SA., Azienda Zero) must programme too; their pages were not reached in the time box. Searches for UniHA/RESAH calendars, Sykehusinnkjøp and Hansel future-tender lists found nothing public (not conclusive). UK NHS Supply Chain: see anglo-pipelines.md (UK1 notices). This source replaces the missing hospital-level signal where devices are bought centrally: Italy (Consip for big imaging, regional aggregators for consumables and lab systems), and by analogy France (UGAP/UniHA/RESAH), Denmark, Norway, Portugal, not checked.

## Limits
- 2026 Consip dates are PDF document dates; only the 2025 base plan and the later 2026 updates are also in the Internet Archive.
- Plan rows are framework agreements; the supplier who wins the framework gets the hospitals' orders later. That is the purchase for Italian hospitals, but the hospital's own call-off is not on TED.
- Intercent-ER "Indizione" date in the plan is the national portal date; TED dates differ by a few days.
- Some Intercent-ER rows go through dynamic purchasing systems (SDA) and never get their own TED notice, which lowers the visible rate.
- Viran already has Consip PINs; the gain is 9 of 14 tenders without any PIN and ~4 months earlier when a PIN exists.

## How to rerun
```
P=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/cpb-calendars; W=/bulk2/runs/prompthack-viran/work/cpb-calendars
# PDFs are in $W/consip and $W/icer (URLs above); text: pdftotext -layout f.pdf f.txt
python3 -I $P/consip_rows.py $W/consip/p2025_0127.pdf $W/consip/0.pdf $W/consip/p2026_q3.pdf   # rows + quarter column (bbox)
python3 -I $P/icer_rows.py $W/icer/ic2026_march_wb.txt $W/icer/0.txt                       # Intercent-ER rows, March vs October
/bulk2/runs/prompthack-viran/venv/bin/python -I $P/ted_consip.py consip      # Consip TED notices 2024+ (competition/planning)
/bulk2/runs/prompthack-viran/venv/bin/python -I $P/ted_consip.py intercent   # Intercent-ER TED notices
```
$P/masterplan_match.py is unfinished (regex too slow on the Masterplan text); do not run as is.
