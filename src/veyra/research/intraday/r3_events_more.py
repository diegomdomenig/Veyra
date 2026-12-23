"""More typed events for round-3 rules (``r3/events_more.parquet``), read through ``rules._more``.

The same columns and timing as ``r3_events`` (public one minute after publication or acceptance;
articles revised more than 30 minutes later do not trigger), plus ``x``, ``y`` (numbers), 2011-2023. Benzinga classes come from channels and generic keywords in titles; no text is kept and no
language model is used. Kinds (all start with ``+``):

News on at most two tickers:

- ``+opt``: option activity. ``side``: calls bought or puts sold +1, the reverse -1 (nothing said:
  bought); ``flag``: the title says which; ``x``: days to expiry.
- ``+rumor``: takeover talk. ``tag``: ``chatter``, ``outlet`` (a news outlet or named sources), ``denial``.
- ``+short``: a short seller's report. ``flag``: the first in a year.
- ``+mgmt``: ``tag``: ``cfo`` / ``ceo`` / ``other``; ``flag``: abrupt (leaves; no successor or retirement).
- ``+fda``: ``side`` from keywords; ``tag``: ``approval``, ``reject``, ``trial``, ``other``; ``flag``: a shelf
  registration in the three years before.
- ``+buyback``: ``value``: dollars, ``x``: share of the company, ``tag``: ``new`` / ``other``.
- ``+div``: ``tag``: ``raise``, ``cut``, ``init``, ``special``; ``value``: new over old - 1.
- ``+split``: ``side``: +1 forward, -1 reverse; ``flag``: announced, not effective.
- ``+contract``: ``value``: dollars, ``x``: over the revenue of the last four quarters; ``flag``: not an
  extension.
- ``+legal``: ``tag``: ``solicit``, ``probe``, ``ruling``; ``side``.
- ``+idea``: trade ideas and technical notes; ``+social``: retail-crowd words.
- ``+stake``: a story about an insider trade or a holder's stake; ``side``.
- ``+stale``: every story with a body; ``value``: mean similarity to the name's previous ten,
  as a percentile of last year's; ``x``: share of its words they cover, the same way.
- ``+mid``: names in mid-session movers lists of at least five tickers.
- ``+sched``: names in the morning's list of results due that day.

Filings:

- ``+8k``: original 8-Ks. ``tag``: items; ``x``: business days from event to filing; ``y``: the same less
  the company's median for those items; ``value``: operating cash flow of the last four quarters.
- ``+nt``: ``tag``: form, ``flag``: the company's first; ``+amend``: 10-K/A and 10-Q/A, ``flag``: likely Part
  III, ``x``: 1 after a late notice or auditor change within 90 days; ``+selftender``; ``+shelf``: S-3 and
  EFFECT (``value`` as ``+8k``); ``+pros``: prospectuses, ``x``: how many in the year to it.
- ``+425``: the first Rule 425 filing of an acquirer on a deal; ``+deal``: merger terms of an acquirer,
  ``tag``: ``cash`` / ``stock`` / ``mixed``, ``value``: deal dollars (thin after 2019).
- ``+periodic``: 10-K and 10-Q. ``value``: text change as a percentile of the company's own past, ``x``:
  of all filings of the year before, ``y``: change of the share of negative words.
- ``+norelease``: 10-K and 10-Q without results news in the 45 days before; ``side``: both surprises
  in the top (bottom) third of the company's past.
- ``+sale``: sales by officers of over $1m and 20% of the direct holding; ``tag``: ``plan`` / ``free``,
  ``flag``: a second such officer in 14 days, ``x``: share sold; ``+buy``: any open-market purchase.

Expected results (past releases + 364 days, known long before):

- ``+due``: a company expected to report after the close of ``value`` sessions from this one, or before
  the next open; ``tag``: ``pre`` / ``post``. ``+overdue``: that date passed five sessions ago.
- ``+slot``: each release: ``flag``: not at the usual time of day; ``value``: business days later than
  a year ago.
"""

from __future__ import annotations

import html
import logging
import re
from collections import Counter, deque
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3, r3_events
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)

OUT = R.ROOT / "events_more.parquet"
LO, HI = date(2010, 12, 25), config.RESEARCH_END
# the table was first built, and its rules tested, up to here; with the holdout open all rows before it stay
FIRST_HI = config.SEALED_END if config.HOLDOUT_OPEN else date(2021, 12, 31)
CLEAN = config.DATA_DIR / "clean"
SEC, BZ = CLEAN / "sec", CLEAN / "benzinga"
COLS = {**r3_events.COLS, "x": pl.Float64, "y": pl.Float64}
FILL = {
    "side": 0,
    "value": None,
    "flag": False,
    "tag": "",
    "ref": "",
    "day": None,
    "x": None,
    "y": None,
}
MOVERS = ("movers", "intraday update", "movers & shakers")
MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
TITLE = pl.col("title").fill_null("")
L = pl.lit


def _cols(e: pl.DataFrame, kind: str, **new) -> pl.DataFrame:
    e = e.with_columns(**{"kind": L(kind), **new})
    e = e.with_columns(*[L(v).alias(k) for k, v in FILL.items() if k not in e.columns])
    return e.select([pl.col(c).cast(t) for c, t in COLS.items()])


def has(words: str) -> pl.Expr:
    return TITLE.str.contains("(?i)" + words)


def first(*cases, other="other") -> pl.Expr:
    """The name of the first true condition."""
    e = L(other)
    for name, cond in reversed(cases):
        e = pl.when(cond).then(L(name)).otherwise(e)
    return e


