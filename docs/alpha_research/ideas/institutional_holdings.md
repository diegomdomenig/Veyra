# Alpha ideas: institutional holdings (OW)

*Ideation agent OW, 2026-12-16. Covers 13F holdings, Form ADV classification, 13D/13G and N-PORT. Written before any data was seen, with no knowledge from 2024 on. First pass: 144 ideas. Second pass: 94 theses and 16 conditioners survive; the 34 removed, merged or moved to the cross-source list are in a table at the end, with the 6 that became conditioners.*

## Counts of surviving theses

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 0 | 3 | 29 | 11 | 43 |
| Reversal and overreaction | 1 | 4 | 5 | 5 | 15 |
| Event-driven | 6 | 12 | 7 | 3 | 28 |
| Relative value and pairs | 1 | 1 | 1 | 0 | 3 |
| Risk premia and quality | 0 | 0 | 1 | 4 | 5 |
| **Total** | **8** | **20** | **43** | **23** | **94** |

Conditioners (16) are listed separately after the theses. Priorities: 7 A, 58 B, 29 C. The A theses are OW1, OW23, OW38, OW46, OW67, OW73 and OW80. The nine N-PORT theses (section G) are *short history*: testable from 2020 only.

**How this catalogue differs from the old library.** The old ownership ideas froze each quarter at one snapshot date (two sessions after the 45-day deadline) and mostly used one holder group (filers with at most 500 positions). Three things are new here and run through most theses:

