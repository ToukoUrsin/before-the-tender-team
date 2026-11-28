#!/usr/bin/env python3
"""Signal Lab: contract end dates under the strict link (same buyer, same CPV class, same title start).
Reads lab/signals/fresh/contract-end-date.json (lab/tools/make_fresh.py) and writes contract-end-same-object.json.
  python3 lab/tools/make_contract_end_same_object.py"""
import os, json, re, hashlib

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def h(s):
    return int(hashlib.md5(s.encode()).hexdigest()[:8], 16)


def obj(t):
    w = re.sub(r"\s+", " ", (t or "").strip().lower())[:30].strip().split(" ")
    return r"\s+".join(re.escape(x) for x in w if x)


def main():
    s = json.load(open(os.path.join(LAB, "signals", "fresh", "contract-end-date.json")))
    evs = []
    for cls in ("no renewal", "not stated", "renewals allowed"):
        part = []
        for e in s["events"]:
            m = re.match(r"Award notice: (.*)\. Term \d+ months, ends ", e["text"], re.S)
            if e["source"] != cls or not m or len(m.group(1).strip()) < 12:
                continue
            part.append(dict(e, object_regex=obj(m.group(1))))
        evs += sorted(part, key=lambda e: h(e["url"]))[:1000]
    evs.sort(key=lambda e: (e["date"], e["url"]))
    s["id"] = "contract-end-same-object"
    s["title"] = "Contract end date, and the same object comes back"
    s["events_note"] = "1,000 award notices per renewal class (fixed hash order) from the list behind contract-end-date, titles of 12 characters or more. Same object = the new call's text contains the first 30 characters of the awarded contract's title."
    s["rule"]["sentence"] = "If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date."
    s["rule"]["tender"] = dict(s["rule"]["tender"], event_regex_field="object_regex")
    s["events"] = evs
    json.dump(s, open(os.path.join(LAB, "signals", "fresh", s["id"] + ".json"), "w"), ensure_ascii=False)
    print(s["id"], len(evs), s["rule"]["knob"])
    # the same link with the window as the knob: does the stated date say WHEN the object comes back?
    s["id"] = "contract-end-same-object-timing"
    s["title"] = "Contract end date as a date: the same object, close to the stated end"
    s["events"] = [e for e in evs if e["source"] != "renewals allowed"]
    s["events_note"] = "The 2,000 award notices without renewals (no renewal, or not stated) from contract-end-same-object. The knob is the window around the stated end date."
    s["rule"]["sentence"] = "If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date."
    s["rule"]["window_days"] = [-180, 60]
    s["rule"]["knob"] = {"name": "window_days", "label": "how far around the end date we look", "cautious": [-120, 30], "balanced": [-180, 60], "wide": [-365, 90]}
    json.dump(s, open(os.path.join(LAB, "signals", "fresh", s["id"] + ".json"), "w"), ensure_ascii=False)
    print(s["id"], len(s["events"]), s["rule"]["knob"])


if __name__ == "__main__":
    main()
