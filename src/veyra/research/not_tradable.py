"""Registered alphas that cannot be traded as they are scored. They stay in the library as
comparisons; strategies and the dashboard's selections leave them out. (A module of its own:
the caches of the alpha arrays are keyed on the code of ``alphas.base``.)"""

from __future__ import annotations

READS_FUTURE = frozenset({
    # the window comes from the date of the actual next release
    "r2_ea24_surp_carry_next_window__act",
    "r2_ea24_surp_carry_next_window__act_rx",
    # diagnoses: the releases are chosen by the day of the record's last edit, known only today
    "r2_ea1_surp_firmz__ed30",
    "r2_ea1_surp_firmz__edlate",
    "r2_ea2_surp_in_surprise__ed30",
    "r2_ea2_surp_in_surprise__edlate",
    "r2_ea2_surp_in_surprise__ez_ed30",
    "r2_ea2_surp_in_surprise__ez_edlate",
    "r2_ea2_surp_in_surprise__ez_o63vs_ed30",
    "r2_ea2_surp_in_surprise__ez_o63vs_edlate",
    "r2_ea2_surp_in_surprise__ez12_o63vs_pe",
    "r2_ea4_rev_surp_z__ed30",
    "r2_ea4_rev_surp_z__edlate",
    "r2_ea4_rev_surp_z__o63vs_ed30",
    "r2_ea4_rev_surp_z__o63vs_edlate",
    "r2_ea5_surp_rev_margin_split__ed30",
    "r2_ea5_surp_rev_margin_split__pct_o63vs_ed30",
    "r2_ea19_streak_break__ed30",
    "r2_ea19_streak_break__edlate",
    "r2_ea19_streak_break__fade21_ed30",
    "r2_ea19_streak_break__fade21_edlate",
})  # fmt: skip
# they use the close of day t, although the r2 alphas are decided at 15:30
USES_CLOSE = frozenset({
    "r2_in25_sell_abnormal_breadth__ctrl_dxclu",
    "r2_in25_sell_abnormal_breadth__ctrl_dxclu_ev",
})  # fmt: skip
# What ``real_leak`` finds and no repair removes without changing the idea: alpha or start of
# its variants' names -> why. They can be used; the reader of a result should know it.
NOT_POINT_IN_TIME = {
    "dx_sp500_event_path": "the day index funds trade a change was announced ahead, but our table "
    "reads it back from the volume of that day and the next: the long side can start one day "
    "early where the volume misleads",
}


# These names only, not every variant of theirs (the ``__ap`` ones use approvals alone)
_AL1 = "r2_al1_fda_decision_reaction_drift"
REJECTIONS_SEEN_LATER = frozenset(
    {_AL1, *(f"{_AL1}__{v}" for v in ("hold10", "d40", "crlclear", "nomap", "avol"))}
)


def not_point_in_time(name: str) -> str | None:
    """Why ``name`` knows something too early (``READS_FUTURE``, ``REJECTIONS_SEEN_LATER`` or
    ``NOT_POINT_IN_TIME``)."""
    if name in READS_FUTURE:
        return "reads the future on purpose (a diagnosis)"
    if name in REJECTIONS_SEEN_LATER:
        return ("the FDA published its rejection letters in 2025, and through 2023 only those of "
                "drugs it approved later: the choice of the letters knows the outcome")  # fmt: skip
    return next((why for k, why in NOT_POINT_IN_TIME.items()
                 if name == k or name.startswith(k + "__")), None)  # fmt: skip
