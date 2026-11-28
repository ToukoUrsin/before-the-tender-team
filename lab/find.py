#!/usr/bin/env python3
"""Signal Lab idea finder: proposes candidate signals and writes signal files that lab/bench.py can score.

  ROUTE A  codes that travel across tender documents
    python3 lab/find.py shapes --country ITA [--cpv 33,38] [--since 2024-01-01] [--top 25]
    python3 lab/find.py shapes --country ITA --emit A99A99999999999      # a shape (only the characters 9 A H . _ / -)
    python3 lab/find.py shapes --country ESP --emit EQC                  # anything else is read as a literal prefix
    python3 lab/find.py shapes --country ITA --emit IR:AA9999999         # PREFIX:SHAPE = exactly one row of the table
  ROUTE B  who must fund, approve or schedule a purchase before the tender
    python3 lab/find.py approvals --country FIN --buyer hospital [--emit]
    python3 lab/find.py approvals --list

Deterministic: no model, no network, no clock. Samples are taken by smallest md5. Organisations only.

================================ ROUTE A: how a "shape" is made ================================
Input: lab/corpus/tokens.parquet = code-shaped tokens of every notice (upper case, 7-50 characters of A-Z 0-9 . _ / -,
at least 4 digits; see lab/build_corpus.py).
 A1  every digit becomes 9 and every letter becomes A, run lengths are kept exactly, separators . _ / - stay as they are:
     J51B21001230006 -> A99A99999999999      EQC2024-007888-P -> AAA9999-999999-A
     (exact lengths are kept because a fixed length is what tells one register from another).
 A2  hash-like codes: a token without separators, 8+ characters, with digits and letters, whose letters after the first
     character are all A-F. If, for one length and one kind of first character, such tokens spread over 6 or more A1 shapes
     and no single shape holds half of them, the letters wander (a checksum or hexadecimal number) and the tokens are put
     in one shape: first character class + H for every other position (Italy's tender code CIG -> 9HHHHHHHHH or AHHHHHHHHH).
     Italy's project code CUP keeps its own shape because one A1 shape holds nearly all 15-character tokens.
 A3  literal prefix: the leading run of 2+ letters, the separator after it, and a year (1900-2099) when it is followed by a
     separator: EQC2024-007888-P -> "EQC2024-", ARCA_2017_052 -> "ARCA_2017_", PE056421-23 -> "PE".
     A prefix carried by 5 or more distinct codes of a shape gets its own row (the prefix names the issuer);
     all other codes of the shape stay in the row with an empty prefix.

================================ ROUTE A: noise rules (applied in this order) ================================
Token rules (regular expressions, see NOISE below; the count dropped by each rule is printed under the table):
 N1  digits_only   no letter and no separator: cannot be told from a phone number, VAT number, amount, postcode, CPV code
                   or TED number. Kept with --keep-digits, minus 8-digit dates and numbers starting 00.
 N2  date          day-month-year with a month name, year + a word (2025-MAGGIO, 2000-LUVULTA), ISO date with a time
                   (2024-03-12T10), day.month ranges (1.9.-30.4), quarters and half-years (Q4/2022)
 N3  phone         TEL/FAX/PUH... followed by digits
 N4  postcode      country letters, hyphen, 4-5 digits (FI-00100, DE-10115)
 N5  cpv_nuts      CPV/NUTS written with their label (the bare forms are digits only or too short to be in the corpus)
 N6  ted_number    OJ S and TED notice numbers (2024/S 123-456789, 123456-2024)
 N7  company_id    VAT with a country prefix, IBAN, labelled company numbers (CF, NIF, NIP, SIRET, ICO ...);
                   Spain: NIF of legal bodies. These identify the buyer or a supplier, not a purchase.
 N8  personal_id   Italian personal fiscal code, Spanish DNI/NIE: always dropped (organisations only).
 N9  url_file      web addresses, domain endings, file names, paths with 4+ slashes. '@' never survives the corpus
                   tokenizer, so e-mail fragments are caught here as domain endings.
 N10 standard      ISO 9001, EN 60601, DIN/UNI/CEI/IEC/ASTM/ECSS ... and national prefixes followed by EN or ISO
 N11 law_ref       act, regulation or directive number / year (L.101/2021, L.N.120/2020, UE.2016/679, 93/42/EEC)
 N12 amount_unit   number or range + currency or unit (500000EUR, 1200MM, 31-34CM, 60X40X20), currency + number
 N13 atc           ATC drug class codes (A01AB03): a catalogue, not a purchase
Code rules (computed inside the chosen country slice):
 S1  buyer_own     a code quoted in at least half of a buyer's procedures (buyer has 4+ procedures, code in 3+ of them)
                   belongs to the buyer itself (its VAT, registration or profile number): dropped for that buyer.
 S2  everywhere    a code quoted by more than 5 buyers or in more than 40 procedures is boilerplate
                   (a law, a platform, a product number), not one purchase.

================================ ROUTE A: columns and ranking ================================
 codes    distinct codes of the row            buyers   distinct buyer names quoting them      notices  distinct notices
 repeat   share of codes seen in 2+ notices on different dates
 ahead    share of codes whose earliest non-call notice (planning, consultation, result, modification, direct-award
          prenotice) is followed, strictly later and in another procedure, by a call (competition notice) quoting the code
 lead     median days from that earliest non-call notice to the first such call (codes counted in "ahead" only)
 early    share of codes already quoted in a call on or before that non-call notice (the bench calls this the placebo)
 score  = 100 * (0.5*repeat + 0.5*ahead) * min(1, log10(codes)/3) * min(1, log10(buyers)/2)
          (1,000 codes and 100 buyers give full weight; ties: more codes first, then shape, then prefix)
 A row needs 10+ codes and 3+ buyers (fewer buyers = one buyer's own file numbering).

================================ ROUTE B ================================
lab/approvals.json holds one row per (country, buyer type, step). A row is "measured" only when this project tested the
source (lab_signal = the signal file that tests it). Rows marked "generic: not verified for this country" are well-known
steps nobody here checked; "not checked" rows have no source at all. A URL is shown only if it is in the project files.
The verdict, hit rate and median lead next to a step are read from lab/cards/<lab_signal>.json when the command runs.
"""
import sys, os, re, json, math, glob, hashlib, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, "corpus")
NONCALL = ("planning", "consultation", "result", "modification", "direct_award_prenotice")
MIN_CODES, MIN_BUYERS, PREFIX_MIN_CODES = 10, 3, 5
OWN_MIN_PROC, OWN_MIN_HITS, OWN_SHARE = 4, 3, 0.5
WIDE_BUYERS, WIDE_PROCS = 5, 40
EVENT_CAP = 5000
BUYER_TYPES = ["hospital", "university", "municipality", "region", "state_agency", "utility"]
STEPS = ["fund", "approve", "plan", "schedule", "consult", "review"]

