from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import leadlag as L

def j4():
    v = []
    for ex in (6, "close"):
        v.append((f"j4_lag_1000_1130_x{ex}", L.etf_gap(L=3, z=0.0, k_lo=6, k_hi=23, z_etf=3.0, follow_max=0.5), E.Spec(exit=ex, hedge="own")))
    v.append(("j4_lag_allday_x6", L.etf_gap(L=3, z=0.0, k_lo=3, k_hi=70, z_etf=3.0, follow_max=0.5), E.Spec(exit=6, hedge="own")))
    v.append(("j4_lag_open_x6", L.etf_gap(L=3, z=0.0, k_lo=0, k_hi=2, z_etf=3.0, follow_max=0.5), E.Spec(exit=6, hedge="own")))
    v.append(("j4_gap_z4_x6", L.etf_gap(L=3, z=4.0, k_lo=3, k_hi=70), E.Spec(exit=6, hedge="own")))
    return v, {"note": "J4 ETF catch-up; z_etf 3 and follow 0.5 chosen from the diagnostic (1 threshold each)"}

BATCHES = {"j4": j4}

U4 = ("comp", "txt10", "tnic3", "corr")

def j11():
    v = [
        ("j11_u4_z3_close", L.earnings_peer(U4, at=0, z_lead=3.0), E.Spec(exit="close", hedge="own")),
        ("j11_u4_z3_later_close", L.earnings_peer(U4, at=0, z_lead=3.0, later_only=True), E.Spec(exit="close", hedge="own")),
        ("j11_u4_z3_later_nextclose", L.earnings_peer(U4, at=0, z_lead=3.0, later_only=True), E.Spec(exit="next_close", hedge="own")),
        ("j11_txt10_z2_close", L.earnings_peer("txt10", at=0, z_lead=2.0), E.Spec(exit="close", hedge="own")),
    ]
    return v, {"note": "J11 earnings peers at 09:35; graphs comp, txt10, tnic3, corr chosen from a 7-graph diagnostic; z 2/3 of 4 inspected"}

BATCHES["j11"] = j11

def prop():
    v = [
        ("shock_txt10_z3_x12", L.shock_peer("txt10"), E.Spec(exit=12, hedge="own")),
        ("ll_tnic3_w3_x12", L.leader_follower("tnic3", w=3), E.Spec(exit=12, hedge="own")),
    ]
    return v, {"note": "peer shock propagation and large->small; one variant each after a diagnostic over 5 graphs"}

BATCHES["prop"] = prop
