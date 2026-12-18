"""Static check of the 4-year look-back cap (decision 12) over every registered alpha.

The leak harness (``leak.assert_lookback_cap``) runs an alpha; this reads what an alpha says
about itself, so it covers alphas the harness cannot run on synthetic data (those reading
event tables from disk) and catches a grid value past the cap before anyone evaluates it:

- the grid parameter of every dx grid (``[param=value, transform]`` at the end of the
  description), each classified by unit (sessions, quarters, years, months, FOMC
  statements, calendar days, short-interest reports, filings, releases) or as not a
  look-back, with a reason. A parameter nobody classified fails the test: add it here;
- windows stated in any alpha's description ("1,260 sessions", "years 2-10", "20
  quarters", ...);
- look-back tokens in names (``w1260``, ``l504``, ``q24``, ``y8``, ``60m``, ``hl90``);
- half-lives: an exponential kernel without a cut-off must have a half-life of at most 40
  sessions (its weight 4 years back is then below 1e-7, what the harness tolerates);
  longer ones must be truncated (``TRUNCATED``, with the reason).

Caps: 1,008 sessions, 16 quarters (or 10-Q/10-K filings, earnings releases), 4 years, 48
months, 31 FOMC statements (8 a year at irregular spacing: 32 reached 1,015 sessions), 1,461
calendar days, 96 short-interest reports (two a month). It is not a proof: a window's own
inputs can add to it (the harness tests those); it catches values like q24, n64, L20, w1260.

Exceptions are explicit: ``EXEMPT`` (the text match is not a look-back, or reads within the
cap) and ``PENDING`` (a real excess, fixed elsewhere; strict: once fixed the test says so
and the entry must go).
"""

from __future__ import annotations

import re

import pytest

from veyra.research.alphas import REGISTRY

CAP = {
    "sessions": 1008, "quarters": 16, "filings": 16, "releases": 16, "years": 4, "months": 48,
    "statements": 31, "days": 1461, "weeks": 201, "reports": 96,
}  # fmt: skip
HL_MAX = 40  # sessions: an untruncated exponential kernel keeps < 1e-7 of its weight 4 years back

# dx grid parameters by name
PARAM_UNITS = {
    "w": "sessions", "W": "sessions", "S": "sessions", "K": "sessions", "L": "sessions",
    "h": "sessions", "H": "sessions",  # holding periods: the score reads the event h back
    "age": "sessions", "lag": "sessions", "l": "sessions", "window": "sessions",
    "long MA": "sessions", "beta window": "sessions", "norm window": "sessions",
    "q": "quarters", "years": "years", "last year": "years", "months": "months",
    "K months": "months", "hl": "half-life",
}  # fmt: skip
# parameters whose meaning depends on the idea: {(base, param): unit, or None and why not a
# look-back}
BY_IDEA: dict[tuple[str, str], str | tuple[None, str]] = {
    ("dx_skill_weighted_own", "L"): "quarters",
    ("dx_arb_net_position", "n"): "reports",
    ("dx_benchmark_intensity", "n"): "quarters",
    ("dx_breadth_change", "n"): "quarters",
    ("dx_flow_explained_return", "n"): "quarters",
    ("dx_inst_persistence_flip", "n"): "quarters",
    ("dx_short_term_inst_flow", "n"): "quarters",
    ("dx_ftd_constraint", "n"): "sessions",
    ("dx_short_utilisation", "n"): "sessions",
    ("dx_mp_exposure_premium", "n"): "statements",
    ("dx_jev_stale_fade", "n"): (None, "minimum number of articles on a session"),
    ("dx_best_ideas_conviction", "k"): (None, "top k tilts of a holder's book"),
    ("dx_div_paydate_drip", "k"): "sessions",
    ("dx_ea_overdue", "k"): "sessions",
    ("dx_hf_qend_mark", "k"): "sessions",
    ("dx_hidden_liabilities", "k"): (None, "percent of lease commitments counted"),
    ("dx_index_share_rebal", "k"): "sessions",
    ("dx_insider_silence_thru_ea", "k"): "sessions",
    ("dx_jev_mat_reversal", "k"): (None, "threshold in residual standard deviations"),
    ("dx_qend_window_dressing", "k"): "sessions",
    ("dx_reporting_opacity", "k"): "filings",
    ("dx_sbc_adjusted_quality", "k"): (None, "percent of stock compensation deducted"),
    ("dx_short_exdiv_cover", "k"): "sessions",
    ("dx_sp500_queue", "k"): "sessions",
    ("dx_tax_loss_owner_calendar", "k"): "sessions",
    ("dx_tom_cash_reversal", "k"): "sessions",
    ("dx_rev_material_mask", "m"): (None, "materiality threshold"),
    ("dx_rev_material_mask_fund", "m"): (None, "materiality threshold"),
    ("dx_rev_material_mask_newsgraph", "m"): (None, "materiality threshold"),
    ("dx_competition_centrality", "a"): "days",
    ("dx_ea_return_busy", "a"): (None, "interaction weight"),
    ("dx_debt_maturity_wall", "c"): (None, "interest-coverage threshold"),
    ("dx_ea_streak", "cap"): "releases",
    ("dx_comp_window_selling", "d"): "sessions",
    ("dx_org_capital", "d"): (None, "depreciation rate, percent a year"),
    ("dx_runway_offering_risk", "r"): (None, "cash-runway threshold in quarters (forward)"),
    ("dx_ea_winner_runup", "top"): (None, "top percent of names"),
    ("dx_goodwill_impairment_risk", "top"): (None, "top percent of names"),
}