def num(e: pl.Expr) -> pl.Expr:
    return e.str.replace(",", "").cast(pl.Float64, strict=False)


def dollars() -> pl.Expr:
    """The first dollar amount with a unit in the title."""
    unit = r"billion|bln|bn|b|million|mln|mn|mm|mil|m"
    m = TITLE.str.extract_groups(rf"(?i)\$\s?(?P<v>\d+(?:[.,]\d+)?)[\s\-]?(?P<u>{unit})\b")
    big = m.struct.field("u").str.to_lowercase().str.starts_with("b")
    return num(m.struct.field("v")) * pl.when(big).then(1e9).otherwise(1e6)


# --------------------------------------------------------------------------- news


def _news() -> pl.DataFrame:
    """Articles of the window by security: those that may trigger, with their title."""
    win = pl.col("published").dt.date().is_between(LO, HI)
    a = (
        pl.scan_parquet(BZ / "news.parquet").filter(win)
        .select("id", "title", "channels", "body_len", ana=r3_events._has(r3_events.ANALYST),
                lst=r3_events._has(r3_events.LISTS),
                late=(pl.col("last_updated") - pl.col("published")) > pl.duration(minutes=30))
        .filter(~pl.col("late").fill_null(False))
    )  # fmt: skip
    t = (
        pl.scan_parquet(BZ / "news_tickers.parquet")
        .filter(win & pl.col("security_id").is_not_null())
        .select("id", "security_id", pl.col("published").alias("ts"), "n_tickers")
        .unique(["id", "security_id"])
    )
    return t.join(a, on="id").collect().with_columns(ref=pl.col("id").cast(pl.String))


def _expiry() -> pl.Expr:
    """Days to the expiry named in an option headline."""
    m = TITLE.str.extract_groups(rf"(?i)\b(?P<m>{'|'.join(MONTHS)})[a-z]*\.?\s+(?P<d>\d{{1,2}})\b")
    mon = m.struct.field("m").str.to_lowercase().replace_strict(
        {k: i + 1 for i, k in enumerate(MONTHS)}, default=None, return_dtype=pl.Int32)  # fmt: skip
    day = m.struct.field("d").cast(pl.Int32, strict=False)
    day = pl.when(day.is_between(1, 28)).then(day).when(day.is_between(29, 31)).then(28)
    pub = pl.col("ts").dt.date()
    e = pl.date(pub.dt.year(), mon, day)
    e = pl.when(e < pub).then(pl.date(pub.dt.year() + 1, mon, day)).otherwise(e)
    left = (e - pub).dt.total_days().cast(pl.Float64)
    return pl.when(has(r"\bweekly\b")).then(4.0).otherwise(left)


def _options(two):
    o = two.filter(
        r3_events._has(["options"]) & (pl.col("n_tickers") == 1)
        & ~has(r"conference call|earnings call|call transcript|margin call|call highlights")
    )  # fmt: skip
    call, put = has(r"\bcalls?\b"), has(r"\bputs?\b")
    buy = has(
        r"(at|above|near) (the )?ask|purchased|bought|\bbuy(er|ers|ing)?\b|bullish call|bearish put"
    )
    sell = has(
        r"(at|below|near) (the )?bid|\bsold\b|\bsell(er|ers|ing)?\b|written|bearish call|bullish put"
    )
    o = o.filter(call ^ put)
    s = pl.when(call).then(1).otherwise(-1) * pl.when(sell & ~buy).then(-1).otherwise(1)
    return _cols(o, "+opt", side=s, flag=buy ^ sell, x=_expiry())


def _rumors(own):
    r = own.filter(r3_events._has(["rumors"]) & has(
        r"takeover|take-over|buyout|buy-out|\bbids?\b|acqui|offer|for sale|sale of|merger|\bdeal\b|in talks|"
        r"m&a|strategic alternatives|potential (sale|buyer|suitor)|suitor|interest(ed)? (in|from)"))  # fmt: skip
    deny = has(
        r"den(y|ies|ied)|not in talks|no talks|not (interested|for sale)|declin|spokes|refut"
    )
    chat = has(r"chatter|hearing|unconfirmed|rumou?r|circulat|speculat|traders")
    return _cols(r, "+rumor", tag=first(("denial", deny), ("chatter", chat), other="outlet"))


def _shorts(own):
    good = has(r"report|research|initiat|new short|short position|short (on|in|of)|says? short|issues?|"
               r"releases?|negative|fraud|target|downside|strong sell")  # fmt: skip
    bad = has(r"short interest|squeeze|cover(s|ed|ing)\b|most shorted|short sellers? (losses|gain)|bullish|"
              r"short sale|positive")  # fmt: skip
    s = own.filter(r3_events._has(["short sellers"]) & good & ~bad).sort("security_id", "ts")
    gap = pl.col("ts") - pl.col("ts").shift(1).over("security_id")
    return _cols(s, "+short", side=L(-1), flag=(gap > pl.duration(days=365)).fill_null(True))


def _management(own):
    leave = has(r"resign|steps? down|stepp(ing|ed) down|depart|terminat|\boust|\bfired\b|"
                r"\bleav(e|es|ing)\b|\bexits?\b|\bquits?\b|removed|dismiss")  # fmt: skip
    calm = has(r"retir|succe(ed|ss)|transition|\bnames?\b|appoint|\bnamed\b|replac|\belect|"
               r"leave of absence|medical|not (leaving|resign)|no plans|board seat|planned")  # fmt: skip
    m = own.filter(r3_events._has(["management"]) & leave)
    role = first(("cfo", has(r"\bcfo\b|chief financial|finance chief")),
                 ("ceo", has(r"\bceo\b|chief executive")))  # fmt: skip
    return _cols(m, "+mgmt", side=L(-1), flag=~calm, tag=role)


