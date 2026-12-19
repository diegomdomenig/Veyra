# AN1 · `rc_quiet_signed`: quiet upgrades and downgrades, both sides

*Round-2 implementation, 2026-12-19, on the rebuilt panel (2026-12-17/18). Code: new module `src/veyra/research/alphas/r2/analyst_actions.py` (LF endings; `FILE_TAGS` entry `r2/analyst_actions.py: an, nw, px` in `dashboard/alpha_map.py`). All names start with `r2_an1_rc_quiet_signed`. AN1 is the first of the analyst-actions theses, so the module opens with the shared G1-G7 helpers (section 0). Benzinga licence: analyst headlines are parsed in memory only, by the existing `r2_earnings.parse_rating` (imported, not copied). No headline or article text is printed, logged, quoted or stored. The disk caches hold ids, times, broker keys, action codes, target numbers and channel flags only, under the gitignored `data/research/u2000/r2_an/`. Nothing dated 2024 or later is read: both Benzinga tables are filtered on the publication time (New York, before 2024-01-01) before anything is collected.*

## 0. Shared helpers for the AN theses (read this first if you implement AN14, AN32-35, AN52, AN57, AN78, AN79)

**Tables (polars, built once).**
- `_bz_tables()` returns `(items, arts)`. Both are cached on disk (numbers only), keyed on the parser's source file and the two Benzinga files, and also held in a module-level memo.
  - `items`: one row per single-ticker article in the six analyst channels, published 2010-01-01 .. 2023-12-31 (New York). Columns: `id`, `security_id`, `ny` (naive New York time), `known` (Benzinga's 15:30-rule session, with the late-insert correction), and the parser fields `broker`, `action`, `pt_dir`, `pt_old`, `pt_new`.
  - `arts`: one row per article x security for articles with at most two tickers that are in none of the six analyst channels nor `analyst color`. Columns: `security_id`, `known`, `ny`, and `ern` (channel `earnings` or `guidance`).
  - Build time is about 11 s; reading the cache is under 1 s.
- `_it(c)` is the G1 item table `IT` on the panel, cached in the context and sorted by (k, cc, broker). Columns:
  - `cc` (company code: the same CIK means the same company), `col` (the tagged column), `k` (known row);
  - `broker` ("" = anonymous), `action`, `pt_dir`, `pt_new`, `pt_old`;
  - `ny` (latest) and `ny0` (first) publication time of the deduplicated group, `nrow` (raw rows merged);
  - `a` (+1 UP / −1 DN / 0), `e` (the signed item of G1);
  - `slot` (0 PRE, 1 INTRA, 2 LATE);
  - `news` and `ern` (the G7 article flags).
- **Rules in `_it`.**
  - **k** is the first session on or after Benzinga's `known`, never earlier than the 15:30 rule applied to `ny`.
  - **Deduplication** follows G1.
    - Broker rows are merged on (company, broker, k). The merged row keeps the latest row's fields. A null action, a zero `pt_dir` or a missing target is filled from the latest earlier row that has one.
    - Anonymous rows are merged on (company, k, action, `pt_dir`, `pt_new`).
    - The parser never sets an action without a broker, so every UP/DN row has a broker.
  - **`ny0`** (the first appearance) dates the slot and the news flags: "published earlier than the item" means before the item was first public.
  - **`news`**: an article from `arts` on the company, known in k−2 .. k and published before `ny0`. **`ern`** is the same test on the earnings/guidance articles.
- `_art_first(c)`: per (company, known row), the earliest publication time of any non-analyst article (`n_any`) and of the earnings ones (`n_ern`).

**Panels (seedable `ctx.get` keys).**
- `_items_panel(c, key, filt, val)`: the (T, N) sum of a polars expression `val` over the IT rows matching `filt`, at row k, on every column of the company. With `val=None` it counts the rows. Use one key per event class: these are the arrays to seed in leak checks.
- `_spread(c, df, values)`: the scatter behind it. It takes any frame with `k` and `cc`.
- **G3 returns.**
  - `_ar` and `_ar_on`: simple returns (suspect bars dropped) minus the equal-weighted member mean of the 2-digit SIC (8+ names, else all members). These are event rows: row k holds session k.
  - `_sig` and `_sig_on`: std over t−63 .. t−1 (40+ values), usable at t.
  - `_z`: ar / σ, clipped at ±6 (event rows).
  - `_z1530`: the industry-adjusted close(t−1) → 15:30 move over σ[t], usable at t.
  - `_move(c)`: G7 MOVE at row k.
  - `_small(c)`: ranks 1,001-2,000 by market cap at t−1.
- **G4 placement.**
  - `_place(x, H, "decay" | "hold")`: DECAY or HOLD from row k. Overlapping events are summed; the result is NaN where nothing is live.
  - `_min_live(c, s, 20)`: NaN on sessions with fewer than 20 live universe names.
- **G5 coverage.**
  - `_nb(c, life=252)`: distinct brokers with an item over k in t−251 .. t (key `r2an_nb252`).
  - `_ni(c, w)`: deduplicated items in the last w sessions.
- **G2 prices.**
  - `_cum(c)` is the cumulative split factor through t.
  - `_P(c) = close × cum`. **The catalogue's `close / cum` has the direction wrong**: with `split` = new shares per old share, it drops by split² at a split.
  - Checked on AAPL: on 2014-06-09 (7-for-1) close × cum goes 645.57 → 655.90, while close / cum goes 645.57 → 13.39. On 2020-08-31 (4-for-1) close × cum is continuous as well.
- **G6 targets.**
  - `_targets(c)` gives one row per IT item with a target. Its columns:
    - `T`: the target in P units;
    - `U`: the upside at issue;
    - `valid`: the target-to-price ratio is in [0.2, 5];
    - `T0`: the base chain, (a) the headline `pt_old`, else (c) the same broker's previous valid target on the company within 400 calendar days;
    - `dT`, `k0` and `gapP`.
  - On the session of a split, a target is read on whichever basis (before or after the split) is nearer the last close.
  - Route (b), the teaser and body text rule, is **not built**.
  - `_tp_book(c, A=126)` is the live target book in upside terms (each broker's target over the price of its tagged line, so share classes and splits cancel). It returns (T, N) arrays `TPn`, `IU` (median upside, clipped to [−0.9, 3], needs TPn ≥ 2), `IUmean`, `IUhi`, `IUlo` and `IUsd`. It takes about 12 s and well under 3 GB.
- **Sanity (2012-2021).**
  - Valid targets: 98-100% of items with a target.
  - `T0` found for 78% (2012, from the headline), 13-32% (2014-2018) and 42-64% (2019-2021, mostly route c).
  - Median |dT| is 0.09-0.18; the median upside at issue is 0.13-0.16.
  - Members with at least one live target: 71%; with at least two: 49%. IU p10/p50/p90: −0.08 / 0.10 / 0.43.
  - NB on members: median 4, p90 12.
- **Tips for later agents.**
  - Polars `median()` on a column with NaN sorts NaN last and returns an inflated median: filter `is_not_nan()` first.
  - `check_alpha` refuses disk writes, so `_bz_tables` keeps the tables in memory if the cache is missing during a leak check.
  - A new thesis needs only new `_items_panel` keys (and their seeds) on top of these.

**Parser yield by year** (raw `items`, before deduplication; New York publication year; 2010-2011 are history only; 2022-2023 not shown).

| Year | Rows | Broker found | Broker keys | Up | Down | Maintain | Initiate | No action | `pt_new` | `pt_old` |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010 | 13,871 | 42% | 914 | 1,027 | 1,056 | 1,734 | 580 | 68% | 4% | 0.8% |
| 2011 | 37,915 | 72% | 359 | 2,953 | 2,631 | 8,704 | 2,393 | 56% | 37% | 2.4% |
| 2012 | 43,575 | 92% | 414 | 4,779 | 6,436 | 17,982 | 5,495 | 20% | 63% | 38% |
| 2013 | 39,073 | 94% | 476 | 6,366 | 8,305 | 11,023 | 7,641 | 15% | 52% | 0.5% |
| 2014 | 25,731 | 83% | 415 | 5,233 | 5,174 | 4,695 | 5,798 | 19% | 46% | 0.7% |
| 2015 | 26,238 | 71% | 565 | 5,083 | 5,967 | 890 | 6,074 | 31% | 36% | 1.1% |
| 2016 | 28,557 | 68% | 668 | 4,528 | 6,593 | 2,249 | 5,710 | 33% | 31% | 1.0% |
| 2017 | 16,952 | 77% | 309 | 3,658 | 4,034 | 522 | 4,674 | 24% | 34% | 1.3% |
| 2018 | 23,297 | 85% | 281 | 4,162 | 4,066 | 6,371 | 5,030 | 16% | 57% | 1.6% |
| 2019 | 28,712 | 88% | 257 | 3,771 | 5,007 | 10,653 | 5,568 | 13% | 68% | 1.0% |
| 2020 | 42,898 | 94% | 224 | 4,566 | 4,408 | 26,386 | 4,824 | 6% | 87% | 0.4% |
| 2021 | 41,670 | 81% | 216 | 3,715 | 3,714 | 19,276 | 6,974 | 19% | 76% | 0.3% |

- **Agreement with the data card.** The yields match the card's 2012-2021 rows.
- **The 2021-Q2 format break is visible.** The broker share is 93-95% in every quarter from 2020-Q1 to 2021-Q1, then 85% in 2021-Q2 and 73-75% in Q3-Q4. The share without an action moves from 5-7% to 15% and then 25-27%.
- **2010 follows another headline format** (broker 42%, no action 68%). It is history only.
- **Against the old cache.** The old `r2_earnings/analyst_articles.parquet` has 369,689 rows through 2021; the new table has 368,489, every one of them in the old cache. The 1,200 missing rows are probably articles the current `news_tickers` no longer maps.
- **On the panel.** IT keeps 231,957 deduplicated items with k in 2012-2021, from 265,891 raw rows; 12.8% of the groups merge more than one row.

**Timing (G0/G1).** The score in row k is traded at the close of k. Session k's own return (close k−1 → close k) is never earned. The first earned return is k+1.

| Slot | Published (New York) | Known row k | Share of member UP/DN items, 2012-21 | Share QUIET |
|---|---|---|---|---|
| PRE | after the close of k−1 (16:00; 13:00 on early closes) up to 09:30 of k; weekends, holidays, late-inserted items | the session it precedes | 85.2% | 55% |
| INTRA | 09:30 ≤ t < 15:30 (12:30) on k | the same session | 14.4% | 44% |
| LATE | 15:30 ≤ t < 16:00 (13:00) on the session before k | the next session | 0.3% | 39% |

**The old `dx_analyst_down_drift` (0.87 in the old top-1000 2012-2019 work), timing check.**
- It places items by the same 15:30 rule, floored at `known`, and its move filter uses the residual of t−1.
- It masks scores with `isfinite(ret[t])` (whether the stock has a bar on t). Its earnings flag `ea_any` covers releases at t and t−1.
- Neither reads day-t prices. Its leak gate errored (dx disk-cache writes are refused under `check_alpha`), so it is not machine-tested.
- **Evaluated once on `ex` on the current setup:** styled h0 **0.08**, residual 0.01, net −0.55.
  - By year: 2013 +3.8, 2014 +1.4, 2015 +1.1, then 2018 −0.7 and 2020 −2.1.
  - The old 0.87 was an early-years, top-1000 result. It has the same era profile as AN1's catalogue form below.

## 1. Mechanism

- **The thesis.** A rating change that follows no news and no price move is the analyst's own information. The market should absorb it over weeks.
- **The catalogue form.**
  - QUIET means no non-analyst article on k−2 .. k before the item, no earnings or guidance article, and max(|z[k−1]|, |z[k−2]|) < 2.
  - x is the sign of the summed a of a company's quiet rating changes on k.
  - The score is DECAY(x, k, 21), gated, with the z transform; sessions with fewer than 20 live names hold no book.
- **The catalogue's predictions:**
  - H = 21 with the full filter is strongest;
  - the down leg is stronger than the up leg;
  - the effect is stronger in ranks 1,001-2,000 and where NB ≤ 5;
  - doubt the thesis if the PROMPTED complement drifts as much.

**Events per year (`ex`, universe lines, event rows).** The book counts one event per company-session.

| Year | QUIET | all UP/DN | unconfirmed at 15:30 (a·z1530 < 0.66) | a·z1530 < 0 | up share of the unconfirmed | sessions |
|---|---|---|---|---|---|---|
| 2012 | 2,746 | 4,984 | 1,985 | 906 | 0.43 | 250 |
| 2013 | 3,921 | 7,072 | 2,751 | 1,298 | 0.40 | 252 |
| 2014 | 2,949 | 5,585 | 2,160 | 1,090 | 0.51 | 252 |
| 2015 | 2,944 | 5,508 | 2,219 | 1,074 | 0.45 | 252 |
| 2016 | 3,599 | 6,420 | 2,743 | 1,279 | 0.43 | 252 |
| 2017 | 2,892 | 5,057 | 1,961 | 906 | 0.48 | 251 |
| 2018 | 3,095 | 5,349 | 2,135 | 1,021 | 0.53 | 251 |
| 2019 | 3,202 | 5,244 | 2,235 | 1,003 | 0.43 | 252 |
| 2020 | 3,398 | 5,965 | 2,742 | 1,384 | 0.53 | 253 |
| 2021 | 2,528 | 4,596 | 1,963 | 928 | 0.52 | 252 |

Of the member UP/DN items, 38-43% have NEWS, 20-30% ERN, 21-25% MOVE and 50-58% are QUIET. The yearly shares are stable, with no break at 2021-Q2: rating changes always carry a broker.

## 2. Leak and timing checks

- **The stock gate.** `leak.check_alpha` (run by `library.run`) calls every AN1 alpha "untestable": the synthetic ids match no Benzinga row.
- **Seeded checks** (`scale/AN1/leak1.py`, the NW73 pattern; a synthetic panel of 1,000 names).
  - The item arrays are seeded as known at 15:30 of row k: `r2an1_s_nn`, `_s_ne` and `_s_er` (signed sums by news class), `_s_nn_pre` and `_s_nn_intra`, and `r2an_nb252`.
  - MOVE and z1530 come from the synthetic prices and snapshot.
  - The same-day, future-rows and 4-year look-back checks (T = 1,300) pass for all 39 alphas. `__ctrl_confirmed` needed denser seeds (probability 0.5 over 1,500 names) to have a live book.
- **Dense event-table check** (FL28 pattern). For 49 values of t, the item arrays are blanked after row t, and the score of rows ≤ t must not change. All 39 pass, with books live on every one of the last 100 synthetic rows.
- **Self-tests.** Two deliberately leaky alphas show the checks bite:
  - tomorrow's quiet event used at row k fails the same-day and the dense checks;
  - MOVE built on z of k itself fails the same-day check.
- **Real-data truncation check** (`trunc1.py`). IT was rebuilt from Benzinga tables cut at 15:30 New York on five dates (2013-06-28, 2015-03-31, 2017-09-29, 2019-12-31, 2021-06-30), on a stand-in panel ending there. It was compared with the full build over rows k ≤ the cut, on every column: company, broker, k, column, action, targets, a, e, slot, news, ern, ny0 and ny. **0 differences at all five cuts.**
- **Static tests.** `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass. The longest windows are σ63, NB's 252 sessions and the 42-session decay, so no look-back exemption is needed.

## 3. The doubt test (`ex`, before and alongside the evaluations)

**Event study** (`es1.py`, `es2.py`).
- **Sample.** Events on k in 2012-2021, universe lines, every forward window inside 2021.
- **Cells.** The mean of x × the forward sum of the industry-adjusted *simple* return (`ar`), in %. "k0" is the reaction on k, which is not earnable. The t in brackets is a Newey-West t of the daily means (lags = window length).

| Events | n / session | k0 | k+1..5 | k+1..10 | k+1..21 | k+22..42 | k+1..21, 2012-16 / 2017-21 |
|---|---|---|---|---|---|---|---|
| QUIET (catalogue) | 12.5 | +1.88 | +0.046 (1.8) | +0.050 (1.2) | +0.010 (0.8) | −0.032 | +0.095 / −0.082 |
| PROMPTED (contrast) | 7.6 | +3.34 | −0.066 (0.3) | −0.048 (0.9) | −0.011 (0.8) | −0.011 | +0.146 / −0.208 |
| non-QUIET | 9.8 | +3.12 | −0.056 (−0.7) | −0.047 (−0.6) | −0.003 (0.1) | −0.050 | +0.148 / −0.190 |
| all UP/DN | 22.3 | +2.42 | +0.002 | +0.008 | +0.005 | −0.040 | +0.119 / −0.128 |
| no NEWS/ERN (moves ignored) | 14.1 | +1.90 | +0.041 (2.1) | +0.049 (1.7) | −0.000 | −0.053 | +0.105 / −0.117 |
| QUIET up / down | 6.2 / 6.3 | +1.86 / +1.90 | +0.070 / +0.023 | +0.075 / +0.026 | +0.029 / −0.008 | +0.064 / −0.125 | |
| PROMPTED up / down | 3.4 / 4.2 | +2.89 / +3.71 | +0.054 / **−0.164** | +0.072 / −0.146 | +0.047 / −0.058 | | |
| QUIET, ranks 1,001-2,000 / 1-1,000 | 3.9 / 8.6 | +2.99 / +1.38 | +0.076 / +0.033 | +0.110 / +0.024 | +0.034 / −0.000 | | +0.266 / −0.224 (small) |
| QUIET, NB ≤ 5 / > 5 | 3.8 / 8.7 | +2.57 / +1.58 | +0.024 / +0.056 | +0.061 / +0.046 | +0.061 / −0.012 | | |
| QUIET, PRE / INTRA | 11.1 / 1.5 | +1.91 / +1.71 | +0.023 / **+0.215 (3.0)** | +0.031 / +0.190 | +0.022 / −0.077 | | |

**Year by year** (QUIET, k+1..21): +0.12, +0.39, −0.08, +0.16, −0.16, +0.14, −0.17, +0.06, −0.42, +0.08. Positive in 6 of 10 years.

**By the reaction known at 15:30 of k** (a × z1530[k], quintiles; `es2.py`).

| QUIET events | a·z1530 range | k0 | k+1..5 | k+1..10 | k+1..21 | k+1..10, 2012-16 / 2017-21 |
|---|---|---|---|---|---|---|
| q1 | < +0.09 | −0.89 | +0.121 | **+0.154** | +0.079 | +0.166 / +0.141 |
| q2 | +0.09 .. +0.66 | +0.75 | +0.017 | +0.056 | +0.079 | +0.060 / +0.052 |
| q3 | +0.66 .. +1.20 | +1.68 | +0.071 | +0.058 | −0.049 | −0.029 / +0.152 |
| q4 | +1.20 .. +1.99 | +2.64 | +0.071 | +0.022 | −0.024 | +0.202 / −0.187 |
| q5 | > +1.99 | +5.17 | −0.052 | −0.032 | −0.060 | +0.243 / −0.359 |
| **all UP/DN, q1** | < +0.01 | −1.84 | +0.140 | **+0.180** | +0.139 | +0.092 / +0.278 |
| all UP/DN, q5 | > +2.28 | +8.43 | −0.145 | −0.178 | −0.185 | +0.008 / −0.418 |

**Verdict of the doubt test.**
- **The quiet filter adds nothing.**
  - Quiet changes drift a little over k+1..5 (+0.05%, t 1.8), and the drift is gone by k+21 (+0.01%).
  - The PROMPTED complement does not drift either, so the contrast is flat at the catalogue's horizon.
  - Most of the information is priced on day k itself: the k0 reaction is +1.9% for quiet and +3.3% for prompted changes.
- **The catalogue's other predictions fail too.**
  - The down leg is *weaker* than the up leg.
  - NB ≤ 5 is not stronger.
  - Ranks 1,001-2,000 drift more in 2012-16 but reverse in 2017-21.
  - The drift is not in "weeks".
- **What does predict drift is whether the tape has confirmed the change by 15:30.**
  - Rating changes the stock has not moved with by the decision time drift +0.15% to +0.18% over k+1..10, in both sub-periods.
  - Changes the stock has already jumped with (q5) reverse in 2017-21.
  - This holds for all rating changes, not only quiet ones. The quiet filter halves the sample without sharpening the effect.

## 4. Expressions tried (`ex`, 2012-2021)

How to read the table:
- **Styled** (the headline: industry + beta, volatility and size): gross Sharpe at **h0** · at the best-gross half-life (h) · residual after momentum and 5-day reversal at h0.
- **Plain** (industry only): h0 · best (h).
- **IC t / ev**: styled Newey-West IC t over all names / over the live names.
- **TO**: turnover at h0. **Net**: styled best-net Sharpe.
- **Names**: median names held per `ex` day.
- **Yrs**: years with a positive styled h0 Sharpe. **Eras**: the mean styled h0 Sharpe in 2012-14 / 2015-19 / 2020-21.
- **Defaults:** gated, `transform="z"`, DECAY from row k. **(c)** = control or contrast. **(ph)** = post-hoc: added after the event study (`__h5`) or after batch 2 (the reaction family).

| Suffix | What is different | Why | Styled h0 · best (h) · resid | Plain h0 · best (h) | IC t / ev | TO | Net | Names | Yrs | Eras |
|---|---|---|---|---|---|---|---|---|---|---|
| (none) | QUIET, x = sign Σa, DECAY 21 | catalogue | 0.26 · 0.26 (0) · 0.27 | 0.35 · 0.35 (0) | 1.72 / 2.75 | 0.25 | −0.21 | 221 | 6/10 | 1.47 / 0.32 / −0.87 |
| `__h5` (ph) | DECAY 5 | the drift sits in k+1..5 | 0.59 · 0.59 (0) · 0.56 | 0.71 · 0.71 (0) | 0.22 / 1.37 | 0.85 | 0.01 | 55 | 7/10 | 1.20 / 0.58 / 0.08 |
| `__h10` | DECAY 10 | catalogue H | 0.22 · 0.37 (60) · 0.25 | 0.32 · 0.51 (60) | 1.19 / 1.37 | 0.48 | −0.10 | | 7/10 | 1.15 / 0.20 / −0.38 |
| `__h42` | DECAY 42 | catalogue H | 0.24 · 0.27 (60) · 0.17 | 0.29 · 0.35 (60) | 2.23 / 2.80 | 0.14 | −0.14 | | 7/10 | 1.09 / 0.31 / −0.51 |
| `__hold21` | HOLD 21 | flat weight | 0.07 · 0.18 (60) · 0.02 | 0.13 · 0.27 (60) | 1.30 / 2.36 | 0.20 | −0.21 | | 6/10 | 0.98 / 0.13 / −0.87 |
| `__sum` | x = net count | several brokers | 0.27 · 0.27 (0) · 0.27 | 0.34 · 0.34 (60) | 2.10 / 2.83 | 0.25 | −0.15 | | 6/10 | 1.53 / 0.34 / −0.90 |
| `__rank` | rank transform | shape | 0.24 · 0.27 (60) · 0.26 | 0.34 · 0.34 (0) | 1.66 / 2.59 | 0.25 | −0.16 | | 6/10 | 1.53 / 0.33 / −1.01 |
| `__up` | quiet upgrades vs the rest (ungated rank) | catalogue leg | 0.32 · 0.39 (20) · 0.35 | 0.32 · 0.37 (40) | −0.75 / 1.69 | 0.12 | −0.12 | 114 | 8/10 | 0.75 / 0.45 / −0.41 |
| `__dn` | quiet downgrades vs the rest | catalogue leg (expected stronger) | −0.15 · −0.15 (0) · −0.31 | −0.07 · −0.07 (0) | 0.22 / 1.32 | 0.13 | −0.67 | | 6/10 | 0.72 / −0.25 / −0.41 |
| `__px` | quiet by price only | catalogue variant | 0.28 · 0.41 (60) · 0.28 | 0.34 · 0.43 (60) | 2.00 / 1.96 | 0.24 | −0.03 | | 7/10 | 1.62 / −0.00 / −0.45 |
| `__nonews` | quiet by news only | the other half of the filter | 0.55 · 0.55 (0) · 0.60 | 0.50 · 0.50 (0) | 2.17 / 3.22 | 0.25 | −0.07 | 243 | 9/10 | 1.71 / 0.61 / −0.62 |
| `__nbw` | x / √(1 + NB) | catalogue variant | 0.30 · 0.32 (60) · 0.31 | 0.40 · 0.44 (60) | 1.79 / 2.61 | 0.25 | −0.10 | | 6/10 | 1.75 / 0.21 / −0.70 |
| `__small` | ranks 1,001-2,000 | catalogue: stronger there | 0.31 · 0.31 (0) · 0.41 | 0.36 · 0.50 (60) | 1.14 / 1.81 | 0.34 | 0.05 | | 6/10 | 1.18 / 0.55 / −1.01 |
| `__large` | ranks 1-1,000 | complement | 0.56 · 0.56 (0) · 0.47 | 0.63 · 0.63 (0) | 1.59 / 2.57 | 0.27 | −0.30 | 149 | 9/10 | 1.11 / 0.19 / 0.72 |
| `__nb5` | NB ≤ 5 | catalogue: stronger there | 0.15 · 0.55 (20) · 0.02 | 0.10 · 0.72 (60) | 0.92 / 1.82 | 0.31 | 0.21 | | 7/10 | 1.41 / −0.09 / −0.31 |
| `__pre` | PRE/LATE items only | known at the open | 0.13 · 0.24 (60) · 0.11 | 0.27 · 0.34 (60) | 1.37 / 2.34 | 0.25 | −0.20 | | 7/10 | 0.59 / 0.51 / −0.83 |
| `__intra` | INTRA items only | published during k | 0.48 · 0.60 (2) · 0.49 | 0.75 · 0.75 (0) | 0.92 / 1.20 | 0.25 | 0.31 | | 7/10 | 1.52 / −0.21 / 0.50 |
| `__ctrl_prompted` (c) | PROMPTED changes | the doubt test | 0.49 · 0.88 (60) · 0.55 | 0.17 · 0.52 (40) | 0.93 / 0.78 | 0.29 | 0.52 | 122 | 7/10 | 1.16 / 0.10 / 0.61 |
| `__ctrl_nonquiet` (c) | every non-quiet change | contrast | 0.41 · 0.85 (60) · 0.47 | 0.19 · 0.55 (60) | 0.88 / 0.40 | 0.27 | 0.48 | | 6/10 | 1.27 / −0.08 / 0.54 |
| `__ctrl_all` (c) | every change, no filter | control | 0.42 · 0.67 (60) · 0.48 | 0.40 · 0.56 (60) | 2.16 / 2.66 | 0.24 | 0.24 | 365 | 7/10 | 1.58 / 0.33 / −0.40 |
| `__muted` (ph) | QUIET and a·z1530 < 0.66, DECAY 10 | the event study's q1-q2 | −0.03 · 0.66 (40) · −0.15 | 0.04 · 0.80 (40) | 1.04 / 0.84 | 0.57 | 0.26 | 45 | 6/10 | −0.21 / 0.27 / −0.23 |
| `__muted_h5` (ph) | same, DECAY 5 | horizon | 0.90 · 0.90 (0) · 0.80 | 0.16 · 0.59 (20) | 2.85 / 3.17 | 0.51 | 0.08 | 23 (book on 63% of days) | 10/10 | 0.36 / 0.88 / 2.05 |
| `__muted_h21` (ph) | same, DECAY 21 | horizon | 0.37 · 0.54 (20) · 0.26 | 0.48 · 0.64 (20) | 1.79 / 2.23 | 0.29 | 0.17 | | 8/10 | 0.38 / 0.79 / −0.23 |
| `__muted0` (ph) | QUIET and a·z1530 < 0 | stricter cut | −0.05 · 0.06 (10) · −0.11 | 0.67 · 0.67 (0) | 1.06 / 1.76 | 0.25 | −0.19 | | 7/10 | −0.29 / −0.15 / 0.53 |
| `__muted12` (ph) | QUIET and a·z1530 < 1.2 | looser cut | −0.08 · 0.45 (60) · −0.17 | 0.01 · 0.68 (60) | 1.23 / 0.92 | 0.53 | 0.04 | | 4/10 | −0.08 / 0.21 / −0.60 |
| `__unabs` (ph) | QUIET, x × clip(1 − a·z1530/2, 0, 2) | continuous form | −0.13 · 0.59 (60) · −0.25 | 0.13 · 0.75 (60) | 1.05 / 0.91 | 0.50 | 0.15 | | 5/10 | −0.51 / 0.45 / −0.70 |
| `__muted_px` (ph) | no MOVE and a·z1530 < 0.66 | which filter half | 0.19 · 0.74 (40) · 0.06 | 0.34 · 0.76 (40) | 2.16 / 1.84 | 0.54 | 0.33 | | 7/10 | 0.36 / 0.36 / −0.02 |
| `__muted_nonews` (ph) | no NEWS and a·z1530 < 0.66 | which filter half | 0.17 · 0.73 (40) · 0.06 | 0.14 · 0.86 (60) | 2.44 / 2.20 | 0.55 | 0.33 | | 5/10 | 0.14 / 0.49 / −0.25 |
| `__ctrl_confirmed` (c, ph) | QUIET and a·z1530 ≥ 2 | the opposite reading | −0.11 · 0.26 (60) · −0.01 | −0.12 · 0.23 (60) | 1.01 / 1.27 | 0.36 | −0.00 | | 5/10 | 0.82 / −0.36 / −0.28 |
| `__ctrl_rev` (c, ph) | x = −sign(z1530) on the quiet event days | is it a 15:30 reversal? | −0.09 · 0.02 (10) · −0.25 | −0.02 · 0.06 (2) | −0.70 / −1.25 | 0.48 | −0.62 | | 5/10 | −1.90 / 0.34 / 0.64 |
| `__muted_all` (ph) | **every** change with a·z1530 < 0.66, DECAY 10 | drop the quiet filter | 0.71 · 0.99 (40) · 0.60 | 0.67 · 0.81 (60) | **3.09 / 3.66** | 0.51 | 0.57 | 80 | 8/10 | 0.70 / 0.81 / 0.63 |
| `__muted_all_h5` (ph) | same, DECAY 5 | short hold | 0.74 · 0.89 (40) · 0.69 | 0.87 · 0.87 (0) | 3.04 / 3.05 | 0.84 | 0.47 | 41 | 7/10 | 0.37 / 0.99 / 0.81 |
| **`__muted_all_h21`** (ph) | same, DECAY 21 | long hold, catalogue H | **0.74** · 0.86 (40) · 0.59 | 0.70 · 0.70 (0) | 2.50 / 3.38 | 0.26 | 0.47 | **161** | **9/10** | 0.92 / 0.96 / 0.38 |
| `__muted_all0` (ph) | every change with a·z1530 < 0, DECAY 10 | stricter cut | **0.77** · 0.77 (0) · 0.71 | 0.80 · 0.80 (0) | 2.24 / 2.57 | 0.55 | 0.23 | 39 | 9/10 | 0.05 / 1.10 / 0.94 |
| `__muted_all12` (ph) | every change with a·z1530 < 1.2 | looser cut | 0.45 · 0.83 (40) · 0.37 | 0.39 · 0.74 (60) | 2.03 / 2.35 | 0.48 | 0.39 | 113 | 7/10 | 0.49 / 0.61 / 0.17 |
| `__muted_all_small` (ph) | ranks 1,001-2,000 | size | 0.22 · 0.85 (20) · 0.19 | 0.26 · 0.85 (40) | 0.50 / 0.82 | 0.33 | 0.66 | | 6/10 | 0.25 / −0.14 / 0.95 |
| `__muted_all_large` (ph) | ranks 1-1,000 | size | 0.33 · 0.59 (40) · 0.19 | 0.55 · 0.55 (0) | 1.63 / 2.04 | 0.55 | 0.16 | | 8/10 | −0.02 / 0.66 / 0.20 |
| `__muted_all_up` (ph) | unconfirmed upgrades vs the rest | leg | 0.45 · 0.63 (40) · 0.35 | 0.36 · 0.50 (40) | −0.08 / 2.54 | 0.25 | 0.11 | | 8/10 | 0.56 / 0.22 / 0.84 |
| `__muted_all_dn` (ph) | unconfirmed downgrades vs the rest | leg | 0.36 · 0.40 (5) · 0.19 | 0.28 · 0.42 (5) | −0.59 / −0.32 | 0.24 | −0.11 | | 6/10 | 0.60 / 0.61 / 0.05 |

**P&L correlations** (daily gross h0, `ex`).

| | main | `__nonews` | `__ctrl_all` | `__ctrl_rev` | `__muted_all` | `__muted_all_h21` | `__muted_all0` | 1-month reversal | `pca_s` |
|---|---|---|---|---|---|---|---|---|---|
| `__muted_all_h21` | 0.39 | 0.44 | 0.56 | 0.04 | 0.78 | 1 | 0.45 | 0.19 | 0.07 |
| `__muted_all0` | 0.15 | 0.19 | 0.24 | 0.16 | 0.51 | 0.45 | 1 | 0.12 | 0.04 |
| main (catalogue) | 1 | 0.90 | 0.65 | −0.48 | 0.29 | 0.39 | 0.15 | −0.03 | −0.03 |

"1-month reversal" is `r2_pr2_lowrisk_short_leg_kink__rev21_ctrl` and `pca_s` is `r2_pa1_pca_s_ctrl`, both on the current panel.

## 5. What I learned

1. **The catalogue form is weak: styled h0 0.26.**
   - It earns in 2012-2017 and loses in 2018-2021 (eras +1.47 / +0.32 / −0.87).
   - The old `dx_analyst_down_drift`, re-run here, has the same profile (0.08).
   - The event study explains why: the quiet drift is small and short (+0.05% over k+1..5), and almost all of the information is in the day-k reaction, which is priced before the close of k.
2. **Horizon.** `__h5` (0.59) beats H 10/21/42 (0.22-0.26), matching the event study. With 55 names it is a thin, fast book (turnover 0.85).
3. **The doubt test is failed on its own terms.**
   - The PROMPTED contrast (0.49) and every change unfiltered (0.42) score above the quiet book (0.26).
   - The down leg is negative (−0.15) and the up leg positive (0.32), against the prediction.
   - NB ≤ 5 (0.15) and the small half (0.31) are weaker than the large half (0.56), also against it.
   - Of the two halves of the filter, the news half carries what there is: `__nonews` scores 0.55 (243 names, 9/10 years), while the price half `__px` scores 0.28. Excluding stocks that moved before the change removes good events.
4. **The tape's verdict at 15:30 is what matters.**
   - Rating changes the stock has not moved with by the decision time (a·z1530 < 0.66, roughly the lower 40%) keep drifting for one to three weeks. Those it has already jumped with do not, and reverse in 2017-21.
   - The quiet subsets of this book are too thin to be stable: 23-45 names, and h0 runs 0.90 / −0.03 / 0.37 over H 5 / 10 / 21. The same gate on **every** rating change is broad and stable.
5. **`__muted_all` sits on a plateau.**
   - Over the horizon: H = 5 / 10 / 21 give h0 0.74 / 0.71 / 0.74.
   - Over the cut: < 0 / 0.66 / 1.2 give 0.77 / 0.71 / 0.45.
   - Plain is 0.67-0.87. The IC t is 2.2-3.1 and the event IC t 2.6-3.7, the best of the thesis.
   - Both legs are positive (up 0.45, down 0.36) and both size halves are positive at h0 (0.22 / 0.33; best 0.85 / 0.59).
6. **It is not a 15:30 reversal in disguise.**
   - The control `__ctrl_rev` (−sign(z1530) on the same event days, no analyst direction) is flat (−0.09).
   - The P&L correlation with that control is 0.04, with 1-month reversal 0.19 and with `pca_s` 0.07. The residual after momentum and 5-day reversal is 0.59.
7. **Overlap with other theses.** This reading is close to AN6 (`rc_muted_reaction`, which uses the full-day reaction from k+1 plus a volume test) and AN7 (`rc_market_disagrees`). Neither is in the current queue. The AN1 versions enter at the close of k, on the 15:30 reaction, one session earlier than AN6's construction.

## 6. Robustness of the chosen expressions

**`__muted_all_h21` (main).**
- Styled h0 0.74, plain h0 0.70, best 0.86 (h40).
- Book: 161 names a day (148-198 by year).
- By year, styled h0: 2012 +0.4, 2013 +2.0, 2014 +0.3, 2015 +1.6, 2016 −0.3, 2017 +2.0, 2018 +1.3, 2019 +0.1, 2020 +0.1, 2021 +0.6. Positive in 9 of 10 years.
- Both sides earn: long 0.54, short 0.33. All three liquidity terciles earn: 0.64 / 0.49 / 0.27.
- Concentration is low: the Sharpe clipped at ±30% is 0.84, and the top 1% of name-days hold 12% of the absolute contributions.
- On the plateau of section 5.5.

**`__muted_all0` (runner-up 1: the top styled h0, 0.77).**
- 39 names a day, books on 95% of sessions, turnover 0.55. Positive in 9 of 10 years, but 2012-14 averages only 0.05.

**`__nonews` (runner-up 2: the best book that keeps half of the catalogue's quiet filter).**
- 0.55, 243 names a day, 9 of 10 years positive. Its 2020-21 era is negative (−0.62).

## 7. `cf` result (2022-2023, one run each)

| Expression | Styled h0 · best (h) · resid | Plain h0 · best (h) | IC t / ev | TO | Net | 2022 / 2023 (h0) |
|---|---|---|---|---|---|---|
| **`__muted_all_h21`** (main) | **−0.51** · −0.13 (60) · −0.57 | −0.35 · −0.01 (60) | 1.05 / 0.83 | 0.27 | −0.45 | +0.3 / −1.3 |
| `__muted_all0` | +0.25 · 0.73 (60) · 0.21 | 0.22 · 0.22 (0) | −0.48 / −0.32 | 0.50 | 0.44 | −0.5 / +1.1 |
| `__nonews` | −0.51 · −0.20 (20) · −0.51 | −0.63 · −0.12 (40) | 0.17 / 0.47 | 0.25 | −0.58 | +0.5 / −1.6 |

- **The main does not hold on `cf`:** −0.51 at h0, with 2023 at −1.3.
  - Its IC stays positive (t 1.05), but the P&L is negative on both sides.
  - The top 1% of name-days are −89% of the signed gross P&L but only 21% of the absolute contributions: the loss is spread, not one name.
- **`__muted_all0` (the stricter cut) is the better runner-up on `cf`** (+0.25 h0, 0.73 at h60). Per the rule it is not promoted.
- **`__nonews` falls as well** (−0.51).
- **Event counts.** The `cf` tear sheets do not report event counts per year, so none are given here. The live-name IC on the main's sheet is 0.0031 (t 0.83).

## 8. Recommendation

- **Main: `r2_an1_rc_quiet_signed__muted_all_h21`.** Every upgrade or downgrade that the stock has not moved with by 15:30 of its known session (a·z1530[k] < 0.66), DECAY 21 from the close of k, gated z.
- **Why this one** (decision 16).
  - It is on a plateau over horizon and cut, and the h0 Sharpes there are within 0.03 of each other.
  - Its book is twice as broad as H = 10 (161 names against 80), and nine years in ten are positive.
  - It has the catalogue's own horizon. In the event study the unconfirmed-change drift peaks by k+10 (+0.18% for all changes) and is mostly kept through k+21 (+0.14%), with no reversal. The 21-session decay is chosen for breadth at an equal Sharpe, not to smooth.
  - The short-hold twin is `__muted_all_h5` (0.74, 41 names).
- **The top-h0 expression is `__muted_all0`** (0.77, 39 names), sent to `cf` as runner-up 1.
- **Runner-up 2: `__nonews`**, the catalogue's own idea with the news half of the quiet filter.
- **The main departs from the thesis's filter.** The doubt test (section 3) shows the quiet filter carries nothing once the tape's verdict is known, so the main drops it. The user may prefer to file `__muted_all*` under AN6/AN7 and keep the catalogue form (0.26) or `__nonews` as AN1's representative.
- **The `cf` view is negative for the main and for `__nonews`, positive for `__muted_all0`.** With 2012-2021 at 0.7-0.8 and 2022-23 at −0.5, I would treat the AN1 family as a weak, era-dependent feature rather than a reliable alpha.
- **Expressions: 39 registered and evaluated on `ex`**, plus one `ex` run of `dx_analyst_down_drift`; three `cf` runs. Post-hoc additions: `__h5` (after the event study), the nine reaction-family expressions of batch 2, the six plateau expressions of batch 4 and the four robustness expressions of batch 6.
- **Exclude from model selection** the controls and contrasts (`__ctrl_*`) and the one-sided legs. They are legitimate (no future data) but are diagnostics.
- No alpha needs a look-back exemption.

## 9. Harness gaps or data problems

- **The leak gate cannot see analyst inputs.** It calls every AN1 alpha "untestable". I seeded the six item arrays, ran the dense check with two self-tests and ran the real-data truncation check (0 differences).
- **The old dx alpha's leak gate errors**, because its disk-cache writes are refused under `check_alpha`. It was evaluated untested; its timing was checked by reading the code (section 0).
- **The `cf` tear sheet has no event counts**, so `cf` breadth can only be read from the live-name IC line.
- **Parser coverage after 2021-Q2** (broker 73-75%, no action 25-27%) does not affect rating changes much, since UP/DN rows always carry a broker. Later broker-based theses should still report 2012-2020 and 2021-2023 separately (G1).
- **The module changed during the run.** Each `_reg1` block was appended between batches, and a one-line fix in `_items_panel` (its unused count path returned a length-1 array; no AN1 alpha uses it) went in after the `cf` runs. Where a recorded config hashes the module source, earlier batches carry an older hash. No AN1 score changed.
