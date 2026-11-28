#!/usr/bin/env python3
"""Signal Lab: build the tender corpus index once (about 5 to 15 minutes).

  python3 lab/build_corpus.py            # writes lab/corpus/{calls,call_buyers,buyers,tokens}.parquet + META.json

Corpus = the local copy of TED (every notice 2023-01-02 .. 2026-11-27, all sectors)
       + the non-TED notices of Viran's dataset (national portals)
       + code-shaped tokens from Viran's tender-document text.
Nothing is filtered by sector. No model. Deterministic.
"""
import duckdb, glob, json, os, re, sys, unicodedata
from concurrent.futures import ProcessPoolExecutor

TED = "/bulk2/runs/prompthack-viran/ted/notices"          # 2023-01-02 .. 2026-11-27, the shared mirror
TED_EXT = "/bulk2/runs/prompthack-viran/work/w3-lab/ted_ext/notices"  # 2021-01 .. 2022-12, same source and parser (lab/tools/extend_corpus.sh)
HF = "/bulk2/runs/prompthack-viran/hf"
OUT = os.environ.get("LAB_CORPUS_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
PARTS = os.environ.get("LAB_PARTS") or os.path.join(OUT, "parts")
WORKERS = int(os.environ.get("LAB_WORKERS", "10"))

# a "code-shaped token": 7..50 chars of A-Z 0-9 . _ / -, at least 4 digits, not a date or an amount
TOK_RX = r"[A-Z0-9._/\-]*[0-9][A-Z0-9._/\-]*"
TOK_SQL = """length(tok) between 7 and 50
  and length(regexp_replace(tok,'[^0-9]','','g')) >= 4
  and (regexp_matches(tok,'^[0-9]{7,14}$') or not regexp_matches(tok,'^[0-9]+([./_-][0-9]+)*$'))
  and not contains(tok,'//') and not starts_with(tok,'WWW.')"""

FX = {"EUR": 1.0, "SEK": 0.088, "DKK": 0.134, "NOK": 0.086, "PLN": 0.233, "CZK": 0.040, "HUF": 0.0025, "RON": 0.20, "BGN": 0.511,
      "CHF": 1.05, "GBP": 1.17, "ISK": 0.0067, "USD": 0.92, "HRK": 0.133, "MKD": 0.0162, "RSD": 0.0085}
A2 = {"FI": "FIN", "SE": "SWE", "NO": "NOR", "DK": "DNK", "DE": "DEU", "FR": "FRA", "ES": "ESP", "IT": "ITA", "PL": "POL", "PT": "PRT",
      "NL": "NLD", "BE": "BEL", "AT": "AUT", "CH": "CHE", "IE": "IRL", "GB": "GBR", "UK": "GBR", "GR": "GRC", "EL": "GRC", "RO": "ROU",
      "CZ": "CZE", "HU": "HUN", "EE": "EST", "LV": "LVA", "LT": "LTU", "HR": "HRV", "SI": "SVN", "SK": "SVK", "BG": "BGR", "LU": "LUX",
      "CY": "CYP", "MT": "MLT", "IS": "ISL", "LI": "LIE", "MK": "MKD", "RS": "SRB", "US": "USA", "JP": "JPN", "TW": "TWN", "CN": "CHN",
      "CO": "COL", "CA": "CAN", "AL": "ALB", "BA": "BIH", "ME": "MNE", "TR": "TUR", "UA": "UKR", "MD": "MDA", "XK": "XKX"}


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[\W_]+", " ", s.lower())).strip()


def month_job(path):
    tag = "-".join(re.findall(r"=(\d+)", path))
    c = duckdb.connect()
    c.execute("set threads=2")
    c.execute("set preserve_insertion_order=false")
    src = f"read_parquet('{path}')"
    c.execute(f"""copy (select 'ted:'||pub_number tid, 'ted' source, pub_date date, kind, notice_type, procedure_id,
        buyer_country country, buyer_name, buyer_id, case when len(buyers)>0 then buyers else [buyer_name] end buyers,
        cpv_main, cpvs, contract_nature, procedure_type, title,
        left(coalesce(description,''),700) descr, left(array_to_string(lot_titles,' | '),600) lots,
        est_value, currency, deadline, eu_funded, len(winner_names)>0 has_winner,
        'https://ted.europa.eu/en/notice/-/detail/'||pub_number url
        from {src}) to '{PARTS}/calls-{tag}.parquet' (format parquet, compression zstd)""")
    c.execute(f"""copy (with t as (select pub_number, unnest(list_distinct(regexp_extract_all(upper(
          coalesce(title,'')||' '||coalesce(description,'')||' '||array_to_string(lot_titles,' ')||' '||array_to_string(lot_descriptions,' ')
          ||' '||array_to_string(funding_ids,' ')||' '||coalesce(all_text,'')), '{TOK_RX}'))) tok0 from {src}),
        f as (select 'ted:'||pub_number tid, trim(tok0,'._/-') tok from t)
        select distinct tid, tok from f where {TOK_SQL}) to '{PARTS}/tok-{tag}.parquet' (format parquet, compression zstd)""")
    return tag


def main():
    os.makedirs(PARTS, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    files = sorted(glob.glob(f"{TED}/year=*/month=*")) + sorted(glob.glob(f"{TED_EXT}/year=202[12]/month=*"))
    jobs = [f + "/*.parquet" for f in files if not os.path.exists(f"{PARTS}/tok-{'-'.join(re.findall(r'=(\d+)', f))}.parquet")]
    print("month partitions:", len(files), "to do:", len(jobs), flush=True)
    with ProcessPoolExecutor(WORKERS) as ex:
        for tag in ex.map(month_job, jobs):
            print("done", tag, flush=True)

    c = duckdb.connect()
    c.execute("set threads=8")
    # --- Viran's dataset: non-TED notices, and which TED notices it holds
    a2 = ", ".join(f"('{k}','{v}')" for k, v in A2.items())
    c.execute(f"create table a2(a,b) as values {a2}")
    c.execute(f"""create table vn as select tender_id::varchar tender_id, notice_ref, notice_type, cast(published_at as date) date, source,
        coalesce(b, upper(country)) country, title, description, buyer_name, buyer_id, cpv_codes, value, currency, url
        from '{HF}/notices.parquet' left join a2 on upper(country)=a where published_at is not null""")
    c.execute(f"""copy (select 'v:'||notice_ref tid, source, date,
        case notice_type when 'competition' then 'competition' when 'prior_info' then 'planning' when 'award' then 'result'
             when 'modification' then 'modification' when 'cancellation' then 'change' else 'other' end kind,
        notice_type, tender_id procedure_id, country, buyer_name, buyer_id, [buyer_name] buyers,
        cpv_codes[1] cpv_main, coalesce(cpv_codes, []) cpvs, null::varchar contract_nature, null::varchar procedure_type, title,
        left(coalesce(description,''),700) descr, ''::varchar lots, value est_value, currency, null::date deadline, null::boolean eu_funded,
        false has_winner, url
        from vn where source<>'ted' and date >= date '2021-01-01') to '{PARTS}/calls-viran.parquet' (format parquet, compression zstd)""")
    # tokens of Viran's documents and non-TED notices, attached to the tender's competition notices
    c.execute(f"""create table vcomp as select tender_id, case when source='ted' then 'ted:'||split_part(notice_ref,':',3) else 'v:'||notice_ref end tid
        from vn where notice_type='competition'""")
    c.execute(f"""copy (with t as (select tender_id::varchar tender_id, unnest(list_distinct(regexp_extract_all(upper(left(text, 400000)), '{TOK_RX}'))) tok0
            from '{HF}/documents.parquet' where text is not null
          union all select tender_id, unnest(list_distinct(regexp_extract_all(upper(coalesce(title,'')||' '||coalesce(description,'')), '{TOK_RX}'))) from vn where source<>'ted'),
        f as (select tender_id, trim(tok0,'._/-') tok from t)
        select distinct tid, tok from f join vcomp using (tender_id) where {TOK_SQL}) to '{PARTS}/tok-viran.parquet' (format parquet, compression zstd)""")
    c.execute("create table inviran as select distinct 'ted:'||split_part(notice_ref,':',3) tid from vn where source='ted'")
    print("viran parts done", flush=True)

    # --- assemble calls, numbered by date
    fx = ", ".join(f"('{k}',{v})" for k, v in FX.items())
    c.execute(f"create table fx(cur, rate) as values {fx}")
    c.execute(f"""create table calls as select row_number() over (order by date, tid)::integer k, c.*,
        round(est_value * rate) value_eur, (i.tid is not null or c.source<>'ted') in_viran
        from read_parquet('{PARTS}/calls-*.parquet', union_by_name=true) c left join fx on fx.cur = upper(c.currency) left join inviran i using (tid)""")
    print("calls", c.execute("select count(*), min(date), max(date) from calls").fetchall(), flush=True)

    # --- buyers: one id per (country, normalised name); every buyer named in a notice counts
    rows = c.execute("select country, b, count(*) n, count(*) filter (kind='competition') nc from (select country, unnest(buyers) b, kind from calls) where b is not null and b<>'' group by 1,2").fetchall()
    agg = {}
    for country, b, n, nc in rows:
        key = (country or "", norm(b))
        if not key[1]:
            continue
        a = agg.setdefault(key, {"n": 0, "nc": 0, "names": {}})
        a["n"] += n
        a["nc"] += nc
        a["names"][b] = a["names"].get(b, 0) + n
    tmp = f"{OUT}/_buyers.jsonl"
    tmp2 = f"{OUT}/_names.jsonl"
    with open(tmp, "w") as f, open(tmp2, "w") as g:
        for gid, (key, a) in enumerate(sorted(agg.items()), 1):
            disp = max(sorted(a["names"]), key=lambda x: a["names"][x])
            f.write(json.dumps({"gid": gid, "country": key[0], "name_norm": key[1], "name": disp, "n_all": a["n"], "n_calls": a["nc"]}, ensure_ascii=False) + "\n")
            for raw in a["names"]:
                g.write(json.dumps({"country": key[0], "b": raw, "gid": gid}, ensure_ascii=False) + "\n")
    c.execute(f"create table buyers as select * from read_json('{tmp}', format='newline_delimited', columns={{gid:'INTEGER',country:'VARCHAR',name_norm:'VARCHAR',name:'VARCHAR',n_all:'INTEGER',n_calls:'INTEGER'}})")
    c.execute(f"create table names as select * from read_json('{tmp2}', format='newline_delimited', columns={{country:'VARCHAR',b:'VARCHAR',gid:'INTEGER'}})")
    c.execute("""create table call_buyers as select distinct x.k, n.gid from (select k, coalesce(country,'') country, unnest(buyers) b from calls) x
        join names n on n.country = x.country and n.b = x.b""")
    c.execute("create table tokens as select distinct t.tok, c.k from read_parquet('%s/tok-*.parquet') t join calls c using (tid)" % PARTS)
    for t, order in (("calls", "k"), ("call_buyers", "gid, k"), ("buyers", "gid"), ("tokens", "tok, k")):
        c.execute(f"copy (select * from {t} order by {order}) to '{OUT}/{t}.parquet' (format parquet, compression zstd, row_group_size 500000)")
        print(t, c.execute(f"select count(*) from {t}").fetchone()[0], flush=True)
    meta = {
        "built": c.execute("select strftime(now(), '%Y-%m-%d %H:%M UTC')").fetchone()[0],
        "notices": c.execute("select count(*) from calls").fetchone()[0],
        "competition_notices": c.execute("select count(*) from calls where kind='competition'").fetchone()[0],
        "from": str(c.execute("select min(date) from calls").fetchone()[0]),
        "to": str(c.execute("select max(date) from calls where source='ted'").fetchone()[0]),
        "by_source": dict(c.execute("select case when source='ted' then 'ted' else 'viran_national_portals' end, count(*) from calls group by 1").fetchall()),
        "in_viran_dataset": c.execute("select count(*) from calls where in_viran").fetchone()[0],
        "buyers": c.execute("select count(*) from buyers").fetchone()[0],
        "tokens": c.execute("select count(*) from tokens").fetchone()[0],
        "distinct_tokens": c.execute("select count(distinct tok) from tokens").fetchone()[0],
    }
    json.dump(meta, open(f"{OUT}/META.json", "w"), indent=1)
    os.remove(tmp)
    os.remove(tmp2)
    print(json.dumps(meta), flush=True)


if __name__ == "__main__":
    main()
