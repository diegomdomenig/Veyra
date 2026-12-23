"""Congressional roll-call votes, legislators and committee membership, point in time.

**For private research only** (see ``veyra.alt.congress`` for the legal notice that applies
to the trades these tables are joined to; the votes and rosters themselves are public).

**Sources** (free, no account; User-Agent ``Veyra-research/0.1``, about one request a
second):

- *Voteview* (``voteview.com/static/data/out``): every member of Congress with ICPSR id,
  bioguide id and DW-NOMINATE scores (``HSall_members.csv``), every roll call with its date,
  bill and question (``HSall_rollcalls.csv``), and every individual vote per Congress
  (``{H,S}{congress}_votes.csv``, Congresses ``FIRST_CONGRESS`` on).
- *unitedstates/congress-legislators* (GitHub, CC0): legislators with all their terms and
  every id (``legislators-{current,historical}.json``), committee and subcommittee names
  and jurisdictions (``committees-{current,historical}.json``), and committee membership
  (``committee-membership-current.yaml``) at **every commit** of that file since it was
  added, which gives dated membership snapshots.

Raw files are kept gzipped under ``data/raw/alt/gov/congress/{voteview,legislators,
committee_history}/``; ``manifest.parquet`` lists them.

**Tables** (``data/clean/alt/gov/``):

- ``vv_members.parquet``: congress, chamber, icpsr, bioguide_id, state, district, party,
  name, NOMINATE dimensions.
- ``vv_rollcalls.parquet``: congress, chamber, rollnumber, date, bill_number, vote_result,
  vote_question, vote_desc, dtl_desc, counts, ``known``.
- ``vv_votes.parquet``: congress, chamber, rollnumber, icpsr, cast_code (1-3 yea, 4-6 nay,
  7-9 present or not voting, 0 not a member), ``vote`` ('yea', 'nay', 'abstain', null),
  date, known.
- ``legislators.parquet`` and ``legislator_terms.parquet`` (bioguide, type, start, end,
  state, district, party).
- ``committees.parquet``: code (``HSAG``, ``HSAG15`` for a subcommittee), name, chamber,
  parent code, jurisdiction.
- ``committee_membership.parquet``: one row per snapshot (commit) x committee x member:
  snapshot date, sha, committee, bioguide, name, party side, rank, title, ``known``.
  ``committee_spells.parquet`` collapses it into spells (bioguide, committee, title, start,
  end): ``start`` is the first snapshot listing the member, ``end`` the first snapshot that
  no longer does (null if still listed).
- ``congress_member_link.parquet``: the members of ``congress_trades.parquet`` (chamber,
  member, office) linked to a bioguide id through the term they served on the filing date
  (House: state and district; Senate: name match among sitting senators), a last-name
  check and, when a surname is shared, the first initial; ``match_how`` says how.

**Point in time.** Votes: the roll call's date has no time of day, so a vote is ``known``
the session after it. Committee membership: a snapshot is ``known`` the session after its
commit (the project is volunteer-maintained and usually lags official changes by days to
weeks, so ``start`` and ``end`` are late, never early). The history begins when the file
entered the repository (see ``report()``), not at the start of the trades data. Voteview's
NOMINATE scores are estimated on whole careers (hindsight); use them as descriptions only.
"""

from __future__ import annotations

import io
import json
import logging
import re
import time
from datetime import UTC, date, datetime
from pathlib import Path

import polars as pl

from veyra.alt import names as nm
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

RAW = nm.RAW_DIR / "congress"
VV_DIR = RAW / "voteview"
LEG_DIR = RAW / "legislators"
HIST_DIR = RAW / "committee_history"
MANIFEST = RAW / "manifest_votes.parquet"
CLEAN = nm.CLEAN_DIR

VOTEVIEW = "https://voteview.com/static/data/out"
GH_RAW = "https://raw.githubusercontent.com/unitedstates/congress-legislators"
GH_API = "https://api.github.com/repos/unitedstates/congress-legislators/commits"
MEMBERSHIP_FILE = "committee-membership-current.yaml"
LEG_FILES = [
    "legislators-current.json",
    "legislators-historical.json",
    "committees-current.json",
    "committees-historical.json",
]
FIRST_CONGRESS = 101  # 1989-
PAUSE = 1.0


def congress_of(d: date) -> int:
    """The Congress sitting on ``d`` (a Congress starts on January 3 of odd years)."""
    y = d.year - (1 if (d.month, d.day) < (1, 3) else 0)
    return (y - 1789) // 2 + 1