def _fda(own, shelves):
    result = has(
        r"phase|trial|study|endpoint|data|fda|approv|clearance|response letter|\bcrl\b|clinical hold"
    )
    f = own.filter(r3_events._has(["fda"]) | (r3_events._has(["biotech"]) & result))
    bad = has(r"complete response|\bcrl\b|reject|\bfail|did not meet|not meet|\bmiss|clinical hold|\bhalt|"
              r"discontinu|\bnegative\b|\bdelay|refus|\bdeaths?\b|adverse|suspend|not approv|"
              r"against approv|terminat|warning letter")  # fmt: skip
    good = has(r"approv(al|es|ed)|clearance|\bclear(s|ed)\b|\bmeets?\b|\bmet\b|\bpositive\b|"
               r"\bgrant(s|ed)?\b|receives|success|significant|favou?rable|statistically")  # fmt: skip
    yes = has(r"(receiv|gets?|granted|grants|wins|announces|secures).*(approval|clearance)|"
              r"\bfda (approves|clears|grants approval)|approved by")  # fmt: skip
    no = has(r"complete response|\bcrl\b|reject|refus|not approv|against approv|declin")
    trial = has(r"phase|trial|study|endpoint|data")
    f = f.with_columns(tag=first(("reject", no), ("approval", yes & ~bad), ("trial", trial)),
                       side=pl.when(bad).then(-1).when(good).then(1).otherwise(0))  # fmt: skip
    f = f.sort("ts").join_asof(shelves, on="ts", by="security_id", check_sortedness=False)
    recent = pl.col("shelf_ts") > pl.col("ts") - pl.duration(days=1096)
    return _cols(f, "+fda", flag=recent.fill_null(False))


def _buybacks(own):
    word = has(r"buyback|repurchase|buy back|buy-back")
    b = own.filter(
        (r3_events._has(["buybacks"]) | has(r"\bbuyback|share repurchase|stock repurchase")) & word
    )
    fresh = has(
        r"authori[sz]|approv|announc|\bnew\b|increas|boost|expand|\badds?\b|launch|rais|\bup to\b"
    )
    other = has(
        r"complet|suspend|halt|pause|tender|dutch|prices|debt|notes|sees|\beps\b|earnings|vs\.? "
    )
    share = num(TITLE.str.extract(r"(\d+(?:\.\d+)?)\s?%")) / 100
    return _cols(
        b, "+buyback", side=L(1), value=dollars(), x=share, tag=first(("new", fresh & ~other))
    )


def _dividends(own):
    off = has(r"ex-dividend|ex-date|\bdate\b|stock dividend|stocks (with|to)|highest|yield|analyz|insight|"
              r"how (much|to)|\beps\b|earnings")  # fmt: skip
    d = own.filter(r3_events._has(["dividends"]) & has("dividend|distribution") & ~off)
    m = TITLE.str.extract_groups(
        r"(?i)from \$?\s?(?P<a>\d*\.?\d+)\s?(?:c|/\w+)?\s*to \$?\s?(?P<b>\d*\.?\d+)"
    )
    d = d.with_columns(_a=num(m.struct.field("a")), _b=num(m.struct.field("b")),
                       _n=num(TITLE.str.extract(r"\$\s?(\d*\.\d+)")))  # fmt: skip
    d = d.sort("ts").join_asof(_last_dividend(), left_on="ts", right_on="ex", by="security_id",
                               check_sortedness=False)  # fmt: skip
    c = pl.when(pl.col("_a") > 0).then(pl.col("_b") / pl.col("_a") - 1)
    c = c.when(pl.col("last") > 0).then(pl.col("_n") / pl.col("last") - 1)
    d = d.with_columns(c=c).with_columns(value=pl.when(pl.col("c").is_between(-0.95, 3)).then("c"))
    cut = has(r"\bcuts?\b|\breduc|\blower|suspend|eliminat|\bomit|slash|halv|decreas|discontinu")
    up = has(r"\brais|increas|boost|\bhike|\blift|\bups\b")
    new = has(
        r"initiat|reinstat|resum|first(-| )ever|inaugural|\bfirst (quarterly|dividend|cash|regular)"
    )
    tag = first(("special", has(r"special|one-time|\bextra\b")), ("cut", cut), ("init", new),
                ("raise", up | (pl.col("value") > 0.001)), other="same")  # fmt: skip
    return _cols(d, "+div", tag=tag, side=pl.when(cut).then(-1).otherwise(1))


def _splits(own):
    s = own.filter((r3_events._has(["stock split"]) | has(r"stock split")) & has("split")
                   & ~has(r"spin-?off|split-?off|split from"))  # fmt: skip
    q = TITLE.str.extract_groups(r"(?i)\b(?P<a>\d+)[- ]?(?:for|:)[- ]?(?P<b>\d+)\b")
    fewer = num(q.struct.field("a")) < num(q.struct.field("b"))
    rev = has(r"reverse|\b1[- ]for[- ]\d|\bone[- ]for[- ]") | fewer.fill_null(False)
    done = has(r"effective|today|complet|\bbegin|trading (on|post)|takes effect|\bwas\b|history")
    return _cols(s, "+split", side=pl.when(rev).then(-1).otherwise(1), flag=~done)


