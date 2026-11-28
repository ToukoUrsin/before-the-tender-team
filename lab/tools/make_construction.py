#!/usr/bin/env python3
"""Signal Lab: the construction chain (works call for a named building -> the fit-out calls), Finland, through the bench.
Events: the construction-chain lane's list of named buildings (signals/proof/w3-construction-chain-buildings.csv).
Tender side: every Hilma contract notice from January 2021 (the Finnish national portal is not on TED below the EU threshold).
  python3 lab/tools/make_construction.py"""
import os, re, csv, json
import duckdb

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = os.path.dirname(LAB)
IX = "/bulk2/runs/prompthack-viran/work/w3-finland-deep/hilma/index.parquet"
FIT = ["30", "32", "33", "35", "37", "38", "39", "48", "9091"]


def url(pid, old, nid):
    if pid and pid > 0:
        return "https://www.hankintailmoitukset.fi/fi/public/procedure/%d/enotice/%d/" % (pid, nid)
    return "https://www.hankintailmoitukset.fi/fi/public/procurement/%d/notice/%d/overview" % (old or 0, nid)


def proc(pid, old, nid):
    return ("P%d" % pid) if pid and pid > 0 else ("O%d" % old) if old and old > 0 else "N%d" % nid


def name_rx(name):
    """'Viialan koulu' -> viialan\s+\S*koulu : the name word, then the kind of building as the end of the next word ('Viialan yhtenaiskoulun')."""
    w = re.sub(r"\s+", " ", name.strip().lower()).split(" ")
    if len(w) < 2 or len(w[0]) < 4:
        return None
    return r"\s+".join(re.escape(x) for x in w[:-1]) + r"\s+\S*" + re.escape(w[-1])


def main():
    c = duckdb.connect()
    c.execute("set threads=4")
    rows = c.execute(f"""select noticeId, coalesce(procedureId,0), coalesce(oldProjectId,0), cast(datePublished as date), title, descr, cpv, lotCpv, lotTitles, org, noticeNumber, ted, estValue
                         from read_parquet('{IX}') where mainType='ContractNotices' and not coalesce(isCorr,false) and not coalesce(isCancelled,false)
                           and datePublished >= timestamp '2021-01-04' and org is not null order by datePublished, noticeId""").fetchall()
    os.makedirs(os.path.join(LAB, "corpus_extra"), exist_ok=True)
    xp = os.path.join(LAB, "corpus_extra", "fi-hilma-calls-2021.jsonl")
    bynum = {}
    with open(xp, "w") as f:
        for nid, pid, old, d, title, descr, cpv, lotcpv, lott, org, num, ted, est in rows:
            bynum[num] = proc(pid, old, nid)
            cpvs = sorted({x for x in ((cpv or "") + " " + (lotcpv or "")).split() if x.isdigit()})
            f.write(json.dumps({"tid": ted if ted and re.fullmatch(r"\d{1,8}-20\d\d", ted) else "hilma:%s" % num, "date": str(d), "kind": "competition", "country": "FIN", "buyer": org,
                                "title": title or "", "text": ((lott or "") + " " + (descr or ""))[:700], "cpvs": cpvs, "value_eur": est, "url": url(pid, old, nid),
                                "procedure_id": proc(pid, old, nid), "ids": []}, ensure_ascii=False) + "\n")
    print("hilma calls", len(rows))
    evs, skipped = [], 0
    for r in csv.DictReader(open(os.path.join(H, "signals", "proof", "w3-construction-chain-buildings.csv"))):
        rx = name_rx(r["name"])
        if not r["works_tender_date"] or r["works_tender_date"] < "2021-01-04" or not rx:
            skipped += 1
            continue
        evs.append({"date": r["works_tender_date"], "date_basis": "published", "org": r["buyer"], "country": "FIN", "procedure_id": bynum.get(r["works_tender_id"]),
                    "text": "Works call for %s (%s, %s): %s" % (r["name"], r["kind"], r["works_class"], r["works_title"][:140]), "url": r["works_tender_url"],
                    "source": r["kind"], "object_regex": rx})
    evs.sort(key=lambda e: (e["date"], e["url"]))
    tender = {"kinds": ["competition"], "cpv_prefixes": FIT, "text_regex": None, "min_value_eur": None, "same_cpv_digits": None, "event_regex_field": "object_regex"}
    sig = {"id": "fi-construction-chain-fit-out", "title": "Finland: a works call for a named building, then the calls for what goes inside",
           "idea": "A buyer that tenders the main works of a school, hall or hospital it names will later tender the furniture, equipment, IT and cleaning for that same building.",
           "demand": "new", "family": "construction-chain",
           "source": {"name": "Hilma, the Finnish national procurement portal: works calls that name a public building (list from the construction-chain lane)",
                      "url": "https://www.hankintailmoitukset.fi/", "how_dated": "publication date of the works call on Hilma"},
           "events_complete": True,
           "events_note": "Every named building with a main works call on Hilma from January 2021, as listed in signals/proof/w3-construction-chain-buildings.csv (%d buildings; %d left out: works call before 2021 or a one-word name). Same building = the call's text has the building's name word followed by the kind of building ('Viialan ... koulu'); this is the bench's stand-in for the lane's name matching." % (len(evs), skipped),
           "corpus_extra": "lab/corpus_extra/fi-hilma-calls-2021.jsonl", "corpus_extra_complete": True,
           "rule": {"sentence": "If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning (CPV 30, 32, 33, 35, 37, 38, 39, 48 or 9091) that names the same building within 36 months.",
                    "join": "org", "anchor": "date", "window_days": [0, 1095], "tender": tender,
                    "knob": {"name": "window_days", "label": "how long we wait for the fit-out call", "cautious": 540, "balanced": 1095, "wide": 1460},
                    "scope": {"countries": ["FIN"], "buyers": "signal_orgs"}, "cut_date": None},
           "claimed": {"where": "signals/proof/w3-construction-chain.md", "n_signals": 862, "hit_rate": 0.122, "median_lead_days": 422, "baseline": 0.023, "verdict": None,
                       "text": "105 of 862 named buildings (works calls 2019 to 2023) got a fit-out call naming the building within 36 months, median 422 days; placebo 58 after against 11 before, of 481"},
           "events": evs}
    json.dump(sig, open(os.path.join(LAB, "signals", "existing", sig["id"] + ".json"), "w"), ensure_ascii=False)
    print(sig["id"], len(evs), "skipped", skipped)


if __name__ == "__main__":
    main()
