# Daily ideas, group EV2: insiders, filings, news (second pass)

In-sample only (2012-2019, evaluator window `is`); the 2020-21 pseudo-holdout was not opened, and the EV2 data builders read nothing filed after 2019. Ideas from `docs/daily_ideas/fundamental_alt.md`. Code: `src/veyra/research/alphas/dx/ev2_*.py` (registrations and grids) and `dx/_ev2_*.py` (builders); tests in `tests/test_dx_ev2.py`; caches in `data/research/dx_ev2/`.

**Scope note.** EV2 was asked to build IN2, IN4, IN6, IN8-IN13, FB2, FB3, FB5, FB8 and NW5-NW8. All seventeen were already registered by the EV group (`ev_insider2.py`, `ev_insider3.py`, `ev_events2.py`, `ev_filing2.py`, `ev_news2.py`, `ev_news3.py`, all written before 22:35) and are being evaluated there, so EV2 skipped them (see "Not built"). EV2 instead built the catalogue ideas of the same themes that nobody had built: IN7 and FB6 (deferred by EV for data work) and EA16 (deferred by EV for time). It then built fourteen conditioned alphas, covering eleven of the interactions in section 4 of the catalogue and applied to EV's events and to library alphas, plus one diagnostic of EV's IN6. Interaction ids are `<base id>x4.<n>`, with n the interaction's number in section 4. Each interaction is judged first against the alpha it conditions (the "Cells" list gives the base alpha's numbers next to them); the brief's verdict rule is reported too, but for a conditioned library alpha it mostly reflects the base alpha.

**Headline.**
- No new stand-alone alpha clears the bar. FB6 is weak and redundant with short value; IN7 and EA16 are dead.
- Two interaction results are worth acting on:
  - EA15's edge sits in 10-Qs filed together with the release (4.5), not in later ones.
  - Without the defective residualisation (diagnostic below), IN6 sell clusters show a real edge: median gross 0.54, library-residual gross Sharpe 1.15.
- A no-news mask (4.10) improved the best peer-spread reversal slightly (1.55 to 1.59-1.66, rank) but did nothing for two other reversals, so it is not a general filter.
- One catalogue conjecture is clearly wrong: taking names with pending events out of the reversal book (4.11) cuts it from 1.55 to about 0.85.
- One defect found in EV's code: `dx_insider_sell_cluster` (IN6) is mostly 126-day momentum, a residualisation artefact (P&L correlation 0.89 with `mom_12_1`); details under 4.19. EV's NW4 uses the same residualisation of a score that is 0 for names without material news, so it may be partly affected (not checked).

**Protocol.** As in `ev_events.md`: each idea has one parameter with three values (short / base / long), fixed in code before any evaluation, crossed with the evaluator's `transform` (rank, z): six cells. The base alpha `dx_<idea>` is the base value with rank. Default neutralisation (industry + style) everywhere. Gross Sharpe at the evaluator's best EWMA half-life; net at 5 bps per side plus borrow. Verdicts by the brief's rule: **promising** = median gross Sharpe >= 0.5, min > 0 and base IC t >= 2; **spiky** = max >= 0.5 but median < 0.5 or min <= 0; **weak** = median in (0, 0.5); **dead** = median <= 0. R² >= 0.5 against the library flags redundancy. The z caveat of `ev_events.md` applies: for sparse event signals the 1st/99th-percentile winsorisation can clip one side away.

## Results