_STD = "ISO|IEC|EN|DIN|UNI|CEI|UNE|ASTM|IEEE|VDE|VDI|ETSI|ECSS|ANSI|AAMI|OHSAS|RFC"
_CUR = "EUR|EURO|EUROS|USD|GBP|SEK|NOK|DKK|PLN|CZK|HUF"
NOISE = [  # (rule, RE2 pattern on the upper-case token, country or None)
    ("date", r"^[0-9]{1,2}[./-]?(JAN|FEB|MAR|APR|MAY|MAI|JUN|JUL|AUG|SEP|OCT|OKT|NOV|DEC|DEZ|GEN|MAG|GIU|LUG|AGO|SET|OTT|DIC|ENE|ABR)[A-Z]*[./-]?(19|20)?[0-9]{2}$|^(19|20)[0-9]{2}-[01][0-9]-[0-3][0-9]T|^(19|20)[0-9]{2}[-/._]?(JAN|FEB|MAR|APR|MAY|MAI|JUN|JUL|AUG|SEP|OCT|OKT|NOV|DEC|DEZ|GEN|MAG|GIU|LUG|AGO|SET|OTT|DIC|ENE|ABR)[A-Z]*$|^[0-9]{1,2}\.[0-9]{1,2}\.([0-9]{4})?-[0-9]|^[QHKT][1-4]/(19|20)[0-9]{2}$|^(19|20)[0-9]{2}-[A-Z]+$", None),
    ("phone", r"^(TEL|TELEFON|TELEFONO|FAX|PHONE|TFNO|TLF|PUH|GSM|MOB)[.:/_-]?[0-9]", None),
    ("postcode", r"^(A|B|D|DE|F|FR|FI|FIN|I|IT|E|ES|PL|CZ|SK|H|HU|P|PT|GR|NL|S|SE|N|NO|DK|L|CH|UK|GB)-[0-9]{4,5}$", None),
    ("cpv_nuts", r"^CPV[.:/_-]?[0-9]{8}|^NUTS[.:/_-]?[A-Z]{2}", None),
    ("ted_number", r"^(OJS?|TED|S)[-/_.]?[0-9]{3}[-/][0-9]{6}$|^[0-9]{4}/S[-_.]?[0-9]{3}-[0-9]{6}$|^[0-9]{5,8}-(19|20)[0-9]{2}$", None),
    ("personal_id", r"^[A-Z]{6}[0-9]{2}[A-Z][0-9]{2}[A-Z][0-9]{3}[A-Z]$", None),
    ("personal_id", r"^[0-9]{8}[A-Z]$|^[XYZ][0-9]{7}[A-Z]$", "ESP"),
    ("company_id", r"^(ATU|BE|BG|CY|CZ|DE|DK|EE|EL|ES|FI|FR|GB|HR|HU|IE|IT|LT|LU|LV|MT|NL|PL|PT|RO|SE|SI|SK|CHE|NO)[-.]?[0-9]{7,12}[A-Z0-9]{0,3}$|^[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}$|^(CF|PI|PIVA|P\.IVA|VAT|NIF|CIF|NIP|REGON|KRS|SIRET|SIREN|ICO|DIC|CVR|KVK)[-.:/_]?[0-9]", None),
    ("company_id", r"^[A-HJ-NP-SUVW][0-9]{7}[0-9A-J]$", "ESP"),
    ("url_file", r"WWW|HTTP|\.(COM|ORG|NET|EU|GOV|EDU|INFO|IT|ES|DE|FR|FI|SE|NO|DK|PL|CZ|SK|HU|PT|GR|NL|UK)(/|$)|\.(PDF|DOCX?|XLSX?|ODT|RTF|HTML?|PHP|ASPX?|ZIP|RAR|7Z|XML|JSON|CSV|P7M|JPE?G|PNG|DWG|TXT)$|(/[^/]+){4,}", None),
    ("standard", r"^(" + _STD + r")([-/._:]?(" + _STD + r"|TS|TR|STD))*[-/._:]?[0-9]|^(PN|CSN|STN|SFS|SS|NS|DS|NEN|NBN|NF|BS|OENORM|ONORM|SN|LST|EVS)[-/._]?(EN|ISO|IEC)", None),
    ("law_ref", r"^(L|N|D|DL|DLGS|D\.LGS|DPR|DPCM|DM|RD|LEY|LOI|ART|NR|NO|NUM)\.?[0-9]{1,6}/(19|20)?[0-9]{2}$|^(UE|EU|CE|EC|EG|EWG|EEC)[-./]?(NO?[-./]?)?[0-9]{1,4}/[0-9]{2,4}$|^[0-9]{2,4}/[0-9]{1,4}/(CE|EC|EEC|CEE|UE|EU|EG|EWG|EURATOM)$|^([A-Z]{1,5}\.){1,4}[0-9]{1,6}/(19|20)?[0-9]{2}$", None),
    ("amount_unit", r"^[0-9][0-9.,/X-]*(" + _CUR + r"|KG|MM|CM|ML|MG|KW|KWH|KV|KVA|MW|MQ|M2|M3|GB|TB|MB|MHZ|GHZ|HZ|RPM|BAR|DPI|PCS|STK|UDS|KPL|SZT|PZ)$|^(" + _CUR + r")[0-9]|^[0-9]+([.,][0-9]+)?X[0-9]+([.,][0-9]+)?(X[0-9]+([.,][0-9]+)?)?(MM|CM|M)?$", None),
    ("atc", r"^[A-Z][0-9]{2}[A-Z]{2}[0-9]{2}($|-)", None),
]
DIGIT_NOISE = r"^(19|20)[0-9]{2}(0[1-9]|1[0-2])([0-2][0-9]|3[01])$|^([0-2][0-9]|3[01])(0[1-9]|1[0-2])(19|20)[0-9]{2}$|^00"
PREFIX_RX = r"^[A-Z]{2,}[._/-]?((19|20)[0-9]{2}[._/-])?"

