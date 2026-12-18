# NW2 · `news_day_continuation`: hard-news moves keep going

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: appended to `src/veyra/research/alphas/r2/news.py` (NW1's code untouched; NW2 reuses its loaders). All names start with `r2_nw2_news_day_continuation`. Benzinga data are used only as article ids, timestamps, ticker links and channel labels (counts); no headline or article text is read.*

## 1. Mechanism

Investors under-react to firm news, so the industry-adjusted move on a day with a hard corporate article should continue for several days instead of reverting. The catalogue's doubt test: hard-news moves should not revert as much as no-news moves (NW1).

**Data and timing** (windows, LIST rule, share-class spread and `z` exactly as NW1; see `NW1.md`):
- `HARDF[k]`: a one-ticker non-LIST article with a CORP channel (earnings, guidance, m&a, asset sales, offerings, financing, buybacks, dividends, stock split, management, contracts, fda, legal) in the R-window of k (close of k−1 to close of k). `HARD`: any non-LIST CORP article. `NEWS`: any non-LIST article.
- `ERNX[k]`: a NARROW (1-2 tickers) earnings-channel article in the R-window of k or k−1. "Not earnings" means `ERNX` = 0.
- The event value x (`z[k]`, its sign, or a part of the move) is placed at row k+1 (the R-window holds articles published after 15:30 of k) and decayed linearly: `DECAY(x, k+1, H)` = x·(1 − (t − k − 1)/H) on rows k+1 .. k+H. A newer event replaces the older one.
- Names with no live event get 0 (`gated=True`); a session with fewer than 30 live universe names is NaN for every name (catalogue N6, and the brief's NaN rule).
- **15:30 versions** (`__1530*`): the event is an article known by 15:30 of t (K-window: published from 15:30 of t−1 to 15:30 of t), and the move is the close(t−1) → 15:30 move of t (`z1530`, industry-adjusted, over σ63 through t−1). Row t scores `z1530[t]`; rows t+1 .. t+H−1 score the full-day `z[t]` on the same decay (1 − a/H at age a). This enters at the close of the news day itself, one session earlier than the catalogue's row k+1. Earnings exclusion there: no NARROW earnings article known by 15:30 of t or in the R-window of t−1.
- Overnight / intraday parts (`__on`, `__id`, `__1530_id`): `g` and `zi` are the industry-adjusted `r_on` and `r_id` over their own 63-session std (catalogue N5); the 15:30 intraday part is the open → 15:30 move (`r_id_1530`) over the std of `zi`.

**Sanity check (2012-2021, primary names):** about 21 HARDF non-earnings events a session with |z| ≥ 0.5, 84 NEWS non-earnings events, 28 HARDF earnings events, 860 NONEWS name-days.

**Event study before any evaluation** (2012-2021, mean of sign(z[k]) × later industry-adjusted returns in σ units):

| Set (|z| ≥ 0.5) | day k+1 (missed by the catalogue's trade) | k+2..k+6 | k+2..k+21 |
|---|---|---|---|
| HARDF, not earnings | +0.001 | −0.010 | −0.011 |
| HARD not focused | +0.009 | −0.013 | −0.048 |
| NEWS, not earnings | +0.008 | −0.019 | −0.015 |
| HARDF, earnings | +0.022 | +0.006 | +0.027 |
| NONEWS | −0.007 | −0.014 | −0.026 |
| All names | −0.005 | −0.014 | −0.025 |

- News-day moves do not continue on average; they revert less than no-news moves (the doubt test passes only in the relative sense).
- By |z| bucket, the HARDF continuation sits in the tail: |z| ≥ 3 gives +0.060 on day k+1 and +0.041 over k+2..k+6, against +0.027 and −0.055 for all names. Most HARDF events are small moves (43% have |z| 0.5-1), which revert (−0.029 over k+2..k+6).
- Only earnings days (excluded by the thesis) drift in the plain sense.

**Leak checks.**
- `leak.check_alpha` passes for the controls on every name (`__ctrl_all`, `__ctrl_1530_all`, `__ctrl_nonews`); every other NW2 alpha is "untestable" on the stock synthetic panel, whose article counts are all zero.
- I seeded all eleven count keys myself (script pattern from NW1/FQ2): the K-window keys `r2nw_kx`, `r2nw_kl`, `r2nw_kfc`, `r2nw_kern`, `r2nw_kc` as known at 15:30 (`seed`), the R-window keys `r2nw_rx`, `r2nw_rl`, `r2nw_rc`, `r2nw_rxa`, `r2nw_rern`, `r2nw_rfc` as post-cut-off data (`post_cutoff`, perturbed at row t like the close). Same-day, future-rows and look-back checks pass for all 42 alphas. Sparse alphas (|z| ≥ 2-3, small/large half, the NONEWS contrast) needed denser seeds or wider synthetic panels (N up to 12,000) before they had live rows; each was rerun until its score was live on the tested rows.
- **Dense event-table check** (FL28 pattern): for 49 values of t, blank the K-window counts after row t and the R-window counts from row t on; the score of rows ≤ t must not change. All 42 pass. A deliberately leaky self-test alpha (an R-window count used at its own row) fails it at every t, so the check bites.
- Channel edits: only 0.2% of the FOC CORP articles of 2012-2021 were edited more than an hour after publication (0.06% more than a day), so the latest-version channel labels are not a material leak. No `known_safe` variant was run.
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass (no new grid parameters).

## 2. Expressions tried (`ex`, 2012-2021)

How to read the table:
- **Styled** (the headline: industry + beta, volatility and size) shows gross Sharpe at the best-gross half-life (h) · gross at h0 · residual Sharpe after momentum and 5-day reversal (best-gross h).
- **Plain** (industry only) shows gross best (h) · h0.
- **IC t** is the styled Newey-West IC t over all names; **ev** is the IC t over the live (event) names. **TO** is turnover at the best-gross half-life. **Net** is the styled best-net Sharpe. **Cov** is the share of sessions with a live book (below 1 when fewer than 30 names were live).
- All are `transform="z"` and `gated=True`. Controls and contrasts are marked.

| Suffix | What is different | Why | Styled | Plain | IC t / ev | TO | Net | Cov |
|---|---|---|---|---|---|---|---|---|
| (none) | HARDF, not earnings, \|z\| ≥ 0.5, DECAY(z, k+1, 5) | the catalogue's formula (a) | 0.15 (60) · −0.13 · 0.11 | 0.07 (2) · −0.01 | −0.16 / −0.04 | 0.05 | −0.24 | 1.00 |
| `__news` | any NEWS day (b) | broader event | 0.17 (2) · −0.12 · 0.87 | 0.07 (60) · −0.08 | −0.30 / 0.02 | 0.37 | −0.32 | 1.00 |
| `__hardnf` | HARD but not focused (c) | multi-ticker hard news | 0.40 (0) · 0.40 · 0.48 | 0.57 (0) · 0.57 | −0.50 / −0.67 | 0.69 | −0.50 | 0.73 |
| `__ern` | earnings days included (d) | PEAD contrast | 0.27 (60) · −0.30 · 0.11 | 0.28 (60) · −0.15 | 1.22 / 0.76 | 0.05 | −0.15 | 1.00 |
| `__h3` | H = 3 (e) | horizon | 0.15 (60) · −0.31 · 0.12 | 0.03 (2) · −0.11 | −1.20 / −0.81 | 0.05 | −0.24 | 0.97 |
| `__h10` | H = 10 (e) | horizon | 0.20 (2) · 0.16 · 0.44 | 0.20 (0) · 0.20 | 0.42 / 1.19 | 0.26 | −0.28 | 1.00 |
| `__h21` | H = 21 | horizon | 0.23 (0) · 0.23 · 0.53 | 0.27 (0) · 0.27 | 1.59 / 1.76 | 0.25 | −0.21 | 1.00 |
| `__sign` | x = sign(z) | direction only, no size | 0.41 (60) · −0.05 · 0.38 | 0.18 (0) · 0.18 | 0.84 / 0.85 | 0.05 | −0.06 | 1.00 |
| `__on` | x = g[k], overnight part | where does the news return sit? | −0.00 (60) · −0.15 · −0.11 | −0.03 (60) · −0.22 | 0.28 / −0.33 | 0.05 | −0.40 | 1.00 |
| `__id` | x = zi[k], open → close part | Jiang-Li-Wang split the return intraday | 0.46 (40) · −0.05 · 0.51 | 0.29 (2) · 0.24 | −0.52 / 0.49 | 0.06 | −0.01 | 1.00 |
| `__small` | small half only | catalogue prediction | −0.01 (60) · −0.31 · −0.05 | 0.08 (2) · −0.01 | 1.01 / 0.66 | 0.05 | −0.25 | 0.73 |
| `__large` | large half only | its complement | 0.04 (60) · −0.37 · 0.03 | −0.05 (60) · −0.29 | −0.69 / −0.73 | 0.05 | −0.39 | 0.97 |
| `__z2_h10` | \|z\| ≥ 2, H = 10 | the event study puts the drift in the tail | −0.01 (0) · −0.01 · 0.13 | −0.09 (2) · −0.09 | −1.05 / −0.31 | 0.50 | −0.43 | 0.85 |
| `__z3_h21` | \|z\| ≥ 3, H = 21 | further in the tail | −0.14 (60) · −0.19 · −0.22 | 0.04 (0) · 0.04 | −0.89 / −0.55 | 0.04 | −0.34 | 0.93 |
| `__news_z2_h10` | any NEWS, \|z\| ≥ 2, H = 10 | more tail events | 0.32 (2) · 0.29 · 0.68 | 0.37 (2) · 0.35 | 0.18 / 0.68 | 0.26 | −0.43 | 1.00 |
| `__id_hold63` | zi[k], held flat 63 sessions | `__id` peaked at h40: slow drift | 0.41 (0) · 0.41 · 0.55 | 0.28 (0) · 0.28 | **3.09 / 3.15** | 0.09 | −0.14 | 1.00 |
| `__sign_hold63` | sign(z), held 63 sessions | the same for the direction | 0.26 (40) · 0.18 · 0.21 | 0.17 (60) · 0.13 | 2.09 / 2.30 | 0.03 | −0.23 | 1.00 |
| `__1530` | [1530] FOC CORP known by 15:30 of t, z1530, H = 5 | enter on the news day itself | 0.35 (2) · 0.25 · 0.65 | 0.38 (2) · 0.35 | −0.72 / −0.43 | 0.38 | −0.10 | 1.00 |
| `__1530_h2` | [1530] H = 2 (t and t+1) | the event study's day-1 continuation | 0.40 (60) · 0.31 · 0.40 | 0.58 (0) · 0.58 | −1.40 / −1.11 | 0.05 | 0.05 | 0.78 |
| `__1530_z1` | [1530] \|z1530\| ≥ 1 | threshold | 0.28 (5) · 0.14 · 0.50 | 0.31 (0) · 0.31 | −1.37 / −1.01 | 0.22 | −0.23 | 0.95 |
| `__1530_z2_h3` | [1530] \|z1530\| ≥ 2, H = 3 | tail | 0.47 (0) · 0.47 · 0.75 | 0.62 (0) · 0.62 | 1.25 / 1.85 | 0.03 | 0.35 | **0.02** |
| `__1530_z2_h5` | [1530] \|z1530\| ≥ 2, H = 5 | tail | 0.06 (60) · −0.17 · 0.17 | 0.04 (60) · −0.24 | −1.13 / −0.76 | 0.04 | −0.09 | **0.15** |
| `__1530_z2_h10` | [1530] \|z1530\| ≥ 2, H = 10 | tail | 0.51 (2) · 0.44 · 0.68 | 0.42 (2) · 0.34 | −1.19 / −0.16 | 0.27 | 0.10 | 0.84 |
| `__1530_hard_z2_h5` | [1530] any non-LIST CORP article, \|z1530\| ≥ 2 | more hard events than FOC only | 0.18 (0) · 0.18 · 0.34 | 0.53 (0) · 0.53 | −1.16 / −1.22 | 0.41 | −0.22 | 0.39 |
| **`__1530_news_z2_h5`** | [1530] any non-LIST article known by 15:30, \|z1530\| ≥ 2, H = 5 | enough tail events for a daily book | **0.81 (0) · 0.81 · 1.01** | **0.87 (0) · 0.87** | −0.35 / 0.06 | 0.83 | −0.06 | 0.96 |
| `__1530_news_z1_h5` | the same at \|z1530\| ≥ 1 | plateau | 0.43 (2) · 0.41 · 1.07 | 0.46 (0) · 0.46 | −0.40 / −0.53 | 0.37 | −0.17 | 1.00 |
| `__1530_news_z15_h5` | at \|z1530\| ≥ 1.5 | plateau | 0.51 (2) · 0.42 · 0.99 | 0.44 (0) · 0.44 | −1.16 / −1.17 | 0.38 | −0.33 | 1.00 |
| `__1530_news_z3_h5` | at \|z1530\| ≥ 3 | plateau | 0.16 (0) · 0.16 · 0.33 | 0.34 (0) · 0.34 | 0.21 / 0.29 | 0.45 | −0.11 | 0.43 |
| `__1530_news_z2_h3` | H = 3 | plateau | 0.74 (2) · 0.66 · 1.03 | 0.71 (0) · 0.71 | 0.43 / 0.85 | 0.40 | 0.03 | 0.75 |
| `__1530_news_z2_h10` | H = 10 | plateau | 0.63 (0) · 0.63 · 0.95 | 0.81 (0) · 0.81 | 0.20 / 0.38 | 0.49 | −0.15 | 1.00 |
| `__1530_news_z2_h5_ern` | earnings days included | does earnings news help? | 0.62 (0) · 0.62 · 0.94 | 0.56 (0) · 0.56 | 0.51 / 0.95 | 0.79 | −0.08 | 0.99 |
| `__1530_id` | [1530] FOC CORP, intraday part: open → 15:30 at t, then zi[t] | the slow intraday-part drift, entered at t | 0.64 (40) · 0.45 · 0.73 | 0.65 (2) · 0.65 | 0.71 / 1.05 | 0.06 | 0.17 | 1.00 |
| `__1530_news_id` | the same on any non-LIST article | broader event | 0.27 (60) · 0.04 · 0.43 | 0.19 (0) · 0.19 | −1.15 / −1.46 | 0.06 | −0.22 | 1.00 |
| `__ctrl_all` (control) | the main's score on every name | the key control: same score, no news filter | −0.28 (60) · −0.57 · −0.56 | −0.21 (60) · −0.34 | −0.12 / −0.05 | 0.13 | −0.72 | 1.00 |
| `__ctrl_nonews` (contrast) | the main's score on NONEWS days | the thesis says these revert | −0.38 (60) · −0.84 · −0.61 | −0.31 (60) · −0.63 | −0.52 / −0.35 | 0.12 | −0.87 | 1.00 |
| `__ctrl_all_z2_h10` (control) | every name, \|z\| ≥ 2, H = 10 | control for `__z2_h10`, `__news_z2_h10` | −0.27 (0) · −0.27 · 0.51 | −0.14 (60) · −0.16 | −1.71 / −1.53 | 0.44 | −0.68 | 1.00 |
| `__ctrl_all_id_hold63` (control) | zi on every name, held 63 | control for `__id_hold63` | −0.26 (60) · −0.69 · −0.39 | −0.22 (60) · −0.41 | 0.06 / 0.06 | 0.11 | −0.73 | 1.00 |
| `__ctrl_1530_all` (control) | [1530] every name, \|z1530\| ≥ 0.5 | control for `__1530` | −0.26 (60) · −0.29 · −0.37 | 0.01 (0) · 0.01 | −2.49 / −2.49 | 0.12 | −0.70 | 1.00 |
| `__ctrl_1530_all_id` (control) | [1530] intraday part, every name | control for `__1530_id` | −0.23 (60) · −0.37 · −0.20 | −0.05 (0) · −0.05 | −2.28 / −2.28 | 0.12 | −0.70 | 1.00 |
| `__ctrl_1530_all_z2_h5` (control) | [1530] every name, \|z1530\| ≥ 2, H = 5 | control for the main | 0.50 (0) · 0.50 · 1.13 | 0.54 (0) · 0.54 | −0.26 / −0.48 | 0.75 | −0.56 | 1.00 |
| `__ctrl_1530_all_z2_h10` (control) | the same, H = 10 | control for `__1530_z2_h10` | 0.47 (0) · 0.47 · 1.34 | 0.56 (0) · 0.56 | −0.73 / −0.47 | 0.44 | −0.57 | 1.00 |
| `__1530_nonews_z2_h5` (contrast) | [1530] \|z1530\| ≥ 2, no article of any kind known by 15:30 | the no-news leg of the main | 0.26 (0) · 0.26 · 0.77 | 0.25 (0) · 0.25 | −0.65 / −0.73 | 0.78 | −0.76 | 1.00 |

Total: 42 registered alphas, 33 expressions and 9 controls or contrasts.

**Each expression against its same-score control** (daily P&L regression, `ex`; residual Sharpe after the control, and after the control plus 1-month reversal and `pca_s`):

| Expression vs control | Version | Own | Corr | Resid on control | + rev21 + pca_s |
|---|---|---|---|---|---|
| main vs `__ctrl_all` | h0 / best | −0.13 / 0.15 | 0.29 / 0.42 | 0.04 / 0.30 | 0.09 / 0.31 |
| `__news` vs `__ctrl_all` | h0 / best | −0.12 / 0.14 | 0.62 / 0.74 | 0.30 / 0.52 | 0.42 / 0.55 |
| `__h21` vs `__ctrl_all` | h0 / best | 0.23 / 0.18 | 0.31 / 0.42 | 0.43 / 0.33 | 0.58 / 0.29 |
| `__1530` vs `__ctrl_1530_all` | h0 / best | 0.25 / 0.30 | 0.32 / 0.44 | 0.35 / 0.45 | 0.46 / 0.49 |
| `__1530_id` vs `__ctrl_1530_all` | h0 / best | 0.45 / 0.64 | 0.29 / 0.37 | 0.56 / 0.79 | 0.65 / 0.87 |
| `__id_hold63` vs `__ctrl_all_id_hold63` | h0 / best | 0.41 / 0.31 | 0.18 / 0.33 | 0.54 / 0.43 | 0.71 / 0.41 |
| `__z2_h10` vs `__ctrl_all_z2_h10` | h0 / best | −0.01 / −0.17 | 0.29 / 0.37 | 0.07 / −0.07 | 0.05 / −0.14 |
| **`__1530_news_z2_h5` vs `__ctrl_1530_all_z2_h5`** | h0 / best | 0.81 / 0.72 | 0.47 / 0.31 | **0.65 / 0.82** | 0.66 / 0.86 |

(The "own" column is recomputed from the P&L file, so it can differ from the summary by a few hundredths.)

## 3. What I learned

1. **The catalogue's formula is flat because news-day moves do not continue; they only revert less.**
   - Main: 0.15 at h60, −0.13 at h0. The event study shows a mean continuation of zero on day k+1 and a small reversal over the next five days.
   - Its same-score control on every name is clearly negative (−0.28, h0 −0.57), and the NONEWS contrast is worse (−0.38, h0 −0.84). So the news filter does what the thesis says, relative to no news. The main's residual over the control is 0.30 at best-h, 0.04 at h0.
   - The pooled reversal of small moves swamps the drift: about 43% of the HARDF events have |z| below 1, and they revert.
2. **The catalogue's timing gives away the part that continues.**
   - The event study puts the HARDF continuation on day k+1 and in the tail (|z| ≥ 3: +0.06σ on k+1). The catalogue's row k+1 trades at the close of k+1, after that day.
   - Entering on the news day at 15:30 helps everywhere: `__1530` 0.35 (h0 0.25) against the main's 0.15 (h0 −0.13).
3. **The 15:30 tail on any news is the best reading: `__1530_news_z2_h5`, 0.81 at h0, residual 1.01, plain 0.87.**
   - Focused CORP articles alone (`__1530_z2_*`, `__1530_hard_z2_h5`) give too few tail events: on many sessions fewer than 30 names are live, and those sessions are empty (`__1530_z2_h3` trades on 2% of sessions, `__1530_z2_h5` on 15%). Their numbers are noise. Any non-LIST article gives a book on 96% of sessions.
   - Its control (every name with |z1530| ≥ 2) also earns 0.50 at h0, but only on day 1: it is −0.32 at h5 and −0.46 at h10, the usual reversal of big moves. The news version holds up longer (0.72 at h2, 0.44 at h5). The NONEWS contrast earns 0.26 at h0 and is negative from h2 on.
   - So big moves with news continue for a few days, while big moves without news continue for the last half hour and maybe the next day, then revert. That is the thesis, measured on the tail.
   - Over its own control the main keeps a residual of 0.65 at h0 and 0.82 at its best, and 0.66-0.86 after also removing 1-month reversal and `pca_s`.
4. **A slow drift lives in the intraday part of the news-day move.**
   - Splitting the news-day move: the overnight part (`__on`) has nothing (0.00); the open → close part (`__id`) earns 0.46 at h40.
   - Holding it flat for 63 sessions (`__id_hold63`) gives the highest IC t of the thesis (3.1, event IC t 3.2) and 0.41 gross at h0. Its all-names control is −0.26 (h0 −0.69). Entered at 15:30 (`__1530_id`) it earns 0.64 at h40 (h0 0.45, plain 0.65).
   - This is the closest reading of Jiang, Li and Wang (2021), whose continuation sits in the return around the news. The P&L correlation with the 15:30 tail main is 0.17, so it is a different trade.
   - It only works on focused hard news: on any article (`__1530_news_id`) it falls to 0.27.
5. **Predictions that fail on `ex`:**
   - The small half is no stronger (`__small` −0.01, `__large` 0.04). For the main expression the liquidity terciles are 0.56 / 0.58 / 0.26 (low / mid / high), so the two less liquid thirds carry it.
   - H = 5 is not special for the catalogue's formula (H = 3, 5, 10, 21: 0.15, 0.15, 0.20, 0.23). It is the best H for the 15:30 tail version (3 / 5 / 10: 0.74 / 0.81 / 0.63).
   - Earnings days help the close-based formula only at long smoothing (`__ern` 0.27 at h60, long side). In the 15:30 tail they dilute it (`__1530_news_z2_h5_ern` 0.62 against 0.81).
   - Busy-day (NW71) and coverage (`COVR`) conditioning were not tried.
6. **The main expression is not carried by a few names, but its IC is weak.**
   - Top 1% of name-days give 17% of absolute P&L, the top 10 names 25% of the P&L. Clipping returns at ±30% gives 0.85.
   - The largest name-days are real moves (ARCT and VXRT 2021, SRPT 2016, GME January 2021, VVUS 2012), none flagged `suspect`.
   - Both sides pay (long Sharpe 0.41, short 0.69).
   - Its IC t over the event names is about 0 (0.06): the P&L comes from the size of the largest z-scored moves, not from the ordering of all live names. That makes it fragile (see `cf`).

## 4. Robustness of the chosen ones

- **`__1530_news_z2_h5`:**
  - Threshold: |z1530| ≥ 1 / 1.5 / 2 / 3 give 0.43 / 0.51 / 0.81 / 0.16. Positive throughout, but 2 is a peak, not a plateau. The 3 version is live on only 43% of sessions.
  - Horizon: H = 3 / 5 / 10 give 0.74 / 0.81 / 0.63. The P&L correlations between these are 0.67-0.87.
  - Eras (styled, best-h = h0): 2012-14 1.23, 2015-19 0.69, 2020-21 0.44. By year: positive in 7 of 10 (2015 −0.14, 2016 −0.70, 2018 −1.33).
  - Both neutralisations: styled 0.81, plain 0.87.
  - Smoothing: 0.81 / 0.72 / 0.44 / 0.22 at h0 / 2 / 5 / 10. It needs h0-h2, so turnover is 0.83 at h0 and net is −0.06.
  - P&L correlation with plain 1-day reversal −0.31, 1-month reversal −0.25, NW1's main (`__1530_d4`) −0.27, intraday momentum (`r2_pm6_id_mom_term`) 0.00.
- **`__1530_id`:**
  - Smoothing: 0.45 / 0.53 / 0.59 / 0.59 / 0.62 / 0.64 / 0.57 at h0 / 2 / 5 / 10 / 20 / 40 / 60. Smooth, and best slow.
  - Eras (best-h): 2012-14 0.27, 2015-19 0.76, 2020-21 0.78. By year: positive in 9 of 10 at best-h (2015 −0.67).
  - Concentrated: top 10 names 50% of P&L, led by biotech event names (ICPT, ACAD, PBYI). One top name-day (OPHT, December 2016, −86%) carries the `suspect` flag; the drop looks like a real trial failure. Clipping at ±30% gives 0.60.
  - Its relatives agree: `__id` 0.46 (h40) and `__id_hold63` 0.41 (IC t 3.1).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · resid · net | By year, styled (best-h / h0) |
|---|---|---|---|
| `__1530_news_z2_h5` (main) | 0.18 (40) · −0.52 · 0.16 · −2.0 · −0.16 | 0.13 (20) · −0.81 · 0.44 · −0.17 | 2022 0.55 / 0.22; 2023 −0.30 / −0.99 |
| `__1530_id` | 0.62 (40) · −0.93 · 0.61 · −0.7 · 0.19 | 0.42 (40) · −0.95 · 0.61 · 0.10 | 2022 1.24 / −0.59; 2023 0.03 / −1.18 |
| catalogue main | 1.29 (40) · −1.10 · 1.37 · 0.5 · 0.90 | 0.84 (40) · −1.15 · 1.17 · 0.56 | 2022 1.66 / −1.19; 2023 0.87 / −1.08 |

- **The main expression does not hold on `cf`.** Its short-horizon edge (h0-h2 on `ex`) turns negative (h0 −0.52, h2 −0.94) and is negative in 2023 at h0 (−0.99). Only heavy smoothing keeps a small positive number (0.18 at h20-h40).
- **The slow reading holds and the fast one flips.** All three are negative at h0 on `cf` (−0.5 to −1.1) and positive at h20-h60. `__1530_id` holds its `ex` level at h40 (0.62 against 0.64). The catalogue's formula, flat on `ex` (0.15 at h60), earns 1.29 at h40 on `cf`, positive in both years.
- One reading is that in 2022-23 news-day moves reverted for a few days and then drifted. The short continuation that carried the main on `ex` did not survive; the slower drift may have strengthened. Two years is short, and the catalogue main's swing from 0.15 to 1.29 is more than its `ex` record supports.

## 6. Recommendation

- **Main: `r2_nw2_news_day_continuation__1530_news_z2_h5`.** On names with a non-LIST article known by 15:30 of t (not earnings) and an industry-adjusted move to 15:30 of at least 2σ: score the move at the close of t, then the full-day move decayed over four more sessions.
  - `ex`: styled 0.81 at h0 (also its best), residual 1.01; plain 0.87. Residual over its same-score control 0.65 (h0) to 0.82 (best).
  - `cf`: fails at its own horizon (h0 −0.52); 0.18 only when smoothed to h40.
  - It is the best `ex` reading of the thesis, and the one that shows the mechanism most clearly (news big moves continue for days, no-news big moves revert after a day). As a tradable signal it is fragile: a threshold peak, a weak IC, and a `cf` failure.
- **Runner-up 1: `__1530_id`.** The intraday part of the move on a focused hard-news day, entered at 15:30, best smoothed (h40).
  - `ex` 0.64 (h0 0.45), residual 0.73, plain 0.65; residual over its control 0.79-0.87.
  - `cf` 0.62 at h40: the only expression that kept its `ex` level. Concentrated in biotech event names.
- **Runner-up 2: the catalogue's own formula (the main name)**, run on `cf` as the reference. `ex` 0.15 (h60); `cf` 1.29 (h40), negative at h0 in both windows.
- **Total:** 42 registered alphas (33 expressions, 9 controls or contrasts); nothing dropped.
- **For the user to judge:**
  1. The thesis holds only relative to no-news moves. In absolute terms, a news-day move in the top 2,000 does not continue on average in 2012-2021. Every expression's value is best read against its same-score control (section 2, second table).
  2. Fast against slow. The fast 15:30 tail continuation (main) was the `ex` winner and failed on `cf`. The slow intraday-part drift (`__1530_id`, `__id_hold63`, and the catalogue formula at h40-h60) was weaker on `ex` and held on `cf`. If one is kept for a combination, the `cf` evidence favours the slow family.
  3. The main needs h0-h2 (turnover 0.83, net −0.06). Levers: H = 3 (`__1530_news_z2_h3`, 0.74, turnover 0.40, net 0.03), and trading only the two less liquid terciles where the gross sits.

## 7. Harness gaps or data problems

- **The leak gate cannot see news counts.** `leak.check_alpha` runs news alphas against synthetic ids, so the counts are zero and 33 of the 42 NW2 alphas are "untestable" (evaluated with a warning). I seeded the eleven count keys myself and ran a dense event-table check. Sparse tail alphas also needed wider synthetic panels (N up to 12,000) to have live rows. NW1's suggestion stands: let `disk_inputs` seed the `r2nw_*` keys, the R-window ones as `post_cutoff`.
- **The 30-live-names floor empties many sessions for sparse events.** It is the catalogue's own rule (N6), but it makes `__1530_z2_h3` (2% coverage) and `__1530_z2_h5` (15%) unreadable. The `coverage` column is worth checking for every event alpha.
- **IC on event alphas.** The all-names IC ranks the zeros; even the event IC was about 0 for the main while its P&L Sharpe was 0.81. The z transform puts the P&L on the largest moves, so a rank IC and the P&L can disagree.
- **Not done:** busy-day (NW71) and coverage (`COVR`) conditioning, the `known_safe` timing variant (edits are 0.2% of the event articles), and the two-day reaction `z2`.