def _contracts(own, revenue):
    over = has(r"terminat|cancel|\blos(t|es|ing)\b|end(s|ed) contract|protest|dispute")
    c = own.filter(
        (r3_events._has(["contracts"]) | has(r"awarded .*contract|contract award")) & ~over
    )
    c = c.with_columns(value=dollars()).filter(pl.col("value") > 0)
    c = c.sort("ts").join_asof(revenue, on="ts", by="security_id", check_sortedness=False)
    old = has(r"modif|\boption\b|exten(d|s)|renew|follow-on")
    return _cols(c, "+contract", side=L(1), x=pl.col("value") / pl.col("rev"), flag=~old)


def _legal(own):
    w = own.filter(
        r3_events._has(["legal"]) | has(r"subpoena|wells notice|\bdoj\b|class action|lawsuit")
    )
    sol = has(r"law (firm|offices?)|\bllp\b|class action|on behalf of|shareholders? (alert|rights)|"
              r"investors? who|reminds|encourages|deadline|investigates (claims|potential)|"
              r"securities fraud")  # fmt: skip
    probe = has(r"investigat|\bprobe|subpoena|inquiry|\braid|indict|\bcharge[sd]\b|wells notice|"
                r"\bsues\b|\bsued\b|files (suit|lawsuit) against|antitrust")  # fmt: skip
    lose = has(r"\bloses?\b|\blost\b|ruled? against|rules against|\bliable\b|guilty|ordered to pay|"
               r"infringes|\bdenied\b|\bdenies\b|invalid|must pay|to pay")  # fmt: skip
    win = has(r"\bwins?\b|\bwon\b|in favou?r|dismiss|upheld|upholds|affirm|\bclear(s|ed)\b|settle|"
              r"\bvictory|drops|\bends?\b|resolv|injunction granted")  # fmt: skip
    tag = first(("solicit", sol), ("probe", probe & ~win), ("ruling", win | lose))
    s = pl.when(probe & ~win).then(-1).when(win).then(1).when(lose).then(-1).otherwise(0)
    return _cols(w, "+legal", tag=tag, side=s)


def _stakes(own):
    k = own.filter(r3_events._has(["insider trades", "hedge funds", "sec"]))
    b = has(r"\bbuys?\b|bought|purchas|acquir|new stake|rais(es|ed) .*(stake|position)|increas|\b13d\b|"
            r"discloses|takes .*stake|reports .*stake|shows .*stake|added")  # fmt: skip
    s = has(
        r"\bsells?\b|\bsold\b|\bsale\b|\bcuts?\b|reduc|liquidat|\bexits?\b|lower(s|ed)|dissolv|no longer"
    )
    return _cols(k, "+stake", side=pl.when(s).then(-1).when(b).then(1).otherwise(0))


def news(shelves: pl.DataFrame, revenue: pl.DataFrame) -> list[pl.DataFrame]:
    n, ch = _news(), r3_events._has
    two = n.filter(pl.col("n_tickers") <= 2)
    own = two.filter(~pl.col("ana") & ~pl.col("lst"))  # the "story" of the other table
    ideas = ch(["long ideas", "short ideas", "trading ideas", "technicals"]) & ~pl.col("ana") & ~ch(
        ["earnings", "m&a", "guidance", "fda", "offerings", "rumors", "options", "movers", "legal",
         "contracts"])  # fmt: skip
    crowd = has(r"wallstreetbets|\bwsb\b|reddit|stocktwits|trending|social media|meme stock|short squeeze|"
                r"retail (traders|investors)")  # fmt: skip
    lists = n.filter(ch(MOVERS) & (pl.col("n_tickers") >= 5))
    return [
        _options(two), _rumors(own), _shorts(own), _management(own), _fda(own, shelves), _buybacks(own),
        _dividends(own), _splits(own), _contracts(own, revenue), _legal(own), _stakes(own),
        _cols(two.filter(ideas), "+idea"), _cols(two.filter(crowd & ~pl.col("ana")), "+social"),
        _cols(lists, "+mid", value=pl.col("n_tickers")), _cols(n.filter(has("earnings scheduled for")), "+sched"),
        _stale(own.filter(pl.col("body_len") >= 300)),
    ]  # fmt: skip


def _last_dividend() -> pl.DataFrame:
    """Cash dividends as traded, from the bars, known at 08:00-09:00 of the ex-date."""
    fs = [f for f in sorted((R.ROOT / "days").glob("????.parquet")) if int(f.stem) <= HI.year]
    t = pl.col("date").cast(pl.Datetime("us")).dt.replace_time_zone("UTC") + pl.duration(hours=13)
    x = pl.scan_parquet(fs).filter(pl.col("div") > 0)
    return x.select("security_id", last="div", ex=t).collect().sort("ex")


WORD, MARKUP = re.compile(r"[a-z]{3,}"), re.compile(r"<[^>]*>")


def _words(title: str, body: str | None) -> Counter:
    return Counter(
        WORD.findall((title + " " + html.unescape(MARKUP.sub(" ", body or ""))[:6000]).lower())
    )


