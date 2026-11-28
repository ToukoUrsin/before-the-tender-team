#!/usr/bin/env python3
"""Signal Lab: TED prior information notices as a signal (the buyer says in advance what it plans to buy).
  python3 lab/tools/make_prior_notices.py     # writes lab/signals/fresh/ted-prior-notices*.json"""
import os, json, hashlib
import duckdb

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(LAB, "signals", "fresh")
TEDURL = "https://ted.europa.eu/en/notice/-/detail/"


def h(s):
    return int(hashlib.md5(s.encode()).hexdigest()[:8], 16)


def main():
    c = duckdb.connect()
    c.execute("set threads=4")
    rows = c.execute(f"""select tid, date, buyer_name, country, cpv_main, title, value_eur, procedure_id, notice_type from read_parquet('{LAB}/corpus/calls.parquet')
                         where source='ted' and kind='planning' and date between date '2024-01-01' and date '2025-11-27'
                           and buyer_name is not null and cpv_main is not null order by date, tid""").fetchall()
    print("planning notices", len(rows))
    tender = {"kinds": ["competition"], "cpv_prefixes": [], "text_regex": None, "min_value_eur": None, "same_cpv_digits": 4, "event_regex_field": None}

    def ev(r):
        tid, d, b, cc, cpv, t, v, proc, nt = r
        return {"date": str(d), "date_basis": "published", "org": b, "country": cc, "cpv": cpv, "value_eur": v, "procedure_id": proc,
                "text": "Prior information notice (%s): %s" % (nt, (t or "")[:150]), "url": TEDURL + tid[4:]}

    def sig(i, title, evs, note, sentence):
        return {"id": i, "title": title, "idea": "A buyer that publishes a prior information notice has budget and a plan, so the call follows.",
                "demand": "both", "family": "prior-notices",
                "source": {"name": "TED prior information and planning notices", "url": "https://ted.europa.eu/", "how_dated": "publication date on TED"},
                "events_complete": True, "events_note": note,
                "rule": {"sentence": sentence, "join": "org", "anchor": "date", "window_days": [0, 365], "tender": tender,
                         "knob": {"name": "window_days", "label": "how long we wait for the call", "cautious": 180, "balanced": 365, "wide": 540},
                         "scope": {"buyers": "signal_orgs"}, "cut_date": None},
                "claimed": None, "events": evs}

    os.makedirs(OUT, exist_ok=True)
    allr = sorted(sorted(rows, key=lambda r: h(r[0]))[:6000], key=lambda r: (r[1], r[0]))
    med = [r for r in rows if r[4][:2] in ("33", "38")]
    for s in (sig("ted-prior-notices", "The buyer announces its plan: prior information notice, all sectors", [ev(r) for r in allr],
                  "A fixed sample of 6,000 of the %d TED planning notices published January 2024 to November 2025, all sectors." % len(rows),
                  "If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days."),
              sig("ted-prior-notices-medical-lab", "The buyer announces its plan: prior information notice, medical and laboratory", [ev(r) for r in med],
                  "Every TED planning notice with a main CPV code in division 33 or 38, January 2024 to November 2025.",
                  "If a buyer publishes a prior information notice for medical or laboratory equipment (CPV 33 or 38), expect its call in the same CPV class (first 4 digits) within 365 days.")):
        json.dump(s, open(os.path.join(OUT, s["id"] + ".json"), "w"), ensure_ascii=False)
        print(s["id"], len(s["events"]))


if __name__ == "__main__":
    main()
