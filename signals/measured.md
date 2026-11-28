# Measured signals: handover from the research and first-build thread

Written 28 Nov 2026. Everything here was measured that day unless marked "not checked".
Nothing is committed.

## Files

- [../RESEARCH.md](../RESEARCH.md): full catalogue, 22 ranked signals, sources, rules, real
  cases (section 5), what Viran said on site (section 0). It goes deeper on fewer signals than
  [../SIGNALS.md](../SIGNALS.md) and does not repeat it.
- [../../first-build/README.md](../../first-build/README.md): working pipeline for the lead
  signal, exact commands.
- Outputs in `first-build/out/`: `proof_table.csv` (2,397 rows), `summary.md`, `backtest.md`
  (forward test and confidence table), `backtest_rates.json`, `coverage.md`, `watchlist.csv`
  (10,548 open predictions), `id_census.md`, `hf/proof_table.csv` and `hf/summary.md` (Viran's
  dataset).
- Delegate notes with exact TED queries: `/tmp/viran-research/A.md`, `B.md`, `C.md`; scripts in
  `/tmp/viran-b-scripts/`. These are in /tmp and will not survive a reboot.
- Data on the box: dataset at `/bulk2/runs/prompthack-viran/hf/{notices,documents}.parquet`;
  duckdb venv `/bulk2/runs/prompthack-viran/venv/bin/python` (run with `-I`); registry dump
  `/bulk2/runs/prompthack-viran/opencup/OpendataComplessivo.zip`; national tender register
  files in `/bulk2/runs/prompthack-viran/anac/`.

## Lead signal (built): Italy's CUP project code

- **What.** Every Italian public investment project gets a 15-character code from the OpenCUP
  registry before money is committed, and the tender must quote it. Exact-key join, no fuzzy
  matching. Regex `[A-Z][0-9]{2}[A-Z][0-9]{11}`. Signal date = generation date + 8 days (the
  measured lag of one open-data dump, so an estimate).
- **Rules, registry fields only.** Works >= EUR 5.404m: works tender. Works EUR 2.16m to
  5.404m: design tender. Supplies >= EUR 216,000. Services >= EUR 216,000.
- **Backward proof on TED.** 1,934 codes, 2,397 rows. Codes since 2024 (n=901): median 190 days
  ahead, 78% at least 30 days. All codes: median 516 days, inflated by old codes. 60 of 1,934
  were not public before the tender.
- **Forward test on the full national register (ANAC)**, cohort Jan 2024 to Apr 2025. A large
  competitive tender followed for 22% of works signals, 18% design, 16% supplies, 8% services.
  Any tender at all: 35 to 53%. So it is a watchlist, not a sure thing.
- **Confidence** per rule and sector (groups of at least 200 past signals), copied to every
  watchlist row. Supplies in public services, where hospital equipment sits: 58% any tender,
  21% large competitive, n=906. Services in research: 44% and 2%.
- **On Viran's dataset.** 71 of 309 Italian procedures with a competition notice quote a real
  code, 40 of them only in the tender documents, across ten portals. None of the 71 has a prior
  information notice. Codes since 2024: n=52, median 272 days.
- **Coverage.** 31% of large competitive Italian lots in 2025 carry a CUP. Investment spending
  only.

Cases for Viran's clients (instruments and medical devices):