# a text or name match that is not a look-back past the cap: {(base, match): why}
EXEMPT: dict[tuple[str, str], str] = {
    ("dx_fomc_constrained_lag", "2012 statements"):
        "a year (the 2-year yield from 2012 statements on), not a count",
    ("dx_release_window_catchup", "40 release"):
        "40 macro release sessions (FOMC, employment, CPI, PPI: about 4 a month, so about "
        "10 months), not earnings releases",
    ("dx_innov_efficiency", "5 years"):
        "R&D capital from 5 yearly TTM R&D values at t, t-252, ..., t-1,008: the oldest is "
        "read 1,008 sessions back, within the cap",
    ("r2_ps3_rev_open_to_open", "l1530"): "the last price at 15:30 (a time of day)",
}  # fmt: skip
# half-lives past HL_MAX on a kernel with a cut-off: {base: why}
TRUNCATED: dict[str, str] = {}
# real excesses fixed on another branch of the 2026-12-17 round (agent H3 owns these
# modules): {base: why}. Strict: the test fails once one is fixed.
PENDING: dict[str, str] = {
    "dx_buyback_intensity_infreq": "q=24 quarters: dx/fn_fund2.py (agent H3)",
    "dx_employee_exercise": "q=24 quarters: dx/fn_fund2.py (agent H3)",
    "dx_moat_persistence": "q=24 quarters: dx/fn_fund2.py (agent H3)",
    "dx_gov_distress_score": "half-life w/2 (63-252 sessions) without a cut-off (E.ewsum): "
    "dx/ev_events.py and dx/_ev_common.py (agent H3)",
}

DESC_PARAM = re.compile(r"\[([^=\]]+)=([^,\]]+), (rank|z)\]$")
_UNIT_WORD = {"session": "sessions", "quarter": "quarters", "year": "years", "month": "months",
              "day": "days", "week": "weeks", "release": "releases", "statement": "statements",
              "filing": "filings", "report": "reports"}  # fmt: skip
# "1,260 sessions", "20 fiscal quarters", "5-year" ...; and ranges "years 2-10"
DESC_WINDOW = re.compile(
    r"(\d[\d,]*)(?:\s*(?:-|to|and|or)\s*\d[\d,]*)?[- ](?:calendar |trading |fiscal |FOMC "
    r"(?:statement )?|realised |quarterly |prior |past |previous )?"
    r"(session|quarter|year|month|day|week|release|statement|filing|report)s?\b"
)
DESC_RANGE = re.compile(
    r"\b(session|quarter|year|month|release|statement|filing|report)s? (\d+)\s*(?:-|\.\.|to)"
    r"\s*(\d+)\b"
)
HALF_LIFE = re.compile(r"half-?life:? (?:is )?(?:at most |<= ?)?(\d+(?:\.\d+)?)", re.I)
HALF_LIFE_PARAM = re.compile(r"half-?life (\w+)(?:/(\d+))?\)", re.I)
NAME_TOKENS = [
    (re.compile(r"^(?:w|l|win|lb)(\d+)$"), "sessions"),
    (re.compile(r"^(\d+)d$"), "sessions"),
    (re.compile(r"^(\d+)m$"), "months"),
    (re.compile(r"^y(\d+)$"), "years"),
    (re.compile(r"^q(\d+)$"), "quarters"),
    (re.compile(r"^(?:hl|ewm)(\d+)$"), "half-life"),
]


def _num(s: str) -> float:
    return float(s.replace(",", ""))


def _param(a) -> tuple[str, float] | None:
    m = DESC_PARAM.search(a.description)
    if not m:
        return None
    try:
        return m.group(1), _num(m.group(2))
    except ValueError:
        return None


def _unit(base: str, param: str):
    if (base, param) in BY_IDEA:
        return BY_IDEA[(base, param)]
    return PARAM_UNITS.get(param)