# ------------------------------------------------------------------------------- download


def download(refresh: bool = False, last_congress: int | None = None) -> pl.DataFrame:
    """Fetch Voteview files, legislator and committee JSON, and every committee-membership
    snapshot not yet on disk. ``refresh`` re-fetches the files that change (the votes of the
    current Congress and of the one before, whose last votes come after its last download;
    members, roll calls and the legislator JSON)."""
    last = last_congress or congress_of(date.today())
    with nm.client(timeout=300.0) as c:
        for name in ("members/HSall_members.csv", "rollcalls/HSall_rollcalls.csv"):
            dest = VV_DIR / (name.split("/")[-1] + ".gz")
            if refresh or not dest.exists():
                nm.write_gz(dest, nm.get(c, f"{VOTEVIEW}/{name}", pause=PAUSE).content)
        for n in range(FIRST_CONGRESS, last + 1):
            for ch in ("H", "S"):
                dest = VV_DIR / "votes" / f"{ch}{n}_votes.csv.gz"
                if dest.exists() and not (refresh and n >= last - 1):
                    continue
                try:
                    body = nm.get(c, f"{VOTEVIEW}/votes/{ch}{n}_votes.csv", pause=PAUSE).content
                except nm.Gone:
                    continue
                nm.write_gz(dest, body)
        for name in LEG_FILES:
            dest = LEG_DIR / (name + ".gz")
            if refresh or not dest.exists():
                nm.write_gz(dest, nm.get(c, f"{GH_RAW}/gh-pages/{name}", pause=PAUSE).content)
        commits = membership_commits(c)
        for sha, when in commits:
            dest = HIST_DIR / f"{when:%Y%m%dT%H%M%S}_{sha[:12]}.yaml.gz"
            if dest.exists():
                continue
            body = nm.get(c, f"{GH_RAW}/{sha}/{MEMBERSHIP_FILE}", pause=PAUSE).content
            nm.write_gz(dest, body)
    return write_manifest()


def membership_commits(c) -> list[tuple[str, datetime]]:
    """(sha, commit time UTC) of every commit touching the membership file, oldest first
    (GitHub API, unauthenticated: a few pages of 100). Cached in ``commits.json``."""
    out, page = [], 1
    while True:
        r = nm.get(
            c,
            GH_API,
            params={"path": MEMBERSHIP_FILE, "per_page": "100", "page": str(page)},
            pause=PAUSE,
        )
        batch = r.json()
        if not batch:
            break
        for it in batch:
            ts = datetime.fromisoformat(it["commit"]["committer"]["date"].replace("Z", "+00:00"))
            out.append((it["sha"], ts.astimezone(UTC).replace(tzinfo=None)))
        if len(batch) < 100:
            break
        page += 1
    HIST_DIR.mkdir(parents=True, exist_ok=True)
    (HIST_DIR / "commits.json").write_text(
        json.dumps([(s, t.isoformat()) for s, t in out]), encoding="utf-8"
    )
    return sorted(out, key=lambda x: x[1])


def write_manifest() -> pl.DataFrame:
    rows = []
    for p in sorted(RAW.rglob("*.gz")):
        if any(part in p.parts for part in ("voteview", "legislators", "committee_history")):
            rows.append((p.relative_to(RAW).as_posix(), p.stat().st_size,
                         datetime.fromtimestamp(p.stat().st_mtime, UTC)))  # fmt: skip
    df = pl.DataFrame(
        rows, schema={"file": pl.String, "bytes": pl.Int64,
                      "fetched_at": pl.Datetime("us", "UTC")}, orient="row",
    )  # fmt: skip
    write_parquet_atomic(df, MANIFEST)
    return df


# --------------------------------------------------------------------------------- parse

CAST = {1: "yea", 2: "yea", 3: "yea", 4: "nay", 5: "nay", 6: "nay", 7: "abstain", 8: "abstain",
        9: "abstain"}  # fmt: skip


def parse_members(body: bytes) -> pl.DataFrame:
    df = pl.read_csv(io.BytesIO(body), infer_schema_length=0)
    return df.select(
        pl.col("congress").cast(pl.Int32),
        pl.col("chamber"),
        pl.col("icpsr").cast(pl.Int64),
        pl.col("bioguide_id").replace("", None),
        pl.col("state_abbrev").alias("state"),
        pl.col("district_code").cast(pl.Int32, strict=False).alias("district"),
        pl.col("party_code").cast(pl.Int32, strict=False).alias("party_code"),
        pl.col("bioname").alias("name"),
        pl.col("nominate_dim1").cast(pl.Float64, strict=False),
        pl.col("nominate_dim2").cast(pl.Float64, strict=False),
    )