def _stale(s: pl.DataFrame) -> pl.DataFrame:
    """How far each story repeats the name's previous ten: mean cosine similarity of word counts
    (log, weighted by rarity in articles of 2010-2011) and the share of its words they hold."""
    df, n = Counter(), 0
    for y in (2010, 2011):
        b = pl.read_parquet(BZ / "news_body" / f"{y}.parquet", columns=["body"], n_rows=40_000)
        for t in b["body"].to_list():
            df.update(_words("", t).keys())
            n += 1
    idf, rare = {k: float(np.log(n / v)) for k, v in df.items() if v >= 3}, float(np.log(n / 3))
    s = s.sort("ts", "security_id")
    keep: dict[str, deque] = {}
    parts = []
    for y in range(LO.year, HI.year + 1):
        q = s.filter(pl.col("ts").dt.year() == y)
        if not q.height:
            continue
        b = pl.scan_parquet(BZ / "news_body" / f"{y}.parquet").select("id", "body")
        b = b.join(q.select("id").unique().lazy(), on="id", how="semi").collect()
        text = dict(zip(b["id"].to_list(), b["body"].to_list(), strict=True))
        del b
        last_id, v = None, {}
        sim, cov = np.full(q.height, np.nan), np.full(q.height, np.nan)
        for i, (aid, sec, title) in enumerate(q.select("id", "security_id", "title").iter_rows()):
            if aid != last_id:
                c = _words(title or "", text.get(aid))
                w = {k: (1 + float(np.log(m))) * idf.get(k, rare) for k, m in c.items()}
                top = sorted(w, key=w.get, reverse=True)[:150]
                z = sum(w[k] ** 2 for k in top) ** 0.5 or 1.0
                v, last_id = {k: w[k] / z for k in top}, aid
            old = keep.setdefault(sec, deque(maxlen=10))
            if len(old) >= 3:
                sim[i] = sum(sum(x * o.get(k, 0.0) for k, x in v.items()) for o in old) / len(old)
                cov[i] = sum(x for k, x in v.items() if any(k in o for o in old)) / (
                    sum(v.values()) or 1
                )
            old.append(v)
        parts.append(q.select("security_id", "ts", "ref").with_columns(
            sim=pl.Series(sim), cov=pl.Series(cov)))  # fmt: skip
        log.info("stale %d: %d stories", y, q.height)
    out = []
    for a, b in zip(parts[:-1], parts[1:], strict=True):  # against last year's distribution
        new = {}
        for c, to in (("sim", "value"), ("cov", "x")):
            ref, v = np.sort(a[c].drop_nans().to_numpy()), b[c].to_numpy()
            new[to] = pl.Series(
                np.where(np.isfinite(v), np.searchsorted(ref, v) / max(ref.size, 1), np.nan)
            )
        out.append(b.select("security_id", "ts", "ref").with_columns(**new))
    return _cols(pl.concat(out).filter(pl.col("value").is_not_nan()), "+stale")


# --------------------------------------------------------------------------- filings


def _by_security(f: pl.DataFrame, when="accepted", key=("security_id", "accn")) -> pl.DataFrame:
    c = pl.read_parquet(SEC / "security_ciks.parquet").select("security_id", "cik", "first", "last")
    lo, hi = pl.col("first") - pl.duration(days=400), pl.col("last") + pl.duration(days=100)
    f = f.join(c, on="cik").filter(pl.col(when).dt.date().is_between(lo, hi))
    return f.drop("first", "last").unique(list(key), keep="last", maintain_order=True)


def _item(name: str) -> pl.DataFrame:
    """A fundamental by security, usable from the morning after it was filed."""
    x = pl.scan_parquet(SEC / "fundamentals.parquet").filter(
        (pl.col("item") == name) & (pl.col("avail") <= HI)
    )
    ts = (pl.col("avail").cast(pl.Datetime("us")) + pl.duration(days=1)).dt.replace_time_zone("UTC")
    x = x.select("cik", "end", "value", ts=ts).collect().sort("ts", "end")
    return (
        _by_security(x, "ts", ("security_id", "ts")).select("security_id", "ts", "value").sort("ts")
    )


def _filings(forms: list[str], lo: date = LO) -> pl.DataFrame:
    day = pl.col("accepted").dt.date()
    x = pl.scan_parquet(SEC / "filings.parquet").filter(
        pl.col("form").is_in(forms) & pl.col("accepted").is_not_null() & day.is_between(lo, HI))  # fmt: skip
    return x.select("cik", "accn", "accepted", "filed", "report", "form", "items").collect()


def _events(*types: str) -> pl.DataFrame:
    x = pl.scan_parquet(SEC / "events.parquet").filter(
        pl.col("event_type").is_in(list(types)) & pl.col("accepted").is_not_null()
        & pl.col("security_id").is_not_null() & (pl.col("accepted").dt.date() <= HI))  # fmt: skip
    return x.collect().with_columns(ts=pl.col("accepted"), ref=pl.col("accn")).sort("ts")


def _with_cash(x: pl.DataFrame, cfo: pl.DataFrame) -> pl.DataFrame:
    x = x.drop("value", strict=False).sort("ts")
    return x.join_asof(cfo, on="ts", by="security_id", check_sortedness=False)