| Code | Buyer and subject | Public | Tender | Days |
|---|---|---|---|---|
| `H84E24000080006` | Sassari university hospital, two intraoperative imaging systems | 2024-06-11 | TED 693051-2026, 2026-10-08 | 849 |
| `D65H25000680002` | Politecnico di Bari, laboratory instruments | 2026-02-04 | TED 675276-2026, 2026-10-01 | 239 |
| `F14E26000190002` | Lodi hospital trust, electromedical equipment | 2026-07-10 | TED 725357-2026, 2026-10-20 | 102 |
| `D53C25000780001` | Gran Sasso Science Institute; tender is for a dilution cryostat. The registry names the research project, not the instrument | 2025-04-16 | TED 636592-2026, 2026-09-16 | 518 |
| `C14D25002890007` | Leverano, nursery furniture (the organiser's own example, found by the rule; about 20 similar towns) | 2026-02-20 | TED 698049-2026, 2026-10-09 | 231 |

Open predictions: 333 supplies rows from health bodies. 46 name an imaging device; that is a
hand-run keyword filter, not yet a rule.

- `C19I26002320001` Novara university hospital, replacement of a 3-tesla MRI, EUR 2.7m, public
  2026-10-31.
- `I59I26001940003` Bolzano health authority, one biplane angiograph, public 2026-10-17.
- `F49I26001290002` Valtellina hospital trust, three mammographs, public 2026-10-30.
- `B60I26000000005` Naples, 35 trams, EUR 102.7m.

## The method: follow the identifier upstream

This is the answer to "a way to find such angles again and again".

1. Harvest identifier-like tokens from tenders (eForms BT-5010, "EU funds identifier").
2. Reduce each to its shape (digit to 9, letter to A) and count shapes.
3. Find the registry that issues that shape.
4. Read its issue date. That is the signal date; the shared identifier is the proof.
5. Turn the registry into a watchlist with plain rules.

`first-build/id_census.py` does steps 1 and 2. It rediscovered the CUP unaided and found
repeating shapes in 12 other countries:

| Country | Notices with an identifier, 2026 | Example |
|---|---|---|
| Poland | 10,233 | `KPOD.07.03-IP.10-0316/25` |
| Croatia | 1,753 | `NPOO.C3.1.R1-I2.01-V1.0087` |
| Slovakia | 1,528 | `401101B413` (ITMS) |
| Hungary | 890 | `TOP_PLUSZ-1.1.3-21-VS1-2022-00004` |
| Germany | 349 | `2023IEE0001` |
| Spain | 274 | `C02.I05.P01.S11.SI06` (a measure, not a project) |
| Lithuania | 256 | `02-022-P-0007` |
| Bulgaria | 214 | `BG16FFPR002-4.001-0001` |
| France, Finland | 209, 36 | `2019-FI-TM-0151-S` (CEF grant numbers) |
| Greece | 121 | `5225560` (MIS) |

Issuing registries outside Italy are mostly not checked.

Outside the EU, not checked, leads only: US NIH shared-instrument and NSF major-instrument
grant numbers; Indonesia's plan register codes (SiRUP); Vietnam's contractor-selection plan
numbers; Philippine annual procurement plans; Japan's research grant database (KAKEN).

## Other signals with a real dated case

| Signal | Signal (date) | Tender (date) | Days |
|---|---|---|---|
| EU-fund project number, Poland | `FENG.02.01-IP.05-0031/23` call result (2024-03-04) | TED 272086-2025 (2025-04-28) | 420 |
| Horizon pre-commercial procurement grants (CORDIS); grant number is in the notice | 5 of 7 recent grants | TED contract notices | 316 to 454 |
| EIB loan pipeline | Tuusula loan 20230578 (2024-06-03) | Lahela school, TED 330358-2025 (2025-05-22) | 353 |
| EIB loan pipeline | same | furniture awards 697808-2024, no contract notice (2024-11-15) | 165 |
| Finnish board decision | Hyvinkää board item 79 (2024-04-08) | TED 235914-2024 (2024-04-22) | 14 |
| Finnish council decision | Helsinki council item 60 (2025-03-12) | TED 223899-2025 (2025-04-07) | 26 |
| Finnish board decision | Salo board item 177 (2025-11-03) | TED 715333-2026 (2026-10-16) | 347 |
| Finnish board decision, cited in the dataset's own tender document | Keski-Uusimaa wellbeing county board item 159 (2025-06-17) | TED 38472-2026 (2026-01-19) | 216 |
| Bridge extension in a modification notice | Turku 393610-2024, "new contract starts 1.9.2025" (2024-07-02) | TED 32770-2025 (2025-01-17) | 199 |
| Poland procurement plan item number | plan 2026/BZP 00065498 (by 2026-02-04) | 2026/BZP 00560606 (2026-11-26) | up to 295 |

Measured rates, no single case:

- **Failed award or the eForms relaunch flag** (BT-634, BT-144): 72% re-tendered within a year,
  median 21 to 32 days. After a normal award: 43% and 84 days. Samples of about 260, matched on
  buyer and CPV group, not hand-checked.
- **Bridge extensions**: only 5 to 15% come before the new call. Needs a "no call from this
  buyer in the prior 365 days" filter.
- **Contract expiry** (Viran's own example): 11 confirmed Finnish 48-month re-tenders, median
  error 46 days. Only about 8% of such contracts had a matching re-tender on TED. With eForms
  end dates, the new call came a median 199 days before the end.
- **Design contract, then works**: Italy, national register, 41% of 9,487 works projects with
  an awarded design contract got a large works tender, median 270 days.
- **Prior information notices**: median 63 days before the call. Baseline only; Viran has them.
- **Decision citations in dataset documents**: thin, 15 of 606 Finnish procedures.

Open prediction, on target for Viran's clients: Market Court ruling MAO:570/2026 of 2026-11-23
cancelled Tuomi Logistiikka's patient-monitor award (original notice TED 232217-2026). A new
call is expected by about March 2027.

## No real case yet

Catalogued with sources in RESEARCH.md section 4: Italy's CUI plan code, France APProch, Norway
eInnsyn, small consultancy award then a big IT tender, end-of-support dates, procurement
calendars, building permits (Ryhti), public-transport one-year notices, job ads, the Finnish
transparency register (the open API works, the signal is weak), supplier insolvency (one case,
no register date), closed dynamic purchasing systems, repeated direct awards.

## What Viran said on site

From [../TELEGRAM.md](../TELEGRAM.md), voice transcripts:

- Proof decides: "I want to see actual tenders, maybe of multiple examples" and "where exactly
  you took the data".
- "Even if it's just a PowerPoint presentation and nothing else, that's also perfectly fine."
- They want "some sort of algorithm, some sort of pipeline".
- "Confidence would matter a lot."
- "How does it map across the countries? ... we really work globally."
- "Whom should we contact?"
- Their clients are scientific instrument and medtech companies.
- Small clients want few tenders they are sure about; large ones want everything half-matching.

## Caveats

- Confidence is a past conversion rate, not a probability for one project.
- The CUP public date is inferred (generation + 8 days) from one dump.
- The registry's holder is the tendering body in 60% of TED cases; the rest go through a
  central purchasing body.
- Open question for Viran: do prior information notices and market consultations count as
  "published"?
