# NW4 · `overnight_news_gap_drift`: gaps on overnight news continue

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: appended to `src/veyra/research/alphas/r2/news.py` (NW1-NW3 untouched; NW4 reuses their link table, LIST rule, share-class spread, `z`, `z1530`, `_zid1530`, `_events`, `_min_live` and `_vs_all`). All names start with `r2_nw4_overnight_news_gap_drift`. Benzinga data are used only as article ids, timestamps, ticker links and channel labels (counts); no headline or article text is read.*

## 1. Mechanism

Most identified firm news is released outside trading hours. If the opening gap on such an article is information, the market should complete it over the next days, especially when it is negative. The catalogue's doubt test: news gaps should not fade like no-news gaps (NW5).

**Data and timing.**
- **Slots** (catalogue N2). An article known by 15:30 of t (K-window: published from 15:30 of t−1 to 15:30 of t) is in the overnight slot `OVN` if it was published after the close of t−1 (16:00, 13:00 on early closes) and before 09:30 of t's calendar day. `OVN` splits into `AH` (after the close, on t−1's calendar day), `OFF` (a day between the two sessions) and `PRE` (t's calendar day before 09:30). Every `OVN` article was public before the open of t.
  - Shares of non-LIST K-window links in 2012-2021: `OVN` 68% (`PRE` 47%, `AH` 20%, `OFF` about 1%), `DAY` (09:30-15:30 of t) 31%, `LATE` (15:30-16:00 of t−1) 1.6%.
- **Event** (catalogue): a focused hard corporate article (one ticker, non-LIST, a CORP channel; NW2's `HARDF` definition) in the `OVN` slot. No NARROW earnings article known by 15:30 of t or of t−1.
- **Gap** g[t]: the industry-adjusted overnight return of t (close t−1 → open t, `r_on`, usable at 15:30) over the 63-session std of that series through t−1, clipped at ±6. `ret_suspect` masks the history only; the flag of t is a full-day quantity and is not read at row t.
- **Score:** `HOLD(x, t, H)`: x on rows t .. t+H−1, entered at the close of t, a newer event replacing the older one.
  - `__1530*` scores z1530[t] (close t−1 → 15:30, NW2's measure) at row t, then the full-day z[t].
  - `__lag` is the catalogue's daily-bar variant: z[t] on rows t+1 .. t+3.
- **Books.**
  - *Gated* (catalogue N6): the event names are standardised among themselves; the rest get 0.
  - *Vs all* (`__neg*`, `__pos_one_h21`, the `ctrl_*short*` controls, as in NW3): ungated, every other universe name scores 0, so the event names are traded against the market.
  - Sessions with fewer than 30 live names are NaN for every name. The **Sess** column below gives the share of `ex` sessions with a book: the catalogue's main is live on only 24% of them.

**Event study before the first evaluation** (2012-2021, primary universe names, forward windows kept inside 2021; mean of sign(g) × later industry-adjusted returns over σ63; |g| ≥ 1):

| Set | events / session | open → 15:30 of t | t+1 | t+2..3 | t+2..6 | t+1..21 |
|---|---|---|---|---|---|---|
| A: OVN focused CORP, not earnings (catalogue) | 8.1 | +0.042 | +0.016 | +0.014 | +0.007 | +0.045 |
| A, negative gaps | 3.5 | +0.021 | +0.028 | −0.010 | +0.006 | +0.071 |
| A, positive gaps | 4.6 | +0.059 | +0.006 | +0.032 | +0.008 | +0.025 |
| A, `AH` slot only | 3.2 | +0.067 | −0.017 | +0.009 | −0.002 | −0.018 |
| A, `PRE` slot only | 5.1 | +0.022 | +0.026 | +0.019 | +0.020 | +0.073 |
| OVN, any non-LIST article | 33.1 | −0.025 | +0.015 | −0.003 | +0.001 | +0.031 |
| OVN, earnings (the excluded events) | 25.5 | +0.035 | +0.012 | −0.000 | −0.012 | +0.012 |
| News known only after the open (`DAY` slot) | 7.1 | −0.023 | +0.016 | −0.024 | −0.021 | −0.057 |
| No article of any kind known by 15:30 | 214 | −0.150 | −0.004 | −0.010 | −0.004 | −0.010 |
| All gaps | 297 | −0.110 | +0.001 | −0.007 | −0.002 | −0.004 |

- **News gaps hold and drift a little; no-news gaps fade.** No-news gaps give back 0.15σ between the open and 15:30, before the position is entered. News gaps extend (+0.04σ) and continue slightly (+0.016σ on t+1, +0.045σ over 21 sessions). The thesis's doubt test passes, but the effect is small.
- **The drift sits in negative gaps** (+0.071σ over 21 sessions), in the small half (negative gaps +0.20σ, positive +0.09σ; large half about −0.02σ), and in gaps that were still extending at 15:30 (+0.090σ against +0.001σ for gaps that began to fill).
- **`PRE` releases drift and `AH` releases do not.** The catalogue expected the opposite (variant c). After-close news has had a full evening and pre-market to be priced; news released just before the open has not.
- **In dollars the picture changes.** These are unweighted means in σ units. In raw returns, negative news gaps keep falling (−0.08% over t+1..3, −0.22% over 21 sessions), while positive ones rise 0.02% over three sessions and then fall (−0.15% over 21). The fall comes from the most volatile third of positive gaps (−0.47% over t+1..10). A dollar-weighted book that buys good-news gaps therefore loses. This is why the gated continuation books below fail.
- `|g|` buckets: continuation at t+1 is +0.02 to +0.04σ for |g| 1-3 and about 0 for |g| ≥ 3, where a z-scored book puts most of its weight.
- By era over t+1..21: 2012-14 −0.078σ, 2015-19 +0.073σ, 2020-21 +0.185σ.

**Leak checks.**
- `leak.check_alpha` passes the four controls that read no articles (`__ctrl_all`, `__ctrl_all_h10`, `__ctrl_nonews`, `__ctrl_nonews_h10`). The other 41 NW4 alphas are "untestable" on the stock synthetic panel (all article counts are zero); `library.run` logged them as such.
- **Seeded checks:** I seeded the nine K-window count keys NW4 reads (`r2nw_kx`, `r2nw_kl`, `r2nw_kern`, and the new `r2nw4_kofc`, `r2nw4_kahfc`, `r2nw4_kprefc`, `r2nw4_koc`, `r2nw4_kox`, `r2nw4_kdx`) as known at 15:30 (`seed`). NW4 reads no R-window counts.
  - Same-day, future-rows and 4-year look-back checks pass for all 45 alphas.
  - The same-day check moves day t's close and full bar but keeps `open`, `r_on` and the snapshot, which the 15:30 rule allows.
  - Some alphas needed other seeds before they had live, varying rows: the hold-21 hard-short control needed sparser events, and the two |z1530| ≥ 2 alphas needed 4,000 synthetic names. Each was rerun until it did.
- **Dense event-table check** (FL28 pattern): for 49 values of t, blank every K-window count after row t; the score of rows ≤ t must not change. All 45 pass. A deliberately leaky self-test (the event count of t+1 used at row t) fails at every t, so the check bites. Scripts: `scale/NW4/leak4.py`, `dense4.py`, `dense_selftest.py` in the scratch folder.
- **Slot timing** is computed from the New York publication minute, against the panel's session dates and the NYSE early closes (13:00 close, 12:30 cut-off). The seeded checks cannot test it, since they replace the counts. Its logic is shown in `_nw4_links`, and the slot shares above are as expected from the card (39-47% of articles before 09:30, 15-22% after 16:00).
- Channel edits: NW2 found 0.2% of focused CORP articles edited more than an hour after publication. No `known_safe` variant was run.
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass. There are no new grid parameters; the longest window is σ63 plus a 42-session hold.

## 2. Expressions tried (`ex`, 2012-2021)

How to read the table:
- **Styled** (the headline: industry + beta, volatility and size): gross Sharpe at **h0** (the headline, decision 14) · gross at the best-gross half-life (h) · residual Sharpe after momentum and 5-day reversal at h0.
- **Plain** (industry only): gross at h0 · best (h).
- **IC t / ev:** styled Newey-West IC t over all names / over the live event names.
- **TO:** turnover at the best-gross half-life. **Net:** styled best-net Sharpe. **Sess:** share of `ex` sessions with a book.
- All use `transform="z"`; "g" = gated, "v" = vs all. Controls and contrasts are marked.

**Batch 1: the catalogue's variants (a)-(e), the 15:30-price version, controls**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t / ev | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| (none) | g | catalogue (a): OVN focused CORP, not earnings, \|g\| ≥ 1, x = g, H = 3 | the formula | −0.38 · 0.53 (20) · −0.38 | −0.02 · 0.37 (20) | −0.99 / −0.93 | 0.06 | 0.30 | **0.24** |
| `__h5` | g | H = 5 (e) | horizon | −0.34 · −0.20 (10) · −0.28 | −0.30 · −0.05 (5) | −1.19 / −1.39 | 0.12 | −0.57 | 0.80 |
| `__h10` | g | H = 10 | the event study drifts over 21 | −0.36 · −0.08 (5) · −0.33 | −0.23 · 0.00 (5) | −1.15 / −1.30 | 0.17 | −0.47 | 1.00 |
| `__g05` | g | \|g\| ≥ 0.5 | more events (the main is sparse) | −0.32 · −0.32 (0) · −0.30 | −0.22 · −0.22 (0) | −2.13 / −2.91 | 0.93 | −0.78 | 0.81 |
| `__neg_h10` | v | negative gaps only (b), H = 10 | catalogue's expected best | 0.28 · 0.51 (60) · 0.34 | 0.27 · 0.53 (20) | −1.35 / −2.49 | 0.03 | 0.11 | 0.66 |
| `__ah_h10` | g | `AH` slot only (c) | after-close news | −0.78 · 0.06 (60) · −0.74 | −0.80 · −0.07 (60) | −1.69 / −2.08 | 0.04 | −0.15 | 0.57 |
| `__pre_h10` | g | `PRE` slot only | the complement | −0.15 · −0.07 (5) · −0.12 | −0.01 · 0.16 (5) | −1.66 / −1.28 | 0.17 | −0.47 | 0.95 |
| `__lag` | g | (d): z[t] on rows t+1 .. t+3 | daily bars only | −0.43 · 0.28 (20) · −0.36 | −0.01 · 0.05 (40) | −0.32 / −0.63 | 0.06 | 0.06 | **0.24** |
| `__1530` | g | z1530[t] at t, then z[t], H = 3 | the catalogue's 15:30-price version | −0.45 · 0.32 (40) · −0.36 | 0.12 · 0.25 (40) | −0.80 / −0.79 | 0.04 | 0.10 | **0.23** |
| `__1530_h10` | g | the same, H = 10 | horizon | −0.17 · 0.06 (40) · −0.08 | −0.09 · 0.06 (60) | −0.64 / −0.12 | 0.05 | −0.25 | 1.00 |
| `__ctrl_nonews` (contrast) | g | the main's gap score, no article of any kind known by 15:30 | the same gap without news | −0.15 · −0.12 (10) · −0.01 | −0.30 · −0.15 (60) | −3.49 / −3.14 | 0.18 | −0.98 | 1.00 |
| `__ctrl_all` (control) | g | every name with \|g\| ≥ 1 | no news filter | −0.01 · 0.05 (60) · 0.15 | −0.21 · 0.10 (60) | −3.38 / −2.75 | 0.07 | −0.49 | 1.00 |
| `__ctrl_nonews_h10` (contrast) | g | the same, H = 10 | contrast for `__h10` | −0.20 · −0.19 (5) · −0.03 | −0.21 · −0.13 (60) | −2.88 / −2.02 | 0.18 | −1.13 | 1.00 |
| `__ctrl_all_h10` (control) | g | the same, H = 10 | control for `__h10` | 0.05 · 0.05 (0) · 0.24 | −0.07 · 0.07 (60) | −2.24 / −1.46 | 0.40 | −0.70 | 1.00 |
| `__ctrl_hard_short` (control) | v | −1 on every OVN focused-CORP name, any gap, H = 3 | NW3: is it the news or the move? | 0.33 · 0.56 (5) · 0.33 | 0.29 · 0.50 (5) | 0.64 / −3.18 | 0.18 | −0.23 | 0.99 |
| `__ctrl_hard_short_h10` (control) | v | the same, H = 10 | the same | **0.74** · 0.74 (0) · 0.72 | 0.75 · 0.75 (0) | 1.20 / −2.45 | 0.18 | −0.24 | 1.00 |

**Batch 3: the gated book loses in dollars (sizing, the tail, the gap's order among news names); the bad-gap short at more horizons**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t / ev | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| `__vol` | g | main with `scale="vol"` | the σ-unit event study continues on both signs | −0.18 · 0.73 (20) · −0.19 | 0.13 · 0.66 (20) | −0.99 / −0.93 | 0.06 | 0.40 | **0.24** |
| `__vol_h10` | g | `__h10` with `scale="vol"` | the same, live every session | −0.20 · 0.08 (5) · −0.17 | −0.13 · 0.16 (60) | −1.15 / −1.30 | 0.17 | −0.48 | 1.00 |
| `__hn_h10` | g | every OVN focused-CORP name, any gap, x = g | does the gap order the news names? | −0.26 · −0.03 (5) · −0.22 | −0.26 · 0.04 (60) | −0.25 / −0.92 | 0.17 | −0.47 | 1.00 |
| `__cap3_h10` | g | 1 ≤ \|g\| < 3 | \|g\| ≥ 3 does not continue but gets the most weight | −0.02 · 0.26 (40) · −0.00 | 0.09 · 0.44 (40) | −0.30 / −0.54 | 0.05 | −0.05 | 0.95 |
| `__sign_h10` | g | x = sign(g) | equal weights | −0.32 · 0.00 (40) · −0.30 | −0.17 · 0.21 (60) | −1.05 / −0.95 | 0.05 | −0.37 | 1.00 |
| `__f10` | g | main with a 10-name floor | read the catalogue's H = 3 on more sessions | −0.22 · −0.03 (5) · −0.21 | −0.07 · 0.09 (60) | −2.31 / −1.85 | 0.23 | −0.41 | 0.58 |
| `__neg_held_h10` | v | negative gaps still falling at 15:30 | event study: held gaps drift | −0.33 · 0.58 (60) · −0.18 | −0.44 · 0.40 (60) | 1.00 / 2.23 | 0.03 | 0.37 | **0.03** |
| `__neg_h21` | v | negative gaps, H = 21 | the negative drift runs through t+21 | 0.55 · 0.55 (0) · 0.62 | 0.52 · 0.52 (0) | −1.99 / −0.99 | 0.13 | 0.13 | 1.00 |
| `__neg_small_h21` | v | small half | the event study's strongest cell | −0.04 · 0.41 (20) · −0.02 | 0.01 · 0.45 (20) | −2.83 / −1.32 | 0.04 | 0.13 | 0.44 |
| `__neg_1530_h10` | v | negative gaps scored by z1530 at t, then z[t] | the move to 15:30 instead of the gap | 0.23 · 0.38 (10) · 0.38 | 0.33 · 0.40 (10) | −1.71 / 1.21 | 0.08 | 0.00 | 0.64 |

**Batch 4: the bad-gap short (variant b) at its event-study horizon, and its controls**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t / ev | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| `__neg_h5` | v | negative gaps, H = 5 | short hold | 0.16 · 0.26 (40) · 0.36 | 0.17 · 0.36 (40) | 0.33 / −0.96 | 0.03 | −0.03 | **0.05** |
| `__neg_h42` | v | H = 42 | long hold | 0.24 · 0.41 (60) · 0.30 | 0.24 · 0.37 (40) | −1.85 / −0.50 | 0.03 | 0.03 | 1.00 |
| `__neg_pre_h21` | v | negative gaps, `PRE` slot only, H = 21 | event study: `PRE` drifts, `AH` does not | **0.69** · 0.69 (0) · **0.74** | **0.71** · 0.72 (2) | −1.03 / −1.14 | 0.15 | 0.23 | 0.87 |
| `__neg_g05_h21` | v | g ≤ −0.5 | more events | 0.60 · 0.60 (0) · 0.66 | 0.58 · 0.58 (0) | −1.13 / 1.00 | 0.13 | 0.08 | 1.00 |
| `__neg_oc_h21` | v | any non-LIST CORP article (any tickers) | broader event | 0.44 · 0.48 (40) · 0.51 | 0.45 · 0.49 (40) | −1.69 / −0.25 | 0.04 | 0.05 | 1.00 |
| `__neg_1530_h21` | v | `__neg_1530_h10`, H = 21 | horizon | 0.35 · 0.55 (60) · 0.50 | 0.36 · 0.46 (60) | −2.54 / 1.02 | 0.03 | 0.18 | 1.00 |
| `__neg_one_h21` | v | −1 on every negative-gap event, H = 21 | does the gap's size matter? | 0.67 · 0.69 (60) · 0.74 | 0.62 · 0.62 (0) | −1.49 / −3.68 | 0.03 | 0.28 | 1.00 |
| `__pos_one_h21` (contrast) | v | −1 on every *positive*-gap event, H = 21 | if this earns as much, the sign adds nothing to "short the news" | 0.31 · 0.51 (10) · 0.28 | 0.30 · 0.54 (10) | −0.52 / −3.50 | 0.06 | −0.02 | 1.00 |
| `__ctrl_hard_short_h21` (control) | v | −1 on every OVN focused-CORP name, any gap, H = 21 | control at H = 21 | 0.73 · 0.73 (0) · 0.77 | 0.77 · 0.77 (0) | 1.75 / −1.77 | 0.10 | −0.17 | 1.00 |
| `__ctrl_neg_nonews_h21` (contrast) | v | `__neg_h21` on gaps with no article known | the same gap without news | 0.40 · 0.40 (0) · 0.57 | 0.15 · 0.20 (10) | −0.34 / 0.76 | 0.16 | −0.20 | 1.00 |
| `__ctrl_neg_all_h21` (control) | v | `__neg_h21` on every name | no news filter | 0.18 · 0.18 (0) · 0.30 | 0.08 · 0.09 (60) | 2.41 / 2.63 | 0.19 | −0.56 | 1.00 |

**Batch 5: the `PRE` short against its controls; the gap within the news names; NW2's tail on overnight news**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t / ev | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| `__neg_ah_h21` | v | negative gaps, `AH` slot only | the complement of `__neg_pre_h21` | −0.09 · 0.09 (60) · −0.05 | −0.15 · 0.06 (60) | −1.52 / −1.85 | 0.03 | −0.23 | 0.68 |
| `__neg_pre_h10` | v | `PRE`, H = 10 | short hold | 0.19 · 0.36 (10) · 0.27 | 0.19 · 0.34 (10) | −0.02 / −0.95 | 0.04 | 0.05 | **0.12** |
| `__neg_pre_h42` | v | `PRE`, H = 42 | long hold | 0.59 · 0.63 (40) · 0.63 | 0.65 · 0.65 (0) | −1.29 / −0.07 | 0.03 | 0.27 | 1.00 |
| `__neg_pre_g05_h21` | v | `PRE`, g ≤ −0.5 | threshold | 0.67 · 0.67 (0) · 0.74 | 0.67 · 0.67 (0) | −0.34 / 1.28 | 0.13 | 0.16 | 1.00 |
| `__ctrl_pre_short_h21` (control) | v | −1 on every `PRE` focused-CORP name, any gap | is it the slot or the gap? | 0.43 · 0.43 (0) · 0.51 | 0.52 · 0.52 (0) | 0.95 / −1.68 | 0.10 | −0.12 | 1.00 |
| `__hn_neg_h21` | g | every OVN focused-CORP name, min(g, 0), H = 21 | the bad-gap names against the other news names | 0.29 · 0.29 (0) · 0.34 | 0.30 · 0.41 (60) | −1.58 / −0.40 | 0.21 | −0.11 | 1.00 |
| `__ox_1530_z2_h5` | g | NW2's main on `OVN` news only: any non-LIST article, \|z1530\| ≥ 2, H = 5 | is NW2's tail continuation the overnight news? | 0.61 · 0.61 (0) · 0.82 | 0.67 · 0.67 (0) | 0.17 / 0.53 | 0.73 | −0.13 | 0.92 |
| `__dayonly_1530_z2_h5` (contrast) | g | the same where the article came only after the open | its contrast | −0.23 · −0.01 (2) · 0.09 | −0.36 · 0.04 (10) | −0.45 / 0.24 | 0.03 | −0.11 | **0.04** |

Batch 2 (no expressions) was the controls run that finished batch 1. Total: 45 registered alphas, 33 expressions and 12 controls or contrasts.

**P&L correlations** (daily styled gross at h0 / at each one's best-gross half-life):

| | no-news gap (`__ctrl_nonews`) | hard-news short, H = 3 (`__ctrl_hard_short`) | NW3's hard short (`r2_nw3_…__ctrl_1530_hard_short`) | NW2 main | plain overnight reversal (`r2_ps3_…__gap`) | 1-month reversal | `pca_s` | PS42 main |
|---|---|---|---|---|---|---|---|---|
| catalogue main | −0.01 / +0.03 | +0.02 / −0.04 | +0.00 / −0.04 | +0.10 / −0.00 | −0.03 / +0.03 | +0.00 / −0.04 | +0.00 / −0.05 | +0.04 / +0.00 |
| `__neg_pre_h21` (main) | −0.00 / −0.03 | +0.18 / +0.28 | +0.23 / +0.25 | +0.08 / +0.08 | −0.01 / −0.01 | −0.09 / −0.09 | −0.04 / −0.06 | +0.04 / +0.04 |
| `__neg_one_h21` | +0.01 / −0.01 | +0.25 / +0.25 | +0.28 / +0.23 | +0.13 / +0.05 | +0.01 / +0.06 | −0.08 / −0.10 | −0.02 / −0.02 | +0.08 / +0.03 |
| `__ox_1530_z2_h5` | +0.07 / +0.08 | +0.03 / −0.05 | −0.03 / −0.06 | **+0.74** / +0.74 | −0.10 / −0.10 | −0.22 / −0.18 | −0.15 / −0.11 | +0.19 / +0.19 |
| `__ctrl_hard_short_h21` | −0.03 / −0.06 | +0.44 / +0.78 | **+0.64** / +0.71 | −0.03 / −0.03 | +0.07 / +0.07 | −0.04 / −0.04 | −0.00 / +0.01 | −0.00 / −0.00 |

Among the picks (h0): `__neg_pre_h21` vs `__neg_one_h21` +0.72, vs `__ctrl_hard_short_h21` +0.34, vs `__ctrl_pre_short_h21` +0.39, vs NW3's main (`__1530_neg`) +0.28.

**Each expression against its controls** (daily styled gross P&L regression at h0; residual Sharpe; "all" = the hard-news shorts at H = 21 and of NW3, NW3's main, the no-news negative-gap contrast, NW2's main, the plain overnight reversal, 1-month reversal, `pca_s` and PS42's main):

| Expression | Own h0 | Controls (corr → residual) | After all |
|---|---|---|---|
| catalogue main | −0.38 | `__ctrl_all` +0.10 → −0.38; `__ctrl_nonews` −0.01 → −0.38; `__ctrl_hard_short` +0.02 → −0.39 | |
| **`__neg_pre_h21`** | **0.69** | `__ctrl_pre_short_h21` +0.39 → 0.57; `__ctrl_hard_short_h21` +0.34 → 0.47; `__ctrl_neg_nonews_h21` −0.04 → 0.71; NW3 main +0.28 → 0.52; `__neg_one_h21` +0.72 → 0.31 | **0.46** |
| `__neg_one_h21` | 0.67 | `__ctrl_hard_short_h21` +0.43 → 0.39; `__ctrl_neg_nonews_h21` −0.05 → 0.69; NW3 main +0.35 → 0.45 | 0.13 |
| `__neg_h21` | 0.55 | `__ctrl_hard_short_h21` +0.42 → 0.27; NW3 main +0.36 → 0.33 | 0.04 |
| `__neg_g05_h21` | 0.60 | `__ctrl_hard_short_h21` +0.49 → 0.28; NW3 main +0.38 → 0.36 | 0.07 |
| `__hn_neg_h21` | 0.29 | hard shorts and NW3 main → 0.17 | 0.04 |
| `__ox_1530_z2_h5` | 0.61 | NW2 main +0.74 → 0.02; `__dayonly_1530_z2_h5` +0.15 → 0.66 | |

## 3. What I learned

1. **The catalogue's formula fails, and not only because it is sparse.**
   - Main: −0.38 at h0, live on only 24% of sessions: about 8 events a session held 3 sessions rarely reach the 30-name floor.
   - Read on more sessions, every gated continuation book is still negative at h0: H = 5 / 10 give −0.34 / −0.36; a 10-name floor −0.22; |g| ≥ 0.5 −0.32; sign weights −0.32; `scale="vol"` −0.18 / −0.20; the 15:30-price version −0.45 / −0.17; the daily-bar lag −0.43.
   - The only positives are slow (0.53 at h20 for the main, 0.73 for `__vol` at h20). On a 24%-live book, that comes from the EWMA carrying positions across the dead sessions, not from the score.
2. **Why: the σ-unit drift is real but small, and the dollar book is a long of high-volatility good-news gaps that revert.**
   - The long side loses in every gated book (Sharpe −0.25 to −0.66 at h0). The short side earns between −0.5 and +0.33, mostly a little above 0.
   - In raw returns, positive news gaps in the most volatile third fall 0.47% over ten sessions, and |g| ≥ 3 (where the z transform puts its weight) does not continue at all.
   - Capping the gap (`__cap3_h10`) lifts the book to −0.02 at h0 and 0.26 at h40; still nothing at h0.
3. **The no-news contrast and the gap's order among news names.**
   - No-news gaps fade: `__ctrl_nonews` −0.15, and −0.15σ between the open and 15:30 in the event study. So news gaps do differ from no-news gaps, as the thesis says, but mostly before the decision time: by 15:30 the no-news gaps have already faded, and the news gaps have held.
   - Within the news names, the gap's sign and size order nothing at h0: `__hn_h10` −0.26.
4. **What pays is the bad-gap short against the market (variant b), and much of that is "short the news names".**
   - Shorting every name with an overnight focused hard article, whatever its gap, earns 0.74 at h0 (`__ctrl_hard_short_h10`; 0.73 at H = 21). It correlates 0.64-0.80 with NW3's control of the same kind and keeps 0.37 over it: the overnight articles carry more of NW3's effect than the daytime ones.
   - Against that control the gap sign does matter: shorting the negative-gap names gives 0.67 (`__neg_one_h21`) and the positive-gap names 0.31 (`__pos_one_h21`).
   - Shorting no-news gap-downs gives 0.40 (mostly 2012-14), with correlation −0.05 to the news version. So the news short is not a generic "short the gap-downs".
5. **The `PRE` slot carries the bad-gap drift: `__neg_pre_h21`, 0.69 at h0, residual 0.74, plain 0.71.**
   - It shorts names that gapped down at least 1σ on a focused hard article released before the open, held 21 sessions.
   - The after-close complement loses (`__neg_ah_h21` −0.09).
   - Over its own same-slot control (short every `PRE` name, any gap, 0.43) it keeps 0.57. Over all nine controls together it keeps 0.46, the most of any NW4 expression.
   - **Caveat:** the `PRE`/`AH` split was planned (the catalogue's variant c), but which side to keep was read from the `ex` event study, so this choice is in-sample. `__neg_one_h21` (all overnight slots, 0.67) is the version without that choice.
6. **Horizon (event study → hold).**
   - The negative drift runs through t+21 (+0.042σ over t+11..21 and +0.084σ over t+22..42), so H = 21 is supported by the event study and is not smoothing added to lift a slow half-life.
   - Across H the bad-gap short peaks at 21: 5 / 10 / 21 / 42 give 0.16 / 0.28 / 0.55 / 0.24 for the gap-weighted version, and 0.19 / 0.69 / 0.59 at H = 10 / 21 / 42 for `PRE`.
   - The short holds (H = 5 and 10) leave sparse books: live on 5-12% of sessions for `PRE`, 66% for all slots. So the short-hold readings are partly unreadable, not just weak.
7. **NW2's tail continuation lives in overnight news, but adds nothing to NW2.** `__ox_1530_z2_h5` (NW2's main restricted to overnight articles) earns 0.61 at h0 with correlation 0.74 to NW2's main and residual 0.02 over it. Its daytime-news contrast is live on only 4% of sessions, so I cannot say the daytime part carries nothing.
8. **Predictions that fail on `ex`.**
   - `AH` (after-close) releases do not drift; `PRE` releases do (variant c inverted).
   - The small half: in the event study the drift is concentrated there (negative gaps +0.20σ over 21 sessions). As a book (`__neg_small_h21`, 44% live) it gives −0.04 at h0, and `__neg_pre_h21`'s P&L comes from the low and mid liquidity terciles (0.70 / 0.40 / 0.02). The prediction holds for liquidity, not for the size-half book.
   - Friday-evening and weekend items: the `OFF` slot has about 0.1 events a session. Not testable.
   - Gaps that were still extending at 15:30 drift more in the event study, but the book (`__neg_held_h10`) is live on 3% of sessions.

## 4. Robustness of the chosen ones

- **`__neg_pre_h21` (main):**
  - Half-lives: 0.69 / 0.68 / 0.55 / 0.45 / 0.52 / 0.59 / 0.58 at h0 / 2 / 5 / 10 / 20 / 40 / 60. Positive throughout, best at h0.
  - Plateau: g ≤ −0.5 / −1 give 0.67 / 0.69; H = 21 / 42 give 0.69 / 0.59. H = 10 gives 0.19 but is live on 12% of sessions.
  - Both neutralisations: styled 0.69, plain 0.71.
  - Eras (h0): 2012-14 0.51, 2015-19 0.83, 2020-21 0.61. By year at h0: 0.24 / 1.34 / −0.24 / 2.78 / −0.96 / 0.65 / 1.95 / −0.17 / 0.80 / 0.41 for 2012-2021, 7 of 10 positive.
  - Sides: all on the short side (Sharpe 0.79); the long side (the rest of the market) is −0.37.
  - Liquidity terciles 0.70 / 0.40 / 0.02 (low / mid / high).
  - Concentration: top 1% of name-days 40% of absolute P&L; top 10 names 40% of P&L; clipping daily returns at ±30% gives 0.59.
    - The largest name-days are biotech and event collapses: AFFY February 2013 (−85%, flagged `suspect`, a real drug recall and wind-down), MCRB 2021, DCPH 2021, FOLD 2015, ARIA 2013.
    - The worst are shorts hit by rebounds or bids: PTCT 2016, PCG January 2019, PLSE and ALNY 2017.
  - Live on 87% of `ex` sessions (the `PRE` negative gaps average about 2 a session).
  - Turnover 0.15 at h0; net −0.05 at h0, 0.23 at the best-net half-life.
- **`__neg_one_h21`:** half-lives 0.67-0.69 flat (0.48 at h10). Eras 0.34 / 0.46 / 1.39. By year 7 of 10 positive. Short side 0.82, long −0.49. Top 1% of name-days 33% of absolute P&L; clipped 0.54.
- **`__ox_1530_z2_h5`:** half-lives 0.61 / 0.56 / 0.47 / 0.16 / −0.04 / −0.04 / −0.05: a one- to two-day signal. 7 of 10 years positive. Both sides pay (long 0.45, short 0.38). Turnover 0.73, net −0.13.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: h0 · best (h) · resid h0 / best · net | Plain: h0 · best (h) · net | Styled by half-life h0 .. h60 | By year, styled (h0 / best-h) | Sess |
|---|---|---|---|---|---|
| `__neg_pre_h21` (main) | 0.21 · 1.10 (40) · 0.20 / 1.09 · 0.80 | 0.23 · 1.24 (40) · 0.98 | 0.21 / 0.02 / 0.39 / 0.05 / 0.13 / 1.10 / 0.96 | 2022 −0.01 / 0.36; 2023 0.49 / 2.00 | 0.65 |
| `__neg_one_h21` | 0.50 · 1.22 (40) · 0.50 / 1.21 · 0.84 | 0.63 · 1.35 (40) · 1.04 | 0.50 / 0.31 / 0.66 / 0.99 / 1.07 / 1.22 / 1.17 | 2022 0.37 / −0.06; 2023 0.65 / 2.80 | 1.00 |
| `__ox_1530_z2_h5` | −0.66 · 0.05 (20) · −0.62 / 0.03 · −0.31 | −1.02 · 0.19 (20) · −0.14 | −0.66 / −1.08 / −0.76 / −0.39 / 0.05 / −0.02 / −0.51 | 2022 0.37 / 0.55; 2023 −1.68 / −0.50 | 0.87 |

- **The main stays positive on `cf` but weakly at its own horizon:** 0.21 at h0 (2022 −0.01, 2023 0.49), plain 0.23.
  - It is 1.10 at h40, positive in both years there.
  - Two warnings from the `cf` run. With daily returns clipped at ±30% its h0 Sharpe is 0.02, so on `cf` a few extreme name-days carry it. And it is live on only 65% of `cf` sessions (87% on `ex`).
- **The runner-up without the in-sample slot choice does better:** `__neg_one_h21` 0.50 at h0 (plain 0.63), 1.22 at h40, positive in both years at h0, live every session, clipped 0.30. Not promoted, per the `cf` rule.
- **The overnight-news tail continuation fails, as NW2's main did:** −0.66 at h0, −1.68 in 2023.
- The pattern matches NW2 and NW3 on `cf`: the slow news shorts hold, smoothed further than on `ex`, and the fast continuation flips.

## 6. Recommendation

- **Main: `r2_nw4_overnight_news_gap_drift__neg_pre_h21`.**
  - Construction: short every name with a focused hard corporate article (not earnings) published on the gap day before 09:30 and an overnight gap of at most −1σ (industry-adjusted, over its own 63-session std). The score is the gap, held flat for 21 sessions from the close of the gap day, against every other universe name at 0.
  - `ex`: styled 0.69 at h0 (also its best), residual 0.74; plain 0.71; 7 of 10 years positive; 0.46 after nine controls.
  - `cf`: 0.21 at h0, 1.10 at h40; fragile (clipped 0.02, 65% live).
- **Runner-up 1: `__neg_one_h21`.** The same short over every overnight slot (after-close, weekend and pre-open), −1 on each event.
  - `ex` 0.67 at h0, residual 0.74, plain 0.62, but only 0.13 after all controls: it is mostly NW3's bad-news leg plus the hard-news short.
  - `cf` 0.50 at h0, 1.22 at h40: the sturdiest of the three on `cf`.
- **Runner-up 2: `__ox_1530_z2_h5`.** NW2's 15:30 tail continuation on overnight news only. `ex` 0.61 at h0 (plain 0.67), but redundant with NW2's main (correlation 0.74, residual 0.02). `cf` −0.66.
- **Total:** 45 registered alphas (33 expressions, 12 controls or contrasts); nothing dropped.
- **For the user to judge:**
  1. **The thesis as written (overnight news gaps continue, both signs) does not hold in a dollar book.** In σ units news gaps continue slightly and no-news gaps fade, so the doubt test passes. But a book that buys good-news gaps loses: the volatile ones revert, and good-news names underperform the market. Only the negative-gap leg pays, and as a short against the market.
  2. **"Short the overnight hard-news names" is the bigger signal** (0.73-0.74 at h0 at H = 10-21, 8 of 10 years). It is a control here, as in NW3 (correlation 0.64-0.80 with NW3's version). Whether it is a style or volatility effect the neutraliser leaves in, or real post-news underperformance, is still open. It should be settled before news alphas are combined, because NW3's and NW4's mains both lean on it (correlation 0.23-0.34 at h0).
  3. **The `PRE` choice is in-sample.** Over its own same-slot control the main keeps 0.57, and the after-close complement loses, which argues for a real timing effect (news released just before the open is priced less completely than news released the evening before). But `cf` was weaker for the main than for the slot-free runner-up. If one is kept as a feature, `__neg_one_h21` is the safer one.
  4. **Costs:** turnover at h0 is 0.15 (main) and 0.13 (`__neg_one_h21`); net at h0 is −0.05 and −0.13. Both are slow enough to smooth at the strategy level: net at the best-net half-life (h40-h60) is 0.23 / 0.28 on `ex` and 0.80 / 0.84 on `cf`.

## 7. Harness gaps or data problems

- **The leak gate cannot see news counts** (as in NW1-NW3): 41 of the 45 alphas are "untestable" on the stock synthetic panel. I seeded the nine count keys by hand and ran the dense check. The publication-slot logic itself (`OVN`/`AH`/`PRE`/`DAY` from the New York minute) is outside what any seeded test covers; a small fixed-time unit test of `_nw4_links` would be the right guard if this module is kept.
- **The 30-live-name floor decides what can be read.** The catalogue's own main and lagged variant are live on 23-24% of sessions. The short holds (`__neg_h5` 5%, `__neg_pre_h10` 12%), the held-gap filter (3%) and the daytime contrast (4%) are unreadable. On `cf` the main's coverage fell to 65%. The Sess column is in every table.
- **One-signed books need the vs-all workaround** (NW3's point): with the z transform most event names clip at −3, so `__neg_h21` (gap-weighted) and `__neg_one_h21` (flat) differ only through the small gaps.
- **An EWMA on a sparse book fills dead sessions** (positions carry for up to two half-lives). The slow half-life columns of sparse alphas (the main at h20, `__vol` at h20) are therefore not comparable with their h0 numbers.
- **Event study column dropped:** my first event study also had a 15:30 → close column. It was wrong for big moves (z1530 is clipped at ±6 and the close-based return was not), so it is not reported.
- **Not done:** the `known_safe` timing variant; NWC11 (a firm's own share of overnight news) as a conditioner; NWC3 (days since the last article).