def eightk(cfo: pl.DataFrame) -> pl.DataFrame:
    f = _filings(["8-K"], date(2008, 1, 1)).with_columns(pl.col("items").fill_null(""))
    f = f.filter(pl.col("report").is_not_null())
    a, b = (f[c].to_numpy().astype("datetime64[D]") for c in ("report", "filed"))
    f = f.with_columns(x=pl.Series(np.clip(np.busday_count(a, b), 0, 60).astype(float)))
    # the company's own habit: the median lag of its earlier filings of the same item
    i = f.select("cik", "accn", "accepted", "x", item=pl.col("items").str.split(",")).explode(
        "item"
    )
    i = i.filter(pl.col("item").is_in(["1.01", "1.02", "2.05", "2.06", "4.01", "4.02", "5.02"]))
    m = pl.col("x").rolling_median(50, min_samples=3).shift(1).over("cik", "item")
    i = i.sort("accepted").with_columns(m=m).group_by("accn", "cik").agg(pl.col("m").max())
    f = f.join(i, on=["accn", "cik"], how="left").filter(pl.col("accepted").dt.date() >= LO)
    f = _by_security(f).with_columns(ts=pl.col("accepted"))
    return _cols(_with_cash(f, cfo), "+8k", tag=pl.col("items"), ref=pl.col("accn"),
                 y=pl.col("x") - pl.col("m"))  # fmt: skip


def _text_change() -> pl.DataFrame:
    keys = ["cik", "accn", "section"]
    t = pl.scan_parquet(SEC / "text" / "features.parquet").filter(
        pl.col("form").is_in(["10-K", "10-Q"]) & pl.col("section").is_in(["1A", "7", "I-2", "II-1A"])
        & (pl.col("filed") <= HI))  # fmt: skip
    t = t.select(*keys, "prev_accn", "cos_prev", "neg_share").collect().unique(keys)
    p = t.select("cik", "section", prev_accn="accn", neg0="neg_share")
    t = t.join(p, on=["cik", "section", "prev_accn"], how="left")
    dneg = (pl.col("neg_share") - pl.col("neg0")).mean()
    return t.group_by("cik", "accn").agg(change=1 - pl.col("cos_prev").mean(), dneg=dneg)


def periodic() -> list[pl.DataFrame]:
    f = _filings(["10-K", "10-Q"], date(2004, 1, 1)).join(
        _text_change(), on=["cik", "accn"], how="left"
    )
    f = f.sort("accepted")
    own, both = np.full(f.height, np.nan), np.full(f.height, np.nan)
    v = f["change"].cast(pl.Float64).fill_null(np.nan).to_numpy()
    day, form = f["accepted"].dt.date().to_numpy().astype("datetime64[D]"), f["form"].to_numpy()
    past: dict[tuple, list] = {}
    for i, c in enumerate(f["cik"].to_list()):
        q = past.setdefault((c, form[i]), [])
        if np.isfinite(v[i]):
            if len(q) >= 5:
                own[i] = np.mean(np.array(q) < v[i])
            q.append(v[i])
    for k in ("10-K", "10-Q"):
        i = np.flatnonzero((form == k) & np.isfinite(v))
        month = day[i].astype("datetime64[M]")
        for m in np.unique(month):
            a = m.astype("datetime64[D]")
            ref = np.sort(v[i[(day[i] < a) & (day[i] >= a - np.timedelta64(365, "D"))]])
            if ref.size > 200:
                now = i[month == m]
                both[now] = np.searchsorted(ref, v[now]) / ref.size
    f = f.with_columns(value=pl.Series(own), x=pl.Series(both), y=pl.col("dneg"))
    f = f.filter(pl.col("accepted").dt.date() >= LO)
    f = _by_security(f).with_columns(ts=pl.col("accepted"), ref=pl.col("accn"), tag=pl.col("form"))
    return [_cols(f, "+periodic"), _no_release(f)]


def _no_release(f: pl.DataFrame) -> pl.DataFrame:
    """The periodic reports without results news in the 45 days before."""
    k = pl.col("kind")
    e = pl.scan_parquet(R.ROOT / "events.parquet").filter(
        (pl.col("session") <= HI) & ((k == "release") | ((k == "8-K") & pl.col("flag"))
                                     | ((k == "story") & (pl.col("tag") == "earnings"))))  # fmt: skip
    ny = _clock().dt.replace_time_zone(
        "America/New_York", ambiguous="earliest", non_existent="null"
    )
    e = e.select("security_id", ts=ny.dt.convert_time_zone("UTC")).drop_nulls().collect().sort("ts")
    e = e.with_columns(seen=pl.col("ts"))
    g = f.sort("ts").join_asof(e, on="ts", by="security_id", check_sortedness=False)
    g = g.filter((pl.col("seen") < pl.col("ts") - pl.duration(days=45)).fill_null(True))
    g = g.filter(pl.col("ts").dt.date() >= date(2011, 3, 1))  # the news starts in 2011
    for name in ("eps_sue", "revenue_sue"):
        q = pl.scan_parquet(SEC / "fundamentals.parquet").filter(
            (pl.col("item") == name) & (pl.col("filed") <= HI)).select("cik", "filed", "end", "value").collect()  # fmt: skip
        q = q.sort("cik", "filed", "end").unique(["cik", "filed"], keep="last", maintain_order=True)
        hi, lo = (pl.col("value").rolling_quantile(p, window_size=20, min_samples=4).shift(1).over("cik")
                  for p in (2 / 3, 1 / 3))  # fmt: skip
        s = pl.when(pl.col("value") >= hi).then(1).when(pl.col("value") <= lo).then(-1).otherwise(0)
        g = g.join(q.select("cik", "filed", s.alias(name)), on=["cik", "filed"], how="left")
    both = pl.when(pl.col("eps_sue") == pl.col("revenue_sue")).then(pl.col("eps_sue")).fill_null(0)
    return _cols(g.drop("value", "x", "y"), "+norelease", side=both)