ISSUERS = [  # (country or None, "prefix"|"shape", value, likely issuer). Only issuers this project has already met.
    ("ESP", "prefix", "EQC", "Agencia Estatal de Investigación (AEI), equipment grant call; the register side is already tested in lab/signals/existing/es-eqc-grants-*.json"),
    ("ITA", "shape", "A99A99999999999", "the national project code register (CUP, OpenCUP); the register side is already tested in lab/signals/existing/it-cup-*.json"),
    ("ITA", "shape", "9HHHHHHHHH", "ANAC tender code (CIG): issued when the procedure itself is opened, so no register can be ahead of the tender"),
    ("ITA", "shape", "AHHHHHHHHH", "ANAC tender code (CIG): issued when the procedure itself is opened, so no register can be ahead of the tender"),
    ("FRA", "prefix", "ANR-", "Agence nationale de la recherche; see lab/signals/existing/fr-anr-france2030-project-codes.json"),
    ("CZE", "prefix", "CZ.", "Czech EU-fund project number (DotaceEU list of operations); see lab/signals/existing/cz-eu-fund-operations-*.json"),
    ("POL", "prefix", "FENG", "Polish EU-fund programme lists; see lab/signals/existing/pl-eu-fund-selection-lists.json"),
    ("POL", "prefix", "FENX", "Polish EU-fund programme lists; see lab/signals/existing/pl-eu-fund-selection-lists.json"),
    ("POL", "prefix", "FERS", "Polish EU-fund programme lists; see lab/signals/existing/pl-eu-fund-selection-lists.json"),
    ("POL", "prefix", "KPO", "Polish recovery plan lists; see lab/signals/existing/pl-eu-fund-selection-lists.json"),
]


def md5(s):
    return hashlib.md5(s.encode("utf-8")).hexdigest()


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-") or "x"


def pc(x):
    return "-" if x is None else "%d%%" % round(100 * x)


def likely_issuer(country, shape, prefix):
    for c, kind, val, name in ISSUERS:
        if c and c != country:
            continue
        if (kind == "shape" and shape == val) or (kind == "prefix" and prefix and prefix.startswith(val)):
            return name
    return None