def parse_rollcalls(body: bytes) -> pl.DataFrame:
    df = pl.read_csv(io.BytesIO(body), infer_schema_length=0)
    keep = ["bill_number", "vote_result", "vote_desc", "vote_question", "dtl_desc"]
    return df.select(
        pl.col("congress").cast(pl.Int32),
        pl.col("chamber"),
        pl.col("rollnumber").cast(pl.Int32),
        pl.col("date").str.to_date(strict=False),
        pl.col("session").cast(pl.Int32, strict=False),
        pl.col("yea_count").cast(pl.Int32, strict=False),
        pl.col("nay_count").cast(pl.Int32, strict=False),
        *[pl.col(c).replace("", None) for c in keep if c in df.columns],
    )


def parse_votes(body: bytes) -> pl.DataFrame:
    """One Congress's individual votes. Numbers are read as text first: some files write
    ids as floats ('10713.0') and probabilities as 'N/A'."""
    df = pl.read_csv(io.BytesIO(body), infer_schema=False)

    def whole(c: str, t: pl.DataType) -> pl.Expr:
        return pl.col(c).cast(pl.Float64, strict=False).cast(t)

    out = df.select(
        whole("congress", pl.Int32),
        pl.col("chamber"),
        whole("rollnumber", pl.Int32),
        whole("icpsr", pl.Int64),
        whole("cast_code", pl.Int8),
    )
    return out.with_columns(
        pl.col("cast_code").cast(pl.Int64).replace_strict(CAST, default=None,
                                                          return_dtype=pl.String).alias("vote")
    )  # fmt: skip


_KEY = re.compile(r"^([A-Z0-9]+):\s*$")
_ITEM = re.compile(r"^\s*-\s+([A-Za-z_]+):\s*(.*)$")
_FIELD = re.compile(r"^\s+([A-Za-z_]+):\s*(.*)$")


def _unquote(v: str) -> str | None:
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
        v = v[1:-1]
    return v or None


def parse_membership_yaml(text: str) -> list[dict]:
    """The subset of YAML the membership file uses: committee codes as top-level keys, each
    a list of members with scalar fields (name, party, rank, title, bioguide, ...)."""
    rows: list[dict] = []
    committee = None
    cur: dict | None = None
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = _KEY.match(line)
        if m:
            committee, cur = m.group(1), None
            continue
        m = _ITEM.match(line)
        if m and committee:
            cur = {"committee": committee, m.group(1): _unquote(m.group(2))}
            rows.append(cur)
            continue
        m = _FIELD.match(line)
        if m and cur is not None:
            cur[m.group(1)] = _unquote(m.group(2))
    return rows


def legislators(raw: list[dict]) -> tuple[pl.DataFrame, pl.DataFrame]:
    """(legislators, terms) from the congress-legislators JSON records."""
    people, terms = [], []
    for p in raw:
        ids, name = p.get("id", {}), p.get("name", {})
        bio = ids.get("bioguide")
        people.append({
            "bioguide": bio, "icpsr": ids.get("icpsr"), "govtrack": ids.get("govtrack"),
            "opensecrets": ids.get("opensecrets"), "lis": ids.get("lis"),
            "first": name.get("first"), "last": name.get("last"),
            "nickname": name.get("nickname"), "official_full": name.get("official_full"),
            "birthday": p.get("bio", {}).get("birthday"),
        })  # fmt: skip
        for t in p.get("terms", []):
            terms.append({
                "bioguide": bio, "type": t.get("type"), "start": t.get("start"),
                "end": t.get("end"), "state": t.get("state"),
                "district": t.get("district"), "party": t.get("party"),
            })  # fmt: skip
    lg = pl.DataFrame(people, infer_schema_length=None).with_columns(
        pl.col("icpsr").cast(pl.Int64, strict=False),
        pl.col("govtrack").cast(pl.Int64, strict=False),
        pl.col("birthday").str.to_date(strict=False),
    )
    tm = pl.DataFrame(terms, infer_schema_length=None).with_columns(
        pl.col("start").str.to_date(strict=False),
        pl.col("end").str.to_date(strict=False),
        pl.col("district").cast(pl.Int32, strict=False),
    )
    return lg.unique("bioguide"), tm