def _shelves() -> pl.DataFrame:
    a = (
        _events("shelf_registration")
        .filter(~pl.col("amendment"))
        .select("security_id", "ts", "form", "ref")
    )
    b = _by_security(_filings(["EFFECT"], date(2008, 1, 1)))
    return pl.concat(
        [a, b.select("security_id", "form", ts="accepted", ref="accn").select(a.columns)]
    )


def filings(cfo: pl.DataFrame) -> list[pl.DataFrame]:
    form = {"tag": pl.col("form")}
    nt = _events("late_filing").filter(~pl.col("amendment"))
    late = _cols(
        nt, "+nt", side=L(-1), flag=pl.int_range(pl.len()).over("security_id") == 0, **form
    )

    a = _events("periodic_amendment").filter(pl.col("form").is_in(["10-K/A", "10-Q/A"]))
    rep = _filings(["10-K/A", "10-Q/A"]).select("accn", "report").unique("accn")
    old = pl.concat(
        [x.select("security_id", "ts", red="ts") for x in (nt, _events("8k_4.01"))]
    ).sort("ts")
    a = a.join(rep, on="accn", how="left").sort("ts")
    a = a.join_asof(old, on="ts", by="security_id", check_sortedness=False)
    days = (pl.col("filed") - pl.col("report")).dt.total_days()
    part3 = ((pl.col("form") == "10-K/A") & days.is_between(90, 130)).fill_null(False)
    red = (pl.col("red") > pl.col("ts") - pl.duration(days=90)).fill_null(False)
    amend = _cols(a, "+amend", side=L(-1), flag=part3, x=red.cast(pl.Float64), **form)

    own = _cols(
        _events("tender_offer_issuer").filter(~pl.col("amendment")),
        "+selftender",
        side=L(1),
        **form,
    )
    shelf = _cols(_with_cash(_shelves(), cfo), "+shelf", side=L(-1), **form)

    o = _events("offering", "resale_offering").filter(~pl.col("note_program").fill_null(False))
    n = o.select("security_id", "ts", one=L(1.0)).with_columns(
        x=pl.col("one").rolling_sum_by("ts", "365d").over("security_id")).unique(["security_id", "ts"])  # fmt: skip
    o = o.join(n.select("security_id", "ts", "x"), on=["security_id", "ts"])
    pros = _cols(_with_cash(o, cfo), "+pros", side=L(-1), **form)

    m = _events("merger_communication").filter(
        (pl.col("side") == "acquirer") & ~pl.col("amendment")
    )
    gap = pl.col("ts") - pl.col("ts").shift(1).over(
        "security_id", pl.col("counterparty_cik").fill_null("")
    )
    m = _cols(
        m.filter((gap > pl.duration(days=365)).fill_null(True)), "+425", side=L(-1), tag=L("stock")
    )

    d = pl.read_parquet(SEC / "merger_terms.parquet").filter(
        pl.col("is_merger_agreement") & (pl.col("filer_role") == "acquirer") & (pl.col("accepted").dt.date() <= HI))  # fmt: skip
    kind = pl.col("consideration").fill_null("").str.to_lowercase()
    cash, stock = kind.str.contains("cash"), kind.str.contains("stock|share|exchange")
    tag = first(
        ("mixed", kind.str.contains("mix") | (cash & stock)),
        ("stock", stock),
        ("cash", cash),
        other="",
    )
    d = d.with_columns(
        ts=pl.col("accepted"), ref=pl.col("accn"), value=pl.col("deal_value_usd_m") * 1e6
    )
    return [late, amend, own, shelf, pros, m, _cols(d, "+deal", side=L(-1), tag=tag)]


def insiders() -> list[pl.DataFrame]:
    from veyra.sec import insider as INS

    t = pl.scan_parquet(INS.TRADES_PATH).filter(
        pl.col("code").is_in(["S", "P"]) & ~pl.col("derivative") & (pl.col("form") == "4")
        & ~pl.col("amendment") & pl.col("accepted").is_not_null()
        & pl.col("filed").is_between(date(2010, 6, 1), HI))  # fmt: skip
    direct = pl.col("ownership") == "D"
    t = t.select("accn", "issuer_cik", "owner_cik", "accepted", "known", "line_sk", "code", "shares", "price",
                 "shares_after", "plan_fn", "is_officer", "is_director", direct=direct).collect()  # fmt: skip
    g = t.sort("line_sk").group_by("accn", "issuer_cik", "owner_cik", "code").agg(
        pl.col("accepted").first(), pl.col("known").first(), usd=(pl.col("shares") * pl.col("price")).sum(),
        sold=pl.col("shares").filter(pl.col("direct")).sum(),
        left=pl.col("shares_after").filter(pl.col("direct")).last(),
        plan=pl.col("plan_fn").any(), officer=pl.col("is_officer").first(),
        director=pl.col("is_director").first())  # fmt: skip
    g = INS.with_security(g).with_columns(
        ts=pl.col("accepted"), ref=pl.col("accn"), value=pl.col("usd")
    )
    b = g.filter(
        (pl.col("code") == "P")
        & (pl.col("officer") | pl.col("director"))
        & (pl.col("usd") >= 10_000)
    )
    s = g.filter((pl.col("code") == "S") & pl.col("officer")).with_columns(
        x=pl.col("sold") / (pl.col("sold") + pl.col("left")))  # fmt: skip
    s = s.filter((pl.col("usd") >= 1e6) & (pl.col("x") >= 0.2))
    free = s.filter(~pl.col("plan"))
    gap = pl.col("ts") - pl.col("t2")
    two = free.join(free.select("security_id", o2="owner_cik", t2="ts"), on="security_id").filter(
        (pl.col("o2") != pl.col("owner_cik")) & (gap > pl.duration(days=0)) & (gap < pl.duration(days=14)))  # fmt: skip
    two = two.select("security_id", "ref", second=L(True)).unique()
    s = s.join(two, on=["security_id", "ref"], how="left")
    return [_cols(b, "+buy", side=L(1)),
            _cols(s, "+sale", side=L(-1), tag=first(("plan", pl.col("plan")), other="free"),
                  flag=pl.col("second").fill_null(False))]  # fmt: skip