# ---------------------------------------------------------------------------------------------- ROUTE A
def build_codes(a):
    """Returns a duckdb connection with temp tables n (notices of the slice), s (clean sightings), code (one row per code)."""
    import duckdb
    if not re.fullmatch(r"[A-Z]{3}", a.country):
        raise SystemExit("--country takes an ISO alpha-3 code, e.g. ITA, ESP, FIN")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.since):
        raise SystemExit("--since takes a date, e.g. 2024-01-01")
    cpv = [x for x in (a.cpv or "").split(",") if x]
    if any(not re.fullmatch(r"\d{2,8}", x) for x in cpv):
        raise SystemExit("--cpv takes CPV prefixes separated by commas, e.g. 33,38")
    c = duckdb.connect()
    c.execute("set threads=%d" % int(os.environ.get("LAB_THREADS", "4")))
    cpv_sql = (" and regexp_matches(array_to_string(cpvs,' '), '(^| )(%s)')" % "|".join(cpv)) if cpv else ""
    c.execute(f"""create temp table n as select k, date, kind, coalesce(nullif(procedure_id,''), 'k'||k) proc,
        trim(coalesce(buyer_name,'')) buyer, url, title from '{CORPUS}/calls.parquet'
        where country='{a.country}' and date >= date '{a.since}'{cpv_sql}""")
    c.execute(f"create temp table t as select tok, k from '{CORPUS}/tokens.parquet' where k in (select k from n)")
    whens = []
    if a.keep_digits:
        whens.append("when regexp_matches(tok,'^[0-9]+$') and regexp_matches(tok,'%s') then 'digits_only'" % DIGIT_NOISE)
    else:
        whens.append("when regexp_matches(tok,'^[0-9]+$') then 'digits_only'")
    for name, rx, ctry in NOISE:
        if ctry and ctry != a.country:
            continue
        whens.append("when regexp_matches(tok,'%s') then '%s'" % (rx.replace("'", "''"), name))
    c.execute("create temp table t1 as select tok, k, case %s else '' end noise from t" % " ".join(whens))
    dropped = dict(c.execute("select noise, count(distinct tok) from t1 where noise<>'' group by 1 order by 1").fetchall())
    c.execute("create temp table s0 as select t1.tok, n.k, n.date, n.kind, n.proc, n.buyer from t1 join n using (k) where noise=''")
    # S1 buyer's own numbers, S2 boilerplate
    c.execute("create temp table bp as select buyer, count(distinct proc) npb from n group by 1")
    c.execute(f"""create temp table own as select tok, buyer from (select tok, buyer, count(distinct proc) np from s0 group by 1,2) x
        join bp using (buyer) where npb >= {OWN_MIN_PROC} and np >= {OWN_MIN_HITS} and np >= {OWN_SHARE} * npb""")
    c.execute(f"create temp table wide as select tok from s0 group by tok having count(distinct buyer) > {WIDE_BUYERS} or count(distinct proc) > {WIDE_PROCS}")
    dropped["buyer_own"] = c.execute("select count(distinct tok) from own").fetchone()[0]
    dropped["everywhere"] = c.execute("select count(*) from wide").fetchone()[0]
    c.execute("""create temp table s as select s0.* from s0 anti join own using (tok, buyer) anti join wide using (tok)""")
    # A1 shape, A2 hash-like merge, A3 prefix
    c.execute(f"""create temp table c0 as select tok, regexp_replace(regexp_replace(tok,'[0-9]','9','g'),'[A-Z]','A','g') shape0,
        (length(tok) >= 8 and regexp_matches(tok,'^[A-Z0-9]+$') and regexp_matches(tok,'[A-Z]') and regexp_matches(substr(tok,2),'^[0-9A-F]+$')) hexy,
        regexp_extract(tok, '{PREFIX_RX}') prefix0 from (select distinct tok from s)""")
    groups = {}
    for shape0, n in c.execute("select shape0, count(*) from c0 where hexy group by 1").fetchall():
        groups.setdefault((len(shape0), shape0[0]), []).append(n)
    merge = sorted(g for g, ns in groups.items() if len(ns) >= 6 and max(ns) < 0.5 * sum(ns))
    cond = " or ".join("(length(tok)=%d and left(shape0,1)='%s')" % g for g in merge) or "false"
    c.execute(f"""create temp table c1 as select tok, case when hexy and ({cond}) then left(shape0,1) || repeat('H', length(tok)-1) else shape0 end shape, prefix0 from c0""")
    c.execute(f"""create temp table c2 as select tok, shape, case when prefix0 <> '' and count(*) over (partition by shape, prefix0) >= {PREFIX_MIN_CODES} then prefix0 else '' end prefix from c1""")
    nc = ",".join("'%s'" % x for x in NONCALL)
    c.execute(f"""create temp table agg as select tok, count(distinct k) nk, count(distinct date) nd, count(distinct proc) np,
        min(k) filter (kind in ({nc}) and buyer <> '') nc_k from s group by tok""")
    c.execute("""create temp table code as select a.tok, c2.shape, c2.prefix, a.nk, a.nd, a.np, a.nc_k, n.date nc_date, n.proc nc_proc
        from agg a join c2 using (tok) left join n on n.k = a.nc_k""")
    # the call that follows the earliest non-call sighting (other procedure, strictly later), and calls on or before it
    c.execute("""create temp table nxt as select c.tok, min(s.k) call_k, min(s.date) call_date from code c join s on s.tok = c.tok
        where s.kind = 'competition' and s.date > c.nc_date and s.proc <> c.nc_proc group by c.tok""")
    c.execute("""create temp table early as select distinct c.tok from code c join s on s.tok = c.tok
        where s.kind = 'competition' and s.date <= c.nc_date and s.proc <> c.nc_proc""")
    return c, dropped, merge