def committees(raw: list[dict], current: bool) -> pl.DataFrame:
    rows = []
    for c in raw:
        code = c.get("thomas_id")
        if not code:
            continue
        rows.append({"code": code, "parent": None, "name": c.get("name"), "chamber": c.get("type"),
                     "jurisdiction": c.get("jurisdiction"), "current": current})  # fmt: skip
        for s in c.get("subcommittees", []) or []:
            if s.get("thomas_id"):
                rows.append({"code": code + s["thomas_id"], "parent": code, "name": s.get("name"),
                             "chamber": c.get("type"), "jurisdiction": None,
                             "current": current})  # fmt: skip
    return pl.DataFrame(rows, infer_schema_length=None)


def spells(mem: pl.DataFrame) -> pl.DataFrame:
    """Membership spells from snapshots: consecutive snapshots listing (committee, bioguide)
    form one spell; it ends at the first snapshot without the member."""
    snaps = mem.select("snapshot").unique().sort("snapshot").with_row_index("_i")
    x = mem.join(snaps, on="snapshot").sort("committee", "bioguide", "_i")
    x = x.with_columns(
        ((pl.col("_i") - pl.col("_i").shift(1).over("committee", "bioguide")).fill_null(99) > 1)
        .cum_sum()
        .over("committee", "bioguide")
        .alias("_run")
    )
    sp = x.group_by("committee", "bioguide", "_run").agg(
        pl.col("snapshot").min().alias("start"),
        pl.col("_i").max().alias("_last"),
        pl.col("name").last(),
        pl.col("title").last(),
        pl.col("party").last(),
        pl.col("rank").last(),
    )
    nxt = snaps.select((pl.col("_i") - 1).alias("_last"), pl.col("snapshot").alias("end"))
    return (
        sp.join(nxt, on="_last", how="left")
        .drop("_run", "_last")
        .with_columns(pl.col("start").dt.date(), pl.col("end").dt.date())
        .sort("committee", "bioguide", "start")
    )


def _norm(s: str | None) -> str:
    import unicodedata

    s = re.sub(r"['\u2019\u2018`]", "", s or "")  # O'Rourke, O\u2019Halleran -> OROURKE
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Z ]", " ", s.upper()).strip()


def link_members(filings: pl.DataFrame, lg: pl.DataFrame, terms: pl.DataFrame) -> pl.DataFrame:
    """(chamber, member, office) of PTR filings -> bioguide. A House filer is the
    representative of that state and district on the filing date (or within a year, for
    reports filed after leaving office) whose last name appears in the filer's name; a
    senator is the sitting senator whose last name and first initial match."""
    t = terms.join(lg.select("bioguide", "first", "last", "nickname"), on="bioguide")
    out = []
    cand = filings.select("chamber", "member", "office", "filing_date").drop_nulls(
        ["member", "filing_date"]
    )
    by_member = cand.group_by("chamber", "member", "office").agg(
        pl.col("filing_date").min().alias("d0"), pl.col("filing_date").max().alias("d1")
    )
    for r in by_member.iter_rows(named=True):
        words = set(_norm(r["member"]).split())
        if r["chamber"] == "house":
            m = re.match(r"^([A-Z]{2})(\d{1,2})$", (r["office"] or "").strip())
            if not m:
                out.append({**r, "bioguide": None, "match_how": None})
                continue
            st, dist = m.group(1), int(m.group(2))
            c = t.filter(
                (pl.col("type") == "rep") & (pl.col("state") == st) & (pl.col("district") == dist)
                & (pl.col("start") <= r["d1"])
                & (pl.col("end") >= r["d0"] - pl.duration(days=400))
            )  # fmt: skip
            how = "house_district"
        else:
            c = t.filter(
                (pl.col("type") == "sen") & (pl.col("start") <= r["d1"])
                & (pl.col("end") >= r["d0"] - pl.duration(days=400))
            )  # fmt: skip
            how = "senate_name"
        c = c.filter(
            pl.col("last").map_elements(
                lambda s, w=words: bool(set(_norm(s).split()) & w), return_dtype=pl.Boolean
            )
        )
        if c["bioguide"].n_unique() > 1:  # same surname (Dingell, MI12): first name
            first = _norm(r["member"]).split()[0] if words else ""
            c = c.filter(
                pl.col("first").map_elements(
                    lambda s, f=first: _norm(s)[:1] == f[:1], return_dtype=pl.Boolean
                )  # fmt: skip
                | pl.col("nickname").map_elements(
                    lambda s, f=first: _norm(s)[:1] == f[:1], return_dtype=pl.Boolean
                )  # fmt: skip
            )
        ids = c["bioguide"].unique().to_list()
        out.append({**r, "bioguide": ids[0] if len(ids) == 1 else None,
                    "match_how": how if len(ids) == 1 else None})  # fmt: skip
    df = pl.DataFrame(out, infer_schema_length=None)
    return df.join(lg.select("bioguide", "icpsr"), on="bioguide", how="left").drop("d0", "d1")


