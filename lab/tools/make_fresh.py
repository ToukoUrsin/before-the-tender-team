#!/usr/bin/env python3
"""Signal Lab: build the TED-only fresh signal files (no model, deterministic).

  python3 lab/tools/make_fresh.py        # writes lab/signals/fresh/*.json

(a) contract end dates, with and without option periods   <- contract terms re-read from TED's XML (lab/tools/extract_terms.py)
(c1) market consultation notice -> the call
(c2) four years after a service call -> the next call ("framework anniversary", no end date needed)
(c3) hospital building works -> imaging equipment
"""
import os, json, glob, hashlib, datetime as dt
import duckdb

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TERMS = "/bulk2/runs/prompthack-viran/work/w3-lab/terms"
OUT = os.path.join(LAB, "signals", "fresh")
CALLS = f"read_parquet('{LAB}/corpus/calls.parquet')"
UNIT = {"DAY": 1, "DAYS": 1, "WEEK": 7, "WEEKS": 7, "MONTH": 30.44, "MONTHS": 30.44, "YEAR": 365.25, "YEARS": 365.25}
TEDURL = "https://ted.europa.eu/en/notice/-/detail/"


def D(s):
    return dt.date.fromisoformat(s[:10])


def h(s):
    return int(hashlib.md5(s.encode()).hexdigest()[:8], 16)


def sample(rows, n, key):
    """Deterministic sample: the n rows with the smallest hash of their notice number."""
    return sorted(sorted(rows, key=lambda r: h(key(r)))[:n], key=key)


def save(sig):
    os.makedirs(OUT, exist_ok=True)
    json.dump(sig, open(os.path.join(OUT, sig["id"] + ".json"), "w"), ensure_ascii=False)
    print(sig["id"], len(sig["events"]), flush=True)


def contract_terms():
    rows = {}
    for f in sorted(glob.glob(TERMS + "/*.jsonl")):
        for line in open(f):
            r = json.loads(line)
            if not r.get("won") or not r.get("date"):
                continue
            d = D(r["date"])
            start0 = D(r["concluded"][0]) if r.get("concluded") else d
            ends, bases, rens, desc = [], [], [], False
            for lot in r["lots"]:
                try:
                    s = D(lot["start"]) if lot.get("start") else start0
                    if lot.get("end"):
                        e = D(lot["end"])
                    elif lot.get("dur") and lot.get("unit") in UNIT:
                        e = s + dt.timedelta(days=round(lot["dur"] * UNIT[lot["unit"]]))
                    else:
                        continue
                except Exception:
                    continue
                base = (e - s).days
                if not 150 <= base <= 1900:
                    continue
                ends.append(e)
                bases.append(base)
                rens.append(lot.get("ren_max"))
                desc = desc or bool((lot.get("ren_desc") or "").strip())
            if not ends or (max(ends) - min(ends)).days > 92:
                continue
            end = max(ends)
            if (end - d).days < 120:
                continue
            known = [x for x in rens if x is not None]
            if known and max(known) >= 1:
                cls, nren = "renewals allowed", min(max(known), 4)
            elif known and len(known) == len(rens) and not desc:
                cls, nren = "no renewal", 0
            else:
                cls, nren = "not stated", 0
            final = end + dt.timedelta(days=nren * min(max(bases), 365))
            rows[r["pub"]] = (d, end, final, cls, nren, max(bases))
    return rows


