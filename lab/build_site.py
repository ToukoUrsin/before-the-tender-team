#!/usr/bin/env python3
"""Signal Lab: build the static page lab/site/index.html from the verdict cards in lab/cards/.
Usage: python3 lab/build_site.py        (no network, no model; fonts and data are embedded in the one file)"""
import base64, datetime, glob, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "film", "assets", "fonts")


def b64(name):
    return base64.b64encode(open(os.path.join(FONTS, name), "rb").read()).decode()


def money(v):
    return "EUR {:,.0f}".format(v)


def show(knob, p):
    """One short phrase for a knob position."""
    v, w, lab = p.get("value"), p.get("window_days"), p.get("label")
    if knob == "window_days" and w:
        lo, hi = w
        if lo < 0:
            return "from %d days before to %d days after the expected date" % (-lo, hi)
        if lo > 0:
            return "%d to %d days after the signal" % (lo, hi)
        return "wait up to %d days" % hi
    if knob == "min_value":
        return "signals of %s or more" % money(v) if v else "every signal, any value"
    if knob == "min_tender_value":
        return "tenders of %s or more" % money(v) if v else "tenders of any value"
    if knob == "confidence":
        return "confidence %s or more" % v
    if knob == "source":
        return " + ".join(v) if isinstance(v, list) else str(v)
    return str(v)


def slim(c):
    knob = c["tuning"]["what_to_turn"]
    curve = []
    for p in c["tuning"]["curve"]:
        if knob["knob"] == "source" and not p.get("label"):
            continue
        curve.append({"label": p.get("label"), "value": p.get("value"), "show": show(knob["knob"], p), "predictions": p["predictions"], "came_true": p["came_true"], "hit_rate": p["hit_rate"],
                      "tenders_caught": p.get("tenders_caught"), "tenders_in_scope": p.get("tenders_in_scope"), "share_of_tenders_caught": p.get("share_of_tenders_caught"),
                      "median_lead_days": p.get("median_lead_days"), "lift": p.get("lift_random_days"), "org": p.get("org_level")})
    bal = next((i for i, p in enumerate(curve) if p["label"] == "balanced"), 0)
    b = c["baseline"]
    lr = b.get("lift_vs_random_days")
    sc = c["coverage"].get("scope") or {}
    cs = sc.get("countries") or []
    return {"id": c["id"], "title": c["title"], "rule": c["rule"], "idea": c.get("idea"), "demand": c.get("demand"), "family": c.get("family"), "verdict": c["verdict"], "why": [w.replace("fails: ", "", 1) for w in c["why"]],
            "checks": c["checks"], "join": c["join"], "fresh": "/fresh/" in (c.get("signal_file") or "") or bool(c.get("fresh")), "file": c.get("signal_file"),
            "countries": ", ".join(cs) if len(cs) <= 4 else "%d countries" % len(cs),
            "source": {"name": (c.get("source") or {}).get("name"), "url": (c.get("source") or {}).get("url")},
            "signals": {k: c["signals"].get(k) for k in ("in_file", "scoreable", "first", "last", "complete_list")},
            "n": c["hit_rate"]["of"], "hit": c["hit_rate"]["rate"], "leadm": c["lead_days"].get("median"), "liftv": lr["lift"] if lr and c["join"] != "identifier" else None,
            "placebo": [c["leakage"].get("identifier_in_a_call_on_or_before_signal"), c["leakage"].get("identifier_seen_in_a_call")] if c["join"] == "identifier" else None,
            "baseline": {k: b.get(k) for k in ("after_signal", "same_orgs_random_days", "matched_orgs_same_days", "same_orgs_window_before")},
            "lead": {k: c["lead_days"].get(k) for k in ("n", "p10", "median", "p90", "share_30_days_or_more", "histogram")},
            "knob": {"label": knob.get("label") or knob["knob"], "fewer_false_alarms": knob.get("fewer_false_alarms"), "fewer_misses": knob.get("fewer_misses")},
            "curve": curve, "bal": bal,
            "oot": {k: c["out_of_time"].get(k) for k in ("cut_date", "holds", "note")} | {s: ({k: c["out_of_time"][s].get(k) for k in ("hit_rate", "predictions")} if c["out_of_time"].get(s) else None) for s in ("before", "after")},
            "claimed": {"text": (c.get("claimed") or {}).get("text")},
            "examples": c.get("examples") or [], "nohit": (c.get("example_signals_without_tender") or [])[:2]}


def main():
    cards = []
    for p in sorted(glob.glob(os.path.join(HERE, "cards", "*.json"))):
        c = json.load(open(p))
        if "verdict" in c and not any(x in (c.get("signal_file") or "") for x in ("/candidates/", "/tested/")):   # finder candidates and ad-hoc tests are not traces
            cards.append(c)
    fresh = []
    fp = os.path.join(HERE, "fresh_ideas.json")
    if os.path.exists(fp):
        by = {c["id"]: c for c in cards}
        for f in json.load(open(fp)):
            f["cards"] = [i for i in f["cards"] if i in by]
            if f["cards"]:
                fresh.append(f)
                for i in f["cards"]:
                    by[i]["fresh"] = True
                f["cards"] += [i for i in f.get("also", []) if i in by]   # related traces from other lanes: shown with the idea, not marked fresh
    data = {"built": datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y %H:%M UTC"), "corpus": {"calls": cards[0]["corpus"]["calls"], "notices": cards[0]["corpus"]["notices"]},
            "thresholds": cards[0]["thresholds"], "fresh": fresh, "cards": [slim(c) for c in cards]}
    html = open(os.path.join(HERE, "site", "template.html")).read()
    html = html.replace("__FONT_INTER__", b64("InterTight-var.ttf")).replace("__FONT_MONO__", b64("IBMPlexMono-Regular.ttf")).replace("__FONT_MONO_M__", b64("IBMPlexMono-Medium.ttf"))
    html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    json.dump(data["cards"], open(os.path.join(HERE, "site", "cards.json"), "w"), ensure_ascii=False, separators=(",", ":"))   # for Tender Watch (INTEGRATE.md)
    out = os.path.join(HERE, "site", "index.html")
    open(out, "w").write(html)
    print("wrote", out, "%d cards, %.1f MB" % (len(cards), len(html) / 1e6))


if __name__ == "__main__":
    main()
