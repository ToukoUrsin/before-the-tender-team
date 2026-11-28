#!/usr/bin/env python3
"""Signal Lab: state, per signal file, how many days LATER than event.date an estimated date can really have become public.
The bench moves every event marked date_basis "estimated" that many days later before scoring (source.date_late_by_days).
0 means the stated date is already the latest possible day. A file with estimated dates and no entry here fails the check
"signal dates are public dates". Re-runnable: python3 lab/tools/set_date_slack.py"""
import glob, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SLACK = {  # id prefix: (days, why)
    "ca-cfi-": (30, "the 2022 round is dated to the end of its month; allow one more month"),
    "de-dfg-": (365, "only the funding year is known and events are dated 1 January: the grant can have become public any day of that year"),
    "es-eqc-": (14, "ministry news gives the day for 2021 and 2025; the 2024 list is dated by PDF creation, upload allowed two weeks later"),
    "eu-horizon-": (120, "signature date; CORDIS lists a project weeks to months later"),
    "eu-erc-": (120, "signature date; CORDIS lists a project weeks to months later"),
    "fr-anr-": (30, "project start date; selection lists are usually public earlier, allow a month"),
    "fr-heavy-imaging-": (365, "authorisation date; the open-data register is a yearly extract"),
    "hu-supported-": (30, "support decision date; the register is refreshed daily, old rows unproven"),
    "incumbent-distress-": (3, "register entry 0 to 3 days after the court decision"),
    "inhouse-10pct-register": (0, "every event is dated to the last filing day"),
    "it-consip-": (30, "PDF creation date; the 2025 plan was captured the same day"),
    "it-cup-": (0, "already generation date plus 8 days, the weekly bulk file's observed delay"),
    "it-intercent-er-": (31, "PDF created 20 March 2026, first archive capture 20 April 2026"),
    "jp-hospital-budget-": (30, "bill submission date, not checked against an archive"),
    "purchase-invoices-": (0, "already voucher date plus 30 days"),
    "radiation-regulator-asn": (60, "date on the letter; posted online some weeks later"),
    "satellite-": (1, "scene published within about a day of acquisition"),
    "sk-eu-fund-": (30, "approval date in the record; no archive copy of the day it was shown"),
    "uk-research-equipment-": (90, "grant start date; archive captures of grant pages came later"),
    "dk-nnf-": (0, "dated 31 December of the award year, the latest possible day"),
    "fi-erkko-": (0, "press release day; five undated rows use the latest possible day"),
    "infra-failures-": (31, "one survey is dated by its upload month"),
    "supplier-exit-": (31, "one notice is dated by its month"),
    "pl-eu-fund-": (30, "PDF creation date where the upload header is missing"),
}
n = 0
for f in sorted(glob.glob(os.path.join(HERE, "..", "signals", "*", "*.json"))):
    s = json.load(open(f))
    hit = next((v for k, v in SLACK.items() if s["id"].startswith(k)), None)
    if not hit or not any(e.get("date_basis") == "estimated" for e in s["events"]):
        continue
    src = s.setdefault("source", {})
    if src.get("date_late_by_days") == hit[0] and src.get("date_late_why") == hit[1]:
        continue
    src["date_late_by_days"], src["date_late_why"] = hit
    json.dump(s, open(f, "w"), ensure_ascii=False, indent=1)
    n += 1
    print("set", s["id"], hit[0])
print(n, "files changed")