def main():
    c = duckdb.connect()
    c.execute("set threads=6")
    meta = json.load(open(f"{LAB}/corpus/META.json"))
    c1 = D(meta["to"])

    # ---------------------------------------------------------------- (a) contract end dates
    terms = contract_terms()
    print("result notices with one clear end date:", len(terms), flush=True)
    c.execute("create table t(tid varchar)")
    c.executemany("insert into t values (?)", [("ted:" + p,) for p in terms])
    # only awards whose own call is in the corpus under the same procedure number: the bench then never counts that call as the re-tender
    info = c.execute(f"""select tid, buyer_name, country, cpv_main, title, value_eur, procedure_id from {CALLS} join t using (tid)
                         where kind='result' and buyer_name is not null and cpv_main is not null and left(cpv_main,2) <> '45'
                           and procedure_id in (select procedure_id from {CALLS} where kind='competition' and procedure_id is not null)""").fetchall()
    evs = []
    for tid, buyer, country, cpv, title, val, procid in info:
        pub = tid[4:]
        d, end, final, cls, nren, base = terms[pub]
        if end > c1 + dt.timedelta(days=200):
            continue
        evs.append({"pub": pub, "date": str(d), "date_basis": "published", "org": buyer, "country": country, "cpv": cpv, "value_eur": val,
                    "text": "Award notice: %s. Term %d months, ends %s; %s%s." % ((title or "")[:120], round(base / 30.44), end, cls, " (up to %d)" % nren if nren else ""),
                    "url": TEDURL + pub, "source": cls, "expected_date": str(end), "final": str(final), "nren": nren, "procedure_id": procid})
    print("usable contract ends:", len(evs), {k: sum(1 for e in evs if e["source"] == k) for k in ("no renewal", "not stated", "renewals allowed")}, flush=True)

    def strip(e, anchor="expected_date"):
        x = {k: v for k, v in e.items() if k not in ("pub", "final", "nren")}
        if anchor == "final":
            x["expected_date"] = e["final"]
        return x

    tender = {"kinds": ["competition"], "cpv_prefixes": [], "text_regex": None, "event_regex_field": None, "same_cpv_digits": 4, "min_value_eur": None}
    src = {"name": "TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)",
           "url": "https://ted.europa.eu/packages/monthly/", "how_dated": "publication date of the award notice on TED"}
    wknob = {"name": "window_days", "label": "how far around the end date we look", "cautious": [-180, 60], "balanced": [-365, 90], "wide": [-540, 180]}
    note = "Every eForms award notice on TED from June 2023 with one clear end date at least 4 months after the notice and a term of 5 to 62 months, whose own call is on TED under the same procedure number (so the original call is never counted as the re-tender); works excluded. %s"
    by = {k: [e for e in evs if e["source"] == k] for k in ("no renewal", "not stated", "renewals allowed")}
    mix = sample(by["no renewal"], 4000, lambda e: e["pub"]) + sample(by["not stated"], 4000, lambda e: e["pub"]) + sample(by["renewals allowed"], 4000, lambda e: e["pub"])
    save({"id": "contract-end-date", "title": "Contract end date in the award notice, with and without option periods",
          "idea": "An award notice says when the contract ends. The buyer has to re-tender before that date, unless the contract can be renewed.",
          "demand": "retender", "family": "contract-end", "source": src, "events_complete": True,
          "events_note": note % "A fixed sample of 4,000 notices per renewal class (smallest hash of the notice number).",
          "rule": {"sentence": "If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date.",
                   "join": "org", "anchor": "expected_date", "window_days": [-365, 90], "tender": tender,
                   "knob": {"name": "source", "label": "which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods",
                            "cautious": ["no renewal"], "balanced": ["no renewal", "not stated"], "wide": ["no renewal", "not stated", "renewals allowed"]},
                   "scope": {"buyers": "signal_orgs"}, "cut_date": None},
          "claimed": None, "events": [strip(e) for e in mix]})
    s_no = sample(by["no renewal"], 5000, lambda e: e["pub"])
    s_re = sample(by["renewals allowed"], 5000, lambda e: e["pub"])
    for sid, title, rows, anchor, sent in (
        ("contract-end-no-options", "Contract end date, contracts without option periods", s_no, "expected_date",
         "If an award notice states the end date and no renewal, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date."),
        ("contract-end-options-base-date", "Contract end date, contracts with option periods, counted from the base end", s_re, "expected_date",
         "If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the base end date (options ignored)."),
        ("contract-end-options-final-date", "Contract end date, contracts with option periods, counted from the last option", s_re, "final",
         "If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the end of the last renewal (each renewal taken as the base term, at most 12 months)."),
    ):
        save({"id": sid, "title": title, "idea": "The end date predicts the re-tender; option periods move it. This card isolates one case.", "demand": "retender", "family": "contract-end",
              "source": src, "events_complete": True, "events_note": note % "A fixed sample of 5,000 notices.",
              "rule": {"sentence": sent, "join": "org", "anchor": "expected_date", "window_days": [-365, 90], "tender": tender, "knob": wknob, "scope": {"buyers": "signal_orgs"}, "cut_date": None},
              "claimed": None, "events": [strip(e, anchor) for e in rows]})
    med = [e for e in evs if e["cpv"][:2] in ("33", "38") or e["cpv"][:4] == "5042"]
    med = sample(med, 9000, lambda e: e["pub"])
    save({"id": "contract-end-date-medical-lab", "title": "Contract end date, medical and laboratory contracts only",
          "idea": "The same end-date rule on what a medical or laboratory supplier sells: CPV 33, 38 and equipment maintenance 5042.", "demand": "retender", "family": "contract-end",
          "source": src, "events_complete": True, "events_note": note % "CPV 33, 38 or 5042 only; at most 9,000 notices.",
          "rule": {"sentence": "If an award notice for medical or laboratory goods or their maintenance states the contract's end date, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date.",
                   "join": "org", "anchor": "expected_date", "window_days": [-365, 90], "tender": tender,
                   "knob": {"name": "source", "label": "which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods",
                            "cautious": ["no renewal"], "balanced": ["no renewal", "not stated"], "wide": ["no renewal", "not stated", "renewals allowed"]},
                   "scope": {"buyers": "signal_orgs"}, "cut_date": None},
          "claimed": None, "events": [strip(e) for e in med]})

    # ---------------------------------------------------------------- (c1) market consultation -> call
    rows = c.execute(f"""select tid, date, buyer_name, country, cpv_main, title, value_eur from {CALLS}
                         where source='ted' and notice_type='pmc' and buyer_name is not null and cpv_main is not null order by date, tid""").fetchall()
    save({"id": "market-consultation-notices", "title": "Market consultation notice before the tender",
          "idea": "A buyer that asks the market for input (preliminary market consultation) is writing a specification, so the call follows.",
          "demand": "new", "family": "market-consultation",
          "source": {"name": "TED preliminary market consultation notices (eForms notice type pmc, published since March 2025)", "url": "https://ted.europa.eu/", "how_dated": "publication date on TED"},
          "events_complete": True, "events_note": "Every market consultation notice on TED, all sectors.",
          "rule": {"sentence": "If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days.", "join": "org", "anchor": "date",
                   "window_days": [0, 365], "tender": dict(tender, same_cpv_digits=3),
                   "knob": {"name": "window_days", "label": "how long we wait for the call", "cautious": 180, "balanced": 365, "wide": 540}, "scope": {"buyers": "signal_orgs"}, "cut_date": None},
          "claimed": None,
          "events": [{"date": str(d), "date_basis": "published", "org": b, "country": cc, "cpv": cpv, "value_eur": v, "text": "Market consultation: %s" % (t or "")[:160],
                      "url": TEDURL + tid[4:]} for tid, d, b, cc, cpv, t, v in rows]})

    # ---------------------------------------------------------------- (c2) four years after a service call
    rows = c.execute(f"""select tid, date, buyer_name, country, cpv_main, title, value_eur from {CALLS}
                         where source='ted' and kind='competition' and notice_type in ('Contract notice','cn-standard') and lower(contract_nature)='services'
                           and date between date '2021-01-04' and date '2022-11-30' and buyer_name is not null and cpv_main is not null""").fetchall()
    rows = sample(rows, 6000, lambda r: r[0])
    save({"id": "four-year-anniversary-service-calls", "title": "Four years after a service call",
          "idea": "Frameworks run four years at most, so a buyer that tendered a service in 2021 or 2022 tenders it again four years later. No end date needed.",
          "demand": "retender", "family": "contract-end",
          "source": {"name": "TED contract notices for services, 2021 and 2022", "url": "https://ted.europa.eu/packages/monthly/", "how_dated": "publication date on TED"},
          "events_complete": True, "events_note": "A fixed sample of 6,000 of the service contract notices published on TED from January 2021 to November 2022.",
          "rule": {"sentence": "If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary.",
                   "join": "org", "anchor": "expected_date", "window_days": [-180, 180], "tender": tender,
                   "knob": {"name": "window_days", "label": "how far around the anniversary we look", "cautious": [-90, 90], "balanced": [-180, 180], "wide": [-365, 365]},
                   "scope": {"buyers": "signal_orgs"}, "cut_date": None},
          "claimed": None,
          "events": [{"date": str(d), "date_basis": "published", "org": b, "country": cc, "cpv": cpv, "value_eur": v, "text": "Service call: %s" % (t or "")[:160],
                      "url": TEDURL + tid[4:], "expected_date": str(d + dt.timedelta(days=1461))} for tid, d, b, cc, cpv, t, v in rows]})

    # ---------------------------------------------------------------- (c3) hospital building works -> imaging equipment
    rows = c.execute(f"""select tid, date, buyer_name, country, cpv_main, title, value_eur from {CALLS}
                         where source='ted' and kind='competition' and buyer_name is not null and date <= date '2025-11-27'
                           and regexp_matches(array_to_string(cpvs, ' '), '(^| )45215') order by date, tid""").fetchall()
    save({"id": "hospital-building-works-then-imaging", "title": "Hospital building works, then imaging equipment",
          "idea": "A buyer that tenders construction of a health building will equip it, so an imaging tender (CT, MRI, X-ray, ultrasound) follows.",
          "demand": "new", "family": "facility-pipeline",
          "source": {"name": "TED contract notices with CPV 45215 (construction work for buildings relating to health and social services)", "url": "https://ted.europa.eu/", "how_dated": "publication date on TED"},
          "events_complete": True, "events_note": "Every TED call with a CPV code starting 45215, January 2021 to November 2025.",
          "rule": {"sentence": "If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days.", "join": "org", "anchor": "date",
                   "window_days": [0, 730], "tender": dict(tender, same_cpv_digits=None, cpv_prefixes=["3311"]),
                   "knob": {"name": "window_days", "label": "how long we wait for the equipment call", "cautious": 365, "balanced": 730, "wide": 1095}, "scope": {"buyers": "signal_orgs"}, "cut_date": None},
          "claimed": None,
          "events": [{"date": str(d), "date_basis": "published", "org": b, "country": cc, "cpv": cpv, "value_eur": v, "text": "Health building works: %s" % (t or "")[:160],
                      "url": TEDURL + tid[4:]} for tid, d, b, cc, cpv, t, v in rows]})

    # ---------------------------------------------------------------- Spain: the three grant lists in one file, so the rule frozen on the first is scored on the later ones
    ex = os.path.join(LAB, "signals", "existing")
    parts = [json.load(open(f"{ex}/es-eqc-grants-{y}.json")) for y in (2021, 2024, 2025)]
    s = dict(parts[1])
    s.update({"id": "es-eqc-grants-all-calls", "title": "Spain: research agency equipment grants (EQC code), calls of 2021, 2024 and 2025 together",
              "events": [e for p in parts for e in p["events"]], "claimed": None,
              "events_note": "The three grant lists in one file. The cut date sits between the first and the second list: the rule is frozen on the 2021 list and scored on the later ones."})
    s.pop("corpus_extra", None)
    s.pop("corpus_extra_complete", None)
    s["rule"] = dict(parts[1]["rule"], cut_date="2022-12-31")
    json.dump(s, open(f"{ex}/{s['id']}.json", "w"), ensure_ascii=False)
    print(s["id"], len(s["events"]))


if __name__ == "__main__":
    main()