1. **Row-level timing (`ROLL`).** Each report is used from its own `known` session, so early filers, late filers and amendments become events.
2. **Who the holder is.** Form ADV type, leverage (RAUM against 13F value), point-in-time skill measured on *trades*, horizon, habitat and filing habits.
3. **Joins inside the cluster.** 13F with 13D/G (activists' sub-5% positions, 13G news that 13F already showed), 13F with ADV, N-PORT fund cycles.

## Shared definitions

Every thesis refers to these. An implementer should build them once.

**S0. Row convention.** The score in row *t* is traded at the close of session *t*. It may use daily bars through *t*−1 and any filing whose `known` session is ≤ *t*. Nothing dated 2024 or later is used.

**S1. Holding rows.** Stack `holdings_13f` (2013-Q2 on) and `holdings_13f_text` (2004-Q1 to 2013-Q1); each `period` comes from the table with the most rows for it. Keep rows with `security_id` not null and `suspect` false.
- **Share rows `H`:** `put_call` null. Sum `shares` and `value` per (`accession`, `security_id`).
- **Option rows `HO`:** `put_call` in {PUT, CALL}; `value` is underlying notional. Never added to shares.

**S2. A filer's report for quarter *q* as of session *t*, `R(f, q, t)`.** The latest full report for period *q* (an original, or a RESTATEMENT amendment) with `known` ≤ *t*, plus the rows of NEW HOLDINGS amendments for *q* with `known` ≤ *t* that were filed on or after that full report. Positions are summed per security. Two clocks:
- **`SNAP`** (the old library's clock): quarter *q* is frozen at `S(q)`, the second session after the 45-day deadline, using `R(f, q, S(q))`. It applies in rows `S(q)` ≤ *t* < `S(q+1)`, at most 130 sessions.
- **`ROLL`:** in row *t*, each filer contributes its newest quarter with a full report known by *t*, if that quarter ended at most 200 calendar days before *t*; otherwise the filer is dropped. Stock-level aggregates therefore change on any session a report becomes known.
- **`k(f, q)`:** the `known` session of filer *f*'s first full report for *q*. A filer's *trade* for *q* is known at `k(f, q)` and needs a report for *q*−1 known by then.

**S3. Filer statistics**, per filer and quarter, from the report as known at `k(f, q)`:
- `AUM_f` = Σ value of share rows; `npos` = number of share positions; `w_fi` = `V_fi / AUM_f`; `HHI_f` = Σ `w_fi`².
- `TO_f` = min(Σ buys, Σ sells) / mean(`AUM_f(q)`, `AUM_f(q−1)`), buys and sells from S4. `TO4_f` = mean of the last 4 `TO_f` (at least 3).
- `age_f` = quarters since the filer's first report in either era. `AUMpct_f` = percentile of `AUM_f` among `ACT` filers that quarter.
- `delay_f(q)` = `filed` − `period` in calendar days, of the first full report.
- Active share proxy `AS_f` = ½ Σ_i |`w_fi` − `mc_i` / Σ_held `mc`| over the names *f* holds (distance from a cap-weighted version of its own book).
- Duration `DUR_f` = value-weighted mean, over current positions, of the number of consecutive quarters the position has been held (capped at 20).

**Filer groups** (each defined per quarter, point in time):
- `GIANT`: `npos` > 1,000 (index and quasi-index complexes). `ACT`: 10 ≤ `npos` ≤ 500. `CONC`: 10 ≤ `npos` ≤ 60.
- ADV type from `filer_class_13f` for that filing (the ADV known at the 13F's `known`), used only if `adv_age_days` ≤ 500: `HF` (`adviser_type` = hedge_fund; for ADVs known before 2011-11-05, private_fund), `MF` (mutual_fund), `PF` (private_fund after 2011-11-05), `OTH`, and `NOADV` (no match: banks, insurers, pension funds, broker-dealers and unmatched advisers).
- Horizon, among `ACT` filers each quarter: `TRANSIENT` = top tercile of `TO4`; `PATIENT` = bottom tercile; `DEDICATED` = `PATIENT` and top tercile of `HHI`.
- **Double counting.** Default: all rows as filed. Robustness option `SOLE`: only rows with `discretion` = SOLE. Breadth counts distinct `filer_cik`.

**S4. Trades.** For a filer with reports for consecutive quarters *q*−1 and *q*:
- `T_fi` = `V_fi(q)` − `V_fi(q−1)` · `P_i(q) / P_i(q−1)`, where `P` is the split-adjusted close at the quarter end (the dollar value of the change in split-adjusted shares; the total-return index may be used if no price-only index exists, as the old code did).
- `τ_fi` = `T_fi / MC_i(q)`: the fraction of the company bought (+) or sold (−). `τ⁺` = max(τ, 0), `τ⁻` = max(−τ, 0).
- `NEW`: `V_fi(q−1)` = 0 and `V_fi(q)` ≥ $1M. `EXIT`: `V_fi(q−1)` ≥ $1M and `V_fi(q)` = 0, and the security still had a bar at the quarter end (a merger or delisting is not an exit). The $1M floor avoids 13F's small-position exemption.
- A filer's first report, or a report after a gap, gives no trades.

**S5. Stock-level aggregates** for a filer group `G`:
- `MC_i(q)` = point-in-time market cap at the quarter end; `MC_i(t−1)` for daily scaling. `Own_fi` = `V_fi / MC_i(q)`.
- `IO_i[G]` = Σ_{f∈G} `Own_fi`, clipped to [0, 1.5]. `TotIO_i` = the same over all filers, unclipped.
- `NB_i[G]` = Σ_{f∈G} `τ_fi` (net buying as a fraction of the company). `N_i[G]` = number of filers in `G` holding *i*.
- `dv21`, `dv63` = mean daily dollar volume over the previous 21 / 63 sessions.

**S6. Returns.** `ar[t]` = `ret[t]` minus the equal-weighted mean return of universe members in the same `sic2` (at least 8 names; else all members). `AR(a, b)` = Σ `ar` over rows *a* … *b*. `σ63` = standard deviation of `ar` over the previous 63 sessions. `mom` = the 12-1 month return.

**S7. From values to a daily score.**
- `HOLD(x, s, H)`: the score is *x* in rows *s* … *s*+*H*−1. `DECAY(x, s, H)`: *x*·(1 − (*t*−*s*)/*H*) in the same rows. Overlapping events for one security are summed.
- `z(·)`: cross-sectional z-score over universe members with a value, winsorised at ±3. `rk(·)`: cross-sectional rank scaled to [−0.5, 0.5]. `resid(y | x1, x2, …)`: cross-sectional OLS residual that day.
- Carried signals (quarterly aggregates) are standardised with `z` each day; names without a value get 0. Sparse event signals (13D/G, liquidations) are **not** demeaned: the event value where live, 0 elsewhere.

**S8. Filer skill, point in time.**
- **Trade skill `SKT`.** For each past quarter *q*, the filer's trade portfolio is long its buys (weights `T⁺_fi / Σ T⁺`) and short its sells (weights `T⁻_fi / Σ T⁻`). Its return `RT_f(q)` = Σ_i (buy weight − sell weight) · `AR_i(S(q)+1, S(q+1))`: the sector-relative return over the quarter *after* the trades were public. `RT_f(q)` is known at the close of `S(q+1)` and usable from the next row. `SKT_f(t; L)` = (Σ of the last ≤ *L* known `RT_f`) / (*n* + 4), with *n* ≥ 6 quarters; default *L* = 12.
- **Book skill `SKB`** (the old measure): the same with the value-weighted `AR` of the whole reported book.
- `sk_f` = percentile of `SKT_f` among `ACT` filers with a value, in [0, 1]. Filers without a value have no `sk` and are left out of skill-weighted sums.

**S9. Stakes (13D/13G).** `ST` = rows of `stakes_filings` with `security_id` and `known` not null.
- A *stake* is a (`filer_cik`, `security_id`) pair (normalised `filer_name` where the CIK is null). Its *first filing* is its earliest row, if that row is not an amendment.
- `pct` = `percent`, else `percent_last`; 0 if `below5`. `Δpct` = change from the same stake's previous filing (first filing: `pct`).
- `NSUBJ_f(t)` = number of distinct securities on which the filer has filed with `known` in the 5 years to *t*. A **non-index holder** has `NSUBJ` ≤ 50.
- `ACTFLAG` = any of `flag_board`, `flag_strategic`, `flag_sale`, `flag_buyback`, `flag_management`, `flag_engagement`. `flag_deal` is kept apart (an agreed merger is not activism).
- **Point-in-time activists `A(t)`:** filers with at least 3 first filings on Schedule 13D carrying `ACTFLAG`, with `known` in the 5 years before *t*. This replaces `known_activist`, which is never used.
- A filing that maps to several share classes scores on each. A filing accepted before 15:30 is traded at that day's close (`known` already encodes this).

**S10. N-PORT.** A fund is a `series_id`. Per the code (`nport.py`), each public report is a fund's *fiscal-quarter-end* holdings, and the flows of the quarter's three months arrive with it; fiscal quarters are staggered, so reports fall in every month. A report is used from `known`; the latest amendment known by *t* replaces the original.
- `IDX` fund: at least 500 equity positions, or active share (as `AS` in S3, from `pct_nav`) below 0.25. `ACTF`: the others with at least 20 long positions.
- `Δsh_ji` = change in split-adjusted shares between a fund's consecutive reports (about 3 months apart).
- Fund flow by month from `nport_flows` (`flow_rate`), known when its report is known.

**S11. Holder pressure base (the old library's strongest family).** For holder group `G`, weights `g_f` and lookback *w*:

`HP_i[G, g, w](t)` = Σ_f `g_f`·`Own_fi`·(`S_f` − `W_fi`·`x_i`) / Σ_f `g_f`·`Own_fi`·(`D_f` − `W_fi`·`ok_i`)

where `x_j` = Σ log returns over *t*−*w* … *t*−1, `W_fj` = portfolio weight, `S_f` = Σ_j `W_fj`·`x_j`, `D_f` = Σ_j `W_fj` over names with data: each holder's leave-one-out book return, weighted by how much of *i* it owns. `ORTH(·, w)` = `resid(· | own w-session return, own 5-session return, sic2 w-session return)`. The old library tested `G` = `ACT` with four cuts (all holders, losing holders, fast and concentrated holders, liquid-in-book weights) and a VIX filter. Theses in section C use other holders, other clocks or other mechanisms.

---

## A. Following managers: whose trades to trust (slow)

#### OW1 · `ow_skill_trade_follow` — follow the trades of managers whose past trades worked
- **Thesis:** A manager's information shows in what it *changes*, not in the book it carries. Managers whose buys beat their sells after disclosure have kept doing so; their new trades are under-used because few people score managers on trades.
- **Origin:** adapted from Chen, Jegadeesh & Wermers (2000) and Grinblatt & Titman (1993) (from memory): trades are more informative than holdings; the point-in-time, after-disclosure skill score is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `τ_fi` (S4), known at `k(f, q)`; `sk_f` (S8), known one row after `S(q+1)`.
- **Construction:** `ROLL`. In row *t*, for each `ACT` filer with a trade quarter known in the last 100 sessions and an `sk_f`: `X_i(t)` = Σ_f (`sk_f` − 0.5) · `τ_fi`. Score = `z(X)`; names nobody skilled traded get 0.
- **Variants:** (a) *L* = 8 / 12 / 20 quarters of track record; (b) `SNAP` instead of `ROLL`; (c) only filers with `sk_f` ≥ 0.8, Σ `τ_fi`; (d) scale by `dv63`·63 instead of `MC`. Expect (a) with *L* = 12 and `ROLL` strongest.
- **Predictions:** positive. Stronger in ranks 1,001-2,000, for `CONC` filers and for stocks with few holders. Doubt it if the sign differs between *L* = 8 and *L* = 20, or if all the return falls in the first five sessions after disclosure (then it is copycat pressure, see OW57).
- **Closest known factor / old idea:** old `dx_skill_weighted_own` (holdings level weighted by book skill, 0.81). This uses trades and trade skill, and each filer's own disclosure date.
- **Priority:** A. The brief's first question, with a cleaner skill measure than the old test.

#### OW2 · `ow_skill_new_entries` — brand-new positions of proven managers
- **Thesis:** Opening a position takes more conviction than adding to one, and a new name in a proven manager's book is the most informative single trade it makes.
- **Origin:** adapted from Chen, Jegadeesh & Wermers (2000) (from memory); skill filter and weight-based sizing new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `NEW` flags and `w_fi`, known at `k(f, q)`; `sk_f`.
- **Construction:** event at `k(f, q)` for each `NEW` position of an `ACT` filer with `sk_f` ≥ 0.7 and `w_fi` ≥ 0.5%: value `sk_f` · min(`w_fi`, 5%) / 5%. `HOLD(·, k, 63)`, summed over filers.
- **Variants:** hold 42 / 63 / 126; weight floor 0.5% / 1% / 2%; only first-ever entries (not held in the previous 12 quarters); `τ_fi` instead of `w_fi` as size. Expect hold 63 with the 1% floor strongest.
- **Predictions:** positive, larger per event than OW1. Stronger for `CONC` filers. Doubt it if entries by filers with `sk_f` ≤ 0.3 do as well.
- **Closest known factor / old idea:** old `dx_filing_day_copycat` (new positions × AUM percentile, 3-12 sessions). This is a quarter-long hold filtered by skill, not size.
- **Priority:** B. Fewer events than OW1, same story.

#### OW3 · `ow_skill_exits` — full exits by proven managers
- **Thesis:** A proven manager who sells out entirely has stopped believing; the remaining holders are slower to see why.
- **Origin:** new (the sell side of OW2).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `EXIT` flags and `w_fi(q−1)`, known at `k(f, q)`; `sk_f`.
- **Construction:** event at `k(f, q)` for each `EXIT` by an `ACT` filer with `sk_f` ≥ 0.7 and `w_fi(q−1)` ≥ 1%: value −`sk_f` · min(`w_fi(q−1)`, 5%) / 5%. `HOLD(·, k, 63)`.
- **Variants:** hold 42 / 63 / 126; include cuts of at least 75%; split by the stock's `AR` over the exit quarter (exits after a fall against exits after a rise). Expect exits after a fall strongest.
- **Predictions:** negative, weaker than OW2 (sales also happen for targets reached and cash needs). Doubt it if exits after a strong run-up are followed by out-performance and dominate the sample.
- **Closest known factor / old idea:** none in the old library (all follow-the-holder tests were net or long only).
- **Priority:** B.

#### OW4 · `ow_skilled_top_positions` — the biggest bets of proven, concentrated managers
- **Thesis:** A manager's largest active bets are where its information is best. The old test over all managers was weak; the claim should hold only where there is skill and real concentration.
- **Origin:** adapted from Cohen, Polk & Silli, "Best ideas" (from memory); restriction to skilled concentrated filers and a tenure condition are new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `w_fi`, `MC`, `SKB`/`sk_f`, all as of `S(q)`.
- **Construction:** `SNAP`. For each `CONC` filer with `sk_f` ≥ 0.6: tilt `w_fi` − `mc_i`/Σ_held `mc`; its top 5 tilts are its best ideas. `X_i` = Σ_f `sk_f` · 1{*i* in top 5 of *f*}. Score = `z(X)`, 0 where no filer.
- **Variants:** top 3 / 5 / 10; skill by `SKB` instead of `SKT`; require the position to have been held at least 4 quarters; require it to have been increased in the last 2 quarters. Expect top 5 with recent increase strongest.
- **Predictions:** positive. Stronger outside the top 500 names. Doubt it if the same score over filers with `sk_f` < 0.4 is as good.
- **Closest known factor / old idea:** old `dx_best_ideas_conviction` (all active filers, volatility-scaled tilt, 0.28). Adds the skill and concentration filters.
- **Priority:** B. A known weak result with a specific reason to expect better.

#### OW5 · `ow_sector_specialist` — holdings of managers inside their specialist sector
- **Thesis:** Managers who concentrate in an industry know it better; their picks inside that industry carry more information than a generalist's.
- **Origin:** adapted from Kacperczyk, Sialm & Zheng (2005), "On the industry concentration of actively managed equity mutual funds" (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `w_fi`, `sic2`, trades; as of `S(q)`.
- **Construction:** filer *f* is a specialist in `sic2` group *s* if its weight in *s* was at least 15% and at least 3 times *s*'s share of total `ACT` holdings, in 6 of the last 8 quarters. `X_i` = `IO_i`[specialists of sic2(*i*)] / (`IO_i[ACT]` + 0.01). Score = `z(X)` within `sic2`.
- **Variants:** (a) level share as above; (b) `NB_i`[specialists] − `NB_i`[non-specialist `ACT`], each `z`; (c) sector-specific skill: `SKT` computed only on the filer's trades in *s* (at least 8 quarters with 3 or more trades), then OW1's formula; (d) thresholds 10% / 15% / 25%. Expect (b) strongest.
- **Predictions:** positive. Stronger in specialist-heavy sectors (biotech, banks, energy, software). Doubt it if generalists' trades in the same stocks predict equally.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B.

#### OW6 · `ow_contrarian_manager_trades` — trades of managers who habitually trade against the herd
- **Thesis:** Managers who often trade against the crowd have their own information; funds that follow the herd don't. The contrarians' trades predict returns whether or not a given trade is against the herd.
- **Origin:** Wei, Wermers & Yao (2015), "Uncommon value" (checked); adapted to 13F filers and to our timing.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `τ_fi`; herd direction from the previous quarter's counts (OW27), all as of `S(q)`.
- **Construction:** herd sign `h_i(q−1)` = sign of OW27's signed herding measure. Contrarian index `CI_f(q)` = −Σ_i |`T_fi`|·sign(`T_fi`)·`h_i(q−1)` / Σ_i |`T_fi`|; average over the last 8 quarters (at least 4); `ci_f` = percentile among `ACT`. `X_i` = Σ_f (`ci_f` − 0.5)·`τ_fi(q)`. Score = `z(X)`.
- **Variants:** averaging 4 / 8 / 12 quarters; top-decile contrarians only; holdings level (Σ `ci_f`·`Own_fi` / `IO[ACT]`) instead of trades. Expect the 8-quarter trade version strongest.
- **Predictions:** positive. Doubt it if `ci_f` is just low turnover or value style: check that the score survives residualising on `mom` and size.
- **Closest known factor / old idea:** value and reversal in spirit; none in the old library.
- **Priority:** B.

#### OW7 · `ow_distinct_book` — managers whose books look like nobody else's
- **Thesis:** A manager whose holdings overlap little with peers is not sharing a crowded source of ideas; its positions are less arbitraged.
- **Origin:** adapted from Sun, Wang & Zheng (2012), "The road less traveled" (from memory; they used return distinctiveness, this uses holdings).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** weight vectors of `ACT` filers as of `S(q)`.
- **Construction:** `U_f` = 1 − mean cosine similarity between *f*'s weight vector and those of its 20 most similar `ACT` filers; average over 4 quarters; `u_f` = percentile. `X_i` = Σ_f `u_f`·`Own_fi` / Σ_f `Own_fi` over `ACT`. Score = `z(X)`.
- **Variants:** 10 / 20 / 50 nearest filers; change in `X` over 2 quarters; only `CONC` filers. Expect the change version strongest.
- **Predictions:** positive, small. Doubt it if it loads only on small size.
- **Closest known factor / old idea:** size; old `dx_skill_weighted_own` in form.
- **Priority:** C. Indirect link from distinctiveness to stock returns.

#### OW8 · `ow_patient_active_own` — ownership by patient, high-active-share managers
- **Thesis:** Few investors can hold a slow idea for years. Stocks chosen by managers who are both far from the index and slow to trade earn a premium for patience.
- **Origin:** Cremers & Pareek (2016), "Patient capital outperformance" (checked).
- **Type · horizon:** risk premia · 3-12 months
- **Inputs:** `DUR_f`, `AS_f` (S3), `Own_fi`; as of `S(q)`.
- **Construction:** `PA` filers = top tercile of `DUR` and top tercile of `AS` among `ACT`. `X_i` = `IO_i[PA]` / (`IO_i[ACT]` + 0.01). Score = `z(X)`.
- **Variants:** (a) the share as above; (b) level `IO_i[PA]`; (c) Σ of `NB_i[PA]` over 4 quarters; (d) `HF` filers only (the paper's strongest group). Expect (c) strongest for timing, (a) for capacity.
- **Predictions:** positive. Stronger among `HF`. Doubt it if it disappears after the standard neutralisation (it may be quality and low volatility).
- **Closest known factor / old idea:** quality, low volatility; none in the old library.
- **Priority:** B.

#### OW9 · `ow_small_young_buys` — buying by young and small managers
- **Thesis:** New managers are small, motivated and unconstrained by capacity, so each trade moves their result; their buys carry more information per dollar.
- **Origin:** adapted from Aggarwal & Jorion (2010), "The performance of emerging hedge funds and managers" (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `age_f`, `AUM_f`, `τ_fi`; at `k(f, q)`.
- **Construction:** `Y` filers = `ACT`, `age_f` ≤ 12 quarters, `AUM_f` below the `ACT` median. `X_i` = Σ_{f∈Y} `τ⁺_fi`·`MC_i` / (`dv63_i`·63) (buying against a quarter's volume). Score = `z(X)`, `HOLD` from `k` for 63 sessions (`ROLL`).
- **Variants:** age ≤ 8 / 12 / 20 quarters; net `τ` instead of buys; `HF` type only. Expect age ≤ 12 strongest.
- **Predictions:** positive, in ranks 1,001-2,000 mostly. Doubt it if older small managers do as well (then it is size of manager, not youth).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### OW10 · `ow_adds_into_weakness` — a committed holder adds after the stock fell
- **Thesis:** A manager who already owns a meaningful position and buys more after a sharp fall is acting on a view, against its own loss. Such adds mark over-reaction.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `τ_fi`, `w_fi(q−1)`, the stock's quarter `AR`; at `k(f, q)`.
- **Construction:** `F_i(q)` = `AR_i` over the quarter (quarter end to quarter end). For `ACT` filers with `w_fi(q−1)` ≥ 1%: `X_i` = Σ_f `τ_fi` · 1{`F_i(q)` ≤ −10%}. Score = `resid(z(X) | F_i(q))` on names with `F_i(q)` ≤ −10%, 0 elsewhere; held to the next quarter's value.
- **Variants:** fall threshold −10% / −20%; buys only against signed `τ` (cutting a loser as the negative leg); skill-weighted by `sk_f`. Expect signed `τ` at −10% strongest.
- **Predictions:** positive. The residual step matters: doubt it if nothing is left after removing the plain quarter reversal.
- **Closest known factor / old idea:** short-term and quarterly reversal; old `dx_flow_explained_return`.
- **Priority:** B.

#### OW11 · `ow_accumulation_streak` — the same manager buying quarter after quarter
- **Thesis:** Large informed positions are built over several quarters to limit impact. A holder in its third straight quarter of buying has probably not finished.
- **Origin:** new at the filer level (related to Sias 2004 on persistence of institutional demand, from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** share changes per filer and stock over the last 6 quarters; as of `k(f, q)`.
- **Construction:** `streak_fi` = number of consecutive quarters, ending at *q*, in which split-adjusted shares rose at least 5% (negative count for falls of at least 5%), capped at ±6. `X_i` = Σ_{f∈ACT} `Own_fi` · (1{`streak` ≥ 3} − 1{`streak` ≤ −3}) / (`IO_i[ACT]` + 0.01). Score = `z(X)`.
- **Variants:** streak ≥ 2 / 3 / 4; `CONC` filers only; buys only. Expect ≥ 3 with `CONC` strongest.
- **Predictions:** positive at 1-3 months. Doubt it if negative, which would say the Dasgupta-Prat-Verardo reversal (OW28) dominates even at the filer level.
- **Closest known factor / old idea:** old `dx_inst_persistence_flip` (aggregate ownership share, with it for a quarter, against it for a year). This is per filer and ownership-weighted.
- **Priority:** B.

#### OW12 · `ow_repeat_buy_experience` — re-entering a stock the manager won with before
- **Thesis:** Managers learn specific companies. Coming back to a name they made money on signals a view grounded in experience; coming back to a past loser signals stubbornness.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** full position history per filer and stock (both eras); at `k(f, q)`.
- **Construction:** a *round trip* = entry quarter to `EXIT` quarter; its result `RR_fi` = `AR_i` from the entry quarter end to the exit quarter end. Event: `NEW` by an `ACT` filer after an absence of at least 2 quarters, with a previous round trip in the stock lasting at least 2 quarters. Value sign(`RR_fi`)·min(`w_fi`, 5%)/5%. `HOLD(·, k, 126)`.
- **Variants:** hold 63 / 126; winners only; require |`RR`| ≥ 10%. Expect winners only strongest.
- **Predictions:** positive for past winners, zero or negative for past losers. Doubt it if both legs are positive (then it is just OW2).
- **Closest known factor / old idea:** none.
- **Priority:** C. Few events per quarter.

#### OW13 · `ow_unusual_trade_size` — a trade that is large by the manager's own standard
- **Thesis:** Each manager has a habitual trade size. A trade far above it shows unusual conviction (or unusual information) and should predict more than its dollar size suggests.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** |`T_fi`| / `AUM_f` for the filer's trades of the previous 8 quarters; at `k(f, q)`.
- **Construction:** `u_fi` = percentile of |`T_fi`|/`AUM_f` within the filer's own trades of the previous 8 quarters (at least 40 trades). `X_i` = Σ_{f∈ACT} sign(`T_fi`) · 1{`u_fi` ≥ 0.95} · |`τ_fi`|. Score = `z(X)`, `HOLD` 63 from `k`.
- **Variants:** threshold 0.90 / 0.95 / 0.99; buys only; includes *large at first sight* (`NEW` with `Own_fi` ≥ 1%, which suggests accumulation hidden in earlier quarters). Expect 0.95, buys only, strongest.
- **Predictions:** positive. Stronger for `PATIENT` filers, whose large trades are rare. Doubt it if the equal-count version with ordinary trades does as well.
- **Closest known factor / old idea:** old `dx_filing_day_copycat` in part.
- **Priority:** B.

#### OW14 · `ow_purge_survivors` — what a manager keeps when it cuts its book
- **Thesis:** When a manager sharply reduces its number of positions without losing assets, the names it keeps and enlarges are its highest-conviction ones.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `npos`, `AUM_f`, implied flow `FL_f` (OW23), `w_fi`; at `k(f, q)`.
- **Construction:** purge quarter: `npos` falls at least 30% and `FL_f` ≥ −15%. For survivors with `w_fi(q)` − `w_fi(q−1)` > 0: value Δ`w_fi` (capped at 5 points)/5. `HOLD(·, k, 63)`, summed over filers.
- **Variants:** `npos` fall 20% / 30% / 50%; add the purged names with positive sign (the selling is over); `CONC` after the purge only. Expect the 30% survivors-only version strongest.
- **Predictions:** positive for survivors. Doubt it if purged names do better than survivors.
- **Closest known factor / old idea:** best ideas (OW4).
- **Priority:** C.

#### OW15 · `ow_leader_manager_trades` — managers whose trades the others copy a quarter later
- **Thesis:** Some managers are followed: what they buy this quarter, the aggregate buys next quarter. Their latest trades predict future institutional demand and the price pressure that comes with it.
- **Origin:** new (related to the herding and fund-network literature).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `τ_fi` histories; `NB_i[ACT]`; as of `S(q)`.
- **Construction:** for each `ACT` filer and past quarter *p*: `ρ_f(p)` = rank correlation, over the names *f* traded in *p*, between `τ_fi(p)` and `NB_i[ACT without f](p+1)`. `LD_f` = Σ of the last ≤ 8 `ρ_f` / (*n* + 3), *n* ≥ 5; `ld_f` = percentile. (`ρ_f(p)` is known at `S(p+1)`.) `X_i` = Σ_f (`ld_f` − 0.5)·`τ_fi(q)`. Score = `z(X)`.
- **Variants:** 8 / 12 quarters; top-decile leaders only; partial out `mom` from `NB` before correlating (leaders are not just trend followers). Expect the `mom`-adjusted version strongest.
- **Predictions:** positive, with returns concentrated in the following quarter. Doubt it if `ld_f` is not persistent (split-half check on the filer scores themselves, not on returns).
- **Closest known factor / old idea:** momentum (institutions chase returns); none in the old library.
- **Priority:** B.

#### OW16 · `ow_predicted_demand` — natural buyers who do not yet own the stock
- **Thesis:** Managers who hold a stock's closest "co-held" neighbours but not the stock itself are its likeliest next buyers. Stocks with many such managers have latent demand ahead.
- **Origin:** new (a recommender-system reading of holdings data).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** holdings matrix of `ACT` filers as of `S(q)`.
- **Construction:** `B_fi` = 1 if `w_fi` ≥ 0.25%. Stock-stock similarity `s_ij` = cosine of columns *i* and *j* of `B`; keep each stock's 50 nearest neighbours. Propensity `p_fi` = Σ_j `s_ij`·`B_fj` / Σ_j `s_ij`. Gap `G_i` = Σ_f `AUM_f`·`p_fi`·(1 − `B_fi`) / `MC_i`. Score = `resid(z(log G) | log MC, IO[ACT])`.
- **Variants:** 20 / 50 / 100 neighbours; count-weighted instead of `AUM`-weighted; only filers with `TO4` above the median (they act on gaps sooner). Expect 50 neighbours, high-turnover filers, strongest.
- **Predictions:** positive, and it should predict next quarter's `NB_i[ACT]` (a check on the mechanism that uses no returns). Doubt it if the gap marks stocks that natural buyers have deliberately avoided for years: test the 4-quarter change in `G` as well.
- **Closest known factor / old idea:** none.
- **Priority:** B. A frontier idea; cheap to build from the same matrix as OW7.

#### OW17 · `ow_latent_demand_change` — demand changes that characteristics do not explain
- **Thesis:** Much of the change in a manager's weights is mechanical (price drift, size, momentum tilts). The part of its demand not explained by characteristics is the active decision, and the aggregate of these shifts moves prices slowly.
- **Origin:** adapted from Koijen & Yogo (2019), "A demand system approach to asset pricing" (from memory): their latent demand, used as a signal.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `w_fi`, `MC`, `mom`, `σ63`, 252-session beta; as of `S(q)`.
- **Construction:** for each `ACT` filer with `npos` ≥ 30, each quarter, OLS across its holdings of log `w_fi` on log `MC_i`, `mom_i`, `σ63_i`, beta. Residual `ε_fi`. For positions held in both quarters, Δ`ε_fi` = `ε_fi(q)` − `ε_fi(q−1)`. `X_i` = Σ_f `Own_fi`·Δ`ε_fi` / Σ_f `Own_fi`. Score = `z(X)`.
- **Variants:** with and without `sic2` fixed effects in the regression; winsorise Δ`ε` at ±1; `HF` and `MF` separately. Expect the `sic2` version strongest.
- **Predictions:** positive. Doubt it if it is indistinguishable from `NB_i[ACT]` (correlation above 0.8).
- **Closest known factor / old idea:** old `dx_flow_explained_return` (the stock-level split of returns by flow); this splits demand at the filer level.
- **Priority:** B.

#### OW18 · `ow_hidden_gems` — few holders, but skilled and committed ones
- **Thesis:** A stock that most institutions ignore but that two or more proven managers hold in size is both neglected and vetted.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `N_i[ACT]`, `sk_f`, `w_fi`; as of `S(q)`.
- **Construction:** `b_i` = percentile of `N_i[ACT]` within the stock's market-cap decile. `c_i` = number of `ACT` filers with `sk_f` ≥ 0.8 and `w_fi` ≥ 1%. Score = min(`c_i`, 4)·(1 − `b_i`) for `c_i` ≥ 2, else 0; then `z` over non-zero names.
- **Variants:** `c_i` ≥ 1 / 2 / 3; skill floor 0.7 / 0.8 / 0.9; `SKB` instead of `SKT`. Expect `c_i` ≥ 2 at 0.8 strongest.
- **Predictions:** positive, almost entirely in ranks 1,001-2,000. Doubt it if low breadth alone (without the skill condition) does as well.
- **Closest known factor / old idea:** neglected-stock effect; old `dx_skill_weighted_own`.
- **Priority:** B.

#### OW19 · `ow_smart_dumb_transfer` — shares moving from unskilled to skilled hands
- **Thesis:** When proven managers buy what unproven ones sell, the stock is passing to better-informed holders. The size of that transfer matters more than net institutional demand.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `τ_fi`, `sk_f`; `ROLL` or `SNAP`.
- **Construction:** `X_i` = `z(NB_i[sk ≥ 0.67])` − `z(NB_i[sk ≤ 0.33])`. Score = `z(X)`.
- **Variants:** (a) as above; (b) only when the two legs have opposite signs; (c) the 2-quarter change in the holdings-weighted mean `sk_f` of the holder base (the old skill-weighted ownership, in changes); (d) terciles against quintiles. Expect (b) strongest.
- **Predictions:** positive. Doubt it if the unskilled leg alone carries the result with a positive sign.
- **Closest known factor / old idea:** old `dx_skill_weighted_own` (level).
- **Priority:** B.

#### OW20 · `ow_hf_vs_mf` — hedge funds buying what mutual funds sell
- **Thesis:** Mutual-fund trades are largely driven by investor flows; hedge-fund trades are discretionary. When the two disagree, the hedge funds are providing liquidity to forced or uninformed trades and are paid for it.
- **Origin:** new with ADV types (related to Griffin & Xu 2009 and Ben-David, Franzoni & Moussawi 2012, from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `τ_fi` by ADV type (S3); usable for quarters from 2011-Q4.
- **Construction:** `X_i` = `z(NB_i[HF])` − `z(NB_i[MF])`, non-`GIANT` filers only. Score = `z(X)`.
- **Variants:** only when signs are opposite; `HF` leg alone; `ROLL` against `SNAP`; scale by `dv63`·63. Expect opposite-sign `ROLL` strongest.
- **Predictions:** positive. Stronger in quarters when mutual-fund filers' implied flows (OW23) are extreme. Doubt it if the `MF` leg alone is positive.
- **Closest known factor / old idea:** old `dx_short_term_inst_flow` (0.26) grouped by turnover, not by type.
- **Priority:** B.

#### OW21 · `ow_adviser_vs_bank` — independent advisers against banks, insurers and pensions
- **Thesis:** Registered advisers compete on performance; bank trust departments, insurers and pension plans trade for liability and client reasons. Demand from the first group is informed, from the second it is noise or even contrarian.
- **Origin:** adapted from Bennett, Sias & Starks (2003) and Yan & Zhang (2009) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `τ_fi`; ADV match (non-null type against `NOADV`), non-`GIANT`.
- **Construction:** `X_i` = `z(Σ over the last 2 quarters of NB_i[ADV-matched])` − `z(same for NOADV)`. Score = `z(X)`.
- **Variants:** 1 / 2 / 4 quarters; `NOADV` leg alone with negative sign. Expect 2 quarters strongest.
- **Predictions:** positive. Doubt it if the match rate (about 60%) simply sorts large from small filers: repeat within `AUM` terciles.
- **Closest known factor / old idea:** none.
- **Priority:** C. `NOADV` mixes true non-advisers with unmatched advisers.

#### OW22 · `ow_cross_type_agreement` — every kind of institution on the same side
- **Thesis:** Hedge funds, mutual funds, other advisers and non-advisers rarely trade the same way for the same reason. When all do, the news is broad and strong, and retail holders on the other side are slow.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `NB_i` for `HF`, `MF`, `OTH`+`PF`, `NOADV` (non-`GIANT`); `SNAP`.
- **Construction:** `a_i` = (number of groups with `NB` > +0.05% of the company) − (number with `NB` < −0.05%), in [−4, 4]. Score = `a_i`, then `z`.
- **Variants:** threshold 0.02% / 0.05% / 0.10%; require |`a_i`| = 4; weight groups equally against by `IO`. Expect |`a_i`| ≥ 3 strongest.
- **Predictions:** positive. Doubt it if it adds nothing to total `NB_i` (compare with `z(NB_i[all non-GIANT])`).
- **Closest known factor / old idea:** old `dx_inst_persistence_flip` (first leg).
- **Priority:** C.

## B. The crowd, flows and the shape of the holder base (slow)

#### OW23 · `ow_forced_vs_chosen_selling` — selling by managers who had to, against selling by managers who chose to
- **Thesis:** A manager facing redemptions sells across its whole book; the price pressure is uninformed and should reverse. A manager with stable assets who sells one name out of many has a reason, and the stock should keep falling. The same quarter's selling splits into the two.
- **Origin:** adapted from Coval & Stafford (2007), "Asset fire sales (and purchases) in equity markets" (from memory), with flows implied from 13F; the split is the brief's question.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `AUM_f`, holdings and trades for *q*−1 and *q*; quarter returns; all as of `S(q)` (or `k(f, q)` in `ROLL`).
- **Construction:** implied flow `FL_f(q)` = [`AUM_f(q)` − `AUM_f(q−1)`·(1 + `RH_f`)] / `AUM_f(q−1)`, where `RH_f` = total return over the quarter of the *q*−1 holdings at *q*−1 weights; winsorise at ±0.6. `sellfrac_f` = share of *q*−1 positions with `τ_fi` < 0.
  - *Forced* filer: `FL_f` ≤ −15% and `sellfrac_f` ≥ 0.6. `FS_i` = Σ_forced `τ⁻_fi`.
  - *Chosen* sale: filer with `FL_f` ≥ −5% and `sellfrac_f` ≤ 0.4. `CS_i` = Σ `τ⁻_fi`.
  - Score = `z(FS_i)` − `z(CS_i)` over `ACT` filers.
- **Variants:** (a) as above; (b) `HF` filers only; (c) `FS` alone, only where the stock's quarter `AR` < 0 (pressure visible in the price); (d) thresholds −10% / −15% / −25%; (e) scale by `MC/(dv63·63)`. Expect (c) and (a) strongest.
- **Predictions:** positive (forced: rebound; chosen: continued fall). Stronger for illiquid names and when several forced filers hit the same stock. Doubt it if forced-sold names keep falling for a further quarter: then redemptions persist and the sign of the `FS` leg should flip at this horizon (see OW25).
- **Closest known factor / old idea:** old `dx_flow_explained_return` (0.72, stock-level regression) and `dx_hf_crowding_unwind`. This identifies forced sellers filer by filer.
- **Priority:** A. Directly answers the brief; both legs have clear, opposite predictions.

#### OW24 · `ow_flow_fit_13f` — long-run reversal of flow-induced trading, from 13F
- **Thesis:** Stocks pushed up by years of inflows to the managers that hold them are overpriced, and the pressure unwinds slowly. 13F implied flows give this measure for every manager type, back to 2004.
- **Origin:** Lou (2012), "A flow-based explanation for return predictability" (checked), and Frazzini & Lamont (2008), "Dumb money" (from memory); applied to 13F implied flows instead of mutual-fund flows.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `FL_f(q)` (OW23), shares held at *q*−1; as of `S(q)`.
- **Construction:** `FIT_i(q)` = Σ_f `sh_fi(q−1)`·`FL*_f(q)` / Σ_f `sh_fi(q−1)` over `ACT` filers, where `FL*` = `FL` for outflows and 0.62·`FL` for inflows (Lou's partial scaling). `X_i` = Σ of `FIT_i` over the last *n* quarters. Score = −`z(X)`.
- **Variants:** *n* = 4 / 8 / 12 (12 is the dumb-money horizon); `MF` filers only (the cleanest flows); without partial scaling. Expect *n* = 8, `MF` only, strongest.
- **Predictions:** negative relation (score positive for low cumulative `FIT`). Stronger for growth names and in ranks 1,001-2,000. Doubt it if the last quarter's `FIT` alone, with a positive sign, explains everything.
- **Closest known factor / old idea:** long-term reversal, value; old `dx_inst_persistence_flip` (second leg).
- **Priority:** B. Strong literature, slow signal; implied flows are noisy for hedge funds.

#### OW25 · `ow_expected_flow` — flows that the holders' performance makes predictable
- **Thesis:** Investors chase a manager's past year. Managers at the top of the performance league will receive money and buy more of what they hold; those at the bottom will sell. The expected part of this trading is not fully priced.
- **Origin:** Lou (2012), expected flow-induced trading (checked); the daily, holdings-based performance rank is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** latest known holdings (`ROLL`); daily returns through *t*−1.
- **Construction:** for each `ACT` filer, book return `BR_f(t)` = Σ_j `W_fj` · (return of *j* over *t*−252 … *t*−1). For stock *i*, use the leave-one-out version without *i*. `e_f` = percentile of `BR_f` among `ACT` filers. `X_i(t)` = Σ_f `Own_fi`·(`e_f` − 0.5) / Σ_f `Own_fi`. Score = `resid(z(X) | own 252-session return, sic2 252-session return)`.
- **Variants:** (a) lookback 126 / 252; (b) `MF` filers only; (c) only the top and bottom quintile of `e_f` (flows are convex in performance); (d) lookback 63 with `MF` only (monthly statements and ratings); (e) weight `Own_fi` by `MC/(dv63·63)`. Expect (b) with 252 strongest.
- **Predictions:** positive. Stronger for stocks that are a large share of their holders' trading capacity. Doubt it if nothing survives the residual on own momentum, since winners' holders are winners.
- **Closest known factor / old idea:** momentum (Lou's point is that this explains part of it); old `dx_own_press_*` used 10-42 session book returns in absolute terms. Here the horizon is the one flows respond to, and performance is ranked across managers.
- **Priority:** B.

#### OW26 · `ow_liquidating_filer_rebound` — stocks a closing manager had to dump
- **Thesis:** A manager that closes or collapses sells everything, whatever the price. The damage is done inside a quarter nobody saw; once the 13F shows it, the selling is over and the stock is cheap for no reason of its own.
- **Origin:** new (the limit case of Coval & Stafford 2007).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `AUM_f`, `FL_f`, `Own_fi(q−1)`, quarter `AR`; at `k(f, q)`, or at `S(q)` for filers that stop reporting.
- **Construction:** a filer liquidates in *q* if it was `ACT` with `AUM_f(q−1)` ≥ $200M and either (i) `FL_f(q)` ≤ −50% and `AUM_f(q)` ≤ 0.4·`AUM_f(q−1)`, or (ii) it files no report for *q* by `S(q)` after at least 8 consecutive quarters. For its *q*−1 positions with `Own_fi` ≥ 0.5% or position ≥ 5·`dv63`: value `Own_fi(q−1)` · 1{`AR_i` over quarter *q* < 0}. `HOLD(·, s, 63)`, *s* = `k(f, q)` in case (i), `S(q)` in case (ii).
- **Variants:** case (i) only; without the negative-return condition; hold 42 / 63 / 126; size floor 0.25% / 0.5% / 1%. Expect case (i) with the condition strongest.
- **Predictions:** positive. Stronger the larger the position against volume. Doubt it if case (ii) is dominated by filers that merely fell below the $100M threshold.
- **Closest known factor / old idea:** quarterly reversal; old `dx_hf_crowding_unwind`.
- **Priority:** B. Rare, clean events.

#### OW27 · `ow_herding_quarter` — how many managers bought against how many sold
- **Thesis:** The *number* of managers on each side says more about shared information than dollars do, since one giant can dominate dollars. Stocks that many managers buy in a quarter keep rising for a quarter.
- **Origin:** Wermers (1999), "Mutual fund herding and the impact on stock prices", and Sias (2004) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** signs of share changes of `ACT` filers present in both quarters; `SNAP`.
- **Construction:** `B_i` = number of filers with shares up at least 5% (or `NEW`); `S_i` = number down at least 5% (or `EXIT`); need `B_i` + `S_i` ≥ 10 (5 in ranks 1,001-2,000). `p_i` = `B_i`/(`B_i`+`S_i`); `p̄` = cross-sectional mean. `HM_i` = (`p_i` − `p̄`)·√(`B_i`+`S_i`). Score = `z(HM)`.
- **Variants:** `MF` filers only; `HF` only; `ROLL` with reports known so far (at least 10 traders); `resid(· | mom)`. Expect the `mom`-residual strongest.
- **Predictions:** positive for one quarter. Stronger in the smaller half. Doubt it if it is fully explained by `mom` and the quarter's own return.
- **Closest known factor / old idea:** momentum; old `dx_breadth_change` (0.64) counts holders, not traders.
- **Priority:** B.

#### OW28 · `ow_herding_persistence` — bought by the crowd for many quarters in a row
- **Thesis:** Managers copy each other for career reasons. Stocks the crowd has bought for many quarters running become overpriced and underperform for up to two years; persistently sold stocks recover.
- **Origin:** Dasgupta, Prat & Verardo (2011), "Institutional trade persistence and long-term equity returns" (checked).
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `p_i` − `p̄` (OW27) for the last 6 quarters; `SNAP`.
- **Construction:** `P_i` = number of consecutive quarters, ending at *q*, with `p_i` > `p̄` (positive) or `p_i` < `p̄` (negative), capped at ±6. Score = −`P_i` where |`P_i`| ≥ 3, else 0; then `z`.
- **Variants:** threshold 3 / 4 / 5; all filers against `ACT`; using the sign of `NB_i` instead of counts. Expect ≥ 4 with counts strongest.
- **Predictions:** positive score-return relation. The paper finds it concentrated in smaller stocks with high institutional ownership. Doubt it if persistently sold stocks do not out-perform (then it is just long-term reversal of winners).
- **Closest known factor / old idea:** long-term reversal; old `dx_inst_persistence_flip` (0.69) used z-scores of ownership-share changes. This is the paper's count of consecutive net-buyer quarters.
- **Priority:** B.

#### OW29 · `ow_hf_crowd_lifecycle` — a hedge-fund crowd that is forming against one that is leaving
- **Thesis:** The first funds into a name are early; the last are late. A rising number of hedge-fund holders is good news while the crowd is small and little news once it is large; a falling number is worst when the crowd was large.
- **Origin:** new (related to Sias, Turtle & Zykaj 2016, "Hedge fund crowds and mispricing", checked, who find hedge-fund demand is not destabilising).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `N_i[HF]`, `IO_i[HF]`; quarters from 2011-Q4 (earlier: `CONC` ∩ `TRANSIENT` as a proxy).
- **Construction:** `d_i` = (`N_i[HF](q)` − `N_i[HF](q−2)`) / (`N_i[HF](q−2)` + 5). `L_i` = percentile of `IO_i[HF]` within the market-cap decile. Score = `d_i`·(1 − `L_i`) if `d_i` > 0; `d_i`·`L_i` if `d_i` < 0; then `z`.
- **Variants:** change over 1 / 2 / 4 quarters; without the level interaction; level measured by `N` instead of `IO`. Expect 2 quarters with the interaction strongest.
- **Predictions:** positive. Doubt it if the plain change does as well as the interacted version.
- **Closest known factor / old idea:** old `dx_breadth_change` (all filers).
- **Priority:** B.

#### OW30 · `ow_holder_departures` — holders who left, against holders who arrived
- **Thesis:** When investors who cannot short lose faith, their only signal is leaving. Departures therefore carry more information than arrivals, which also reflect marketing and index effects.
- **Origin:** adapted from Chen, Hong & Stein (2002), "Breadth of ownership and stock returns" (from memory); the split into departures and arrivals is the new part.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `NEW` and `EXIT` counts among `ACT` filers present in both quarters; `SNAP`.
- **Construction:** `Dep_i` = number of `EXIT` / (`N_i[ACT](q−1)` + 5); `Arr_i` = number of `NEW` / (`N_i[ACT](q−1)` + 5). Score = −`z(Dep)` + 0.5·`z(Arr)`.
- **Variants:** (a) as above; (b) −`z(Dep)` alone; (c) `MF` filers only (the constrained investors of the theory); (d) `resid(· | mom)`. Expect (c) with (b) strongest.
- **Predictions:** positive. Stronger where shorting is hard (small, low `TotIO`). Doubt it if arrivals alone predict as well as departures.
- **Closest known factor / old idea:** old `dx_breadth_change` (net change, 0.64).
- **Priority:** B.

#### OW31 · `ow_institutional_discovery` — the quarter institutions first take up a small stock
- **Thesis:** A stock moving from almost no active holders to a real institutional base gains liquidity, coverage and a lower required return. The re-rating takes several quarters.
- **Origin:** adapted from Merton (1987) investor recognition and Lehavy & Sloan (2008) (from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** `N_i[ACT]`, `IO_i[ACT]` history; `SNAP`.
- **Construction:** event at `S(q)` when, for the first time in the stock's history, `N_i[ACT]` ≥ 15 after being ≤ 8 four quarters earlier, or `IO_i[ACT]` ≥ 20% after being < 10% four quarters earlier. Value 1. `DECAY(·, S(q), 252)`.
- **Variants:** thresholds (10, 15, 25 holders); `HOLD` 126; only stocks listed for at least 3 years (not post-IPO uptake, which is OW44). Expect 15 holders with `DECAY` 252 strongest.
- **Predictions:** positive, in ranks 1,001-2,000. Doubt it if negative: Lehavy & Sloan find recognition rises with past returns and predicts *lower* future returns; then use it with the opposite sign after residualising on `mom`.
- **Closest known factor / old idea:** momentum; old `dx_breadth_change`.
- **Priority:** B. The top-2,000 universe makes this testable for the first time.

#### OW32 · `ow_top_holder_trades` — what the largest holders did, against the small ones
- **Thesis:** A stock's largest active holders have paid to know it and talk to its management. Their trades are informed; the trades of the many small holders are closer to noise.
- **Origin:** new (related to blockholder-information work, e.g. Bushee & Goodman 2007, from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `Own_fi(q−1)`, `τ_fi(q)`; `SNAP` or `ROLL`.
- **Construction:** top holders = the 5 `ACT` filers with the largest `Own_fi(q−1)`. `Top_i` = Σ_top `τ_fi`; `Rest_i` = Σ_other ACT `τ_fi`. Score = `z(Top)` − 0.5·`z(Rest)`.
- **Variants:** top 3 / 5 / 10; `z(Top)` alone; top holders by `w_fi` (for whom the stock matters most) instead of by `Own`. Expect top 5 by `Own` strongest.
- **Predictions:** positive. Stronger in ranks 1,001-2,000. Doubt it if `Rest` predicts as well as `Top`.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### OW33 · `ow_large_holder_exit` — a top holder walks away
- **Thesis:** When one of a company's largest active holders sells most of its stake, it is voting with its feet. Other investors learn of it only at the filing, and the stock drifts down.
- **Origin:** adapted from Parrino, Sias & Starks (2003), "Voting with their feet" (from memory); timed at the filer's own disclosure.
- **Type · horizon:** event · weeks
- **Inputs:** `Own_fi(q−1)`, share change; at `k(f, q)`.
- **Construction:** event at `k(f, q)`: a non-`GIANT` filer among the 3 largest `ACT` holders at *q*−1, with `Own_fi(q−1)` ≥ 1%, cuts its shares by a fraction *c* ≥ 0.5 (or `EXIT`, *c* = 1). Value −`Own_fi(q−1)`·*c* / 1%, capped at −5. `DECAY(·, k, H)`.
- **Variants:** *H* = 5 / 10 / 21 / 63; floor 1% / 2%; split by the stock's `AR` over quarter *q* (already down more than 20% against not). Expect *H* = 21 for names not already down strongest.
- **Predictions:** negative. Where the stock already fell more than 20% in the hidden quarter the sale has had its impact, and the sign may turn positive (cf. OW26). Doubt it if there is no difference between the two subsets.
- **Closest known factor / old idea:** old `dx_filing_day_copycat` was long only (new positions).
- **Priority:** B.

#### OW34 · `ow_holder_concentration_change` — ownership gathering into fewer hands
- **Thesis:** If active ownership is flat but more concentrated, a few holders have bought from many. Concentrated buyers are more likely informed than dispersed sellers.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `Own_fi` of `ACT` filers at *q* and *q*−2; `SNAP`.
- **Construction:** `HH_i` = Σ_f (`Own_fi`/`IO_i[ACT]`)². `X_i` = `HH_i(q)` − `HH_i(q−2)`, only where |`IO_i[ACT](q)` − `IO_i[ACT](q−2)`| ≤ 2 points and `N_i[ACT]` ≥ 8. Score = `z(X)`, 0 elsewhere.
- **Variants:** 1 / 2 / 4 quarters; without the flat-ownership filter; top-3 share instead of `HH`. Expect 2 quarters with the filter strongest.
- **Predictions:** positive, small. Doubt it if the sign changes between the 1- and 4-quarter versions.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### OW35 · `ow_habitat_orphan` — a stock that moved out of its holders' size range
- **Thesis:** Managers have size mandates. A small-cap that grows past its holders' range, or a mid-cap that falls below it, must be sold by holders who can no longer own it, before the natural holders of its new size have arrived. The pressure is mechanical and temporary.
- **Origin:** new.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** each filer's holdings history; `MC_i(t−1)` daily.
- **Construction:** for each `ACT` or `MF` filer: `lo_f`, `hi_f` = the value-weighted 10th and 90th percentiles of log `MC` of its holdings, averaged over the last 8 quarters. `Up_i(t)` = Σ_f `Own_fi`·1{log `MC_i(t−1)` > `hi_f` + 0.25} / Σ_f `Own_fi`; `Dn_i(t)` likewise with < `lo_f` − 0.25. Phase 1 (first 63 sessions after `Up` or `Dn` first exceeds 0.3): score = −(`Up_i` + `Dn_i`). Phase 2 (sessions 64-252, `Dn` only): score = +`Dn_i`. Residualise on `mom`.
- **Variants:** band 0.25 / 0.5 log points; trigger 0.3 / 0.5; phase 1 only; `Dn` only. Expect `Dn`, both phases, strongest.
- **Predictions:** negative then positive for fallen stocks; mildly negative for outgrown stocks. Stronger in ranks 1,001-2,000. Doubt it if nothing remains after the `mom` residual.
- **Closest known factor / old idea:** momentum and long-term reversal; old `dx_benchmark_intensity`.
- **Priority:** B.

#### OW36 · `ow_sponsor_overhang` — a private-equity sponsor still distributing its stake
- **Thesis:** After an IPO the sponsor sells down over years. While it is selling, a known supply of stock hangs over the price; when the stake is gone, the overhang lifts.
- **Origin:** new with ADV types (related to work on post-IPO lock-ups and venture distributions, e.g. Gompers & Lerner 1998, from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** 13F holdings of `PF` filers and of any filer with `npos` ≤ 15; 13D/13G stakes with `pct` ≥ 10 by non-index holders; the security's first bar date.
- **Construction:** only for securities whose first bar is at most 6 years before *t*. Sponsor stake `SP_i` = the larger of (Σ `Own_fi` over `PF` filers and filers with `npos` ≤ 15, each with `Own_fi` ≥ 5%) and (Σ `pct`/100 of live stakes ≥ 10% whose `person_types` include PN, CO or OO and no IA/IC). Selling state: `SP_i` fell by at least 2 points over the last 2 quarters (or a filing with `Δpct` ≤ −2 in the last 126 sessions) and `SP_i` ≥ 10%. Score = −`SP_i` in the selling state; +1 for 126 sessions after `SP_i` first falls below 5%; else 0.
- **Variants:** selling state only; cleared state only; 13F source only against stakes source only. Expect the selling state from the stakes source strongest.
- **Predictions:** negative while selling, positive once cleared. Doubt it if stocks with a large *stable* sponsor stake do as badly (then it is post-IPO underperformance, not overhang).
- **Closest known factor / old idea:** issuance and post-IPO underperformance.
- **Priority:** B.

#### OW37 · `ow_over_ownership` — institutions report more shares than exist
- **Thesis:** A lent share is reported by its lender and by whoever bought it from the short seller. Reported institutional ownership near or above 100% therefore reveals heavy shorting, years before our short-interest data begins (2017-12).
- **Origin:** new as a signal (the accounting identity is discussed in Asquith, Pathak & Ritter 2005, from memory).
- **Type · horizon:** risk premia · 1-3 months
- **Inputs:** Σ `shares` over all filers (including `GIANT`), shares outstanding = `MC`/price at the quarter end; `SNAP`.
- **Construction:** `TotIO_i` (S5). `E_i` = max(`TotIO_i` − 0.95, 0). Score = −`z(E)` over names with `E_i` > 0, else 0.
- **Variants:** threshold 0.90 / 0.95 / 1.00; the 2-quarter change in `TotIO` for names above 0.9, negative sign; `SOLE` rows only (to check that double counting within families is not the cause). Expect 0.95 strongest.
- **Predictions:** negative. Stronger in 2012-2017 if short interest later arbitrages it. Doubt it if the names with `E_i` > 0 change entirely from quarter to quarter (data error, stale share counts) or if `SOLE` removes them all.
- **Closest known factor / old idea:** short interest; old `dx_short_utilisation` (thin sample) needed the short-selling data.
- **Priority:** B. A pure-ownership proxy for something the platform otherwise lacks before 2018.

#### OW38 · `ow_cost_basis_overhang` — institutions' unrealised gain, from their actual purchases
- **Thesis:** Holders sitting on gains sell too readily and holders sitting on losses hold on, so prices under-react: to good news where holders have gains, to bad news where they have losses. The holders' cost basis can be rebuilt from quarterly changes.
- **Origin:** Frazzini (2006), "The disposition effect and underreaction to news" (checked); built on 13F for all active managers and updated daily with prices.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** share histories per filer and stock (both eras); quarterly average split-adjusted closes; `P_i(t−1)`.
- **Construction:** per (filer, stock), average cost: when split-adjusted shares rise in quarter *q*, the added shares cost the stock's mean close over *q*; when they fall, cost per share is unchanged; a `NEW` after an `EXIT` restarts. `RP_i` = Σ_f `sh_fi`·`cost_fi` / Σ_f `sh_fi` over `ACT` filers (`ROLL`). `CGO_i(t)` = (`P_i(t−1)` − `RP_i`) / `P_i(t−1)`, clipped to [−2, 1]. Score = `resid(z(CGO) | mom)`.
- **Variants:** (a) as above; (b) raw `z(CGO)`; (c) first-in-first-out cost (Frazzini's choice); (d) `MF` filers only; (e) news interaction: `CGO`⁺·1{`AR` over the last 21 sessions > 0} − `CGO`⁻·1{`AR` over the last 21 sessions < 0}. Expect (e) and (a) strongest.
- **Predictions:** positive. Stronger after news of the matching sign and for `MF` holders. Doubt it if (a) is zero while (b) is not: then it is momentum.
- **Closest known factor / old idea:** momentum; the turnover-based overhang of Grinblatt & Han (2005) belongs to the price cluster. This uses real institutional purchases.
- **Priority:** A. Strong published evidence, and nothing like it in the old library.

#### OW39 · `ow_short_horizon_ownership` — the level of ownership by fast traders
- **Thesis:** Short-horizon institutions trade on near-term information, so the stocks they hold now are the ones with good near-term news coming.
- **Origin:** Yan & Zhang (2009), "Institutional investors and equity returns: are short-term institutions better informed?" (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `IO_i[TRANSIENT]`; `SNAP`.
- **Construction:** `X_i` = `IO_i[TRANSIENT]`. Score = `resid(z(X) | log MC, IO[ACT])`.
- **Variants:** level; 1-quarter change; `TRANSIENT` ∩ `HF`. Expect the change strongest.
- **Predictions:** positive, small. Doubt it given the old flow version was weak (0.26); keep mainly for the level and as a conditioner (OWC2).
- **Closest known factor / old idea:** old `dx_short_term_inst_flow` (net buying by high-turnover filers).
- **Priority:** C.

#### OW40 · `ow_ownership_stability` — a holder base that stays
- **Thesis:** Stable owners monitor management and do not dump on noise. Stocks with a persistent holder base have steadier prices and better governance, and earn a quality premium.
- **Origin:** adapted from Elyasiani & Jia (2010) on ownership stability and Bushee (1998) (from memory).
- **Type · horizon:** risk premia · 3-12 months
- **Inputs:** holdings of `ACT` filers over the last 8 quarters; `SNAP`.
- **Construction:** `PS_i` = (shares held now by filers that held the stock in each of the last 8 quarters) / (shares held now by all `ACT` filers). Score = `resid(z(PS) | log MC)`.
- **Variants:** 4 / 8 / 12 quarters; −(standard deviation of quarterly Δ`IO_i[ACT]` over 8 quarters); `IO_i[DEDICATED]` share. Expect 8 quarters strongest.
- **Predictions:** positive, modest; much of it may be removed by volatility neutralisation. Doubt it if the sign differs between 2012-2019 and 2020-2023.
- **Closest known factor / old idea:** quality, low volatility.
- **Priority:** C.

#### OW41 · `ow_neglected_breadth` — fewer holders than its size warrants
- **Thesis:** A stock known to few investors must offer a higher return to be held. Breadth far below what size and liquidity predict marks neglect.
- **Origin:** Merton (1987) (from memory); adapted to 13F breadth.
- **Type · horizon:** risk premia · 3-12 months
- **Inputs:** `N_i`[all filers], `MC`, `dv63`, price; `SNAP`.
- **Construction:** `e_i` = cross-sectional residual of log(1 + `N_i`) on log `MC`, log `dv63` and log price. Score = −`z(e)`.
- **Variants:** `ACT` holders only; add stock age as a regressor; within `sic2`. Expect `ACT` holders strongest.
- **Predictions:** positive (neglected names out-perform), slow. Doubt it if the sign is negative in both sub-periods, which would say low breadth marks bad news as in Chen, Hong & Stein.
- **Closest known factor / old idea:** size, illiquidity; old `dx_breadth_change` used the change.
- **Priority:** C.

#### OW42 · `ow_residual_io` — institutional ownership relative to size
- **Thesis:** Stocks with little institutional ownership for their size are hard to short and held by less sophisticated investors; they are more often overpriced.
- **Origin:** Nagel (2005), "Short sales, institutional investors and the cross-section of stock returns" (from memory).
- **Type · horizon:** risk premia · 3-12 months
- **Inputs:** `TotIO_i`, `MC`; `SNAP`.
- **Construction:** `RIO_i` = residual of logit(clip(`TotIO_i`, 0.001, 0.999)) on log `MC` and (log `MC`)². Score = `z(RIO)`.
- **Variants:** `IO[ACT]` instead of `TotIO`; bottom-tercile dummy; interacted with high `σ63` (Nagel's effect is in high-dispersion names). Expect the `σ63` interaction strongest.
- **Predictions:** positive, weak alone; its main use is as a conditioner (OWC9). Doubt it as a stand-alone alpha.
- **Closest known factor / old idea:** institutional ownership; size.
- **Priority:** C.

#### OW43 · `ow_round_trips` — stocks that managers enter and leave within a quarter or two
- **Thesis:** A stock that many managers buy and drop again within two quarters is being traded as a short-term story. Such attention marks speculative, lottery-like names that disappoint.
- **Origin:** new.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `NEW` and `EXIT` histories of `ACT` filers over 5 quarters; `SNAP`.
- **Construction:** a short round trip = `NEW` in *p* and `EXIT` in *p*+1 or *p*+2. `RT_i` = (number of short round trips completed in the last 4 quarters) / (mean `N_i[ACT]` over those quarters + 5). Score = −`resid(z(RT) | σ63, log MC)`.
- **Variants:** 4 / 8 quarters; `TRANSIENT` filers excluded (to find the unusual churn); positive-sign version restricted to `PATIENT` filers' round trips (a patient manager's quick exit is a mistake recognised). Expect 4 quarters strongest.
- **Predictions:** negative relation. Doubt it if nothing is left after controlling for volatility.
- **Closest known factor / old idea:** idiosyncratic volatility, lottery demand.
- **Priority:** C.

#### OW44 · `ow_seasoning_uptake` — how fast institutions take up a newly listed stock
- **Thesis:** Institutions sort new listings by fundamentals in the first year. Names they accumulate quickly do better over the following years than names left to retail.
- **Origin:** adapted from Field & Lowry (2009), "Institutional versus individual investment in IPOs" (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** first bar date; `IO_i[ACT]` and `N_i[ACT]` in the first 5 reported quarters; `SNAP`.
- **Construction:** cohort = securities whose first bar was 4 to 12 quarters before *t*. `U_i` = `IO_i[ACT]` at the 4th quarter end after listing − at the 1st. Score = `z(U)` within the cohort, held while the security is in the cohort; 0 for others.
- **Variants:** level at the 2nd quarter end instead of the change; `N` instead of `IO`; `HF` uptake only. Expect the change in `IO` strongest.
- **Predictions:** positive. Doubt it if the cohort is too thin (fewer than 40 names) in most years; report coverage.
- **Closest known factor / old idea:** post-IPO underperformance.
- **Priority:** C.

#### OW45 · `ow_raum_growth` — holders whose regulatory assets are growing
- **Thesis:** An adviser whose total assets grew over the past year has been receiving money, and flows persist. It will keep buying what it holds. Form ADV shows asset growth across the whole firm, not only its US longs.
- **Origin:** new (data-specific: ADV `raum`).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `raum` from `adv_filings`, each used from its `known`; latest holdings (`ROLL`).
- **Construction:** for each ADV-matched non-`GIANT` filer: `g_f(t)` = log(`raum` of the latest ADV known by *t* / `raum` of the latest ADV known at least 300 days before it); needs the latest to be at most 400 days old. `gp_f` = percentile across filers. `X_i(t)` = Σ_f `Own_fi`·(`gp_f` − 0.5) / Σ_f `Own_fi`. Score = `z(X)`.
- **Variants:** growth net of the filer's own 13F book return over the same span (closer to flow); `HF` only; `MF` only. Expect the return-adjusted version strongest.
- **Predictions:** positive for 1-2 quarters after the annual ADV season (late March); possibly negative beyond a year (dumb money, OW24). Doubt it if the effect is no stronger just after new ADVs arrive than before.
- **Closest known factor / old idea:** OW25 (performance-implied flows). This uses reported assets.
- **Priority:** C.

## C. Holder pressure and common ownership (fast)

*The old library's best results are here: a stock follows moves in the rest of its holders' books over the next weeks, then reverts. The theses below change the holder set, the clock or the mechanism; none repeats an old cut. Unless a thesis says otherwise, the sign convention is the old one: score = +`HP` (follow). For each, the implementer should also report the 1-5 session and 10-21 session decay separately, because the old results show follow-then-revert.*

#### OW46 · `ow_press_levered_hf` — pressure from hedge funds that run leverage
- **Thesis:** A levered fund must cut positions when its book falls; an unlevered mutual fund need not. Pressure on a stock should be strongest when the losing holders are levered hedge funds, which Form ADV lets us identify.
- **Origin:** new with ADV data (mechanism from Brunnermeier & Pedersen 2009, from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `HF` filers (S3); `raum` of the ADV known at the 13F; `AUM_f`; latest holdings (`SNAP`); daily returns through *t*−1.
- **Construction:** leverage proxy `LEV_f` = `raum` / `AUM_f` (regulatory assets are gross, so a ratio well above 1 means leverage, shorts or non-13F assets); `g_f` = percentile of `LEV_f` among `HF` filers with `hf_share` ≥ 0.5. Score = `ORTH(HP_i[HF, g, w], w)`.
- **Variants:** *w* = 5 / 10 / 21; (b) contrast: `HP[HF, g, w]` − `HP[MF, 1, w]`; (c) losing holders only (`S_f` < 0), the old `neg` cut applied to levered funds; (d) `g_f` = 1 (all `HF`, no leverage weight). Expect (c) at *w* = 10 strongest.
- **Predictions:** same sign as the old pressure, larger per unit, with the negative side dominant. Doubt it if (d) equals the levered version (then leverage adds nothing) or if `MF` pressure is as strong.
- **Closest known factor / old idea:** old `dx_own_press_fastconc` (1.72) weighted by concentration × turnover; `dx_hf_crowding_unwind` needed the VIX. This uses holder type and leverage.
- **Priority:** A. The old family's best mechanism, sharpened with data the old cuts did not use.

#### OW47 · `ow_hf_redemption_calendar` — losing hedge funds raise cash before the quarter turns
- **Thesis:** Hedge-fund investors redeem at quarter ends with weeks of notice. A fund that is down for the quarter knows by early in the last month what it must pay out, and sells in the final weeks. The pressure stops at the turn.
- **Origin:** new (calendar mechanism; cf. Ben-David, Franzoni & Moussawi 2012 on redemption-driven selling, from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `HF` filers' latest holdings; quarter-to-date returns through *t*−1; the calendar.
- **Construction:** `QTD_f(t)` = book return of filer *f* from the last quarter end to *t*−1 at reported weights. Loser funds = bottom quintile of `QTD_f` among `HF` filers, measured 20 sessions before the quarter end and then fixed. `L_i` = Σ_losers `Own_fi`·`MC_i` / (`dv21_i`·21). In the last 15 sessions of a calendar quarter: score = −`z(L)`. In the first 10 sessions of the next quarter: score = +`z(L)`. Zero on other days.
- **Variants:** window 10 / 15 / 20 sessions before the turn; December only (annual redemptions); without the rebound leg; all `CONC` ∩ `TRANSIENT` filers for 2012 and earlier. Expect 15 sessions, all quarters, strongest.
- **Predictions:** negative before the turn, positive after. Stronger in December and for illiquid names. Doubt it if the pre-turn leg is no stronger than the same construction placed mid-quarter (a placebo the implementer should run).
- **Closest known factor / old idea:** old `dx_hf_qend_mark` (0.25) tested last-day marking *up*; `dx_tom_cash_reversal`. This is selling over weeks by identified losers.
- **Priority:** B.

#### OW48 · `ow_book_blowup_spillover` — a holder's big position blows up; its other names suffer
- **Thesis:** When a concentrated manager's large position gaps down, the manager cuts risk elsewhere within days, and others who know its book front-run. Its unrelated holdings take a short, sharp hit.
- **Origin:** new at the filer level (related to Coval & Stafford 2007 and to the old event-shock propagation idea).
- **Type · horizon:** event · days
- **Inputs:** latest holdings (`SNAP`); `ar` through *t*−1; `σ63`.
- **Construction:** a blow-up of stock *j* on session *d*: `ar_j[d]` ≤ −max(10%, 4·`σ63_j`). A filer is hit if it is `ACT` with `W_fj` ≥ 3%; its loss `ℓ_f` = `W_fj`·`ar_j[d]`. For every other stock *i* outside *j*'s `sic2`: `Sp_i(d)` = Σ_hit `Own_fi`·`ℓ_f` (negative). Score(*t*) = Σ of `Sp_i(d)` over *d* in *t*−*h* … *t*−1, scaled by `MC_i/(dv21_i·21)`.
- **Variants:** *h* = 3 / 5 / 10; weight floor 3% / 5%; include positive jumps symmetrically; reversal leg (sign flipped) over sessions 11-21. Expect *h* = 5, negative jumps only, strongest.
- **Predictions:** negative score → under-performance for about a week, then partial recovery. Stronger for `HF` and `CONC` filers. Doubt it if same-industry exclusion removes the effect (then it was industry news).
- **Closest known factor / old idea:** old `rx_event_shock_own13f_5` (0.74) spread shocks through a stock-to-stock ownership graph. This goes through the hit filers and their loss size, across industries only.
- **Priority:** B.

#### OW49 · `ow_illiquid_sold_later` — a losing holder sells its liquid names first and its illiquid names later
- **Thesis:** A manager that must cut sells what is easy first. If losses continue, the hard-to-sell positions follow two to four weeks later. So a holder's losses predict pressure on its illiquid names with a lag.
- **Origin:** new (the second half of the pecking order in Scholes 2000 and Ben-David, Franzoni & Moussawi 2012, from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** latest holdings (`SNAP`); returns through *t*−1; `dv63`.
- **Construction:** `liq_fi` = percentile of `dv63_i` within filer *f*'s book (1 = most liquid). Lagged loser flag `lose_f(t)` = 1 if the filer's book return over *t*−*g*−10 … *t*−*g*−1 is in the bottom quintile of `ACT` filers. `X_i(t)` = Σ_f `Own_fi`·`lose_f(t)`·(1 − `liq_fi`). Score = −`ORTH(z(X), 21)`.
- **Variants:** lag *g* = 5 / 10 / 21; the unlagged version (*g* = 0) as the comparison; `HF` only. Expect *g* = 10 strongest.
- **Predictions:** negative for illiquid-in-book names of lagged losers, and stronger at *g* = 10 than at *g* = 0. Doubt it if *g* = 0 is strongest (then there is no sequencing).
- **Closest known factor / old idea:** old `dx_own_press_liqbook` (1.60) weighted *towards* liquid-in-book names with no lag. This is the delayed, illiquid leg.
- **Priority:** B.

#### OW50 · `ow_weight_drift_trim` — a position that has grown past the manager's own limit
- **Thesis:** Managers cap position sizes. When a winner drifts above the largest weight a manager has ever carried, it trims, whatever its view. The selling is predictable from reported weights and prices.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** latest holdings; each filer's weight history over 12 quarters; prices through *t*−1.
- **Construction:** current weight `wn_fi(t)` = `V_fi(q)`·`P_i(t−1)/P_i(q)` / Σ_j of the same. Limit `wmax_f` = the 95th percentile of all position weights the filer reported over the last 12 quarters. `Ex_fi` = max(`wn_fi` − `wmax_f`, 0). `X_i(t)` = Σ_{f∈ACT} `Ex_fi`·`AUM_f` / (`dv21_i`·21). Score = −`resid(z(X) | own 21-session return, own 63-session return)`, 0 where `X` = 0.
- **Variants:** limit as the filer's all-time maximum weight; fixed limits (5% and 10%, common fund rules) for `MF` filers; general rebalancing version: −Σ_f (`wn_fi` − `w_fi(q)`)·`AUM_f`/`MC_i` over `PATIENT` filers; only the 10 sessions around a quarter end. Expect the 95th-percentile version strongest.
- **Predictions:** negative for names with excess. Stronger near quarter ends and for `MF` filers with regulatory limits. Doubt it if the residual step leaves nothing (then it is plain reversal of winners).
- **Closest known factor / old idea:** short-term reversal; old `dx_qend_window_dressing`.
- **Priority:** B.

#### OW51 · `ow_co_traded_spread` — stocks the same managers just bought together
- **Thesis:** Names that several managers bought in the same quarter share a thesis in those managers' minds. They should move together; when one lags the rest of its basket, it catches up.
- **Origin:** adapted from Antón & Polk (2014), "Connected stocks" (from memory): links from recent co-*trading* instead of co-holding.
- **Type · horizon:** relative value · weeks
- **Inputs:** buy flags of `ACT` filers for the latest quarter (`SNAP`); returns through *t*−1.
- **Construction:** `b_fi` = 1 if `NEW` or shares up at least 20%. Link `c_ij` = Σ_f `b_fi`·`b_fj` / √(Σ_f `b_fi` · Σ_f `b_fj`), for pairs with at least 3 common buyers and different `sic2`. Basket of *i* = its 10 strongest links. `Spr_i(t)` = (own return over *t*−*w* … *t*−1) − (`c`-weighted mean of the basket's return). Score = −`z(Spr)`; 0 for names without a basket of at least 3.
- **Variants:** *w* = 5 / 10 / 21; same-`sic2` pairs allowed; links from co-selling; links pooled over 2 quarters. Expect *w* = 10, cross-industry, strongest.
- **Predictions:** convergence (negative spread → out-performance). Stronger in the first two months after `S(q)`, while the co-trade is fresh. Doubt it if the result is the same with random baskets matched on size (a placebo).
- **Closest known factor / old idea:** old `rx_own_press_rel_peer1` and `rx_own_press_peer21_orth` (1.45-1.70) used holdings overlap. Co-trading links are fewer, newer and more thematic.
- **Priority:** B.

#### OW52 · `ow_connected_leader_lag` — liquid co-held stocks lead illiquid ones
- **Thesis:** When shared holders reprice a group of stocks, the liquid ones move first. A small stock's larger co-held peers predict its next few days.
- **Origin:** adapted from Antón & Polk (2014) and Lo & MacKinlay (1990) (from memory).
- **Type · horizon:** relative value · days
- **Inputs:** ownership vectors of `ACT` filers (`SNAP`); `ar` through *t*−1; `dv63`.
- **Construction:** similarity = cosine of ownership vectors (`Own_fi` over `ACT` filers). Leaders of *i* = its 10 most similar stocks among those with `dv63` at least 3 times `dv63_i`, different `sic2`. `X_i(t)` = similarity-weighted mean of the leaders' `AR(t−h, t−1)`. Score = `resid(z(X) | own h-session return)`.
- **Variants:** *h* = 1 / 3 / 5; same-`sic2` leaders allowed; ranks 1,001-2,000 as followers only. Expect *h* = 1, small followers, strongest.
- **Predictions:** positive, days. Doubt it if followers in ranks 1-1,000 show the same effect (then it is not about liquidity).
- **Closest known factor / old idea:** old `rx_own_press_peer1` (0.89). Adds the leader/follower direction.
- **Priority:** C. Close to the old idea.

#### OW53 · `ow_shock_rebound_short_holders` — after a market shock, stocks held by short-horizon investors rebound
- **Thesis:** In a market-wide sell-off, short-horizon holders sell hardest, so their stocks fall too far and then recover more.
- **Origin:** Cella, Ellul & Giannetti (2013), "Investors' horizons and the amplification of market shocks" (checked).
- **Type · horizon:** reversal · weeks
- **Inputs:** `IO_i[TRANSIENT]`, `IO_i[ACT]` (`SNAP`); the equal-weighted universe return; `ar`.
- **Construction:** shock state on session *t* if the equal-weighted universe return over *t*−10 … *t*−1 is at or below the 5th percentile of its own trailing 756-session distribution. `SH_i` = `IO_i[TRANSIENT]` / (`IO_i[ACT]` + 0.01). During the shock state: score = −`z(SH)`. For 42 sessions after the state ends: score = +`z(SH)`·1{`AR_i` over the shock window < 0}. Zero otherwise.
- **Variants:** percentile 5 / 10; rebound leg only; rebound window 21 / 42 / 63. Expect the rebound leg, 42 sessions, strongest.
- **Predictions:** negative in the shock, positive after. Few episodes in 2012-2023, so results per episode matter more than the pooled Sharpe. Doubt it if high-`SH` names fall no more than others during shocks.
- **Closest known factor / old idea:** old `dx_own_press_stress` and `dx_hf_crowding_unwind` (with VIX). This needs no macro data and tests the rebound.
- **Priority:** B.

#### OW54 · `ow_press_explained_reversal` — the part of a stock's move that its holders' books explain
- **Thesis:** A price move that tracks what the holders' other positions did is flow, not news, and flow-driven moves revert. Stocks differ in how tightly they are tied to their holders; the loading can be estimated.
- **Origin:** new (the daily version of the old quarterly flow-explained split).
- **Type · horizon:** reversal · weeks
- **Inputs:** `HP_i[ACT, 1, 1]` daily (1-session holder book return, leave-one-out); `ar`.
- **Construction:** `β_i(t)` = slope of `ar_i` on `HP_i[ACT, 1, 1]` over the previous 126 sessions (same-day values). `E_i(t)` = `β_i`·Σ of `HP_i[ACT, 1, 1]` over *t*−10 … *t*−1. Score = −`z(E)`.
- **Variants:** window 5 / 10 / 21; estimation 126 / 252; names with `β_i` in the top tercile only. Expect 10 sessions, top-tercile `β`, strongest.
- **Predictions:** negative relation (explained move reverts), mainly beyond 10 sessions. Doubt it: the old results say stocks first *follow* their holders, so the short-window sign may be the opposite; report both.
- **Closest known factor / old idea:** old `dx_flow_explained_return` (quarterly) and the `own_press` family.
- **Priority:** C.

#### OW55 · `ow_dual_class_flow` — institutions shifting between a company's share classes
- **Thesis:** The two classes of one company should trade at a stable ratio. When institutions move from one class to the other (index rules, voting policy), the ratio moves for non-fundamental reasons and reverts.
- **Origin:** new.
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** pairs of universe securities sharing a company; `NB[ACT]` per class; prices through *t*−1.
- **Construction:** for a pair (A, B): `r(t)` = log(`P_A`/`P_B`); `m` = `r(t−1)` − mean of `r` over the previous 126 sessions. Flow gap `F` = `NB_A[ACT]` − `NB_B[ACT]`, latest quarter. Score_A = −`m` / (126-session standard deviation of `r`) · 1{sign(`F`) = sign(`m`)}; Score_B = −Score_A.
- **Variants:** without the flow condition; window 63 / 126; all filers instead of `ACT`. Expect the flow-conditioned 126 version strongest.
- **Predictions:** convergence. Only a few dozen pairs: judge by the stability of the per-pair result, not the Sharpe. Doubt it if the flow condition makes no difference.
- **Closest known factor / old idea:** pairs trading (price cluster); the ownership condition is what belongs here.
- **Priority:** C. Tiny cross-section.

#### OW56 · `ow_activist_halo` — an activist's new campaign draws eyes to its other positions
- **Thesis:** When a known activist announces a new target and the market likes it, investors look through the rest of its 13F. Its other large holdings get a short burst of attention buying.
- **Origin:** new.
- **Type · horizon:** event · days
- **Inputs:** first 13D filings by filers in `A(t)` (S9); the filer's latest 13F (`ROLL`); `ar`.
- **Construction:** trigger: a first filing on 13D by a filer in `A(t)` with known session *k*, where the target's `ar[k]` + `ar[k+1]` ≥ +3% (so the trigger is complete at the close of *k*+1 and the score starts in row *k*+2). For the filer's other 13F positions with `Own_fi` ≥ 1% and `w_fi` ≥ 3%: value 1. `HOLD(·, k+2, 10)`.
- **Variants:** hold 5 / 10 / 21; no reaction condition (start at *k*); positions where the filer also has a live 13D. Expect hold 10 with the condition strongest.
- **Predictions:** positive, small. Doubt it if the match between 13D filers and 13F filers by CIK is too thin to give events; report the match rate.
- **Closest known factor / old idea:** old `dx_common_blockholder` (0.32).
- **Priority:** C.

## D. The moment a 13F becomes public (fast)

*The 13F tables carry a filing date but no acceptance time, so `known` is the session after filing. A filing made public during a session has already had most of a day to be read. These theses test what is left; if acceptance times were added (see open questions), each could start a session earlier.*

#### OW57 · `ow_disclosed_flow` — the day-by-day flow of disclosed institutional trades
- **Thesis:** Each 13F tells the market what one manager did. Summed over the managers that report on a given day, the disclosed net buying is news that takes days to be absorbed, in small stocks especially.
- **Origin:** adapted from Brown & Schwarz, "Do market participants care about portfolio disclosure? Evidence from hedge funds' 13F filings" (checked: they find trading spikes at filing dates); all trades and all active filers, by `known` date.
- **Type · horizon:** event · days
- **Inputs:** `τ_fi` with `k(f, q)`.
- **Construction:** `D_i(s)` = Σ over `ACT` filers with `k(f, q)` = *s* of `τ_fi`. Score(*t*) = Σ_{s = t−h+1 … t} `D_i(s)`, then `z` over names with a non-zero value; 0 elsewhere.
- **Variants:** *h* = 3 / 5 / 10; (b) novelty weight: each `τ_fi` divided by (1 + number of `ACT` filers whose same-sign trade in *i* for *q* was already known); (c) large filers only (`AUMpct` ≥ 0.8); (d) scaled by `MC/(dv21·21)`; (e) buys and sells as separate scores. Expect (b) with *h* = 5 strongest.
- **Predictions:** positive. Stronger in ranks 1,001-2,000 and for filings outside the deadline crowd. Doubt it if both size halves show nothing in the first five sessions.
- **Closest known factor / old idea:** old `dx_filing_day_copycat` (0.77): new positions only, weighted by filer size. This counts every trade, in units of the company, with sells.
- **Priority:** B.

#### OW58 · `ow_concentrated_reveal` — a concentrated manager shows a new top-ten position
- **Thesis:** A manager with thirty positions that puts a new name in its top ten has made a visible, high-conviction call. Followers of such managers buy in the days after the filing.
- **Origin:** new construction of the copycat idea.
- **Type · horizon:** event · weeks
- **Inputs:** `w_fi`, rank within the book, `npos`, `AUM_f`; at `k(f, q)`.
- **Construction:** event at `k(f, q)`: filer with `npos` ≤ 40 and `AUM_f` ≥ $250M; stock is in its top 10 by weight at *q* and was either absent at *q*−1 or at least 2 weight points smaller. Value min(`w_fi`, 10%)/10%. `HOLD(·, k, H)`, summed.
- **Variants:** *H* = 5 / 10 / 21; require `Own_fi` ≥ 0.5%; multiply by `sk_f`; `npos` ≤ 25. Expect *H* = 10 strongest.
- **Predictions:** positive. Stronger where `Own_fi` is large against volume. Doubt it if the return is all in the first session (already gone by our first trade).
- **Closest known factor / old idea:** old `dx_filing_day_copycat`.
- **Priority:** B.

#### OW59 · `ow_early_filer_preview` — early filers show where the deadline crowd will point
- **Thesis:** A minority of managers file weeks before the deadline. Their trades sample what all managers did that quarter. Stocks they bought are likely to show strong aggregate buying when the crowd files, and the market does not fully extrapolate.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** reports with `k(f, q)` at least 16 sessions before `S(q)`; `τ_fi`, `Own_fi(q−1)`.
- **Construction:** in rows from `S(q)` − 20 to `S(q)` − 1: over `ACT` filers whose report for *q* is known by *t*, `E_i(t)` = Σ `τ_fi` / Σ `Own_fi(q−1)` (their proportional change), for stocks held or bought by at least 5 such filers (3 in ranks 1,001-2,000). Score = `z(E)`. Zero from `S(q)` on.
- **Variants:** start 30 / 20 / 10 sessions before `S(q)`; count-based (buyers − sellers)/(buyers + sellers); only filers that also filed early in at least 6 of the last 8 quarters (so earliness is a habit, not a signal). Expect the habitual-early version strongest.
- **Predictions:** positive up to the deadline. As a mechanism check (no returns needed), `E_i` should correlate with the final `NB_i[ACT]`. Doubt it if that correlation is below about 0.2.
- **Closest known factor / old idea:** none; the old library waited for the snapshot date.
- **Priority:** B. Only possible with row-level `known`.

#### OW60 · `ow_delayed_filer_buys` — buys disclosed by managers who file as late as they can
- **Thesis:** Managers delay filing to hide positions they are still building. Buys shown by habitual last-day filers, and by managers filing later than their own habit, are more likely unfinished and so followed by more buying.
- **Origin:** Christoffersen, Danesh & Musto, "Why do institutions delay reporting their shareholdings? Evidence from Form 13F" (checked: delays are motivated by front-running concerns).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `delay_f` history (S3); `τ⁺_fi`, `NEW`; at `k(f, q)`.
- **Construction:** habit `h_f` = median `delay_f` over the previous 8 quarters. Hider: `h_f` ≥ 43 days. Late this time: `delay_f(q)` − `h_f` ≥ 5 days. Early filer: `h_f` ≤ 30. Event value at `k(f, q)`: `τ⁺_fi` for hiders or late-this-time filers (`ACT`). `X_i` = `HOLD` sum over 42 sessions. Score = `z(X)`.
- **Variants:** (a) hiders only; (b) late-this-time only; (c) hiders' buys minus early filers' buys, each `z`; (d) hold 21 / 42 / 63. Expect (b) strongest, since a change in behaviour is the cleaner signal.
- **Predictions:** positive, and larger than the same buys by early filers. Doubt it if early filers' buys do as well.
- **Closest known factor / old idea:** old `dx_filing_day_copycat`; `dx_conf_reveal` (the extreme form of delay).
- **Priority:** B.

#### OW61 · `ow_deadline_inattention` — trades disclosed on the busiest filing days
- **Thesis:** Thousands of 13Fs arrive in the two days around the deadline. Readers cannot process them all, so information in deadline-day filings is absorbed more slowly than the same information filed on a quiet day.
- **Origin:** adapted from Hirshleifer, Lim & Teoh (2009), "Driven to distraction" (from memory), applied to 13F days.
- **Type · horizon:** event · weeks
- **Inputs:** `τ_fi`, `k(f, q)`; number of 13F reports known per session.
- **Construction:** `n(s)` = number of 13F full reports with `known` = *s*. Busy day: `n(s)` in the top 3 sessions of that filing season. `X_i(t)` = Σ over the last 21 sessions of `D_i(s)` (OW57) on busy days only. Score = `z(X)`.
- **Variants:** hold 10 / 21 / 42; quiet-day flow as the comparison score; weight by log(1 + `n(s)`). Expect hold 21 strongest.
- **Predictions:** positive, and slower-decaying than quiet-day flow. Doubt it if quiet-day flow has the larger total drift.
- **Closest known factor / old idea:** OW57; the old snapshot-date signals all start two sessions after the deadline.
- **Priority:** C.

#### OW62 · `ow_below_cost_copycat` — a disclosed buy that can now be had below the manager's price
- **Thesis:** A 13F buy is up to 4.5 months old. If the stock has since run, the idea is partly spent; if it now trades below what the manager paid, followers and the manager both have reason to buy more.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `NEW` and adds of at least 50%, at `k(f, q)`; mean close over quarter *q*; `P_i(k−1)`.
- **Construction:** entry price `EP_i` = mean split-adjusted close over quarter *q*. Discount `d_i` = `EP_i`/`P_i(k−1)` − 1, clipped to ±0.3. Event value for `ACT` filers: `τ⁺_fi`·`MC_i`/(`dv21_i`·21) · `d_i`. `HOLD(·, k, 21)`, summed. To separate it from plain reversal, subtract the cross-sectional fit of the score on `d_i` alone over all universe names.
- **Variants:** indicator `d_i` > 5% instead of the product; skilled filers only (`sk_f` ≥ 0.6); hold 10 / 21 / 42. Expect skilled filers, hold 21, strongest.
- **Predictions:** positive. Doubt it if the same `d_i` on stocks with no disclosed buy does as well.
- **Closest known factor / old idea:** short-term reversal; old `dx_filing_day_copycat`.
- **Priority:** B.

#### OW63 · `ow_copycat_spike_fade` — fade the jump after a high-profile reveal
- **Thesis:** When a reveal makes a stock jump, the buyers are followers with no information of their own. Once they are in, part of the jump fades.
- **Origin:** new.
- **Type · horizon:** reversal · days
- **Inputs:** OW58 events; `ar`, `σ63`.
- **Construction:** for an OW58 event with known session *k* (filing date *d* = *k*−1): spike `sp` = `ar[d]` + `ar[k]`, required ≥ max(4%, 2·`σ63`·√2). From row *k*+1: value −`sp`·min(`w_fi`, 10%)/10%. `HOLD(·, k+1, 10)`.
- **Variants:** hold 5 / 10; threshold 3% / 4% / 6%; only when the same quarter's position was already visible through another filer. Expect hold 10 at 4% strongest.
- **Predictions:** negative after spikes. Doubt it if OW58 itself shows continuation through day 10 (the two cannot both hold; the spike condition is what separates them).
- **Closest known factor / old idea:** short-term reversal after attention.
- **Priority:** C.

#### OW64 · `ow_conf_reveal_held` — confidential positions that the manager still holds when they are revealed
- **Thesis:** Managers ask for confidential treatment for positions they are building on private information. The old test pooled every late reveal and found nothing. The signal should survive only where the manager still holds the position at reveal, and be strongest where the SEC denied the request and forced disclosure early.
- **Origin:** Agarwal, Jiang, Tang & Yang (2013), "Uncovering hedge fund skill from the portfolio holdings they hide" (checked: confidential holdings out-perform for 2-12 months).
- **Type · horizon:** event · 1-3 months
- **Inputs:** NEW HOLDINGS amendments with `filed` − `period` > 90 days, their rows, `known`; `date_denied_expired`; the filer's latest regular report known at the amendment's `known`.
- **Construction:** for each revealed share row: `still` = 1 if the filer's latest regular report shows at least 50% of the revealed shares (split-adjusted). `den` = 1 if `date_denied_expired` is not null and within 30 days before `filed`. Value = (`value`/`MC_i`)·`still`·(1 + `den`), capped at 3%. `DECAY(·, known, 63)`, summed.
- **Variants:** (a) as above; (b) `still` = 0 rows with negative sign; (c) exclude likely merger-arbitrage names (63-session `σ63` in the bottom decile and price within 3% of its 126-session high); (d) hold 21 / 63 / 126; (e) text-era amendments included for longer filer histories. Expect (a) with (c) strongest.
- **Predictions:** positive for still-held, about zero for exited. Doubt it if still-held and exited reveals do equally.
- **Closest known factor / old idea:** old `dx_conf_reveal` (0.06): all late amendments, 63-252 session decay.
- **Priority:** B. A specific reason why the old test failed.

#### OW65 · `ow_conf_filer_visible_buys` — the visible buys of managers who hide part of their book
- **Thesis:** A manager that regularly requests confidential treatment has private information worth protecting. Its buys that are *not* hidden still come from the same research.
- **Origin:** adapted from Agarwal, Jiang, Tang & Yang (2013) (checked) and Aragon, Hertzel & Shi (2013) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `conf_omitted` per filing (`filings_13f`, XML era); `τ⁺_fi`; at `k(f, q)`.
- **Construction:** `hider2_f` = `conf_omitted` true on at least 2 of the filer's last 8 quarterly reports known by *t*. `X_i` = Σ over `ACT` filers with `hider2_f` of `τ⁺_fi`, `HOLD` 63 from `k`. Score = `z(X)`.
- **Variants:** flag in the current quarter only; `NEW` only; net `τ`. Expect `NEW` only strongest.
- **Predictions:** positive. Usable from about 2015 (needs 8 XML quarters). Doubt it if the flag marks mostly merger-arbitrage funds; check the type mix.
- **Closest known factor / old idea:** OW1 (skill by track record); this is skill by revealed behaviour.
- **Priority:** C.

#### OW66 · `ow_first_report` — a manager's first-ever 13F
- **Thesis:** When a manager first crosses $100M and files, its whole book is disclosed at once. For a concentrated newcomer, every large position is news.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** filer's first report in either era; `Own_fi`, `npos`; at `k(f, q)`.
- **Construction:** event at `k(f, q)` for a filer with no earlier report, `npos` ≤ 100: for positions with `Own_fi` ≥ 0.25%, value `Own_fi`/1% capped at 3. `HOLD(·, k, 21)`.
- **Variants:** hold 10 / 21 / 63; `npos` ≤ 40; `HF` type only. Expect `npos` ≤ 40 strongest.
- **Predictions:** positive, small. Doubt it if most first filers are family offices and wealth managers with stale books; report the type mix.
- **Closest known factor / old idea:** OW9; old `dx_filing_day_copycat` skipped first reports (no prior quarter).
- **Priority:** C.

## E. 13D and 13G: holders of 5% or more

*13D/G filings have exact acceptance times, so a filing accepted before 15:30 is traded at that day's close. All theses use S9: non-index holders (`NSUBJ` ≤ 50), `pct`, `Δpct`, `ACTFLAG`, and point-in-time activists `A(t)`. `known_activist` is never used. Event scores are not demeaned. The old library's slow activist drift (63-252 sessions) was negative; the theses here are shorter, conditional, or about a different event.*

#### OW67 · `ow_13d_first_fast` — the first days after a first 13D
- **Thesis:** A new 13D is read first by specialists; generalist investors and index-aware holders adjust over the following days, so the announcement move continues briefly, most of all in small stocks.
- **Origin:** Brav, Jiang, Partnoy & Thomas (2008), "Hedge fund activism, corporate governance, and firm performance" (checked: about 7% around the announcement, no reversal over the following year); the short post-filing window with exact acceptance timing is ours.
- **Type · horizon:** event · days
- **Inputs:** first filings on Schedule 13D (not amendments), `pct`, `accepted`, `known`, flags.
- **Construction:** event: first filing of a stake on 13D by a non-index holder, `pct` ≥ 5, excluding filings with `flag_deal` and no `ACTFLAG`. Value *v* = 1 + clip((`pct` − 5)/5, 0, 2). `HOLD(v, known, H)`.
- **Variants:** *H* = 3 / 5 / 10 / 21; (b) only filings accepted before 15:30 (traded the same day) against those accepted later, as two scores; (c) `ACTFLAG` required; (d) main `person_types` not IN and not CO (funds only). Expect *H* = 5 with (c) strongest.
- **Predictions:** positive. Stronger in ranks 1,001-2,000 and for same-day events. Doubt it if the whole move is between acceptance and the next open, leaving nothing at the close.
- **Closest known factor / old idea:** old `dx_activist_13d_drift` (−0.16, linear decay over 63-252 sessions). This is the first 3-21 sessions.
- **Priority:** A. Clean event, exact timestamps, untested at this horizon and in the smaller half.

#### OW68 · `ow_13d_intent` — what the activist says it wants
- **Thesis:** The gains from activism come mostly from campaigns that end in a sale of the company; demands for board seats or buybacks pay less. Item 4 states the aim on the day of filing.
- **Origin:** Greenwood & Schor (2009), "Investor activism and takeovers" (from memory), and Brav, Jiang, Partnoy & Thomas (2008) (checked).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `flag_sale`, `flag_strategic`, `flag_board`, `flag_buyback`, `flag_management`, `flag_engagement`, on first 13Ds and on any 13D/A where a flag first appears for that stake; `known`.
- **Construction:** event when a flag is first seen for a stake (non-index holder, no `flag_deal`). Combined value = 1.0·(`flag_sale` or `flag_strategic`) + 0.5·`flag_board` + 0.25·(any other). `DECAY(·, known, 126)`.
- **Variants:** one score per flag (5 scores); `HOLD` 63; combined with equal weights. Expect the sale/strategic score strongest.
- **Predictions:** positive for sale/strategic, weaker for the rest. Doubt it if the flag-specific scores are indistinguishable (then the regex flags are too noisy to separate intents).
- **Closest known factor / old idea:** old `dx_activist_13d_drift` pooled all intent flags.
- **Priority:** B.

#### OW69 · `ow_13d_quiet_accumulation` — a 13D the market did not see coming
- **Thesis:** Between crossing 5% and filing, the buyer keeps buying. Sometimes the price runs up as others notice; sometimes it does not. Where there was little run-up, less of the news is in the price on filing day.
- **Origin:** adapted from Collin-Dufresne & Fos (2015), "Do prices reveal the presence of informed trading?" (checked: activists buy when liquidity is high and prices reveal little).
- **Type · horizon:** event · weeks
- **Inputs:** `event_date`, `known`, `pct`; `ar` from `event_date` − 10 to `known` − 1.
- **Construction:** for OW67 events: run-up `RU` = `AR(event_date − 10, known − 1)`. `q` = percentile of `RU` among OW67 events of the previous 756 sessions (at least 50; else among that day's universe 15-session `AR`). Value *v*·(1 − `q`). `HOLD(·, known, 21)`.
- **Variants:** raw −`RU` clipped to ±0.2, times *v*; gap length: only events with `known` − `event_date` ≥ 8 sessions (the full window used); hold 10 / 21 / 42. Expect the percentile version, hold 21, strongest.
- **Predictions:** positive, larger than OW67's unconditional value for low run-up events. Doubt it if high run-up events drift more (attention and momentum win).
- **Closest known factor / old idea:** OW67.
- **Priority:** B.

#### OW70 · `ow_13d_amendment_change` — an active holder raises or cuts its stake
- **Thesis:** A 13D holder knows the company and often its board's thinking. Each further 1% it buys or sells is disclosed within days, and is an informed trade the market under-weights because amendments are routine.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** 13D/A filings with `pct` and the stake's previous `pct`; `known`.
- **Construction:** event: 13D amendment by a non-index holder, no `flag_deal`, with |`Δpct`| ≥ 1 and resulting `pct` ≥ 5. Value clip(`Δpct`/5, −1, 1). `DECAY(·, known, 42)`, summed.
- **Variants:** increases only; decreases only; hold 21 / 42 / 63; increases made after the stock's 63-session `AR` was negative. Expect increases after weakness strongest.
- **Predictions:** positive for increases, negative for decreases. Doubt it if changes caused by the company's own share count (buybacks raise `pct` with no purchase) dominate; the `shares` field can check this (require the share count itself to change by at least 5%).
- **Closest known factor / old idea:** old `dx_stake_switch_exit` (0.88) used only switches and exits below 5%.
- **Priority:** B.

#### OW71 · `ow_wolf_pack` — a second activist, or a group forming
- **Thesis:** One activist can be ignored; two cannot. A second independent 13D on the same company, or new members joining a filing group, raises the odds that the campaign succeeds.
- **Origin:** adapted from Brav, Dasgupta & Mathews, "Wolf pack activism" (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** 13D filings per security; `filer_cik`, `filer_names`, `group_members`, `n_persons`; `known`.
- **Construction:** event (a): a first filing on 13D by a non-index holder within 252 sessions after another holder's first 13D on the same security, where the new filer's CIK and names do not appear in the earlier filer's `filer_names` or `group_members`. Event (b): a 13D/A whose `group_members` gains a name absent from the stake's previous filing. Value 1 for (a), 0.5 for (b). `DECAY(·, known, 63)`.
- **Variants:** (a) only; window 126 / 252; hold 21 / 63 / 126. Expect (a), hold 63, strongest.
- **Predictions:** positive. Doubt it if (a) events are mostly merger-arbitrage funds crossing 5% after a deal (the `flag_deal` filter should remove them; check).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### OW72 · `ow_item4_escalation` — the activist's language hardens
- **Thesis:** Campaigns escalate in steps: first "discussions", later a board slate or a call to sell. The amendment that adds a harder demand is a second announcement, less watched than the first.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** flags and `item4` text of consecutive filings of one stake; `known`.
- **Construction:** event: a 13D/A (non-index holder, no `flag_deal`) where (i) `flag_board`, `flag_sale` or `flag_strategic` is set and was not set on any earlier filing of the stake, or (ii) `item4` length grows by at least 50% and at least 500 characters against the stake's previous filing. Value 1 (1.5 if `flag_sale` or `flag_strategic` is the new flag). `HOLD(·, known, 21)`.
- **Variants:** (i) only; hold 10 / 21 / 63; only stakes whose first filing had no `ACTFLAG` (a quiet holder turning vocal). Expect (i) from quiet holders strongest.
- **Predictions:** positive. Doubt it if rule (ii) alone shows nothing (then length is not informative and should be dropped).
- **Closest known factor / old idea:** old `dx_stake_switch_exit` (the 13G-to-13D switch is the extreme form).
- **Priority:** B.

#### OW73 · `ow_activist_track_record` — activists whose past targets did well
- **Thesis:** Activists differ in clout. The market reacts to a famous name, but fame is hindsight for us; a track record computed from each filer's own past campaigns is not.
- **Origin:** Krishnan, Partnoy & Thomas (2016), "The second wave of hedge fund activism: the importance of reputation, clout, and expertise" (checked); the point-in-time record is ours.
- **Type · horizon:** event · 1-3 months
- **Inputs:** each filer's earlier first 13Ds (from 2004) with their `known` dates; `ar` after each; new first 13Ds and OW70 increases.
- **Construction:** for a filer at time *t*: over its earlier first 13Ds with `known` ≤ *t* − 126 sessions, `C_e` = `AR(known, known + 126)`. `TR_f` = Σ `C_e` / (*n* + 3), *n* ≥ 2. `tr_f` = percentile among filers with a record. Event: OW67 event by a filer with a record; value *v*·(`tr_f` − 0.5)·2. `DECAY(·, known, 126)`.
- **Variants:** (a) as above; (b) experience only: value *v*·1{*n* ≥ 5}; (c) clout: record measured by past announcement reactions `ar[known]` + `ar[known+1]`; (d) hold 63 / 126. Expect (a) strongest for drift, (c) for the first days.
- **Predictions:** positive for good records, negative for poor ones. Doubt it if experience alone (b) does as well as the record.
- **Closest known factor / old idea:** the `known_activist` filter (hindsight). This is its point-in-time replacement.
- **Priority:** A. Removes the look-ahead that the data card warns about, and gives the old negative drift result a second chance.

#### OW74 · `ow_corporate_toehold` — a company takes a 5% stake in another
- **Thesis:** An operating company that buys 5% or more of another rarely does so as a portfolio investment. The stake is often a first step to a bid or a partnership.
- **Origin:** adapted from Betton, Eckbo & Thorburn (2009) on toeholds (from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** first filings (13D or 13G) with `person_types`, `NSUBJ`, flags; `known`.
- **Construction:** event: first filing of a stake whose `person_types` include CO and none of IA, IC, IV, HC, BD, with `NSUBJ_f` ≤ 5, no `flag_deal`. Value 1 (1.5 on Schedule 13D). `DECAY(·, known, 252)`.
- **Variants:** 13D only; hold 126 / 252; include `flag_strategic`. Expect 13D only strongest.
- **Predictions:** positive, lumpy (a few takeovers carry it). Doubt it if most CO filers turn out to be holding companies of funds; inspect a sample of names (a data check, not a return check).
- **Closest known factor / old idea:** takeover-probability factors.
- **Priority:** B.

#### OW75 · `ow_fresh_13g` — a new passive 5% holder, filed while the news is fresh
- **Thesis:** Most 13G filings arrive in February and describe year-end positions that 13Fs already showed. But some are filed within days of crossing 5% or 10%. Those are real-time news that a large investor is accumulating.
- **Origin:** new (data-specific: `event_date` against `known`).
- **Type · horizon:** event · weeks
- **Inputs:** first filings on 13G (not `D_to_G` switches) with `event_date`, `known`, `pct`.
- **Construction:** event: first 13G of a stake by a non-index holder with `known` − `event_date` ≤ 15 sessions. Value `pct`/5 capped at 3. `HOLD(·, known, H)`.
- **Variants:** *H* = 10 / 21 / 42; stale firsts (`known` − `event_date` > 30 sessions) as the comparison score; individuals (`person_types` IN) against funds. Expect *H* = 21 strongest.
- **Predictions:** positive for fresh, about zero for stale. Stronger in ranks 1,001-2,000. Doubt it if fresh and stale are alike.
- **Closest known factor / old idea:** old `dx_feb_13g_dump` (0.05) pooled all 13G changes regardless of freshness.
- **Priority:** B.

#### OW76 · `ow_13g_news_net_of_13f` — block changes by holders who do not file 13F
- **Thesis:** When a 13F filer amends its 13G, the market already knew its position from the 13F. For holders outside 13F (individuals, companies, foreign and small managers), the 13G is the only disclosure, so its change is all news.
- **Origin:** new (a join of the two tables).
- **Type · horizon:** event · weeks
- **Inputs:** 13G and 13G/A filings with `Δpct`; the set of `filer_cik` with a 13F report known in the last 400 days; `known`.
- **Construction:** `non13F` = the filing's `filer_cik` (and every CIK in its reporting-person list) is not a 13F filer as of `known`. Event value `Δpct`/5 (first filing: `pct`/5; drop below 5%: −previous `pct`/5), clipped to ±2, for non-index `non13F` holders. Score(*t*) = Σ of event values over the last 21 sessions.
- **Variants:** window 10 / 21 / 42; the 13F-filer complement as the comparison score; increases and decreases separately. Expect 21 sessions strongest.
- **Predictions:** positive. The complement should be near zero. Doubt it if the complement is as strong (then 13Fs are not being read as assumed).
- **Closest known factor / old idea:** old `dx_feb_13g_dump`.
- **Priority:** B.

#### OW77 · `ow_ten_percent_crossing` — a holder goes above 10%
- **Thesis:** Above 10% a holder becomes an insider under Section 16: it must report every trade and give back short-swing profits. Crossing that line by choice shows a long horizon and strong conviction.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** any 13D/G filing with `pct` ≥ 10 where the stake's previous `pct` < 10 (or a first filing at ≥ 10 for a security listed more than 2 years); `known`.
- **Construction:** event for non-index holders, no `flag_deal`. Value 1 on 13G, 1.5 on 13D. `DECAY(·, known, 63)`.
- **Variants:** hold 21 / 63 / 126; require a rise in `shares` of at least 5% (not a buyback effect); crossings of 15% and 20% as further events. Expect the share-rise version strongest.
- **Predictions:** positive. Doubt it if crossings caused by company buybacks (no purchase) perform as well.
- **Closest known factor / old idea:** insider buying (the insider cluster sees these holders only after they cross).
- **Priority:** B.

#### OW78 · `ow_activist_goes_passive` — a 13D holder refiles on 13G
- **Thesis:** Switching from 13D to 13G is a formal statement that the holder no longer seeks influence. If the campaign brought no sale and no change, the reason to own the stock has gone and the holder will drift out.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `switch` = `D_to_G`; the stock's `AR` since the stake's first 13D; `known`.
- **Construction:** event at `known` for non-index holders. Value −1 if `AR` since the first 13D ≤ 0 (a campaign that failed), −0.5 otherwise. `DECAY(·, known, 63)`.
- **Variants:** all switches at −1; hold 21 / 63 / 126; also: a live 13D stake with no filing for more than 3 years (a stale activist), value −0.5. Expect the failed-campaign version strongest.
- **Predictions:** negative. Doubt it if switches after successful campaigns do worse than after failed ones.
- **Closest known factor / old idea:** old `dx_stake_switch_exit` used the opposite switch.
- **Priority:** C.

#### OW79 · `ow_13d_exit_capitulation` — an active holder gives up after the stock has fallen
- **Thesis:** An exit filing is made after the selling. If the holder sold into a falling price, the pressure that pushed the stock down is over on filing day and the stock rebounds. If it sold into strength, the catalyst is spent.
- **Origin:** new (the old test gave every exit the same negative sign).
- **Type · horizon:** reversal · weeks
- **Inputs:** 13D/A with `below5` or `Δpct` ≤ −2; `AR` over the 63 sessions before `known`.
- **Construction:** event for non-index holders, no `flag_deal`. `pre` = `AR(known − 63, known − 1)`. Value −clip(`pre`/0.15, −1, 1)·min(|`Δpct`|, 5)/5. `HOLD(·, known, 21)`.
- **Variants:** capitulation leg only (`pre` ≤ −15%); hold 10 / 21 / 42; the old uniform −1 as the comparison. Expect the capitulation leg strongest.
- **Predictions:** positive after capitulation exits, mildly negative after victory exits. Doubt it if exits after falls keep falling.
- **Closest known factor / old idea:** old `dx_stake_switch_exit` (exit leg); short-term reversal.
- **Priority:** B.

#### OW80 · `ow_activist_sub5` — positions of proven activists that are still below 5%
- **Thesis:** An activist's 13F shows the names it holds below the 13D threshold. A sizeable, growing sub-5% position in a small company is a campaign in preparation, or at least a stock an expert in undervalued, fixable companies has chosen.
- **Origin:** new (a join of 13F and 13D).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `A(t)` (S9); those filers' 13F positions (`ROLL`; CIK match, with exact normalised-name match as a fallback); live stakes.
- **Construction:** for filers in `A(t)`: positions with 1% ≤ `Own_fi` < 5%, `w_fi` ≥ 2%, shares not reduced in the latest quarter, and no live 13D/G stake by the filer in the security. `X_i` = Σ_f `Own_fi`·(1 + 1{shares rose at least 20%}). Score = `X_i` (not demeaned), held until the filer's next report.
- **Variants:** `Own` floor 0.5% / 1% / 2%; activists with a good record only (`tr_f` ≥ 0.5, OW73); `NEW` positions only. Expect the 1% floor with rising shares strongest.
- **Predictions:** positive, lumpy; and a higher rate of later first 13Ds on these names than on matched names (a mechanism check that needs no returns). Doubt it if fewer than half of `A(t)` filers can be matched to a 13F filer; report the match rate.
- **Closest known factor / old idea:** old `dx_activism_threat` (0.28) predicted targets from fundamentals and peers. This reads the activists' own books.
- **Priority:** A. New information from a join nobody in the old library made; clear mechanism check.

#### OW81 · `ow_activist_underwater` — an activist sitting on a loss
- **Thesis:** An activist whose target trades well below its entry price cannot leave without admitting failure. It escalates, adds or finds a buyer, so the downside is defended.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** live 13D stakes (latest filing on 13D, `pct` ≥ 5, first filed within 3 years) with any `ACTFLAG` so far; close on the first filing's `event_date`; `P_i(t−1)`.
- **Construction:** `U_i(t)` = `P_i(t−1)`/`P_i(event_date)` − 1 (split-adjusted; if several stakes, the largest). Score = 1 where `U_i` ≤ −20% and the stake is live; 0 elsewhere.
- **Variants:** threshold −15% / −20% / −30%; only where the holder increased its stake since (OW70); with the opposite sign as the alternative hypothesis (a failing campaign keeps failing). Expect the stake-increase version strongest.
- **Predictions:** positive. The old slow drift result was negative, so the opposite sign is a live alternative; this is a two-sided test. Doubt the thesis if underwater stakes without increases under-perform.
- **Closest known factor / old idea:** old `dx_activist_13d_drift`.
- **Priority:** C.

#### OW82 · `ow_13g_to_13d_fast` — the first days after a passive holder turns active
- **Thesis:** A holder that already owns 5% and switches to 13D has decided to act. The old test held for months; the freshest part of the news is the first days, and what the holder says it wants.
- **Origin:** new at this horizon (the event is the old library's).
- **Type · horizon:** event · days
- **Inputs:** `switch` = `G_to_D`; flags; `known`.
- **Construction:** event for non-index holders. Value 1 + 0.5·1{`flag_board` or `flag_sale` or `flag_strategic`}; 0 if `flag_deal` and no `ACTFLAG`. `HOLD(·, known, H)`.
- **Variants:** *H* = 3 / 5 / 10 / 21; same-day (accepted before 15:30) against next-day events; with `flag_deal` events included. Expect *H* = 10 strongest.
- **Predictions:** positive, larger per event than OW67 (the holder already has scale). Doubt it if all of the old 63-252 session result came after day 21.
- **Closest known factor / old idea:** old `dx_stake_switch_exit` (0.88, 63-252 sessions).
- **Priority:** B.

#### OW83 · `ow_pack_anticipators` — funds that tend to be in targets before the 13D
- **Thesis:** Some funds repeatedly hold companies in the quarters just before an activist appears, whether through shared research or being tipped as part of the pack. Their new small-cap positions point to future targets.
- **Origin:** adapted from Brav, Dasgupta & Mathews, "Wolf pack activism" (from memory); the point-in-time hit record is new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** OW67 events with `known`; 13F holdings of non-`GIANT` filers in the quarter before each event; latest holdings (`SNAP`).
- **Construction:** a *hit* for filer *f*: it held the target with `NEW` or shares up at least 20% in the last quarter end before an OW67 event's `event_date`, and is not the 13D filer. Only 13F reports known by *t* count (a hit on a recent event appears once that quarter's report is public). `hits_f(t)` = hits over events with `known` in the 3 years before *t*; `rate_f` = `hits_f` / (number of `NEW` positions it opened in those years + 20). Anticipators = top 5% of `rate_f` among `ACT` filers with `hits_f` ≥ 3. `X_i` = Σ_anticipators `Own_fi`·1{`NEW` or shares up 20% in the latest quarter}, for stocks with no live 13D. Score = `X_i`/1%, capped at 3.
- **Variants:** top 5% / 10%; `hits_f` ≥ 3 / 5; all their holdings, not only fresh buys. Expect fresh buys, top 5%, strongest.
- **Predictions:** positive. Mechanism check without returns: these names should receive first 13Ds at a higher rate. Doubt it if `rate_f` does not persist from one 3-year window to the next.
- **Closest known factor / old idea:** old `dx_activism_threat`.
- **Priority:** C.

## F. Options in 13F

#### OW84 · `ow_hf_option_initiations` — new directional option positions of hedge funds
- **Thesis:** A hedge fund that opens a sizeable call position, or a put with no stock against it, is making a levered directional bet. The old test mixed these with market makers' inventories and with stale positions.
- **Origin:** Aragon & Martin (2012), "A unique view of hedge fund derivatives usage: safeguard or speculation?" (checked: option users show timing and selection skill).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `HO` rows (S1) and share rows by filer and quarter; ADV type; at `k(f, q)`.
- **Construction:** drop market-maker-like filers: option rows on more than 150 securities, or both PUT and CALL on more than half of their option names. For remaining `HF` filers (before 2011-Q4: `ACT`): a *new call* = CALL notional at *q* ≥ 0.5% of (`AUM_f` + option notional) and no CALL row at *q*−1; a *new naked put* = the same for PUT with no shares of the security held. `X_i` = Σ (new call notional − new naked put notional) / `MC_i`. Score = `z(X)` over non-zero names, `HOLD` 63 from `k`.
- **Variants:** hold 42 / 63 / 126; all non-market-maker filers; calls only; size floor 0.25% / 0.5% / 1%. Expect `HF`, 0.5%, hold 63 strongest.
- **Predictions:** positive. Stronger in the larger half (listed options are liquid there). Doubt it if new calls by filers who also cut their shares (stock replacement) drive the result with the wrong sign; split them out.
- **Closest known factor / old idea:** old `dx_own_13f_options` (0.20): level of calls minus naked puts over all active filers.
- **Priority:** B.

#### OW85 · `ow_hedge_changes` — a holder adds or removes a put against its own shares
- **Thesis:** A manager that buys puts on a stock it keeps holding is worried about something specific; one that lets the puts go while keeping the shares has stopped worrying. Both are informed views of downside risk.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** share rows and PUT rows per filer and security at *q*−1 and *q*; at `k(f, q)`.
- **Construction:** non-market-maker filers (OW84's filter). *Hedge added*: shares at *q* ≥ 80% of *q*−1 and a PUT row at *q* with notional ≥ 25% of the share value, none at *q*−1: value −`Own_fi`. *Hedge removed*: PUT row at *q*−1 as above, none at *q*, shares ≥ 80% kept: value +`Own_fi`. `X_i` = Σ values / 1%, capped at ±3. `HOLD` 63 from `k`.
- **Variants:** hedge added only; top-5 holders only; put notional floor 10% / 25% / 50%. Expect hedge added, 25%, strongest.
- **Predictions:** negative after hedges are added, positive after removal. Doubt it if added hedges cluster before known events (earnings) with no directional content; then it belongs with the conditioners (OWC11).
- **Closest known factor / old idea:** old `dx_own_13f_options`.
- **Priority:** C.

## G. N-PORT: mutual funds and ETFs (short history)

*All theses in this section are **short history**: N-PORT starts in 2019-09 and reports are known about two months after the report date, so tests run from 2020. Read them per year, not by pooled Sharpe. They use S10. Fund-level data adds three things 13F lacks: actual flows, staggered fiscal quarter ends (some fund reports become public every month) and short positions.*

#### OW86 · `ow_nport_fit_reversal` — reversal of cumulative flow-induced trading
- **Thesis:** Stocks bought because their holders received inflows, not because anyone chose them, are pushed above fair value; the excess unwinds over the following year or more.
- **Origin:** Lou (2012) (checked); Coval & Stafford (2007) (from memory). *Short history.*
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `nport_fit`: `fit`, `n_funds`, `known` per security and month.
- **Construction:** `CF_i(t)` = Σ of `fit` over months with `known` ≤ *t* and month end within the last 15 months, for names with `n_funds` ≥ 5 in at least 6 of those months. Score = −`z(CF)`.
- **Variants:** 6 / 12 / 24 months (24 only from 2022); `fit_value`/`MC` instead of `fit`; active funds only (recompute `fit` over `ACTF`, since index-fund flows are spread by cap weight and say little about relative pressure). Expect 12 months, active funds, strongest.
- **Predictions:** positive score-return relation. Doubt it if the most recent 3 months of `fit`, taken with a positive sign, dominate (flows persist; see OW87).
- **Closest known factor / old idea:** long-term reversal; OW24 (the 13F version with implied flows).
- **Priority:** B. Short sample for a slow effect.

#### OW87 · `ow_nport_flow_nowcast` — this month's fund flows, predicted from what is already known
- **Thesis:** Fund flows are persistent and chase recent performance, so the flow a fund is receiving now can be forecast from its last reported flows and its holdings' recent returns. The trading this expected flow forces has not happened yet.
- **Origin:** Lou (2012), expected flow-induced trading (checked); the daily nowcast from holdings is new. *Short history.*
- **Type · horizon:** drift · weeks
- **Inputs:** `nport_flows` (`flow_rate`, known with the report); latest known holdings per fund; daily returns through *t*−1.
- **Construction:** for each `ACTF` fund: `pf_j` = mean of its last 3 known monthly `flow_rate`. `pr_j(t)` = its holdings-based return over *t*−63 … *t*−1 minus the median across funds. Forecast `f̂_j(t)` = *a* + *b*₁·`pf_j` + *b*₂·`pr_j`, with coefficients from a pooled regression of monthly `flow_rate` on the same two variables measured as they were known 3 months before each flow month, fitted on fund-months known by the previous 31 December (first fit end of 2020; before that *b*₁ = 0.5, *b*₂ = 0.2, *a* = 0). `EF_i(t)` = Σ_j `sh_ji`·`f̂_j` / Σ_j `sh_ji` (at least 5 funds). Score = `resid(z(EF) | own 63-session return)`.
- **Variants:** persistence only (*b*₂ = 0); performance only; all funds including `IDX`; weight by fund ownership of the stock against `dv21`. Expect the full model on active funds strongest.
- **Predictions:** positive. Stronger for stocks where funds own a large multiple of daily volume. Doubt it if the performance-only variant is as good (then it is OW25 again).
- **Closest known factor / old idea:** momentum; OW25.
- **Priority:** B.

#### OW88 · `ow_nport_distressed_rebound` — stocks sold by funds in heavy outflow
- **Thesis:** A fund losing a tenth of its assets in a quarter sells what it holds. By the time the report is public the selling is two months old, and the stocks it dumped are due a rebound.
- **Origin:** Coval & Stafford (2007) (from memory). *Short history.*
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** per fund: the 3 monthly `flow_rate` of the report's quarter, `Δsh_ji`, `known`; stock `AR` over that quarter.
- **Construction:** distressed fund-quarter: Σ of the 3 `flow_rate` ≤ −10%, or `net_assets` down at least 30% against the previous report. `P_i` = Σ_distressed max(−`Δsh_ji`, 0)·price / (`dv63_i`·63), accumulated over reports with `known` in the last 63 sessions. Score = `z(P)`·1{the stock's `AR` over the sale quarter < 0}; 0 elsewhere.
- **Variants:** threshold −5% / −10% / −20%; without the negative-return condition; inflow mirror (forced buying, negative sign). Expect −10% with the condition strongest.
- **Predictions:** positive. Doubt it if distressed funds' sales keep under-performing after the report (outflows persist), in which case the sign flips and it merges with OW87.
- **Closest known factor / old idea:** OW23 (13F implied flows). Here flows are reported, not inferred.
- **Priority:** B.

#### OW89 · `ow_nport_rolling_mf_demand` — mutual-fund demand refreshed every month
- **Thesis:** Because funds' fiscal quarters are staggered, some active funds reveal their trades every month. A rolling total of active mutual-fund buying is fresher than the quarterly 13F picture and counts funds, not fund families.
- **Origin:** new (data-specific). *Short history.*
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `Δsh_ji` of `ACTF` funds with each report's `known`.
- **Construction:** `X_i(t)` = Σ over reports with `known` in the last 63 sessions of `Δsh_ji`·price / `MC_i`. Count version: `B_i`, `S_i` = funds raising / cutting shares by at least 5%; `HM_i` as in OW27. Score = `z(X)`.
- **Variants:** dollar version; count version; window 21 / 63; only reports known in the last 21 sessions (the newest third). Expect the count version, 63 sessions, strongest.
- **Predictions:** positive. Doubt it if the newest third carries no more information than the older two thirds.
- **Closest known factor / old idea:** OW27; old `dx_breadth_change`.
- **Priority:** B.

#### OW90 · `ow_nport_fund_best_ideas` — best ideas at the level of the fund, not the family
- **Thesis:** A 13F pools every fund of a family, which hides each manager's convictions. N-PORT shows each fund's own weights, where a best idea is visible.
- **Origin:** Cohen, Polk & Silli, "Best ideas" (from memory), which used fund-level holdings as here. *Short history.*
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `pct_nav`, `MC`, `σ63`; latest report per `ACTF` fund (`known`).
- **Construction:** tilt `tl_ji` = `pct_nav`/100 − `mc_i`/Σ_held `mc`. Conviction `cv_ji` = `tl_ji`·`σ63_i`² (the tilt a mean-variance manager would choose only with a high expected return). Best ideas = each fund's top 3 `cv`. `X_i` = (net assets of funds for which *i* is a best idea) / (net assets of `ACTF` funds holding *i*). Score = `z(X)`, for names held by at least 5 funds.
- **Variants:** top 1 / 3 / 5; plain tilt without the variance term; funds with at most 60 positions. Expect top 3 with the variance term strongest.
- **Predictions:** positive. Doubt it if it equals the 13F version (OW4) in the same years.
- **Closest known factor / old idea:** old `dx_best_ideas_conviction` (13F level, 0.28).
- **Priority:** B.

#### OW91 · `ow_nport_return_gap` — funds that beat their own disclosed holdings
- **Thesis:** A fund whose reported return exceeds the return of its last disclosed portfolio is adding value through trades we cannot see. Such funds' disclosed holdings are worth following.
- **Origin:** Kacperczyk, Sialm & Zheng (2008), "Unobserved actions of mutual funds" (from memory). *Short history.*
- **Type · horizon:** drift · 3-12 months
- **Inputs:** fund monthly returns (`nport_funds`), holdings of the previous report, daily stock returns; all known with the later report.
- **Construction:** for each month after a report: holdings return = Σ `pct_nav`-weighted total returns of the long equity positions, rescaled to the fund's equity share. Gap = reported return − holdings return. `RG_j` = mean gap over the last 12 known months (at least 9), for funds with equity share ≥ 80%. `rg_j` = percentile. `X_i` = Σ_j `rg_j`·`value_ji` / Σ_j `value_ji` over `ACTF` funds. Score = `z(X)`.
- **Variants:** top against bottom quintile only; 6 / 12 months; gap net of the fund's expense drag (subtract the median gap). Expect top-bottom, 12 months, strongest.
- **Predictions:** positive, small. Doubt it if the gap is dominated by fees and cash (it should then be about the same for all funds).
- **Closest known factor / old idea:** OW1 (skill by trades).
- **Priority:** C. Needs 12 months of history inside a four-year sample.

#### OW92 · `ow_nport_fund_shorts` — stocks that registered funds are short
- **Thesis:** Long-short mutual funds disclose their shorts position by position, which hedge funds never do. A stock several such funds are short has been singled out by professional short sellers.
- **Origin:** new (data-specific: `payoff` = short). *Short history.*
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `payoff`, `value`, latest report per fund (`known`).
- **Construction:** `SF_i` = Σ over funds of short `value_ji` / `MC_i`; `ns_i` = number of funds short. Score = −`z(SF)` for names with `ns_i` ≥ 2, else 0.
- **Variants:** `ns_i` ≥ 1 / 2 / 3; the change in `SF` between consecutive reports (new shorts); short value against the same funds' long value in the stock. Expect new shorts with `ns_i` ≥ 2 strongest.
- **Predictions:** negative for shorted names. Doubt it if nearly all short rows are index or ETF hedges in mega caps (then restrict to ranks 200 and below).
- **Closest known factor / old idea:** short interest (short-selling cluster); this identifies the shorter's type.
- **Priority:** C.

#### OW93 · `ow_nport_fiscal_dressing` — window dressing on each fund's own reporting date
- **Thesis:** Funds tidy their books before the holdings they must publish: losers out, winners in. Reporting dates differ by fund, so each month-end has its own set of funds dressing, and we know which stocks they hold.
- **Origin:** adapted from Lakonishok, Shleifer, Thaler & Vishny (1991), "Window dressing by pension fund managers" (from memory); fund-specific reporting cycles are the new part. *Short history.*
- **Type · horizon:** event · days
- **Inputs:** each fund's past `report_date` cycle; latest known holdings; stock returns through *t*−1.
- **Construction:** a fund *reports at month-end m* if its last two known reports fall 3 and 6 months (to the month) before *m*, or 3 months before with a known later one absent. `DS_i(m)` = Σ over `ACTF` funds reporting at *m* of `value_ji` / `MC_i`. `r_i` = the stock's `AR` over the 55 sessions to *t*−1; loser = bottom quintile, winner = top quintile of the universe. In the last 5 sessions of *m*: score = `z(DS)`·(1{winner} − 1{loser}). In the first 5 sessions of *m*+1: the opposite sign. Zero otherwise.
- **Variants:** window 3 / 5 / 8 sessions; loser leg only; only months that are the fund's fiscal year end (the 12-month cycle, once two years of reports exist). Expect the loser leg, 5 sessions, strongest.
- **Predictions:** losers held by reporting funds fall into the month-end and rebound after; winners the reverse. Doubt it if stocks held by funds *not* reporting that month show the same pattern (the placebo).
- **Closest known factor / old idea:** old `dx_qend_window_dressing` (0.69, calendar quarters, 13F holders).
- **Priority:** B.

#### OW94 · `ow_nport_distribution_season` — funds that must fund year-end distributions
- **Thesis:** Funds with large realised gains pay them out in December. Managers raise cash beforehand, and investors hold off buying until after the record date, so such funds are net sellers in November and early December.
- **Origin:** new. *Short history.*
- **Type · horizon:** event · weeks
- **Inputs:** `nport_funds` monthly reinvestment flows (known with the report); net assets; latest holdings.
- **Construction:** `dr_j` = last December's reinvestment / the net assets reported before it (a persistent trait of high-turnover, high-gain funds), required ≥ 3%; and the fund's holdings-based return for the current year to 31 October > 0. `X_i` = Σ_j `dr_j`·`sh_ji` / Σ_j `sh_ji` over `ACTF` funds. From 1 November to 15 December: score = −`z(X)`. First 10 sessions of January: +`z(X)`. Zero otherwise.
- **Variants:** without the January leg; `dr_j` ≥ 5%; weight by fund ownership against `dv21`. Expect the November-December leg strongest.
- **Predictions:** negative into mid-December, rebound in January. Only three or four seasons in sample: read each year. Doubt it if the sign differs across seasons.
- **Closest known factor / old idea:** old `dx_tax_loss_owner_calendar` (0.23), turn-of-year effects.
- **Priority:** C.

---

## Conditioners

*Variables that may not predict returns alone but should change how strongly other signals work. Same fields as a thesis, without a sign prediction. All use `SNAP` unless stated; each is a per-stock, per-day value for the later model.*

#### OWC1 · `owc_passive_share` — share of the company held by index-like holders
- **Why:** Passive holders do not respond to price, so the float that sets prices is smaller and flows move prices more.
- **Origin:** adapted from Ben-David, Franzoni & Moussawi (2018), "Do ETFs increase volatility?", and Pavlova & Sikorskaya, "Benchmarking intensity" (from memory).
- **Inputs:** `IO_i[GIANT]`; from 2020 also Σ `value_ji` of `IDX` funds / `MC_i` (N-PORT, *short history*).
- **Construction:** `PS_i` = `IO_i[GIANT]`; active float `AF_i` = 1 − `PS_i` − Σ `pct`/100 of live non-index 5% stakes (S9), floored at 0.05. Use `PS` and 1/`AF`.
- **Variants:** N-PORT `IDX` share; 4-quarter change in `PS`.
- **Should strengthen:** short-term reversal, flow and pressure signals (OW25, OW46-OW50), index-event effects. **Should weaken:** slow information-diffusion signals in the largest names.

#### OWC2 · `owc_transient_share` — share of active ownership held by fast traders
- **Why:** Short-horizon holders react quickly and trade on momentum; anomalies tied to over-trading are stronger in their stocks.
- **Origin:** Cremers & Pareek (2015), "Short-term trading and stock return anomalies" (from memory); Bushee (1998).
- **Inputs:** `IO_i[TRANSIENT]`, `IO_i[ACT]`; alternatively the `Own`-weighted mean `DUR_f` of holders (stock duration).
- **Construction:** `IO_i[TRANSIENT]` / (`IO_i[ACT]` + 0.01); stock duration = Σ_f `Own_fi`·(quarters *f* has held *i*) / Σ_f `Own_fi`.
- **Variants:** `HF` share of `IO[ACT]`.
- **Should strengthen:** momentum, short-term reversal, reaction to earnings and news (larger first move, less drift), OW53. **Should weaken:** post-event drift.

#### OWC3 · `owc_holder_distraction` — the holders are busy elsewhere
- **Why:** When a stock's main holders have extreme moves in unrelated industries of their books, they pay less attention to it; news is absorbed more slowly and management is watched less.
- **Origin:** Kempf, Manconi & Spalt (2017), "Distracted shareholders and corporate actions" (checked).
- **Inputs:** holdings (`SNAP`); `sic2` returns over the last 21 and 63 sessions.
- **Construction:** industry shock `IS_s` = 1 if `sic2` group *s* has the highest or lowest 63-session return among groups. Filer distraction `d_f` = Σ over groups *s* other than sic2(*i*) of (weight of *s* in *f*'s book)·`IS_s`. `Dis_i(t)` = Σ_f `Own_fi`·`d_f` / Σ_f `Own_fi`, over non-`GIANT` filers.
- **Variants:** 21-session shocks; top-5 holders only.
- **Should strengthen:** post-earnings and post-news drift, insider-trade signals, slow fundamental signals. **Should weaken:** immediate event reactions.

#### OWC4 · `owc_fragility` — concentrated holders with volatile, correlated flows
- **Why:** A stock owned by a few holders whose trading needs are large and move together has non-fundamental volatility ahead.
- **Origin:** Greenwood & Thesmar (2011), "Stock price fragility" (checked).
- **Inputs:** `Own_fi`; each filer's `FL_f` history (OW23) over 12 quarters; from 2020, fund `flow_rate` (N-PORT).
- **Construction:** `G_i` = *o*ᵀ Ω *o*, with *o* = the vector of `Own_fi` of the stock's 50 largest holders and Ω = the covariance matrix of those filers' `FL_f` over the last 12 quarters (off-diagonal terms shrunk by half). Use √`G_i`.
- **Variants:** diagonal Ω only; N-PORT funds with reported flows.
- **Should strengthen:** all pressure and flow signals, reversal after large moves; a predictor of volatility for risk scaling.

#### OWC5 · `owc_crowding_dtl` — days of volume the hedge-fund crowd would need to leave
- **Why:** The same hedge-fund ownership is harmless in a liquid stock and dangerous in an illiquid one.
- **Origin:** new as built (crowding literature; Sias, Turtle & Zykaj 2016, checked, find crowds are not generally destabilising, so this is a conditioner, not a thesis).
- **Inputs:** `V_fi` of `HF` filers (before 2011-Q4: `CONC` ∩ `TRANSIENT`), price-updated to *t*−1; `dv63`.
- **Construction:** `DTL_i(t)` = Σ_f `V_fi`·`P_i(t−1)/P_i(q)` / `dv63_i`; use log(1 + `DTL`), ranked within market-cap decile.
- **Variants:** number of `HF` holders instead of value.
- **Should strengthen:** pressure signals on the downside, stress-regime signals, OW47. **Should weaken:** momentum in stress regimes.

#### OWC6 · `owc_holder_churn` — how fast the holder base is turning over
- **Why:** High turnover of the holder list means disagreement and fresh attention.
- **Origin:** new.
- **Inputs:** `Arr_i`, `Dep_i` (OW30).
- **Construction:** `Arr_i` + `Dep_i`, mean over the last 2 quarters.
- **Should strengthen:** momentum and news drift (attention is high but views differ). **Should weaken:** slow value-type signals.

#### OWC7 · `owc_holdings_staleness` — age of the ownership picture
- **Why:** Every holdings-based signal decays as the snapshot ages, and the filing season itself changes behaviour.
- **Origin:** new.
- **Inputs:** `period` and `known` of the reports in use; the calendar.
- **Construction:** `age_i(t)` = `Own`-weighted mean calendar days since the period end of the reports used for stock *i* (`ROLL`); `season(t)` = 1 in the 10 sessions around each 45-day deadline.
- **Should strengthen:** nothing directly; it should scale every signal in sections A-D (weights fall with age) and mark the days when disclosure effects (section D) are live.

#### OWC8 · `owc_monitoring_weight` — how much the stock matters to its holders
- **Why:** Holders watch their large positions. A stock that is a top position for the owners of most of its shares is closely monitored and quickly priced.
- **Origin:** Fich, Harford & Tran (2015), "Motivated monitors" (from memory).
- **Inputs:** `w_fi`, `Own_fi`; `SNAP`.
- **Construction:** `MW_i` = Σ_f `Own_fi`·1{*i* is in the top 10% of *f*'s positions by weight} / `TotIO_i`.
- **Should weaken:** drift after news and earnings, mispricing signals. **Should strengthen:** governance-related events (13D outcomes).

#### OWC9 · `owc_shorting_supply` — residual institutional ownership and breadth
- **Why:** Institutions supply the shares that short sellers borrow. Where they own little, overpricing cannot be corrected.
- **Origin:** Nagel (2005) (from memory).
- **Inputs:** `RIO_i` (OW42); `e_i` (OW41).
- **Construction:** as in OW42 and OW41.
- **Should strengthen:** every signal's short leg (overpricing signals: issuance, accruals, high volatility, lottery features), where `RIO` is low.

#### OWC10 · `owc_block_float` — stock locked up in 5% blocks
- **Why:** Large blocks reduce the tradable float and signal monitored management.
- **Origin:** new.
- **Inputs:** live stakes (S9: latest filing per stake within 500 days, `pct` ≥ 5), non-index holders.
- **Construction:** `BF_i` = Σ `pct`/100, capped at 0.9; `nb_i` = number of live blocks; a flag for a live 13D with `ACTFLAG` (activist present).
- **Should strengthen:** liquidity and pressure effects, takeover-related signals. The activist flag should change the reaction to bad earnings and to capital-allocation news.

#### OWC11 · `owc_option_straddle_holders` — directional managers holding both puts and calls
- **Why:** A non-market-maker that holds both sides expects a large move without knowing its direction.
- **Origin:** Aragon & Martin (2012) (checked: option positions predict volatility).
- **Inputs:** `HO` rows of non-market-maker filers (OW84's filter); `SNAP`.
- **Construction:** `ST_i` = number of such filers with both a PUT and a CALL row on *i*; plus total option notional / `MC_i`.
- **Should strengthen:** event signals around earnings and catalysts, volatility-timing; **should weaken:** low-volatility-type signals for that name.

#### OWC12 · `owc_sole_vote_share` — shares whose holder also votes them
- **Why:** Shares held with sole voting authority belong to engaged owners; shares with none are held for clients or lent. The mix says how contestable the company is.
- **Origin:** new (data-specific: `vote_sole`, `vote_none`).
- **Inputs:** `vote_sole`, `vote_shared`, `vote_none` on share rows (XML era).
- **Construction:** `VS_i` = Σ `vote_sole` / Σ (`vote_sole` + `vote_shared` + `vote_none`) over non-`GIANT` filers; its 2-quarter change.
- **Should strengthen:** activism and governance events (OW67-OW73). Low conviction; cheap to compute.

#### OWC13 · `owc_holder_leverage` — leverage of the stock's hedge-fund holders
- **Why:** Levered holders must sell in drawdowns.
- **Origin:** new (ADV `raum` against 13F value).
- **Inputs:** `LEV_f` (OW46), `Own_fi` of `HF` filers.
- **Construction:** `HL_i` = Σ_f `Own_fi`·percentile(`LEV_f`) / Σ_f `Own_fi` over `HF` filers, times `IO_i[HF]`.
- **Should strengthen:** pressure and crowding signals, reversal after market shocks.

#### OWC14 · `owc_holder_skill_level` — average skill of the holder base
- **Why:** Where holders are skilled, public news is priced quickly and remaining mispricing is smaller.
- **Origin:** the old `dx_skill_weighted_own` (0.81), reused as a state variable.
- **Inputs:** `sk_f`, `Own_fi`.
- **Construction:** Σ_f `sk_f`·`Own_fi` / Σ_f `Own_fi` over `ACT` filers with a skill value.
- **Should weaken:** anomaly signals (both legs). **Should strengthen:** signals that follow informed trades (insider, short interest agree with holders).

#### OWC15 · `owc_institutional_disagreement` — institutions split between buyers and sellers
- **Why:** Many buyers and many sellers at once means views differ; with short-sale limits, disagreement biases prices upward and slows the response to news.
- **Origin:** adapted from Diether, Malloy & Scherbina (2002) (from memory), with trades instead of forecasts.
- **Inputs:** `B_i`, `S_i` (OW27); Σ |`τ_fi`| and |Σ `τ_fi`| over `ACT`.
- **Construction:** `DG_i` = 1 − |Σ_f `τ_fi`| / Σ_f |`τ_fi`| (1 = perfectly offsetting trades), with gross trading Σ |`τ_fi`| as a second input.
- **Should strengthen:** momentum, post-earnings drift, overpricing signals where `RIO` is low.

#### OWC16 · `owc_nport_fund_liquidity` — funds holding more of a stock than they can sell (short history)
- **Why:** Open-ended funds promise daily liquidity. A stock held by funds whose positions are many days of volume, and whose flows are volatile, is exposed to their redemptions.
- **Origin:** adapted from Chen, Goldstein & Jiang (2010), "Payoff complementarities and financial fragility" (from memory).
- **Inputs:** `value_ji`, fund `flow_rate` history, `dv63`.
- **Construction:** `FLQ_i` = Σ_j `value_ji`·(standard deviation of fund *j*'s monthly `flow_rate`, at least 9 months) / `dv63_i`, over `ACTF` funds.
- **Should strengthen:** OW87, OW88, reversal after sell-offs.

---

## Cross-source ideas

*Ideas that need another cluster's data. Brief on purpose; the cross-source agent works these out.*

1. **Capital-gains overhang × earnings news** (earnings): Frazzini's main result is that drift after a surprise is strongest when the holders' unrealised gain (OW38) has the same sign as the news. Interact `CGO` with the earnings surprise.
2. **Institutional exits before bad earnings** (earnings): top holders' cuts (OW32, OW33) disclosed in the 30 sessions before a release should predict the surprise.
3. **Smart holders against short sellers** (short selling): skilled-manager buying (OW1) while short interest rises marks a disagreement between two informed groups; the old `dx_arb_net_position` netted hedge-fund holdings against short interest with a thin sample. Over-ownership (OW37) should be validated against short interest from 2018.
4. **Insiders and institutions on the same side** (insider trades): insider buying in a quarter when proven managers also enter; insiders selling to institutions (transfer to less informed holders).
5. **13D follow-through in filings** (filings and events): proxy fights, 8-K item 5.02 departures and item 1.01 agreements after a 13D; secondary offerings by a sponsor (OW36) from registration statements; merger terms to remove merger-arbitrage 13Ds and confidential positions (OW64, OW71).
6. **Activism vulnerability** (fundamentals): undervalued, cash-rich, under-levered firms held by `A(t)` activists below 5% (OW80) or by anticipators (OW83).
7. **Issuance absorbed by whom** (fundamentals): share issuance taken up by skilled holders against issuance taken up by breadth of new unskilled holders.
8. **Passive share × index events** (dividends and index events): the reaction to additions, deletions and share-count rebalances should scale with OWC1.
9. **Pressure in funding stress** (macro and ETFs): the levered-holder pressure (OW46) and the redemption calendar (OW47) conditioned on VIX, credit spreads and funding spreads; daily ETF flows as a same-day proxy for the fund flows that N-PORT shows two months late (OW87).
10. **Holder distraction × news** (news, earnings): OWC3 as the conditioner for news and earnings drift.
11. **Coverage and discovery** (analyst actions): analyst initiations following institutional discovery (OW31) and the reverse; downgrades after a top holder's exit.
12. **Corporate toeholds through the supply chain** (company links): a CO-type 13D/13G filer (OW74) that is a customer, supplier or industry peer of the target is far more likely a bidder.
13. **Common holders and economic links** (company links): the co-trading graph (OW51) against the supply-chain and peer graphs: pairs linked by both, or only by holders.
14. **Retail on the other side** (price and volume, intraday retail flow): institutional selling absorbed by retail (falling `TotIO` with rising retail share of volume).
15. **Attention to 13F reveals** (news, alternative data): news coverage or page views of the stock on the disclosure day separate noticed reveals (OW63, fade) from unnoticed ones (OW57, drift).

## Open questions and data we lack

**Unclear or inconsistent in the card and brief**
- **N-PORT frequency.** The card says "one row per fund × month × security". The code (`nport.py`) says only each fund's *fiscal-quarter-end* report is public (the first two months stay non-public); flows are monthly. The theses assume the code is right. If monthly holdings exist, OW89 and OW93 become stronger.
- **`nport_fit` timing.** A month's `fit` is complete only when the last contributing fund has reported; its `known` is the latest contributing filing. A point-in-time partial `fit` (funds known so far) would be more useful for OW87.
- **`NOADV` is a mix.** About 40% of 13F filings have no ADV match; the card says banks, insurers and pension funds, but unmatched advisers are in there too. A flag separating "not an adviser" from "adviser, not matched" would sharpen OW21.
- **`switch` values.** The card documents only the 13G-to-13D switch; the code also sets `D_to_G` (used in OW78).
- **Text era.** Whether `amendment_type`, confidential-treatment fields and voting columns exist for 2004-2013 is not stated on the card (the code derives `amendment_type`; voting columns are null). OW64 and OW65 assume the XML era unless these exist.
- **The prompt mentions a table of agents in the brief;** this brief has none (one agent), which is fine.

**Data that would make this cluster more useful**
- **Acceptance times for 13F filings** (from the EDGAR index, as for 13D/G). Today `known` is the session after the filing date, which gives away up to a day on every theme in section D.
- **A split-adjustment factor and point-in-time shares outstanding** per security and quarter end, so that share changes (S4) and `TotIO` (OW37) do not depend on value/price approximations.
- **The 13F "other managers" table**, to remove double counting directly instead of the `SOLE` approximation.
- **13D details not yet parsed:** the rule a 13G is filed under (13d-1(b), (c) or (d): institution, passive investor, pre-IPO holder), the Item 5 table of trades in the last 60 days (dates and prices, which give the activist's true cost and buying speed), Item 3 source of funds, and exhibits (letters to the board).
- **A CIK link between 13D/G filers and 13F filers** (fund vehicles often file 13D under a different CIK from the adviser's 13F). OW56, OW76, OW80 and OW83 depend on it.
- **N-PORT fund metadata:** fund name, index-fund and ETF flags, fiscal year end, and a series-to-adviser link to the 13F filer (to split a family's 13F into funds and separate accounts).
- **More of Form ADV:** fiscal year end, office location (local holders), client types, performance-fee flag, gross asset value by private fund, and the prime brokers and custodians listed in Schedule D 7.B.(1) (funds sharing a prime broker de-lever together).
- **Fund-level cash:** N-PORT rows other than common equity are dropped, so a fund's cash buffer can only be inferred from net assets minus equity value.
- **Missing by nature:** short positions of 13F filers, intra-quarter trades, and Form PF.

## Removed or merged in the second pass

| First-pass idea | What happened | Why |
|---|---|---|
| `known_activist_follow` | removed | The list is hindsight by construction; replaced by OW73. |
| `guru_clone` (copy named famous managers) | removed | Choosing names is look-ahead; replaced by OW1 and OW58. |
| `pre_filing_front_run` (trade before a 13F is public) | removed | Look-ahead that cannot be fixed. |
| `intra_quarter_round_trips` | removed | Invisible in quarter-end snapshots. |
| `local_holder_bias` | removed | No holder location on the card (see open questions). |
| `price_floor_mandate` (funds dropping stocks under $5) | removed | The universe floor is $5; nothing to test. |
| `sector_flow_rotation` (13F and N-PORT) | removed | Industry neutralisation removes it. |
| `restatement_corrections` | removed | No story; restatements are error fixes. |
| `value_total_mismatch` | removed | A data-quality check, not an alpha. |
| `activist_option_positions` | removed | No link between 13D filers and option rows beyond OW84. |
| `nport_family_vs_fund_gap` | removed | Needs a fund-to-adviser link the card does not have. |
| `io_level_plain` | removed | A known factor that adds nothing; kept as residual ownership (OW42). |
| `breadth_change_plain` | removed | Exact repeat of old `dx_breadth_change`; OW30 splits it. |
| `benchmark_intensity_plain` | removed | Exact repeat of the old idea; OWC1 keeps the variable. |
| `hf_qend_mark_plain` | removed | Exact repeat; OW47 tests a different quarter-end mechanism. |
| `tax_loss_owner_calendar` | removed | Exact repeat; OW94 is the fund-level relative. |
| `skill_weighted_own_level` | merged | Into OW19 (variant c) and OWC14. |
| `best_ideas_all_filers` | merged | Into OW4 (the old construction is its comparison). |
| `mf_slow_pressure` (63-session mutual-fund pressure) | merged | Into OW25 (variant d). |
| `disclosed_exit_fast` | merged | Into OW33 (short `H` variants). |
| `size_at_first_sight` | merged | Into OW13 (variant). |
| `13g_exit_block` | merged | Into OW76 (drops below 5% are negative `Δpct`). |
| `dumb_money_3yr` | merged | Into OW24 (*n* = 12). |
| `stale_activist_overhang` | merged | Into OW78 (variant). |
| `peer_fund_second_order_pressure` | merged | Into OW46; the two-step version adds little. |
| `nport_fund_closure` | merged | Into OW88 (net assets down 30%). |
| `nport_dumb_money` | merged | Into OW86 (24-month variant). |
| `hf_new_entries_plain` | merged | Into OW2 (`HF` filter) and OW20. |
| `dedicated_owner_change` | merged | Into OW8 (variant c) and OW40. |
| `skill_upgrade_of_holder_base` | merged | Into OW19 (variant c). |
| `index_share_rebalance` | moved to cross-source | Needs index and share-count events (item 8). |
| `short_utilisation`, `arb_net_position` | moved to cross-source | Need short-interest data (item 3). |
| `activism_threat_fundamentals` | moved to cross-source | Needs fundamentals (item 6). |
| `crowded_exit_dtl` | moved to conditioners | Literature says crowds are not destabilising on average (OWC5). |
| `holder_distraction` | moved to conditioners | Works through other signals (OWC3). |
| `fragility` | moved to conditioners | Predicts volatility, not returns (OWC4). |
| `passive_share` | moved to conditioners | Mechanical; changes other signals (OWC1). |
| `voting_authority_shift` | moved to conditioners | Weak story as a signal (OWC12). |
| `option_straddle` | moved to conditioners | No direction (OWC11). |
