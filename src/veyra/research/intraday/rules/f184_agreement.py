"""F184: two kinds of informed party that say the same within days, or the company and its insiders
acting against good news.

Families: insider purchases, broker upgrades and downgrades, original 13D filings and buyback
announcements (+), offerings and clusters of insider sales (-). Buybacks: single-company stories with
a keyword for a new programme in the title. A cluster: the third insider in 14 days to report open-
market sales over $50,000 without a trading plan. Pairs are looked for within a year: the first
sessions of January miss events of December."""

import re
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, sector
from . import _events as E

COMPANY = ("offering", "sales")
# A story about a new or larger buyback programme
BUYBACK_TITLE = re.compile(r"buyback|repurchase|buy back|buy-back", re.I)
NEW_PROGRAM = re.compile(
    r"authori[sz]|approv|announc|new|increase|boost|expand|adds?\b|launch", re.I
)
NOT_NEW = re.compile(r"complet|accelerated|ASR|tender|dutch|prices|suspend|halt|pause", re.I)


@lru_cache(maxsize=1)
def _extra() -> pl.DataFrame:
    """Buyback stories and clusters of insider sales: security, session, ``t``, ``kind``."""
    from veyra.sec import insider as INS

    bz = config.DATA_DIR / "clean" / "benzinga"
    win = pl.col("published").dt.year().is_between(2011, 2023)
    title, late = pl.col("title"), pl.col("last_updated") - pl.col("published")
    b = (
        pl.scan_parquet(bz / "news.parquet")
        .filter(win, pl.col("channels").list.contains("buybacks"), late <= pl.duration(minutes=30),
                title.str.contains(f"(?i){BUYBACK_TITLE.pattern}"),
                title.str.contains(f"(?i){NEW_PROGRAM.pattern}"),
                ~title.str.contains(f"(?i){NOT_NEW.pattern}"))
        .select("id")
        .join(pl.scan_parquet(bz / "news_tickers.parquet").filter(
            win, pl.col("n_tickers") == 1, pl.col("security_id").is_not_null()), on="id")
        .select("security_id", ts="published", kind=pl.lit("buyback")).collect()
    )  # fmt: skip
    s = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(pl.col("code") == "S", ~pl.col("derivative"), pl.col("form") == "4", ~pl.col("amendment"),
                pl.col("accepted").dt.year().is_between(2011, 2023), pl.col("is_director") | pl.col("is_officer"))
        .group_by("accn", "issuer_cik", "owner_cik")
        .agg(pl.col("accepted").first(), pl.col("plan_fn").any(),
             value=(pl.col("shares") * pl.col("price")).sum())
        .filter(~pl.col("plan_fn"), pl.col("value") >= 50_000).collect().sort("issuer_cik", "accepted")
    )  # fmt: skip
    n = s.with_row_index("i").with_columns(pl.col("i").cast(pl.Int64))
    n = n.rolling("accepted", period="14d", group_by="issuer_cik").agg(
        pl.col("owner_cik").n_unique().alias("n"), pl.col("accn").last())  # fmt: skip
    c = n.filter(pl.col("n") >= 3).unique("accn").select("issuer_cik", "accepted", "accn")
    c = INS.with_security(c.with_columns(known=pl.col("accepted").dt.date())).select(
        "security_id", ts="accepted", kind=pl.lit("sales")
    )
    e = pl.concat([b.with_columns(pl.col("ts").cast(pl.Datetime("us", "UTC"))),
                   c.with_columns(pl.col("ts").cast(pl.Datetime("us", "UTC")))])  # fmt: skip
    return RD._on_session(e.drop_nulls("security_id")).select("security_id", "session", "t", "kind")