def _read_json_gz(path: Path):
    return json.loads(nm.read_gz(path).decode("utf-8"))


def build() -> dict[str, pl.DataFrame]:
    out: dict[str, pl.DataFrame] = {}
    sess_cache: dict[date, date] = {}

    def known_of(col: str) -> pl.Expr:
        return pl.col(col).map_elements(
            lambda d: sess_cache.setdefault(d, nm.session_after(d)) if d else None,
            return_dtype=pl.Date,
        )

    mem = parse_members(nm.read_gz(VV_DIR / "HSall_members.csv.gz"))
    out["vv_members"] = mem
    rc = parse_rollcalls(nm.read_gz(VV_DIR / "HSall_rollcalls.csv.gz"))
    rc = rc.filter(pl.col("congress") >= FIRST_CONGRESS)
    dates = {d: nm.session_after(d) for d in rc["date"].drop_nulls().unique().to_list()}
    rc = rc.with_columns(
        pl.col("date").replace_strict(dates, default=None, return_dtype=pl.Date).alias("known")
    )
    out["vv_rollcalls"] = rc
    parts = []
    for p in sorted((VV_DIR / "votes").glob("*_votes.csv.gz")):
        parts.append(parse_votes(nm.read_gz(p)))
    votes = pl.concat(parts).join(
        rc.select("congress", "chamber", "rollnumber", "date", "known"),
        on=["congress", "chamber", "rollnumber"],
        how="left",
    )
    out["vv_votes"] = votes

    raw_leg = []
    for n in ("legislators-current.json", "legislators-historical.json"):
        raw_leg += _read_json_gz(LEG_DIR / f"{n}.gz")
    lg, terms = legislators(raw_leg)
    out["legislators"], out["legislator_terms"] = lg, terms
    out["committees"] = pl.concat(
        [
            committees(_read_json_gz(LEG_DIR / "committees-current.json.gz"), True),
            committees(_read_json_gz(LEG_DIR / "committees-historical.json.gz"), False),
        ],
        how="diagonal_relaxed",
    ).unique("code", keep="first")

    rows = []
    for p in sorted(HIST_DIR.glob("*.yaml.gz")):
        stamp, sha = p.name.split("_")[0], p.name.split("_")[1].split(".")[0]
        ts = datetime.strptime(stamp, "%Y%m%dT%H%M%S")
        for r in parse_membership_yaml(nm.read_gz(p).decode("utf-8", errors="replace")):
            rows.append({"snapshot": ts, "sha": sha, "committee": r.get("committee"),
                         "bioguide": r.get("bioguide"), "name": r.get("name"),
                         "party": r.get("party"), "rank": r.get("rank"),
                         "title": r.get("title")})  # fmt: skip
    cm = pl.DataFrame(rows, infer_schema_length=None).with_columns(
        pl.col("rank").cast(pl.Int32, strict=False)
    )
    cm = cm.with_columns(pl.col("snapshot").dt.date().alias("_d"))
    cm = cm.with_columns(known_of("_d").alias("known")).drop("_d")
    out["committee_membership"] = cm
    out["committee_spells"] = spells(cm.drop_nulls("bioguide"))

    trades_f = CLEAN / "congress_filings.parquet"
    if trades_f.exists():
        out["congress_member_link"] = link_members(pl.read_parquet(trades_f), lg, terms)
    for name, df in out.items():
        write_parquet_atomic(df, CLEAN / f"{name}.parquet")
        log.info("%s: %d rows", name, df.height)
    return out


def report() -> dict:
    """Row counts and date ranges for the summary report (no values inspected)."""
    out = {}
    for name in ("vv_rollcalls", "vv_votes", "committee_membership", "committee_spells",
                 "congress_member_link"):  # fmt: skip
        p = CLEAN / f"{name}.parquet"
        if p.exists():
            out[name] = pl.scan_parquet(p).select(pl.len()).collect().item()
    return out


if __name__ == "__main__":  # pragma: no cover
    logging.basicConfig(level=logging.INFO)
    t0 = time.time()
    download()
    build()
    log.info("done in %.0fs", time.time() - t0)