| id | name | data | grid (base) | SR gross med / min / max | base SR gross | base IC x100 (t) | base SR net | style-resid SR net | library-resid SR gross | turnover | style R² | R² vs library (adj.) | top library corr | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IN7 | `dx_insider_plan_redflag` | raw Form 4 footnotes + insider trades | h 60/120/240 (120) | -0.02 / -0.32 / 0.39 | -0.02 | 0.21 (1.1) | -0.30 | -0.19 | 0.64 | 3.2% | 0.06 | 0.28 (0.16) | hi52 -0.20 | **dead** |
| FB6 | `dx_reporting_opacity` | SEC company facts (raw, per filing) | k 2/4/8 (4) | 0.27 / 0.09 / 0.39 | 0.29 | 0.16 (2.1) | -0.10 | 0.00 | 0.29 | 2.2% | 0.35 | 0.53 (0.45) | value_composite -0.54 | **weak** (R² >= 0.5: redundant) |
| EA16 | `dx_ea_nowcast_links` | Benzinga revenue surprise + TNIC-3 graph | w 21/42/63 (42) | -0.06 / -0.23 / 0.42 | 0.42 | -0.14 (-1.0) | -0.61 | -0.60 | 0.50 | 17.9% | 0.05 | 0.26 (0.15) | ebit_ev -0.20 | **dead** |
| IN1x4.1 | `dx_insider_buy_drift_sw` | EV's IN1 events x size-rank weight | h 20/40/80 (40) | 0.25 / 0.19 / 0.42 | 0.24 | 0.64 (3.5) | -0.06 | -0.15 | 0.30 | 3.7% | 0.14 | 0.47 (0.38) | mom_resid -0.35 | **weak** (better than IN1 in 5/6 cells) |
| IN3x4.1 | `dx_insider_silence_sw` | EV's IN3 events x size-rank weight | h 30/60/120 (60) | 0.70 / 0.25 / 0.83 | 0.83 | -0.40 (-2.7) | 0.46 | 0.58 | 0.41 | 3.6% | 0.10 | 0.39 (0.29) | cash_prof 0.33 | **spiky (IC t < 2)**; worse than IN3 in 6/6 cells |
| IN3x4.15 | `dx_insider_silence_thru_ea` | EV's IN3 events + release dates | k 2/5/10 (5) | 0.68 / 0.65 / 0.72 | 0.71 | -0.58 (-3.5) | 0.34 | 0.52 | 0.38 | 3.2% | 0.08 | 0.39 (0.29) | cash_prof 0.32 | **spiky (IC t < 2)**; below IN3's h30/h60 |
| NWx4.11 | `dx_rev_pending_mask` | rx_sim_txt_rev1_vs + releases, deals, insider buys | w 3/5/10 (5) | 0.84 / 0.67 / 1.04 | 0.89 | 0.90 (6.0) | -0.66 | -0.96 | -0.99 | 24.4% | 0.47 | 0.91 (0.89) | rx_sim_txt_rev1_vs 0.93 | rule: promising; **rejected** (base alpha 1.55; redundant) |
| NWx4.10 | `dx_rev_material_mask` | rx_sim_txt_rev1_vs + Jev materiality + 8-Ks | m 1/2/3 (2) | 1.55 / 1.31 / 1.66 | 1.59 | 1.09 (7.6) | -0.16 | -0.38 | 0.18 | 27.6% | 0.47 | 0.97 (0.96) | rx_sim_txt_rev1_vs 0.97 | rule: promising; redundant (R² 0.97); a small gain on the base alpha's 1.55 |
| NW1x4.2 | `dx_jev_news_drift_short` | EV's NW1 flow | hl 1/2/4 (2) | 0.05 / -0.05 / 0.12 | 0.01 | 0.27 (3.0) | -0.47 | -1.07 | -0.58 | 3.7% | 0.47 | 0.70 (0.65) | mom_12_1 0.65 | **weak**; same as NW1 |
| EA1x4.7 | `dx_ea_surprise_opacity` | EV's EA1 surprise x FB6 | h 20/40/80 (40) | 0.31 / 0.15 / 0.48 | 0.48 | -0.16 (-1.3) | -0.14 | -0.18 | 0.05 | 9.3% | 0.03 | 0.34 (0.24) | combo_1245 0.21 | **weak**; +0.01 to +0.05 on EA1 per cell |
| IN6x4.19 | `dx_insider_sell_cluster_redact` | EV's IN6 events x CT ORDER | w 10/21/42 (21) | 0.64 / 0.40 / 0.79 | 0.51 | 0.36 (2.2) | 0.24 | -0.10 | 0.58 | 4.1% | 0.81 | 0.97 (0.97) | trade_size 0.93 | rule: promising; **artefact, redundant** (see note) |
| IN6x4.14 | `dx_insider_sell_cluster_offer` | EV's IN6 events x offerings/shelves | w 10/21/42 (21) | 0.58 / 0.41 / 0.70 | 0.51 | 0.36 (2.2) | 0.25 | -0.09 | 0.67 | 4.1% | 0.81 | 0.97 (0.97) | trade_size 0.94 | rule: promising; **artefact, redundant** (see note) |
| EA15x4.5 | `dx_cfo_surprise_late10q` | EV's EA15 events + release dates | h 20/40/80 (40) | 0.25 / 0.09 / 0.49 | 0.18 | -0.02 (-0.2) | -0.38 | -0.52 | -0.40 | 3.8% | 0.12 | 0.47 (0.39) | sue_rev 0.41 | **weak**; far below EA15 (see note) |
| EA1x4.4 | `dx_ea_return_busy` | library ea_return + announcement counts | a 0.5/1/2 (1) | 0.69 / 0.64 / 0.72 | 0.69 | 0.45 (3.7) | -0.12 | -0.29 | -0.26 | 8.0% | 0.25 | 1.00 (1.00) | ea_return 1.00 | rule: promising; **no gain** on `ea_return` (0.70); redundant |
| EA1x4.8 | `dx_ea_surprise_high` | EV's EA1 surprise + prices | h 20/40/80 (40) | 0.35 / 0.24 / 0.50 | 0.50 | -0.14 (-1.1) | -0.12 | -0.17 | 0.06 | 9.3% | 0.04 | 0.34 (0.24) | combo_1245 0.23 | **spiky**; +0.02 to +0.12 on EA1 per cell |
| NWx4.10b | `dx_rev_material_mask_fund` | rx_fund_rev1_style + Jev materiality + 8-Ks | m 1/2/3 (2) | 1.16 / 1.00 / 1.35 | 1.33 | 0.99 (6.0) | -0.19 | -0.38 | 0.06 | 28.0% | 0.50 | 0.97 (0.97) | rx_fund_rev1_style 0.98 | rule: promising; **no gain** on the base alpha (1.35) |
| NWx4.10c | `dx_rev_material_mask_newsgraph` | rx_news_rev1_nonews + Jev materiality + 8-Ks | m 1/2/3 (2) | 0.88 / 0.73 / 1.02 | 1.02 | 0.88 (6.1) | -0.44 | -0.57 | 0.07 | 22.0% | 0.40 | 0.99 (0.99) | rx_news_rev1_nonews 0.99 | rule: promising; **no gain** on the base alpha (1.06) |
| IN6-diag | `dx_insider_sell_cluster_plain` | EV's IN6 events | w 10/21/42 (21) | 0.54 / 0.44 / 0.65 | 0.52 | 0.36 (2.8) | -0.07 | 0.44 | 1.15 | 4.2% | 0.35 | 0.75 (0.71) | mom_resid -0.61 | **promising**, R² 0.75 (redundant flag; see note) |