def cmd_shapes(a):
    c, dropped, merge = build_codes(a)
    if a.emit:
        return emit_shape(c, a)
    rows = c.execute(f"""
        with b as (select c.shape, c.prefix, count(distinct s.buyer) buyers, count(distinct s.k) notices from code c join s using (tok) group by 1,2),
        m as (select c.shape, c.prefix, count(*) codes, avg((c.nd >= 2)::int) repeat, avg((c.nc_k is not null)::int) with_noncall,
              avg((x.tok is not null)::int) ahead, median(x.call_date - c.nc_date) lead, count(x.tok) n_ahead, avg((e.tok is not null)::int) early
              from code c left join nxt x using (tok) left join early e using (tok) group by 1,2)
        select m.*, b.buyers, b.notices from m join b using (shape, prefix) where codes >= {MIN_CODES} and buyers >= {MIN_BUYERS}""").fetchall()
    cols = ["shape", "prefix", "codes", "repeat", "with_noncall", "ahead", "lead", "n_ahead", "early", "buyers", "notices"]
    out = []
    for r in rows:
        d = dict(zip(cols, r))
        d["score"] = round(100 * (0.5 * d["repeat"] + 0.5 * d["ahead"]) * min(1, math.log10(d["codes"]) / 3) * min(1, math.log10(d["buyers"]) / 2), 2)
        out.append(d)
    out.sort(key=lambda d: (-d["score"], -d["codes"], d["shape"], d["prefix"]))
    out = out[:max(a.top, 200)]
    # examples: codes that were ahead first, then codes seen on 2+ dates, then smallest md5
    c.execute("create temp table want(shape varchar, prefix varchar)")
    c.executemany("insert into want values (?, ?)", [(d["shape"], d["prefix"]) for d in out] or [("", "")])
    ex = c.execute("""select shape, prefix, tok, nc_k, call_k, k1, k2 from (
          select c.shape, c.prefix, c.tok, c.nc_k, x.call_k, row_number() over (partition by c.shape, c.prefix
                 order by (x.tok is not null) desc, (c.nd >= 2) desc, md5(c.tok)) rn,
                 (select min(k) from s where s.tok = c.tok) k1, (select max(k) from s where s.tok = c.tok) k2
          from code c join want w on w.shape = c.shape and w.prefix = c.prefix left join nxt x using (tok)) where rn <= 3 order by shape, prefix, rn""").fetchall()
    url = dict(c.execute("select k, url from n where k in (select unnest(?))", [[k for e in ex for k in e[3:] if k is not None] or [-1]]).fetchall())
    exm = {}
    for shape, prefix, tok, nc_k, call_k, k1, k2 in ex:
        m = exm.setdefault((shape, prefix), {"codes": [], "urls": []})
        m["codes"].append(tok)
        if not m["urls"]:
            ks = [nc_k, call_k] if call_k is not None else [k1, k2]
            m["urls"] = sorted(set(url[k] for k in ks if k is not None and url.get(k)))
    for i, d in enumerate(out, 1):
        m = exm.get((d["shape"], d["prefix"]), {"codes": [], "urls": []})
        d.update(rank=i, example_codes=m["codes"], example_urls=m["urls"], likely_issuer=likely_issuer(a.country, d["shape"], d["prefix"]) or "issuer to be found",
                 lead=None if d["lead"] is None else float(d["lead"]))
        for k in ("repeat", "with_noncall", "ahead", "early"):
            d[k] = round(d[k], 4)
    n_notices, n_codes = c.execute("select (select count(*) from n), (select count(*) from code)").fetchone()
    suffix = ("-cpv" + "-".join(x for x in a.cpv.split(",") if x) if a.cpv else "") + ("-since" + a.since if a.since != "2021-01-01" else "") + ("-digits" if a.keep_digits else "")
    path = os.path.join(HERE, "candidates", "shapes-%s%s.json" % (a.country, suffix))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    doc = {"country": a.country, "cpv_prefixes": [x for x in (a.cpv or "").split(",") if x], "since": a.since, "notices_in_slice": n_notices, "codes_after_noise_rules": n_codes,
           "distinct_tokens_dropped_by_rule": dropped, "hash_like_groups_merged": ["%s + %d x H" % (g[1], g[0] - 1) for g in merge],
           "columns": "see the top of lab/find.py (repeat, ahead, lead, early, score)", "rows": out}
    json.dump(doc, open(path, "w"), indent=1, ensure_ascii=False, sort_keys=True)
    print("Code shapes in %s tender notices since %s%s: %d notices, %d codes left after the noise rules" % (a.country, a.since, (", CPV " + a.cpv) if a.cpv else "", n_notices, n_codes))
    print("%3s %6s  %-26s %-14s %6s %6s %7s %6s %5s %6s %5s  %s" % ("#", "score", "shape", "prefix", "codes", "buyers", "notices", "repeat", "ahead", "lead d", "early", "examples"))
    for d in out[:a.top]:
        print("%3d %6.1f  %-26s %-14s %6d %6d %7d %6s %5s %6s %5s  %s" % (d["rank"], d["score"], d["shape"][:26], d["prefix"][:14] or "-", d["codes"], d["buyers"], d["notices"], pc(d["repeat"]), pc(d["ahead"]),
              "-" if d["lead"] is None else "%d" % d["lead"], pc(d["early"]), ", ".join(d["example_codes"][:2])))
        for u in d["example_urls"][:2]:
            print("%12s%s" % ("", u))
    print("dropped (distinct tokens): " + ", ".join("%s %d" % kv for kv in sorted(dropped.items())))
    if merge:
        print("hash-like groups put in one shape: " + ", ".join("%s + %d x H" % (g[1], g[0] - 1) for g in merge))
    print("table: " + os.path.relpath(path, os.path.dirname(HERE)))
    print("next: python3 lab/find.py shapes --country %s --emit '<shape or prefix>'   then   nice -n 10 python3 lab/bench.py <file> --quiet" % a.country)
    return 0