# --------------------------------------------------------------------------- expected results


def _clock() -> pl.Expr:
    """The New York time of an event of ``session`` at minute ``t``."""
    return (
        pl.col("session").cast(pl.Datetime("us"))
        + pl.duration(minutes=570)
        + pl.duration(minutes=pl.col("t"))
    )


def release_list(hi: date = HI) -> pl.DataFrame:
    """Results by security: the first release or item 2.02 filing of each cluster of 20 days."""
    k = pl.col("kind")
    e = pl.scan_parquet(R.ROOT / "events.parquet").filter(
        (pl.col("session") <= hi) & ((k == "release") | ((k == "8-K") & pl.col("flag"))))  # fmt: skip
    e = e.select("security_id", "session", "t", at=_clock()).collect().sort("security_id", "at")
    keep, last, sec = np.zeros(e.height, bool), None, None
    for i, (s, a) in enumerate(e.select("security_id", "at").iter_rows()):
        if s != sec or (a - last).days >= 20:
            keep[i], last, sec = True, a, s
    return e.filter(pl.Series(keep))


def expected() -> pl.DataFrame:
    """``+due``, ``+overdue`` and ``+slot``, on their sessions already."""
    cal = r3.calendar().filter(pl.col("date") <= HI)["date"].to_numpy().astype("datetime64[D]")
    e = release_list()
    day = e["at"].dt.date().to_numpy().astype("datetime64[D]")
    post = e["at"].dt.hour().to_numpy() >= 16
    want = day + np.timedelta64(364, "D")
    react = np.searchsorted(cal, want) + post  # the first session after the release
    react[want > cal[-1]] = -99  # past the last session of the table
    sec, slot = e["security_id"].to_numpy(), np.where(post, "post", "pre")

    def rows(s, kind, t=None, **c):
        ok = (s >= 0) & (s < cal.size)
        t = np.full(s.size, -600) if t is None else t
        f = pl.DataFrame({"security_id": sec[ok], "session": cal[s[ok]], "t": t[ok], "tag": slot[ok],
                          **{k: v[ok] for k, v in c.items()}})  # fmt: skip
        blank = {"kind": kind, **FILL}
        f = f.with_columns(*[L(v).alias(k) for k, v in blank.items() if k not in f.columns])
        rest = [pl.col(k).cast(v) for k, v in COLS.items() if k not in ("security_id", "ts")]
        return f.select("security_id", "session", pl.col("t").cast(pl.Int32), *rest)

    out = [rows(react - 1 - k, "+due", value=np.full(react.size, float(k))) for k in range(6)]
    out.append(rows(react + 4, "+overdue"))
    odd, late = np.zeros(react.size, bool), np.full(react.size, np.nan)  # against its own habits
    start = 0
    for z in range(1, react.size + 1):
        if z < react.size and sec[z] == sec[start]:
            continue
        for q in range(start + 1, z):
            if q - start >= 6:
                h = post[max(start, q - 8) : q].mean()
                odd[q] = (h >= 0.8 and not post[q]) or (h <= 0.2 and post[q])
            d = (day[start:q] - (day[q] - np.timedelta64(364, "D"))).astype(int)
            b = np.argmin(np.abs(d))
            if abs(d[b]) <= 45:
                late[q] = np.busday_count(want[start + b], day[q])
        start = z
    s = np.searchsorted(cal, e["session"].to_numpy().astype("datetime64[D]"))
    out.append(rows(s, "+slot", t=e["t"].to_numpy(), flag=odd, value=late))
    return pl.concat(out)


def build() -> None:
    """All events. Rows up to ``FIRST_HI`` of a table that exists are kept as they are, so that results
    on 2012-2021 stay reproducible: a longer window changes a few ``+due`` and ``+stale`` rows."""
    cfo = _item("cfo_ttm")
    rev = _item("revenue_ttm").rename({"value": "rev"}).filter(pl.col("rev") > 1e6)
    shelf = _shelves().select("security_id", "ts", shelf_ts="ts").sort("ts")
    day = pl.col("ts").dt.date()
    parts = [eightk(cfo), *periodic(), *filings(cfo), *insiders()]
    log.info("filings: %s", {x["kind"][0]: x.height for x in parts if x.height})
    parts += news(shelf, rev)
    e = RD._on_session(pl.concat([x.filter(day.is_between(LO, HI)) for x in parts])).drop("ts")
    due = expected()
    e = pl.concat([e.select(due.columns), due]).filter(pl.col("session") <= HI)
    if OUT.exists():
        kept = pl.read_parquet(OUT).filter(pl.col("session") <= FIRST_HI)
        e = pl.concat([kept.select(e.columns), e.filter(pl.col("session") > FIRST_HI)])
    e = e.sort("session", "security_id", "t", "kind", "ref")
    write_parquet_atomic(e, OUT)
    for row in e.group_by("kind").len().sort("kind").rows():
        log.info("%s %d", *row)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