def signed(D) -> pl.DataFrame:
    """Every signed event of the year: ``d``, ``j``, ``t``, ``kind``, ``side``; the first of a kind, side and
    session."""
    e = D.events("insider", "rating", "13D", "offering").select("d", "j", "t", "kind", "side")
    kind = pl.col("kind")
    e = e.with_columns(side=pl.when(kind.is_in(["insider", "13D"])).then(1)
                       .when(kind == "offering").then(-1).otherwise(pl.col("side")).cast(pl.Int64))  # fmt: skip
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    ses = pl.DataFrame({"session": D.dates, "d": np.arange(D.D)})
    x = _extra().join(pos, on="security_id").join(ses, on="session").select(
        "d", "j", pl.col("t").cast(e["t"].dtype), "kind",
        side=pl.when(kind == "buyback").then(1).otherwise(-1).cast(pl.Int64))  # fmt: skip
    e = pl.concat([e, x]).filter(pl.col("side") != 0).sort("d", "t", "j", "kind", "side")
    return e.unique(["d", "j", "kind", "side"], keep="first", maintain_order=True)


def second(D, w=10, how="agree", pair=None):
    """At the later of two events of different families on a name within ``w`` sessions. ``agree``: same
    side, with them; ``contra``: an offering or a sales cluster after a good event, short; ``single``:
    no other event in those sessions (the control). ``pair``: only these two kinds (in this order for
    ``contra``)."""
    e = signed(D).with_row_index("i")
    p = e.join(e, on="j", suffix="_0").filter(
        (pl.col("kind") != pl.col("kind_0")) & (pl.col("d_0") <= pl.col("d")) & (pl.col("d_0") >= pl.col("d") - w)
        & ((pl.col("d_0") < pl.col("d")) | (pl.col("t_0") < pl.col("t"))))  # fmt: skip
    if how == "single":
        e = e.join(p.select("i"), on="i", how="anti")
        if pair:
            e = e.filter(pl.col("kind").is_in(list(pair)) & (pl.col("side") > 0))
    else:
        if how == "agree":
            p = p.filter(pl.col("side") == pl.col("side_0"))
            if pair:
                p = p.filter(
                    pl.col("kind").is_in(list(pair))
                    & pl.col("kind_0").is_in(list(pair))
                    & (pl.col("side") > 0)
                )
        else:
            p = p.filter(pl.col("kind").is_in(list(COMPANY)) & (pl.col("side_0") > 0))
            if pair:
                p = p.filter((pl.col("kind_0") == pair[0]) & (pl.col("kind") == pair[1]))
        e = p.unique("i", keep="first", maintain_order=True)
    e = E.once(e.filter(pl.col("t") <= 360))
    d, j, t, s = E.cols(e, "d", "j", "t", "side")
    k = E.member(D, d, j)
    return D.frame(d[k], j[k], np.where(t < 0, -5, t + 1)[k], s[k])


def to(n):
    return Spec(exit="close", days=n)


def P(**kw):
    return sector(partial(second, **kw))


C5 = to(5)
VARIANTS = [
    Variant("EV157", "main: two that agree, 5 sessions", P(), C5),
    Variant("EV157", "3 sessions", P(), to(3)),
    Variant("EV157", "10 sessions", P(), to(10)),
    Variant("EV157", "within 5 sessions", P(w=5), C5),
    Variant("EV157", "within 20 sessions", P(w=20), C5),
    Variant("EV157", "one event alone (control)", P(how="single"), C5),
    Variant("EV157", "insider purchase and upgrade", P(pair=("insider", "rating")), C5),
    Variant("EV157", "insider purchase and buyback", P(pair=("insider", "buyback")), C5),
    Variant("EV157", "insider purchase and 13D", P(pair=("insider", "13D")), C5),
    Variant("EV157", "insider purchase alone (control)", P(how="single", pair=("insider",)), C5),
    Variant("EV157", "main: company or insiders against good news, short", P(how="contra"), C5),
    Variant("EV157", "offering after an upgrade", P(how="contra", pair=("rating", "offering")), C5),
    Variant("EV157", "insider sales after a buyback", P(how="contra", pair=("buyback", "sales")), C5),
    Variant("EV157", "against good news, 10 sessions", P(how="contra"), to(10)),
]  # fmt: skip