def emit_shape(c, a):
    arg = a.emit.strip().upper() if not re.fullmatch(r"[9AH._/\-]+", a.emit.strip()) else a.emit.strip()
    both = re.fullmatch(r"([^:]+):([9AH._/\-]+)", arg) if a.emit_as == "auto" else None   # PREFIX:SHAPE = one row of the table
    as_shape = bool(re.fullmatch(r"[9AH._/\-]+", arg)) if a.emit_as == "auto" else a.emit_as == "shape"
    if both:
        as_shape = False
        c.execute("create temp table pick as select * from code where starts_with(tok, ?) and shape = ?", [both.group(1), both.group(2)])
        arg = both.group(1)
    else:
        c.execute("create temp table pick as select * from code where " + ("shape = ?" if as_shape else "starts_with(tok, ?)"), [arg])
    total, with_nc = c.execute("select count(*), count(nc_k) from pick").fetchone()
    if not total:
        raise SystemExit("no code in %s matches %s '%s' after the noise rules (run the table first; --emit-as shape|prefix forces the reading)" % (a.country, "shape" if as_shape else "prefix", arg))
    rows = c.execute(f"""select p.tok, n.date, n.buyer, n.url, n.title, n.kind from pick p join n on n.k = p.nc_k
        order by md5(p.tok), p.tok limit {EVENT_CAP}""").fetchall()
    events = [{"date": str(d), "date_basis": "published", "org": buyer, "country": a.country, "id": tok, "text": (title or "")[:200], "url": u, "source": kind}
              for tok, d, buyer, u, title, kind in rows if buyer and u]
    events.sort(key=lambda e: (e["date"], e["id"]))
    shapes = [r[0] for r in c.execute("select shape from pick group by 1 order by count(*) desc, 1 limit 3").fetchall()]
    prefixes = [r[0] for r in c.execute("select prefix from pick where prefix <> '' group by 1 order by count(*) desc, 1 limit 1").fetchall()]
    issuer = likely_issuer(a.country, shapes[0], arg if not as_shape else (prefixes[0] if prefixes else ""))
    what = ("shape %s" % arg) if as_shape else ("prefix %s (shape %s)" % (arg, shapes[0]))
    sid = "shape-%s-%s" % (a.country.lower(), slug(a.emit.strip()))
    cpv = [x for x in (a.cpv or "").split(",") if x]
    sig = {
        "id": sid,
        "title": "%s: codes of %s seen in a non-call notice, then quoted in a call" % (a.country, what),
        "idea": "A code of this family shows up in a prior notice, an award or a contract change before a call quotes it, so whoever issues the code knows about the purchase before the call.",
        "demand": "both", "family": "fresh",
        "source": {"name": "Signal Lab tender corpus (TED and national portal notices), code-shaped tokens of %s, %s" % (a.country, what), "url": "https://ted.europa.eu/",
                   "how_dated": "publication date of the earliest non-call notice (planning, consultation, result, modification or direct-award prenotice) that quotes the code"},
        "events_complete": True,
        "events_note": ("Self-test inside the tender corpus, not an outside source. %d codes match %s in %s%s; %d of them appear in at least one non-call notice and are the events here%s. "
                        "Each event is the earliest such notice of one code. The test only shows whether this code family carries across documents in time: an award or a prior notice quoting the code, then a later call quoting it. "
                        "It does not show that the code can be read before any tender document exists. Next step: find the register that issues the code before any tender document and test that register. Likely issuer: %s.")
                       % (total, what, a.country, (" (CPV %s)" % a.cpv) if a.cpv else "", with_nc, (", cut to the %d with the smallest md5 of the code" % EVENT_CAP) if with_nc > EVENT_CAP else "", issuer or "issuer to be found"),
        "rule": {"sentence": "If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days.",
                 "join": "identifier", "anchor": "date", "window_days": [0, 365],
                 "tender": {"kinds": ["competition"], "cpv_prefixes": cpv, "text_regex": None, "event_regex_field": None, "same_cpv_digits": None, "min_value_eur": None},
                 "knob": {"name": "window_days", "label": "how long we wait for the call", "cautious": 180, "balanced": 365, "wide": 730},
                 "scope": {"countries": [a.country], "buyers": "signal_orgs"}, "cut_date": None},
        "events": events,
    }
    path = os.path.join(HERE, "signals", "candidates", sid + ".json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(sig, open(path, "w"), indent=1, ensure_ascii=False)
    print("wrote %s: %d events (%d codes match, %d seen in a non-call notice); likely issuer: %s" % (os.path.relpath(path, os.path.dirname(HERE)), len(events), total, with_nc, issuer or "issuer to be found"))
    print("score it: nice -n 10 python3 lab/bench.py %s --quiet" % os.path.relpath(path, os.path.dirname(HERE)))
    return 0


# ---------------------------------------------------------------------------------------------- ROUTE B
def load_approvals():
    return json.load(open(os.path.join(HERE, "approvals.json")))


def signal_path(sid):
    for g in ("existing", "fresh"):
        p = os.path.join(HERE, "signals", g, sid + ".json")
        if os.path.exists(p):
            return p
    return None


def card_text(sid):
    p = os.path.join(HERE, "cards", sid + ".json")
    if not os.path.exists(p):
        return "no card yet"
    try:
        k = json.load(open(p))
    except ValueError:
        return "card unreadable"
    h, l = k.get("hit_rate") or {}, k.get("lead_days") or {}
    return "%s, hit %s%s, median lead %s" % (k.get("verdict"), pc(h.get("rate")), (" (%s/%s)" % (h.get("came_true"), h.get("of"))) if h.get("of") else "",
                                           "-" if l.get("median") is None else "%d d" % round(l["median"]))


def cmd_approvals(a):
    data = load_approvals()
    rows = data["rows"]
    if a.list:
        return approvals_list(rows)
    if not a.country or not a.buyer:
        raise SystemExit("give --country (e.g. FIN, or EU for the EU-wide set) and --buyer (%s), or --list" % ", ".join(BUYER_TYPES))
    country = a.country.upper()
    if a.buyer not in BUYER_TYPES:
        raise SystemExit("--buyer is one of: " + ", ".join(BUYER_TYPES))
    known = sorted(set(r["country"] for r in rows))
    if country not in known:
        raise SystemExit("no rows for %s. Countries in lab/approvals.json: %s" % (country, ", ".join(known)))
    order = {s: i for i, s in enumerate(STEPS)}
    rank = {"measured": 0, "measured, no lab signal": 1, "generic: not verified for this country": 2, "not checked": 3}
    blocks = [(country, [r for r in rows if r["country"] == country and r["buyer_type"] == a.buyer])]
    if country != "EU":
        blocks.append(("EU", [r for r in rows if r["country"] == "EU" and r["buyer_type"] == a.buyer]))
    written = []
    for name, rs in blocks:
        rs.sort(key=lambda r: (order[r["step"]], rank.get(r["status"], 9), r["body"], r.get("lab_signal") or ""))
        print("\n%s, %s: who funds, approves or schedules the purchase before the tender%s" % (name, a.buyer, " (EU-wide sources, they cover this country too)" if name == "EU" and country != "EU" else ""))
        print("%-8s %-46s %-15s %-23s %s" % ("step", "body", "format", "status", "bench card / what it publishes"))
        for r in rs:
            card = card_text(r["lab_signal"]) if r.get("lab_signal") else ""
            print("%-8s %-46s %-15s %-23s %s" % (r["step"], r["body"][:46] or "-", r["format"][:15], r["status"].replace("generic: not verified for this country", "generic, not verified")[:23],
                                                 ("[%s] %s" % (r["lab_signal"], card)) if card else (r["publishes"] or "-")))
            extra = [x for x in (("publishes: " + r["publishes"]) if card and r["publishes"] else "", ("identifier: " + r["identifier"]) if r.get("identifier") else "",
                                 ("typical lead: " + r["typical_lead"]) if r.get("typical_lead") else "", r.get("url") or "", r.get("note") or "") if x]
            if extra:
                print("%9s%s" % ("", " | ".join(extra)))
            if a.emit:
                written.append(emit_step(r))
    if a.emit:
        print("\ncandidate signal files:")
        for path, state in written:
            print("  %-13s %s" % (state, os.path.relpath(path, os.path.dirname(HERE))))
        print("'ready' files can be scored: nice -n 10 python3 lab/bench.py <file> --quiet.  'needs events' files are skeletons: the bench cannot score an empty file, see events_note inside.")
    return 0


CPV_BY_BUYER = {"hospital": ["33"], "university": ["38"]}


def emit_step(r):
    cid = "cand-%s-%s-%s-%s" % (r["country"].lower(), r["buyer_type"].replace("_", "-"), r["step"], slug(r.get("lab_signal") or r["body"] or "not-checked")[:40].strip("-"))
    path = os.path.join(HERE, "signals", "candidates", cid + ".json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    src = signal_path(r["lab_signal"]) if r.get("lab_signal") else None
    if src:
        sig = json.load(open(src))
        sig["events_note"] = ((sig.get("events_note") or "") + " [copy of lab/signals/%s/%s.json, same events, made by find.py approvals --emit]" % (os.path.basename(os.path.dirname(src)), r["lab_signal"])).strip()
        sig["id"] = cid
        json.dump(sig, open(path, "w"), indent=1, ensure_ascii=False)
        return path, "ready" if sig.get("events") else "needs events"
    c3 = r["country"]
    body = r["body"] or "the body that does this step (to be found)"
    sig = {
        "id": cid,
        "title": "%s, %s: %s step, %s" % (c3, r["buyer_type"], r["step"], body),
        "idea": "When %s records the '%s' step for a %s, that buyer's tender follows." % (body, r["step"], r["buyer_type"].replace("_", " ")),
        "demand": "new", "family": "fresh",
        "source": {"name": body, "url": r.get("url") or "", "how_dated": "to be set: the day the record was public (publication date, not the fetch date)"},
        "events_complete": False,
        "events_note": ("NEEDS EVENTS: this is a skeleton, the bench cannot score a file with no events. Status of the source: %s. "
                        "What to download: every record that %s published for the '%s' step since 2021 (%s), hits and non-hits alike, then set events_complete to true. "
                        "Field map: date = the day the record was published (decision or publication date; say date_basis 'estimated' if only a file date exists); "
                        "org = the buying organisation exactly as the source names it; id = %s; text = the object and the amount as written; "
                        "url = the page or file where the record is; country = %s. Do not put a person's name or an e-mail address in any field.")
                       % (r["status"], body, r["step"], r["publishes"] or "what it publishes is not known yet", r.get("identifier") or "the source's own record number if it gives one, else leave it out",
                          c3 if c3 != "EU" else "the buyer's country (alpha-3)"),
        "rule": {"sentence": "If %s records this step for a %s, expect a call from the same organisation within 540 days." % (body, r["buyer_type"].replace("_", " ")),
                 "join": "org", "anchor": "date", "window_days": [0, 540],
                 "tender": {"kinds": ["competition"], "cpv_prefixes": CPV_BY_BUYER.get(r["buyer_type"], []), "text_regex": None, "event_regex_field": None, "same_cpv_digits": None, "min_value_eur": None},
                 "knob": {"name": "window_days", "label": "how long we wait for the tender", "cautious": 365, "balanced": 540, "wide": 730},
                 "scope": {"countries": [] if c3 == "EU" else [c3], "buyers": "signal_orgs"}, "cut_date": None},
        "events": [],
    }
    json.dump(sig, open(path, "w"), indent=1, ensure_ascii=False)
    return path, "needs events"


def approvals_list(rows):
    countries = sorted(set(r["country"] for r in rows), key=lambda x: (x == "EU", x))
    def cell(rs):
        t = sum(1 for r in rs if r.get("lab_signal"))
        return "%d/%d" % (t, len(rs) - t)
    print("Coverage of lab/approvals.json: each cell is tested/untested rows (tested = a signal file in lab/signals/ tests the source)")
    print("\nby buyer type\n%-8s" % "country" + "".join("%14s" % b for b in BUYER_TYPES) + "%10s" % "all")
    for c in countries:
        print("%-8s" % c + "".join("%14s" % cell([r for r in rows if r["country"] == c and r["buyer_type"] == b]) for b in BUYER_TYPES) + "%10s" % cell([r for r in rows if r["country"] == c]))
    print("%-8s" % "all" + "".join("%14s" % cell([r for r in rows if r["buyer_type"] == b]) for b in BUYER_TYPES) + "%10s" % cell(rows))
    print("\nby step\n%-8s" % "country" + "".join("%11s" % s for s in STEPS))
    for c in countries:
        print("%-8s" % c + "".join("%11s" % cell([r for r in rows if r["country"] == c and r["step"] == s]) for s in STEPS))
    print("%-8s" % "all" + "".join("%11s" % cell([r for r in rows if r["step"] == s]) for s in STEPS))
    by = {}
    for r in rows:
        by[r["status"]] = by.get(r["status"], 0) + 1
    print("\nrows by status: " + ", ".join("%s %d" % kv for kv in sorted(by.items())))
    missing = sorted(set(r["lab_signal"] for r in rows if r.get("lab_signal") and not signal_path(r["lab_signal"])))
    if missing:
        print("lab_signal ids with no file in lab/signals/: " + ", ".join(missing))
    return 0


def main():
    p = argparse.ArgumentParser(prog="find.py", formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Signal Lab idea finder. Proposes signals that could announce a tender before it is published and writes them as signal files for lab/bench.py.",
        epilog="""Two ways to look for a new signal:

  shapes     Reads the codes quoted in tender notices of one country (project numbers, grant numbers, file numbers),
             groups them by shape (letters -> A, digits -> 9) and ranks the shapes whose codes show up in several
             notices at different dates. A code quoted in an award or a prior notice and later in a call is issued
             by somebody before the call: find that issuer's register and you have an early signal.
               python3 lab/find.py shapes --country ITA
               python3 lab/find.py shapes --country ESP --cpv 33,38 --since 2024-01-01 --top 15
               python3 lab/find.py shapes --country ITA --emit A99A99999999999     writes lab/signals/candidates/shape-ita-....json
  approvals  For one country and one kind of buyer, lists who must fund, approve, plan or schedule a purchase
             before the tender, whether they publish it, and what the bench says about each source already tested.
               python3 lab/find.py approvals --country FIN --buyer hospital
               python3 lab/find.py approvals --country FIN --buyer hospital --emit  one candidate signal file per step
               python3 lab/find.py approvals --list                                 coverage matrix

Then score any file that has events:  nice -n 10 python3 lab/bench.py lab/signals/candidates/<file>.json --quiet
All noise rules and the ranking formula are written at the top of lab/find.py.""")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("shapes", help="rank repeating code shapes in the tender text of one country", formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Rank code shapes found in tender notices of one country. Columns: codes, buyers, notices, repeat (codes seen on 2+ dates), "
                    "ahead (codes seen in a non-call notice and then in a later call of another procedure), lead (median days between the two), early (codes already in a call before that).")
    s.add_argument("--country", required=True, help="ISO alpha-3 country of the buyer, e.g. ITA, ESP, FIN, DEU")
    s.add_argument("--cpv", default="", help="only notices with a CPV code starting with one of these, e.g. 33,38 (medical, laboratory)")
    s.add_argument("--since", default="2021-01-01", help="only notices published on or after this date (default 2021-01-01, the start of the corpus)")
    s.add_argument("--top", type=int, default=25, help="rows to print (default 25; the JSON table keeps up to 200)")
    s.add_argument("--keep-digits", action="store_true", help="keep codes made of digits only (off by default: they cannot be told from phone, VAT or notice numbers)")
    s.add_argument("--emit", metavar="SHAPE_OR_PREFIX", help="write a candidate signal file for this shape (only 9 A H . _ / -), literal prefix (anything else, e.g. EQC or EQC2024-), or one table row as PREFIX:SHAPE (e.g. IR:AA9999999)")
    s.add_argument("--emit-as", choices=["auto", "shape", "prefix"], default="auto", help="force how --emit is read (default auto)")
    b = sub.add_parser("approvals", help="who funds, approves or schedules a purchase before the tender, per country and buyer type",
        description="Print the chain of bodies that fund, approve, plan, schedule, consult on or review a purchase before the tender, from lab/approvals.json, with the bench verdict of every source already tested.")
    b.add_argument("--country", help="ISO alpha-3 country, or EU for the EU-wide set")
    b.add_argument("--buyer", help="buyer type: " + ", ".join(BUYER_TYPES))
    b.add_argument("--emit", action="store_true", help="write one candidate signal file per step to lab/signals/candidates/ (a copy of the tested file, or a skeleton that needs events)")
    b.add_argument("--list", action="store_true", help="print the coverage matrix: countries x buyer types and countries x steps, tested/untested")
    a = p.parse_args()
    if a.cmd == "shapes":
        a.country = a.country.upper()
        return cmd_shapes(a)
    if a.cmd == "approvals":
        return cmd_approvals(a)
    p.print_help()
    return 2


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "shapes" and not any(x in sys.argv for x in ("-h", "--help")):
        # shapes needs duckdb; re-run under the lab's interpreter when the system python lacks it (same trick as bench.py)
        try:
            import duckdb  # noqa
        except ImportError:
            VENV = "/bulk2/runs/prompthack-viran/venv/bin/python"
            if os.path.exists(VENV) and sys.executable != VENV:
                os.execv(VENV, [VENV, "-I"] + [os.path.abspath(sys.argv[0])] + sys.argv[1:])
            raise
    sys.exit(main())