def findings(name: str, a) -> list[tuple[str, str]]:
    """(match, problem) of one alpha: each look-back it states past the cap."""
    base = name.split("__")[0]
    out = []

    def check(match: str, v: float, unit: str):
        if unit == "half-life":
            if v > HL_MAX and base not in TRUNCATED:
                out.append((f"half-life {v:g} sessions", f"{match}: no cut-off past {HL_MAX}"))
        elif v > CAP[unit]:
            out.append((match, f"{v:g} {unit} > {CAP[unit]}"))

    pv = _param(a)
    if pv is not None:
        u = _unit(base, pv[0])
        if isinstance(u, str):
            check(f"{pv[0]}={pv[1]:g} {u}", pv[1], u)
    d = a.description
    for m in DESC_WINDOW.finditer(d):
        check(m.group(0), _num(m.group(1)), _UNIT_WORD[m.group(2)])
    for m in DESC_RANGE.finditer(d):
        check(m.group(0), _num(m.group(3)), _UNIT_WORD[m.group(1)])
    for m in HALF_LIFE.finditer(d):
        check(m.group(0), _num(m.group(1)), "half-life")
    for m in HALF_LIFE_PARAM.finditer(d):
        if pv is not None and m.group(1) == pv[0]:
            check(m.group(0), pv[1] / float(m.group(2) or 1), "half-life")
    for tok in re.split(r"_+", name):
        for rx, unit in NAME_TOKENS:
            t = rx.match(tok)
            if t:
                check(tok, float(t.group(1)), unit)
    return [(f, why) for f, why in out if (base, f) not in EXEMPT]


def _all() -> dict[tuple[str, str], str]:
    out: dict[tuple[str, str], str] = {}
    for name, a in REGISTRY.items():
        for f, why in findings(name, a):
            out.setdefault((name.split("__")[0], f), f"{name}: {why}")
    return out


def test_no_alpha_states_a_look_back_past_the_cap():
    found = _all()
    new = {k: v for k, v in found.items() if k[0] not in PENDING}
    assert not new, "look-backs past the 4-year cap (decision 12):\n" + "\n".join(
        f"  {k}: {v}" for k, v in sorted(new.items())
    )
    fixed = sorted(set(PENDING) - {b for b, _ in found})
    assert not fixed, f"fixed, remove from PENDING: {fixed}"


def test_every_dx_grid_parameter_is_classified():
    """A new grid parameter must be given a unit (or a reason it is not a look-back)."""
    missing = set()
    for name, a in REGISTRY.items():
        pv = _param(a)
        if pv is not None and _unit(name.split("__")[0], pv[0]) is None:
            missing.add((name.split("__")[0], pv[0]))
    assert not missing, f"classify these grid parameters in BY_IDEA or PARAM_UNITS: {missing}"
    assert sum(_param(a) is not None for a in REGISTRY.values()) > 1000


def test_the_exception_lists_are_live():
    """Every exemption still matches a registered alpha's text (no stale entries)."""
    for base, match in EXEMPT:
        names = [n for n in REGISTRY if n.split("__")[0] == base]
        assert names, base
        assert any(match in REGISTRY[n].description or match in n for n in names), (base, match)
    for base, _ in BY_IDEA:
        assert base in REGISTRY, base
    for base in (*TRUNCATED, *PENDING):
        assert base in REGISTRY, base


@pytest.mark.parametrize(
    ("name", "desc", "want"),
    [
        ("dx_demo__q24_rank", "Demo over q quarters [q=24, rank]", "q=24 quarters"),
        ("dx_demo__n64_rank", "Demo [n=64, rank]", None),  # n alone: needs BY_IDEA
        ("dx_mp_exposure_premium__n64_z", "Beta over the last n statements [n=64, z]",
         "n=64 statements"),
        ("dx_demo__L20_rank", "Demo [L=20, rank]", None),  # sessions: fits
        ("dx_skill_weighted_own__L20_z", "Skill [L=20, z]", "L=20 quarters"),
        ("dx_demo__w1260_rank", "Demo [window=1260, rank]", "window=1260 sessions"),
        ("r2_demo__w1260", "Demo", "w1260"),
        ("seasonality", "Mean return in years 2-10 ago", "years 2-10"),
        ("r2_demo", "Momentum over the last 1,260 sessions", "1,260 sessions"),
        ("r2_demo", "Exponentially decayed, half-life 63 sessions", "half-life 63 sessions"),
        ("r2_demo", "Exponentially decayed, half-life 21 sessions", None),
    ],
)  # fmt: skip
def test_the_scan_catches_values_past_the_cap(name, desc, want):
    from veyra.research.alphas.base import Alpha

    got = [f for f, _ in findings(name, Alpha(name, "D", "-", desc, lambda p, c: None))]
    assert (want in got) if want else not got, got