Cells (gross Sharpe at the evaluator's best half-life):

- IN7: `__h60_rank` 0.32, `__h60_z` 0.39, `base` -0.02, `__h120_z` -0.01, `__h240_rank` -0.24, `__h240_z` -0.32
- FB6: `__k2_rank` 0.39, `__k2_z` 0.35, `base` 0.29, `__k4_z` 0.26, `__k8_rank` 0.09, `__k8_z` 0.10
- EA16: `__w21_rank` 0.23, `__w21_z` -0.08, `base` 0.42, `__w42_z` -0.03, `__w63_rank` -0.23, `__w63_z` -0.17
- IN1x4.1: `__h20_rank` 0.25, `__h20_z` 0.31, `base` 0.24, `__h40_z` 0.20, `__h80_rank` 0.42, `__h80_z` 0.19 (IN1: 0.14, 0.13, 0.22, 0.21, 0.29, 0.16)
- IN3x4.1: `__h30_rank` 0.77, `__h30_z` 0.68, `base` 0.83, `__h60_z` 0.72, `__h120_rank` 0.39, `__h120_z` 0.25 (IN3: 0.82, 0.71, 0.90, 0.81, 0.48, 0.45)
- IN3x4.15: `__k2_rank` 0.72, `__k2_z` 0.65, `base` 0.71, `__k5_z` 0.65, `__k10_rank` 0.71, `__k10_z` 0.65 (IN3 at h60: 0.90 rank, 0.81 z)
- NWx4.11: `__w3_rank` 1.04, `__w3_z` 0.82, `base` 0.89, `__w5_z` 0.69, `__w10_rank` 0.86, `__w10_z` 0.67 (base alpha `rx_sim_txt_rev1_vs`, rank: 1.55)
- NWx4.10: `__m1_rank` 1.66, `__m1_z` 1.56, `base` 1.59, `__m2_z` 1.47, `__m3_rank` 1.54, `__m3_z` 1.31 (base alpha, rank: 1.55)
- NW1x4.2: `__hl1_rank` -0.05, `__hl1_z` 0.12, `base` 0.01, `__hl2_z` 0.12, `__hl4_rank` -0.03, `__hl4_z` 0.09 (NW1: -0.12, 0.15, -0.00, 0.14, 0.01, 0.13)
- EA1x4.7: `__h20_rank` 0.42, `__h20_z` 0.15, `base` 0.48, `__h40_z` 0.17, `__h80_rank` 0.43, `__h80_z` 0.21 (EA1: 0.41, 0.12, 0.47, 0.12, 0.41, 0.17)
- IN6x4.19: `__w10_rank` 0.40, `__w10_z` 0.74, `base` 0.51, `__w21_z` 0.68, `__w42_rank` 0.61, `__w42_z` 0.79 (IN6: 0.42, 0.77, 0.52, 0.76, 0.64, 0.91)
- IN6x4.14: `__w10_rank` 0.41, `__w10_z` 0.60, `base` 0.51, `__w21_z` 0.56, `__w42_rank` 0.61, `__w42_z` 0.70 (IN6: as above)
- EA15x4.5: `__h20_rank` 0.09, `__h20_z` 0.23, `base` 0.18, `__h40_z` 0.27, `__h80_rank` 0.43, `__h80_z` 0.49 (EA15: 0.59, 0.69, 0.91, 0.91, 1.04, 1.01)
- EA1x4.4: `__a0.5_rank` 0.70, `__a0.5_z` 0.72, `base` 0.69, `__a1.0_z` 0.69, `__a2.0_rank` 0.68, `__a2.0_z` 0.64 (`ea_return`: 0.70)
- EA1x4.8: `__h20_rank` 0.43, `__h20_z` 0.24, `base` 0.50, `__h40_z` 0.24, `__h80_rank` 0.50, `__h80_z` 0.27 (EA1: 0.41, 0.12, 0.47, 0.12, 0.41, 0.17)
- NWx4.10b: `__m1_rank` 1.22, `__m1_z` 1.00, `base` 1.33, `__m2_z` 1.10, `__m3_rank` 1.35, `__m3_z` 1.08 (base alpha `rx_fund_rev1_style`, rank: 1.35)
- NWx4.10c: `__m1_rank` 1.02, `__m1_z` 0.73, `base` 1.02, `__m2_z` 0.73, `__m3_rank` 1.02, `__m3_z` 0.73 (base alpha `rx_news_rev1_nonews`, rank: 1.06)
- IN6-diag: `__w10_rank` 0.65, `__w10_z` 0.56, `base` 0.52, `__w21_z` 0.44, `__w42_rank` 0.51, `__w42_z` 0.56 (EV's IN6 with the residualisation: 0.42, 0.77, 0.52, 0.76, 0.64, 0.91)

For interactions on library alphas the base alpha has only its rank form in the registry, so compare rank cells with it.

R² vs library: OLS of the base cell's daily gross P&L (best half-life) on the gross P&L of the library alphas in the registry (no variants, no dx_), 2012-2019; adjusted R² in brackets (the same computation as `ev_events.md`). style-resid SR net: the evaluator's net Sharpe with the style part removed. library-resid SR gross: Sharpe of intercept + residual of that OLS (an in-sample fit on ~270 regressors, so on the low side).


## Notes per idea

### IN7 `insider_plan_redflag`
Built: the Rule 10b5-1 adoption (or amendment) date parsed from the Form 4 footnotes in the raw SEC insider data sets, 2006-2019. Patterns: "adopted / entered into / established / dated / amended ... on <date>". The date must follow the adoption word within 80 characters of the same sentence, in any of four date formats. That gives 120k Form 4s with a plan date and 374k plan-flagged sale lines. A plan is (issuer, owner, plan date). Its first observed sale is the earliest sale line in the first Form 4 that cites it. The plan is flagged when that sale came 0-30 days after the plan date (a short cooling-off, Larcker et al. 2021). Score: minus the number of flagged plans whose first Form 4 became known in the last h sessions. About 140 universe events a year. The catalogue's other two red flags were left out. "Single-trade plan" is only known after the plan ends, so it is not point-in-time. "Sale before that quarter's release" is only known at the release.
PIT: each event sits at the `known` session of the first Form 4 that cites the plan (15:30 ET rule, never before the filing date). The adoption date comes from that same filing. Tests check the regex on the common formats and the non-adoption cases, and check the dating on the table on disk.
*Result: dead* (gross Sharpe median -0.02, min -0.32, max 0.39; base IC t 1.1). The sign flips with the hold: the h60 cells are positive (0.32-0.39), h120 is about 0 and h240 is negative. A short cooling-off does not mark a lasting drift in this universe. About 19% of the 25.6k dated plans have a first observed sale within 30 days of the plan date (median gap 64 days), so the flag is not rare; it is uninformative here. The positive short-hold cells are worth no more than a note.

### FB6 `reporting_opacity`
Built: for every original 10-K and 10-Q filed up to 2019 (60k filings), from the raw SEC company facts: (a) the number of distinct standard XBRL tags the filing reports (dei left out), as reporting complexity; (b) the Benford first-digit deviation of the filing's USD values (each tag-period once, at least 50 values). The deviation is the mean absolute deviation over the nine digits divided by its sampling expectation for that many values, so it does not just fall with filing size; its rank correlation with the tag count is 0.07. Each is averaged over the firm's last k filings and carried for up to 252 sessions. Score = 0.5 minus the mean of the two daily cross-sectional percentile ranks. Size and industry are removed by the default neutralisation. The custom-tag share is missing (see "Not built").
PIT: a filing's measures enter at its acceptance session (15:30 ET rule; the day after the filing date when the acceptance time is unknown, 0.9% of filings). Company facts list each filing's own reported values, so a later restatement does not change an earlier filing's measures.
*Result: weak* (gross Sharpe median 0.27, min 0.09, max 0.39; base IC t 2.1). All six cells are positive. Shorter averaging (k2) is best and k8 is near zero: the current filing matters more than the firm's habit. Base R² 0.53 against the library, with value_composite at -0.54 and style R² 0.35 (leverage -0.44, btop -0.34, momentum +0.37). Opaque, complex filers are value-ish and levered, so much of the P&L is short value; flagged as redundant. Its use is more likely as a conditioner (section 4, interaction 7) than as a stand-alone book.

### EA16 `ea_nowcast_links`
Built: Benzinga revenue surprises (actual over consensus minus 1, clipped at ±50%, at the `known_best` session; EV's loader). For each name: the mean, over its TNIC-3 peers (10 nearest; `relations.from_links`) that released in the last w sessions, of their mean revenue surprise there. This is shrunk by n/(n+2) for n reporting peers and set to 0 once the name itself has released in the window. Names whose peers have not reported sit at 0. Revenue rather than EPS, and only before the name's own release, are what separate it from `rx_event_season_*` (peer EPS surprise and announcement returns over a window).
PIT: peer releases at `known_best`; graph periods from their `known` session. The consensus is not strictly point-in-time (Benzinga bulk edits; the same caveat as EA1).
*Result: dead* (gross Sharpe median -0.06, min -0.23, max 0.42; base IC t -1.0). Only the base cell (w42 rank, 0.42) and w21 rank (0.23) are positive. The z cells and the 63-session window are negative, and base IC is negative. Turnover is high (17.9%) because the score jumps as each peer reports and drops to 0 at the name's own release. Peers' revenue surprises do not forecast the name's returns before its own release once the peer announcement returns (already in `rx_event_*`) are public.

### IN1 x section 4.1 `insider_buy_drift_sw`, IN3 x 4.1 `insider_silence_sw`
Built: EV's IN1 and IN3 event panels (rebuilt with EV's builders and re-cached under dx_ev2), with each event's weight multiplied by a size-rank weight. The weight is 0 for the 100 largest universe names by market cap on the event session and rises linearly to 1 at rank 300. The catalogue proposes it because the intraday insider-purchase edge was zero in the top 100. The grids are EV's (h 20/40/80 and 30/60/120), so cells compare one to one with IN1 and IN3.
PIT: market cap from the point-in-time fundamentals layer at the event session.
*Result: weak* (gross Sharpe median 0.25, min 0.19, max 0.42; base IC t 3.5). Taking the 100 largest names out helps a little. It beats IN1 in 5 of 6 cells (median 0.25 against 0.18) and lifts base IC t from 2.9 to 3.5, as the intraday finding predicts, but the drift stays small.
*Result: spiky (IC t < 2)* (gross Sharpe median 0.70, min 0.25, max 0.83; base IC t -2.7). Worse than IN3 in every cell (by 0.05-0.20). The silence effect is not concentrated outside the largest names, so the size weight only throws events away.

### IN3 x section 4.15 `insider_silence_thru_ea`
Built: EV's IN3 silence events held from the event until k sessions after the name's next earnings release (8-K 2.02 or Benzinga, `ea_any`), at most 126 sessions, instead of a fixed window. The catalogue's recollection is that the silence effect sits at the next announcement (Hong & Li).
PIT: a release ends the hold only once it is known; the exit comes k sessions after it.
*Result: spiky (IC t < 2)* (gross Sharpe median 0.68, min 0.65, max 0.72; base IC t -3.5). Very stable across k (0.65-0.72) but below IN3's fixed 30-60 session holds (0.71-0.90). Holding to the next release is not better than a fixed window, so the "effect sits at the announcement" recollection is not supported here. The negative IC t has the same cause as in IN3 (sparse score, rank IC dominated by zeros).

### Reversal x section 4.11 `rev_pending_mask`
Built: the library's best gross reversal `rx_sim_txt_rev1_vs` (minus the vol-scaled residual against its 10-K text peers on the day; gross 1.55, net -0.22 in the registry), unchanged except that a name is out of the book (NaN) on sessions with a pending event. Pending means one of: an earnings release expected within w sessions (`rx/_event_build.expected`: it released in that window a year earlier and not in the last 40 sessions); a merger communication, merger proxy, third-party tender, tender response or going-private filing in the last 126 sessions; or an IN1-filtered insider purchase in the last 3 sessions. It is judged on the change against the base alpha, not on its own level, which is the base's.
PIT: every condition is known at t (filing `known` sessions; the expected-release flag uses only releases a year back and the last 40 sessions).
*Result by the rule: promising* (gross Sharpe median 0.84, min 0.67, max 1.04; base IC t 6.0). **The conditioning is rejected:** every cell is far below the untouched base alpha (1.55, the same construction without the mask). The mask removes 15% / 17.5% / 24% of universe name-days at w = 3 / 5 / 10 (deals alone 6.7%, insider purchases 0.4%, the rest expected releases), and those names carry a large share of the reversal. The catalogue's conjecture has the wrong sign. The intraday finding that "no news" is the right filter does not extend to pending scheduled events at the daily horizon. R² 0.91 against the library (the base alpha).

### NW1 x section 4.2 `jev_news_drift_short`
Built: EV's NW1 Jev news flow (its builder, re-cached under dx_ev2) with only the negative side kept: min(0, decayed flow). Names without negative flow sit at 0, so the book is short the bad-news names against the rest. Same grid as NW1 (hl 1/2/4). The intraday finding behind the interaction: Jev shorts 23.5 bp against 3.6 bp for longs.
PIT: as NW1 (Benzinga `known`, 15:30 rule; cached Jev scores, no new calls).
*Result: weak* (gross Sharpe median 0.05, min -0.05, max 0.12; base IC t 3.0). Indistinguishable from symmetric NW1 (median 0.07). At the daily horizon the short side of the Jev flow carries no more than the long side, unlike the intraday result. R² 0.70 (mom_12_1 0.65), as NW1.

### EA1 x section 4.7 `ea_surprise_opacity`
Built: EV's EA1 consensus EPS surprise at the release session, multiplied by (1.5 - o) for beats and (0.5 + o) for misses, where o is the FB6 opacity percentile (0 = most transparent, 1 = most opaque; k = 4 filings) known at that session, or 0.5 when unknown. Linear decay over h, the EA1 grid (20/40/80).
PIT: both inputs are known at the release session (FB6 from 10-K/10-Q acceptances).
*Result: weak* (gross Sharpe median 0.31, min 0.15, max 0.48; base IC t -1.3). Every cell is 0.01-0.05 above the matching EA1 cell: the direction the catalogue predicts, but far too small to matter.

### IN6 x section 4.19 `insider_sell_cluster_redact`
Built: EV's IN6 events (officer and director non-plan sales of at least 20% of the direct holding), counted twice when the firm obtained a CT ORDER (confidential treatment of contract terms) in the last 252 sessions; then IN6's own construction (minus the sum over w sessions, residualised on the 126-session return rank). Same grid as IN6 (10/21/42).
PIT: CT ORDER filings at their acceptance (`_ev_filing.form_panel`), Form 4s at `known`.
*Result by the rule: promising* (gross Sharpe median 0.64, min 0.40, max 0.79; base IC t 2.2), but **not a real result.** (1) Weighting the sell clusters twice in redacting firms changes nothing (every cell within 0.12 of EV's IN6, mostly lower). (2) More importantly, IN6 itself (and so this) is dominated by a construction artefact. EV's IN6 residualises a sparse score (zero for most names) on the 126-session return rank across the whole cross-section. That turns the zero names into a small multiple of minus the return rank, and the evaluator's rank / z transform then orders the whole book by it. Style R² is 0.81 and the correlation with `trade_size` (a momentum-redundant library alpha) is 0.93. **Flag for the EV group:** neutralise only among event names, or set non-event names back to 0 after residualising, before reading IN6's verdict.

### Reversal x section 4.10 `rev_material_mask`
Built: `rx_sim_txt_rev1_vs` as in 4.11, with a name out of the book on any session with a Jev article of materiality >= m (Jev's 0-3 scale; the cached scores, no new calls) or an 8-K known that session. The reversal then fades only no-news moves. Grid m 1/2/3. Judged against the base alpha.
PIT: articles and 8-Ks by the 15:30 rule, so a late-day article masks the next session, not the one it moved.
*Result by the rule: promising* (gross Sharpe median 1.55, min 1.31, max 1.66; base IC t 7.6). A small, consistent gain on the rank side. Rank cells 1.54-1.66 against 1.55 unmasked, IC t 7.6 against 7.35, base net -0.16 against -0.22, with 4-13% of name-days masked (m = 3 to 1). The z cells are lower (1.31-1.56). It is the same alpha (R² 0.97), so it is a refinement candidate for `rx_sim_txt_rev1_vs` rather than a new alpha. The strictest filter (m = 1, any article) is best, the opposite of the catalogue's "materiality, not presence" claim.

### Reversal x section 4.10, two more bases: `rev_material_mask_fund`, `rev_material_mask_newsgraph`
Built: the 4.10 mask (Jev materiality >= m or an 8-K that session, grid m 1/2/3) applied unchanged to two more library peer-spread reversals. `rx_fund_rev1_style` (style-kNN peers; gross 1.35, net -0.19) and `rx_news_rev1_nonews` (news co-mention peers, already limited to sessions without an article naming the stock; gross 1.06, net -0.43). Added after the first 4.10 result, to check whether the small gain generalises; each is its own trial.
*Results by the rule: promising* (fund: median 1.16, min 1.00, max 1.35; news graph: median 0.88, min 0.73, max 1.02), but **no gain on either base**. On `rx_fund_rev1_style` the rank cells are 1.22-1.35 against 1.35 unmasked. On `rx_news_rev1_nonews` they are 1.02 at every m against 1.06; that alpha already skips article days, so the mask removes little. The small 4.10 gain on `rx_sim_txt_rev1_vs` therefore does not generalise. Treat it as noise, not as a filter to roll out.

### IN6 x section 4.14 `insider_sell_cluster_offer`
Built: as 4.19, but the doubling applies when the firm had an offering or shelf registration (`events.parquet`) known in the last 126 sessions: management and the firm selling together.
PIT: offering and shelf filings at their `known` session.
*Result by the rule: promising* (gross Sharpe median 0.58, min 0.41, max 0.70; base IC t 2.2): the same artefact as 4.19 (`trade_size` 0.94, R² 0.97), and the doubling in issuing firms is slightly worse than plain IN6 in every z cell. Not a result.

### IN6 diagnostic `insider_sell_cluster_plain`
Not a new idea: a check on EV's IN6 after the artefact found under 4.19. Same events and grid (w 10/21/42), but without the residualisation on the 126-session return rank. Non-event names stay at 0, and momentum is left to the evaluator's default style neutralisation. This shows what the sell clusters themselves carry.
*Result: promising* (gross Sharpe median 0.54, min 0.44, max 0.65; base IC t 2.8), with R² 0.75 against the library (mom_resid -0.61). Without the residualisation the sell clusters carry a real edge of their own. Style R² falls from 0.81 to 0.35, the style-residual net Sharpe is 0.44, and the library-residual gross Sharpe is 1.15: the part the library does not explain is strong. The high R² comes from the expected anti-momentum load (insiders sell after run-ups, so shorting their clusters is partly short winners). Compared with EV's IN6 the cell Sharpes are similar or lower, but the P&L is now the insiders' and not momentum's. **EV's IN6 verdict should be read from this diagnostic, or from IN6 fixed as described under 4.19.**

### EA15 x section 4.5 `cfo_surprise_late10q`
Built: EV's EA15 events (seasonal CFO surprise over its own std, placed at the session the 10-Q/10-K value is available), dropped when an earnings release (`ea_any`) was known in that session or the 3 before, i.e. when the cash-flow statement arrived with the release. The rest are held h sessions, the EA15 grid (20/40/80). The catalogue's claim is that EA15 only adds information when the 10-Q comes later. Judged against EA15's cells.
PIT: as EA15 (`avail`); releases at their known session.
*Result: weak* (gross Sharpe median 0.25, min 0.09, max 0.49; base IC t -0.2). **The prediction fails, and the reverse is informative.** 55% of EA15 events (25k of 45k in 2012-2019) have the CFO available within 3 sessions of the release, i.e. the 10-Q came with it. Keeping only the late ones cuts every cell by 0.5-0.7 (base 0.18 against 0.91). So EA15's edge sits mostly in the concurrent filings: the drift after a cash-flow surprise that was public on release day. That reads as a slow reaction to the cash-flow statement inside the release package, not as a second event when the 10-Q comes later. It also means EA15 overlaps the announcement more than its name suggests (`sue_rev` 0.41 here, 0.47 for EA15).

### ea_return x section 4.4 `ea_return_busy`
Built: the library's `ea_return` (2-session market-relative announcement return, held 63 sessions) times 1 + a(b - 0.5). b is the percentile of the announcement session's count of universe announcements among the previous 252 sessions' counts. Busy days should carry more drift (Hirshleifer, Lim & Teoh 2009). Grid a 0.5/1/2; with a = 2 a quiet-day announcement gets weight near 0. Judged against `ea_return`.
PIT: the count of the announcement session is known at its close, and it is used from the next session, the first row `ea_return` is live.
*Result by the rule: promising* (gross Sharpe median 0.69, min 0.64, max 0.72; base IC t 3.7), but **no gain:** the cells equal `ea_return` (0.70) to within ±0.06, and the strongest tilt (a = 2) is the lowest. R² 1.00 against `ea_return`. No busy-day (investor distraction) effect at this horizon in this universe.

### EA1 x section 4.8 `ea_surprise_high`
Built: EV's EA1 surprise with beats multiplied by 0.5 + q, where q is the cross-sectional percentile of nearness to the 52-week high (log total-return price minus its 252-session maximum) at the close before the release. Misses are unchanged. Linear decay over h, the EA1 grid. The prediction (George, Hwang & Li 2018): good news near the high is under-reacted to.
PIT: price data through the prior close; the surprise at `known_best`.
*Result: spiky* (gross Sharpe median 0.35, min 0.24, max 0.50; base IC t -1.1). Better than EA1 in every cell (+0.02 to +0.12; median 0.35 against 0.29), most in the z cells. It is the clearest of the EA1 conditioners, in the direction George, Hwang & Li predict, but still small and with a negative base IC. Labelled spiky only because max = 0.50 and median < 0.5.

## Not built / deferred

| id | name | reason |
|---|---|---|
| IN2, IN4, IN6, IN8, IN9, IN10, IN11, IN12, IN13 | insider ideas | Already registered by the EV group (`ev_insider2.py`, `ev_insider3.py`, `ev_events2.py`); duplicates skipped. Results will be in `ev_events.md`. |
| FB2, FB3, FB5, FB8 | filing ideas | Already registered by EV (`ev_filing2.py`). |
| NW5, NW6, NW7, NW8 | news ideas | Already registered by EV (`ev_news2.py`, `ev_news3.py`). In any case EV2 made no Jev or OpenRouter calls; the LLM questions L1-L3 that NW6-NW8 would need are not run. |
| FB7 | `comment_letter_release` | Not point-in-time on disk. Checked: in `filings.parquet` and the quarterly EDGAR full index, UPLOAD letters and CORRESP replies carry their *letter* dates, interleaved within each review thread (letter, reply, letter ...). Nothing on disk records when EDGAR released them to the public, which is at least 20 business days after the review closes and often months later. Any fixed lag would be a guess that can look ahead. It needs the daily-index dissemination dates, which means downloading them. |
| EV8 | `vote_dissent` | Only 2,240 of the 12,921 item-5.07 8-Ks of 2012-2019 have text on disk (the intraday and overnight 8-K fetches, selected by acceptance time). The rest would have to be downloaded, and that is not allowed tonight. |
| EV6 | `sp500_eligibility` | Already built by the FL group as F1 `dx_sp500_queue` (eligibility proxies plus point-in-time membership; *dead*). |
| FB6 (custom-tag share) | part of `reporting_opacity` | The financial-statement-notes extracts on disk were cut to a fixed tag list, and their zips are deleted. Company facts hold only standard taxonomies. So the share of extension tags cannot be measured, and FB6 is built from the other two components. |
