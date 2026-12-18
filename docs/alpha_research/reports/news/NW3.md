# NW3 · `bad_news_drift_asymmetry`: bad news drifts, good news overshoots

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: appended to `src/veyra/research/alphas/r2/news.py` (NW1 and NW2 untouched; NW3 reuses their count loaders, `z`, `z1530`, `_events` and `_min_live`). All names start with `r2_nw3_bad_news_drift_asymmetry`. Benzinga data are used only as article ids, timestamps, ticker links and channel labels (counts); no headline or article text is read.*

## 1. Mechanism

Bad news travels slowly: holders are reluctant to sell and shorting is costly. Good news draws attention buying that overshoots. So after a hard corporate article, a negative move should continue and a positive one should partly reverse. In trading terms both legs are shorts: short the bad-news names (continuation) and short the good-news names (reversal).

**Data and timing** (windows, LIST rule, share-class spread, `z` and the earnings flag exactly as NW1/NW2; see `NW1.md`, `NW2.md`):
- `HARD[k]`: a non-LIST article with a CORP channel (earnings, guidance, m&a, asset sales, offerings, financing, buybacks, dividends, stock split, management, contracts, fda, legal) in the R-window of k. Not `ERNX` (no NARROW earnings article on k or k−1). |z[k]| ≥ 1.
- Catalogue score: x = z[k] if z < 0, −λ·z[k] if z > 0 (λ = 0.5), `HOLD(x, k+1, 10)`: x on rows k+1 .. k+10; a newer event replaces the older one.
- **15:30 versions** (`__1530*`), as in NW2: the event is a non-LIST CORP article known by 15:30 of t (K-window, no earnings article known on t or in the R-window of t−1), the move is z1530[t] (close t−1 → 15:30, industry-adjusted, over σ63 through t−1). Row t scores asym(z1530[t]); rows t+1 .. t+9 asym(z[t]). This enters at the close of the news day, one session before the catalogue's row k+1.
- **Two book shapes** (the harness's choice of shape changes what the thesis means):
  - *Gated* (the catalogue's N6: standardised among live event names, others 0, `gated=True`). With λ ≥ 0 every live x is negative, so the z transform demeans it: the gated book is long the small asymmetric scores and short the large ones, among event names only. It cannot express "short the bad-news names".
  - *Vs all* (`__vsall`, `__neg`, `__pos`, and most `__1530_*`): ungated; every other universe name scores 0 and is in the book, so the event names are traded against the rest of the market. This is the thesis as stated. With the z transform most event names hit the ±3 clip, so the event weights are close to equal (`__1530_vsall_flat`, −1 on every event, gives the same result).
- Sessions with fewer than 30 live event names are NaN for every name (catalogue N6, brief NaN rule). The **Sess** column below gives the share of `ex` sessions with a position for every alpha; four sparse alphas trade on 10-45% of sessions.

**Event study before any evaluation** (2012-2021, primary universe names, forward windows kept inside 2021; mean of later industry-adjusted returns over σ63, *not* signed: negative = the stock fell):

| Set | sign | day k+1 (missed by row k+1) | k+2..k+11 (the catalogue's hold) | k+2..k+22 | events / session |
|---|---|---|---|---|---|
| HARD, not earnings | z ≤ −1 | −0.013 | **−0.063** | −0.043 | 7.1 |
| | z ≥ 1 | +0.009 | −0.018 | −0.059 | 9.1 |
| NEWS (any non-LIST), not earnings | z ≤ −1 | −0.022 | +0.016 | +0.044 | 20.5 |
| | z ≥ 1 | +0.010 | +0.007 | +0.024 | 25.0 |
| NONEWS | z ≤ −1 | −0.003 | +0.014 | +0.031 | 185 |
| | z ≥ 1 | −0.009 | −0.025 | −0.049 | 182 |
| All names | z ≤ −1 | −0.007 | +0.010 | +0.031 | 231 |
| | z ≥ 1 | −0.006 | −0.022 | −0.040 | 234 |

- Negative moves on hard news continue (−0.063σ over the hold) while negative moves in general revert (+0.010). This is the thesis's negative leg, and it holds in every |z| bucket (−0.08, −0.04, −0.01, −0.11 for 1-1.5, 1.5-2, 2-3, 3+), in both size halves (small −0.076, large −0.057) and in every era (2012-14 −0.034, 2015-19 −0.081, 2020-21 −0.066). In 2012-14 all negative movers drifted too (−0.033), so the news-specific part comes from 2015 on.
- Positive hard-news moves revert (−0.018), but no more than all positive movers (−0.022). The reversal sits in the large half (−0.046); in the small half they continue (+0.036), the opposite of the catalogue's prediction. By era: 2012-14 −0.098, 2015-19 +0.004, 2020-21 +0.075 (continuation in 2020-21, against the prediction).
- Any-article (NEWS) negative moves do not continue. The effect needs a hard corporate channel.
- 15:30 entry (K-window events, from the close of t): negative hard-news events give −0.022 on day t+1 and −0.080 over t+1..t+21; at z1530 ≤ −2, −0.075 on day t+1 and −0.149 over 21 days.

**By channel group** (15:30 K-window events, not earnings, forward t+1..t+10; diagnostic only):
- Bad moves drift most after m&a (−0.20), asset-sale (−0.22), guidance (−0.13) and management (−0.11) articles; after fda, legal, contracts and dividends/buybacks they revert (+0.02 to +0.04).
- Good moves reverse after offerings/financing (−0.20), asset sales (−0.12), legal (−0.09), management (−0.06), and continue after contracts (+0.09), guidance (+0.09) and m&a (+0.03).
- Offerings are 8% of the CORP events, so the result is not the seasoned-offering drift alone.

**Leak checks.**
- `leak.check_alpha` passes for the controls that do not need articles (`__ctrl_all`, `__ctrl_neg_all`, `__ctrl_nonews`, `__ctrl_neg_nonews`, `__ctrl_1530_nonews`, `__ctrl_1530_neg_nonews`, `__ctrl_1530_neg_all`, `__ctrl_1530_vsall_nonews`); the other 38 NW3 alphas are "untestable" on the stock synthetic panel (article counts all zero), and `library.run` logged them as such.
- I seeded the count keys myself (NW2's script, plus the two new channel-group keys `r2nw3_kneg_grp`, `r2nw3_kpos_grp`): the K-window keys as known at 15:30 (`seed`), the R-window keys as post-cut-off data (`post_cutoff`, perturbed at row t like the close). Same-day, future-rows and 4-year look-back checks pass for all 46 alphas. The sparse ones (no-news contrasts, |z| ≥ 2, size halves, the all-hard-news control) needed sparser or denser seeds and wider panels (N up to 1,500) before they had live, varying rows; each was rerun until it did.
- **Dense event-table check** (FL28 pattern): for 49 values of t, blank the K-window counts after row t and the R-window counts from row t on; the score of rows ≤ t must not change. All 46 pass. A deliberately leaky self-test (an R-window event used at its own row) fails at every t, so the check bites.
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass (no new grid parameters; the longest look-back is σ63 plus a 21-session hold).

## 2. Expressions tried (`ex`, 2012-2021)

How to read the table:
- **Styled** (the headline: industry + beta, volatility and size): gross Sharpe at the best-gross half-life (h) · gross at h0 · residual Sharpe after momentum and 5-day reversal (best-gross h).
- **Plain** (industry only): gross best (h) · h0.
- **IC t / ev**: styled Newey-West IC t over all names / over the live event names. **TO**: turnover at the best-gross half-life. **Net**: styled best-net Sharpe. **Sess**: share of `ex` sessions with a position.
- All are `transform="z"`. "g" = gated (event names only), "v" = vs all (ungated). Controls and contrasts are marked.

| Suffix | Book | What is different | Why | Styled | Plain | IC t / ev | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| (none) | g | catalogue (a): HARD, \|z\| ≥ 1, λ 0.5, HOLD 10 from k+1 | the formula | 0.46 (0) · 0.46 · 0.54 | 0.66 (0) · 0.66 | −0.79 / 0.32 | 0.40 | −0.46 | 1.00 |
| `__vsall` | v | main score against the market | the thesis is a short of the event names | 0.71 (5) · 0.49 · 0.67 | 0.71 (5) · 0.54 | 0.44 / 1.76 | 0.11 | 0.07 | 1.00 |
| `__neg` | v | negative leg only (b) | catalogue expects (b) most robust | 0.60 (0) · 0.60 · 0.80 | 0.68 (0) · 0.68 | 0.26 / 1.67 | 0.23 | −0.15 | 0.99 |
| `__neg_g` | g | negative leg, ranked within bad-news names | do bigger bad moves drift more? | 0.03 (0) · 0.03 · 0.03 | 0.29 (0) · 0.29 | −1.33 / −1.14 | 0.46 | −0.70 | 0.99 |
| `__pos` | v | positive leg only: −z on good news | the other leg | 0.77 (10) · 0.20 · 0.65 | 0.68 (10) · 0.17 | 0.61 / 0.67 | 0.08 | 0.00 | 1.00 |
| `__l1` | g | λ = 1 (c): −\|z\| | the sign-free part of the asymmetry | 0.26 (0) · 0.26 · 0.19 | 0.44 (0) · 0.44 | −0.28 / −0.06 | 0.40 | −0.50 | 1.00 |
| `__h5` | g | H = 5 (d) | horizon | 0.56 (0) · 0.56 · 0.63 | 0.52 (0) · 0.52 | 0.29 / 0.50 | 0.72 | −0.50 | 0.99 |
| `__h21` | g | H = 21 (d) | horizon | 0.02 (0) · 0.02 · 0.06 | 0.23 (0) · 0.23 | −1.12 / −0.51 | 0.21 | −0.54 | 1.00 |
| `__small` | g | small half (e) | catalogue: positive reversal lives there | 0.70 (0) · 0.70 · 0.70 | 0.77 (0) · 0.77 | −0.02 / 0.82 | 0.49 | 0.21 | 0.97 |
| `__large` | g | large half | complement | 0.00 (60) · −0.43 · −0.02 | 0.33 (60) · −0.15 | −1.58 / −1.41 | 0.04 | −0.35 | 1.00 |
| `__ctrl_sym` (control) | g | same events, x = z on both signs | symmetric control | 0.20 (0) · 0.20 · 0.44 | 0.35 (0) · 0.35 | 0.83 / 0.85 | 0.39 | −0.43 | 1.00 |
| `__ctrl_nonews` (contrast) | g | main score on NONEWS days | no-news contrast | −0.17 (60) · −0.69 · −0.33 | −0.10 (60) · −0.61 | 0.01 / −0.18 | 0.07 | −0.68 | 1.00 |
| `__ctrl_all` (control) | g | main score on every name | no news filter | −0.50 (60) · −0.69 · −0.85 | −0.21 (60) · −0.50 | −0.26 / −0.44 | 0.07 | −1.00 | 1.00 |
| `__ctrl_neg_nonews` (contrast) | v | `__neg` on NONEWS days | no-news contrast for the leg | 0.21 (60) · −0.51 · 0.25 | 0.05 (60) · −0.47 | −0.45 / 0.94 | 0.06 | −0.22 | 1.00 |
| `__ctrl_neg_all` (control) | v | `__neg` on every name | no news filter | −0.02 (60) · −0.29 · −0.17 | −0.02 (60) · −0.15 | 0.84 / 2.04 | 0.06 | −0.45 | 1.00 |
| `__1530` | g | [1530] main, entered on the news day | NW2: entry at 15:30 helped | 0.58 (0) · 0.58 · 0.69 | 0.70 (0) · 0.70 | 0.79 / 1.07 | 0.42 | −0.36 | 1.00 |
| `__1530_vsall` | v | [1530] against the market | both changes together | 0.83 (5) · 0.53 · 0.81 | 0.79 (5) · 0.49 | 0.54 / 1.77 | 0.11 | 0.21 | 1.00 |
| **`__1530_neg`** | v | [1530] negative leg | the sharpest claim, at 15:30 | **0.75 (2) · 0.70 · 0.94** | **0.73 (2) · 0.72** | −0.15 / 1.75 | 0.15 | −0.03 | 0.99 |
| `__1530_neg_z2` | v | [1530] z1530 ≤ −2 | the event study's tail | −0.11 (40) · −0.13 · −0.07 | −0.02 (40) · −0.02 | −1.42 / 1.41 | 0.04 | −0.45 | **0.23** |
| `__1530_neg_h21` | v | [1530] negative leg held 21 | horizon | 0.67 (0) · 0.67 · 0.91 | 0.68 (0) · 0.68 | 0.04 / 0.69 | 0.12 | −0.08 | 1.00 |
| `__1530_neg_small` | v | [1530] negative leg, small half | size | −0.03 (40) · −0.42 · 0.01 | 0.07 (10) · −0.33 | −2.21 / 1.56 | 0.03 | −0.28 | **0.10** |
| `__1530_neg_large` | v | [1530] negative leg, large half | size | 0.55 (0) · 0.55 · 0.71 | 0.48 (0) · 0.48 | 1.65 / 1.49 | 0.22 | −0.20 | 0.86 |
| `__1530_pos` | v | [1530] positive leg | the other leg | 0.74 (10) · 0.15 · 0.60 | 0.64 (10) · 0.09 | 1.04 / 0.82 | 0.08 | 0.01 | 1.00 |
| `__1530_pos_h21` | v | [1530] positive leg held 21 | horizon | 0.62 (5) · 0.46 · 0.49 | 0.63 (10) · 0.42 | 0.52 / 2.11 | 0.07 | −0.03 | 1.00 |
| `__1530_pos_small` | v | [1530] positive leg, small half | catalogue prediction | 0.64 (10) · 0.07 · 0.59 | 0.67 (10) · −0.09 | −0.13 / −1.20 | 0.07 | 0.19 | **0.45** |
| `__1530_pos_large` | v | [1530] positive leg, large half | event study put the reversal here | 0.73 (10) · 0.40 · 0.56 | 0.39 (10) · 0.28 | 2.41 / 1.35 | 0.07 | −0.02 | 0.94 |
| `__1530_vsall_l1` | v | [1530] λ = 1 | equal legs | 0.81 (5) · 0.50 · 0.76 | 0.76 (5) · 0.45 | 0.67 / 1.68 | 0.11 | 0.18 | 1.00 |
| `__1530_vsall_flat` | v | [1530] −1 on every event, \|z1530\| ≥ 1 | does the move's size matter? | 0.87 (5) · 0.46 · 0.81 | 0.76 (5) · 0.40 | 1.06 / −0.20 | 0.11 | 0.14 | 1.00 |
| `__1530_vsall_hardf` | v | [1530] focused hard articles only | narrower event | 0.60 (5) · 0.37 · 0.58 | 0.57 (10) · 0.33 | 0.30 / 1.52 | 0.11 | 0.07 | 1.00 |
| `__1530_vsall_news` | v | [1530] any non-LIST article | broader event | 0.21 (0) · 0.21 · 0.46 | 0.21 (0) · 0.21 | 1.27 / 1.76 | 0.22 | −0.59 | 1.00 |
| `__1530_vsall_h5` | v | [1530] H = 5 | plateau | 0.77 (10) · 0.54 · 0.73 | 0.67 (10) · 0.44 | 1.10 / 2.00 | 0.10 | 0.12 | 0.98 |
| `__1530_vsall_h21` | v | [1530] H = 21 | plateau | 0.73 (0) · 0.73 · 0.78 | 0.73 (0) · 0.73 | 0.30 / 2.96 | 0.12 | 0.22 | 1.00 |
| `__1530_vsall_z05` | v | [1530] \|z1530\| ≥ 0.5 | plateau | 0.91 (2) · 0.78 · 0.92 | 0.83 (2) · 0.70 | 1.53 / 3.07 | 0.15 | 0.14 | 1.00 |
| `__1530_vsall_z15` | v | [1530] \|z1530\| ≥ 1.5 | plateau | 0.80 (20) · 0.45 · 0.76 | 0.77 (10) · 0.45 | −0.34 / 0.37 | 0.06 | 0.25 | 1.00 |
| `__1530_hn_asym` | g | [1530] every hard-news name (any move), asym(z1530), gated | does the move matter among news names? | 0.63 (0) · 0.63 · 0.76 | 0.60 (0) · 0.60 | 0.39 / 1.31 | 0.39 | 0.19 | 1.00 |
| `__1530_hn_neg` | g | [1530] min(z, 0) among all hard-news names, gated | bad movers vs other news names | 0.60 (0) · 0.60 · 0.93 | 0.66 (0) · 0.66 | −1.19 / 1.22 | 0.39 | −0.02 | 1.00 |
| `__1530_neg_grp` | v | [1530] negative leg, m&a / asset-sale / management / guidance articles | channel groups picked from the `ex` event study | 0.62 (20) · 0.43 · 0.67 | 0.66 (20) · 0.50 | −0.06 / 0.27 | 0.05 | 0.20 | 0.69 |
| `__1530_pos_grp` | v | [1530] positive leg, offering / financing / legal / asset-sale / management | the same, picked on `ex` | 0.50 (2) · 0.40 · 0.41 | 0.41 (2) · 0.40 | 0.33 / 1.25 | 0.08 | −0.03 | **0.39** |
| `__ctrl_1530_sym` (control) | g | [1530] x = z on both signs | symmetric control for `__1530` | 0.38 (0) · 0.38 · 0.65 | 0.45 (0) · 0.45 | 0.68 / 0.89 | 0.40 | −0.34 | 1.00 |
| `__ctrl_1530_nonews` (contrast) | g | [1530] `__1530` on names with no article known by 15:30 | no-news contrast | −0.30 (0) · −0.30 · 0.25 | −0.15 (0) · −0.15 | −0.58 / −0.56 | 0.48 | −1.01 | 1.00 |
| `__ctrl_1530_neg_nonews` (contrast) | v | [1530] `__1530_neg` with no article known | no-news contrast for the main | 0.09 (60) · −0.03 · 0.17 | −0.01 (60) · −0.03 | 0.21 / 1.45 | 0.05 | −0.33 | 1.00 |
| `__ctrl_1530_neg_all` (control) | v | [1530] `__1530_neg` on every name | no news filter | 0.34 (0) · 0.34 · 1.12 | 0.37 (0) · 0.37 | 1.52 / 3.12 | 0.31 | −0.45 | 1.00 |
| `__ctrl_1530_vsall_sym` (control) | v | [1530] x = z on both signs, vs all | symmetric control for `__1530_vsall` | 0.31 (0) · 0.31 · 0.66 | 0.35 (0) · 0.35 | −1.93 / 0.61 | 0.30 | −0.46 | 1.00 |
| `__ctrl_1530_vsall_nonews` (contrast) | v | [1530] `__1530_vsall` with no article known | no-news contrast | 0.13 (60) · 0.02 · 0.22 | −0.02 (0) · −0.02 | −0.23 / 0.67 | 0.05 | −0.32 | 1.00 |
| `__ctrl_1530_hard_short` (control) | v | [1530] −1 on every hard-news name, any move | is it the news or the move? | 0.66 (2) · 0.65 · 0.61 | 0.59 (2) · 0.58 | 2.93 / 0.11 | 0.13 | −0.24 | 1.00 |
| `__ctrl_1530_hard_short_quiet` (control) | v | [1530] the same, \|z1530\| < 1 only | hard news without a move | 0.51 (0) · 0.51 · 0.46 | 0.48 (0) · 0.48 | 2.64 / 0.13 | 0.18 | −0.51 | 1.00 |

Total: 46 registered alphas, 33 expressions and 13 controls or contrasts.

**P&L correlations** (daily styled gross, each at its best-gross half-life; at h0 in brackets where different):

| | sym (`__ctrl_sym` / `__ctrl_1530_sym`) | no-news contrast (`__ctrl_nonews` / `__ctrl_1530_nonews`) | NW2 main (`__1530_news_z2_h5`) | 1-day rev | 1-month rev | `pca_s` |
|---|---|---|---|---|---|---|
| catalogue main | +0.46 / +0.37 | +0.07 | +0.16 | −0.13 (−0.09) | −0.11 | −0.05 |
| `__1530_neg` (main) | +0.52 / +0.49 (+0.58) | +0.16 (+0.26) / +0.16 (+0.23) | +0.13 (+0.23) | −0.30 (−0.22) | −0.32 | −0.17 |
| `__1530_vsall` | +0.08 / +0.07 | +0.05 / −0.02 | −0.02 | 0.00 | −0.05 | −0.02 |
| `__1530_pos` | −0.31 / −0.29 | −0.15 / −0.15 | −0.10 | +0.28 | +0.30 | +0.18 |

Among the picks: `__1530_neg` vs `__1530_pos` +0.09, vs `__1530_vsall` +0.72; `__1530_pos` vs `__1530_vsall` +0.64; `__ctrl_1530_hard_short` vs `__1530_neg` +0.46, vs `__1530_pos` +0.49, vs `__1530_vsall` +0.64.

**Each expression against its controls** (daily gross P&L regression; residual Sharpe after the control(s), then after also removing 1-month reversal and `pca_s`):

| Expression | Version | Own | Controls (corr → residual) | After all controls | + rev21 + `pca_s` |
|---|---|---|---|---|---|
| catalogue main | h0 = best | 0.46 | sym +0.46 → 0.41; nonews +0.07 → 0.50; all +0.18 → 0.59 | 0.44 | 0.41 |
| **`__1530_neg`** | h0 / best | 0.70 / 0.75 | hard_short +0.44 → 0.45 / 0.50; neg_all +0.35 → 0.62 / 0.68; neg_nonews +0.22 → 0.72 / 0.74 | 0.28 / 0.39 | 0.48 / 0.72 |
| `__1530_vsall` | h0 / best | 0.53 / 0.83 | hard_short +0.62 → 0.16 / 0.54; vsall_sym +0.04 → 0.52 / 0.82; vsall_nonews −0.02 → 0.53 / 0.85 | 0.14 / 0.51 | 0.11 / 0.56 |
| `__1530_vsall_z05` | h0 / best | 0.78 / 0.91 | hard_short +0.73 → 0.44 / 0.64 | 0.40 / 0.59 | 0.40 / 0.65 |
| `__1530_pos` | h0 / best | 0.16 / 0.74 | hard_short +0.44 → −0.15 / 0.48 | −0.15 / 0.48 | −0.49 / 0.22 |
| `__1530_neg_grp` | h0 / best | 0.43 / 0.62 | hard_short +0.27 → 0.26 / 0.46; `__1530_neg` +0.58 → 0.03 / 0.33 | 0.02 / 0.30 | 0.16 / 0.59 |

## 3. What I learned

1. **The catalogue's gated formula measures the wrong thing.** With λ = 0.5 every live score is negative, and standardising among the live names turns it into "long the small asymmetric scores, short the large ones" within the event set. It earns 0.46 at h0 (plain 0.66), but only in the least liquid tercile (0.85 / 0.27 / −0.36 by liquidity) and only unsmoothed. Within the bad-news names alone, the size of the bad move carries nothing (`__neg_g` 0.03).
2. **Traded against the market, both legs pay, and both are shorts.** `__neg` 0.60 at h0 (plateau 0.27-0.60 across half-lives) and `__pos` 0.77 at h10. Together (`__vsall`) 0.71. The symmetric control (continuation on both signs: long good news, short bad news) earns 0.20 gated and 0.31 vs all, and its P&L correlation with the vs-all book is about 0.1. So the asymmetry, not continuation, is what pays: a hard-news mover underperforms whichever way it moved.
3. **Entering at 15:30 of the news day helps, as in NW2.** `__1530_vsall` 0.83 (h5; h0 0.53, plateau 0.53-0.83 across all half-lives), `__1530_neg` 0.75 (h0 0.70), against 0.71 and 0.60 for the catalogue's row k+1. The event study shows why: day t+1 holds a third of the 10-day bad-news drift.
4. **The news filter does the work, relative to no news.** The no-news contrasts are flat or negative at h0: −0.69 (`__ctrl_nonews`), −0.51 (`__ctrl_neg_nonews`), −0.03 (`__ctrl_1530_neg_nonews`), 0.02 (`__ctrl_1530_vsall_nonews`). The negative leg on every name is −0.29 (row k+1) and 0.34 at 15:30; the latter runs against 1-day reversal (P&L correlation −0.54), a continuation of big drops into the close. Only hard corporate articles carry it: any non-LIST article gives 0.21 (`__1530_vsall_news`), focused hard articles only 0.60.
5. **A large part is "short the hard-news names", whatever the move.** The control that shorts every name with a hard article known by 15:30, any move, earns 0.66 (h2; h0 0.65, IC t 2.9), and 0.51 on the names that did not move (|z1530| < 1). Over this control:
   - the vs-all book keeps 0.54 at its best half-life but only 0.16 at h0 (correlation 0.62);
   - the negative leg keeps more (0.45 at h0, 0.50 best; 0.28-0.39 after all three of its controls);
   - the positive leg keeps 0.48 at h10 and nothing at h0.

   In the unweighted event study, hard-news names that did not move do not underperform (+0.004σ over t+1..t+10). The style-neutralised book does, so the "short hard news" P&L may partly be a style or volatility effect that the event study's σ-scaling hides. I did not resolve which. It is worth knowing before this family is combined with other news alphas.
6. **Within hard-news names, the bad move matters.** `__1530_hn_neg` (gated among all hard-news names: the bad movers against the other news names) earns 0.60 at h0, residual 0.93, with correlation −0.01 to the short-the-news control. But it correlates 0.73 with the symmetric 15:30 control: among news names it is close to NW2's continuation.
7. **Predictions that fail on `ex`:**
   - The positive-leg reversal is not in the small half. `__1530_pos_large` gives 0.73 (h0 0.40); `__1530_pos_small` gives 0.64 at h10 (h0 0.07) on only 45% of sessions. The event study agrees: good news continues in the small half and reverts in the large half.
   - The positive-leg reversal is not stronger in 2020-21 (eras 0.84 / 0.65 / 0.85 for `__1530_pos`). In the event study good-news moves continued in 2020-21.
   - The negative leg is not stronger in the tail: `__1530_neg_z2` is −0.11, but it trades on only 23% of sessions (the 30-name floor), so it is unreadable, not negative. The same holds for `__1530_neg_small` (10% of sessions).
   - H: 5 is the best H for the gated formula (H 5 / 10 / 21: 0.56 / 0.46 / 0.02). For the vs-all 15:30 book H barely matters (0.77 / 0.83 / 0.73).
   - Channel groups picked from the `ex` event study (`__1530_neg_grp`, `__1530_pos_grp`) are no better than all CORP articles (0.62 and 0.50) and are sparser (69% and 39% of sessions). Their selection used `ex` returns, so they are in-sample twice; treat them as diagnostics.
   - PROMO history (NW33) conditioning was not tried: it needs a new channel loader and the positive leg's simpler predictions already failed.

## 4. Robustness of the chosen ones

- **`__1530_neg` (main):**
  - Smoothing: 0.70 / 0.75 / 0.58 / 0.48 / 0.43 / 0.44 / 0.39 at h0 / 2 / 5 / 10 / 20 / 40 / 60: positive everywhere, best fast.
  - Horizon: H = 10 / 21 give 0.75 / 0.67. Its relatives: `__neg` (row k+1) 0.60, `__1530_vsall_flat` 0.87.
  - Both neutralisations: styled 0.75, plain 0.73.
  - Eras (best-h): 2012-14 0.15, 2015-19 0.49, 2020-21 1.77. By year at h0: positive in 8 of 10 (2016 −0.59, 2019 −1.57); at h2 in 6 of 10 (2012 −0.16, 2014 −0.01, 2016 −0.77, 2019 −0.45).
  - Size: by liquidity tercile 0.04 / 0.59 / 0.54 (low / mid / high). The large half alone gives 0.55 (86% of sessions); the small half is too sparse to trade (10%).
  - Sides: all on the short side (Sharpe 0.84). The long side (the rest of the market) is −0.36 against the equal-weighted market.
  - Concentration: top 1% of name-days give 30% of absolute P&L; the top 10 names −13% of P&L (they lose). Clipping returns at ±30% gives 0.74. The largest name-days are short positions hit by takeovers or rebounds (MMR 2012, ALDR 2019 on its acquisition, VVUS 2012, PCG 2019, GES 2020) and bad-news names that kept falling (ADVM 2021, MDCA 2016, ARIA 2013, CCXI 2021); none is flagged `suspect`.
  - IC t over all names is −0.15 and over the event names 1.75: the P&L is "short the bad-news names against the rest", not an ordering of all names.
- **`__1530_vsall`:**
  - Smoothing 0.53-0.83 across all half-lives; threshold |z1530| ≥ 0.5 / 1 / 1.5: 0.91 / 0.83 / 0.80; H 5 / 10 / 21: 0.77 / 0.83 / 0.73; λ 0.5 / 1 / flat: 0.83 / 0.81 / 0.87. A plateau.
  - Eras 0.67 / 0.52 / 1.60; by year at best-h, positive in 8 of 10 (2016 −0.15, 2019 −0.37).
  - Liquidity terciles −0.14 / 0.98 / 0.43. Short side Sharpe 0.77, long −0.03. Top 1% of name-days 20% of absolute P&L.
- **`__1530_pos`:** best at h10 (0.15 / 0.49 / 0.70 / 0.74 / 0.65 / 0.49 / 0.41 at h0 .. h60). Eras 0.84 / 0.65 / 0.85. Liquidity terciles −0.45 / 1.04 / 0.45. Correlated +0.30 with 1-month reversal; after rev21 and `pca_s` the best-h residual falls to 0.22.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · resid · net | Styled by half-life h0 .. h60 | By year, styled (best-h / h0) |
|---|---|---|---|---|
| `__1530_neg` (main) | **0.93 (40) · 0.41 · 0.90** · 0.18 · 0.56 | 0.74 (40) · 0.46 · 0.71 · 0.42 | 0.41 / −0.14 / 0.15 / 0.66 / 0.89 / 0.93 / 0.73 | 2022 0.30 / 0.54; 2023 1.61 / 0.29 |
| `__1530_vsall` | 0.49 (40) · 0.29 · 0.43 · 0.21 · 0.07 | 0.38 (40) · 0.15 · 0.29 · 0.00 | 0.29 / −0.10 / −0.07 / 0.26 / 0.48 / 0.49 / 0.33 | 2022 −0.30 / 0.09; 2023 1.55 / 0.49 |
| `__1530_pos` | 0.16 (20) · 0.02 · 0.14 · −0.15 · −0.33 | −0.09 (40) · −0.37 · −0.24 · −0.43 | 0.02 / −0.04 / −0.13 / −0.03 / 0.16 / 0.11 / 0.04 | 2022 −0.72 / −0.51; 2023 1.38 / 0.62 |

- **The main holds on `cf`:** 0.93 at h40 and 0.41 at h0, positive in both years at both half-lives, plain 0.74. It is the only one of the three that holds in both years. Its `cf` best half-life (h40) is slower than on `ex` (h2), and h2-h5 are weak (−0.14, 0.15), so the timing profile is not stable even though the sign is.
- **The positive leg fails:** 0.16 at best, negative in 2022. Shorting good-news movers was a 2012-2021 effect, or an `ex` reversal effect (its 1-month-reversal correlation is 0.30).
- **The combined book** gets 0.49: the negative leg carries it and the positive leg dilutes it.

## 6. Recommendation

- **Main: `r2_nw3_bad_news_drift_asymmetry__1530_neg`.** On names with a non-LIST hard corporate article known by 15:30 of t (not earnings) and an industry-adjusted move to 15:30 of at most −1σ, short the name at the close of t (score z1530), then hold the full-day z[t] flat for 9 more sessions, against every other universe name at 0.
  - `ex`: styled 0.75 (h2), h0 0.70, residual 0.94; plain 0.73 / 0.72; net −0.03 (turnover 0.15).
  - Over its controls: 0.45-0.50 over "short every hard-news name"; the no-news contrast is −0.03 and the every-name version 0.34.
  - `cf`: 0.93 (h40), h0 0.41, positive in both years.
- **Runner-up 1: `__1530_vsall`**, the catalogue's two-leg score (λ = 0.5) entered at 15:30 and traded against the market. Best `ex` composite (0.83, a plateau over thresholds, horizons and λ), but much of it is the short-the-hard-news-names control (h0 residual over it 0.16). `cf` 0.49.
- **Runner-up 2: `__1530_pos`**, the good-news reversal leg. `ex` 0.74 at h10, in the large half; `cf` 0.16 (2022 negative).
- **Total:** 46 registered alphas (33 expressions, 13 controls or contrasts); nothing dropped.
- **For the user to judge:**
  1. The thesis's sign pattern holds on `ex` in trading form: both legs are profitable shorts against the market, and the symmetric reading (continuation on both signs) is clearly worse. On `cf` only the bad-news leg held. Of the two claims ("bad news drifts", "good news overshoots"), the first is the one to keep.
  2. "Short hard-news names" is itself a 0.66 signal on `ex` (`__ctrl_1530_hard_short`), unweighted by the move. I registered it as a control, but it may deserve a thesis of its own. Whether it is a style or volatility effect the neutraliser leaves in, or a real post-news underperformance, is open; check it before combining news alphas.
  3. The catalogue's gated formula (0.46, h0 only, least liquid tercile) is a different trade from the thesis. Read the vs-all versions.
  4. Costs: the main needs h0-h2 on `ex` (net −0.03). Levers: H = 21 (`__1530_neg_h21`, 0.67 at h0, turnover 0.12) or the slower half-lives that `cf` preferred (h40 0.44 on `ex`, 0.93 on `cf`); and trading the large half only (0.55, the small half is too sparse to trade).

## 7. Harness gaps or data problems

- **The leak gate cannot see news counts** (as in NW1/NW2): 38 of the 46 alphas are "untestable" on the stock synthetic panel. I seeded the nine count keys (and two new channel-group keys) by hand and ran the dense event-table check. NW1's suggestion stands: let `disk_inputs` seed the `r2nw*` keys, the R-window ones as `post_cutoff`.
- **No "vs the market" book for one-sided event scores.** With `gated=True` a one-signed score is demeaned among the event names and loses its meaning; the vs-all workaround (ungated, 0 for every other name) works but the z transform then clips most event weights at 3, so magnitude is lost. A harness option to standardise the event names without demeaning them (and to hold the rest at 0) would express "short the event names" directly.
- **The 30-live-names floor** empties sparse expressions (|z| ≥ 2 on 23% of sessions, the small half on 10%). The Sess column is in the table for every alpha.
- **Pooled `styled_gross_best` in the P&L file is the best-net half-life**, not the best-gross one. My era and correlation numbers use the `gross_h<h>` column at the best-gross half-life. NW2's eras and correlations used `styled_gross_best`, so they are at its best-net half-life.
- **Not done:** the PROMO-history and 2020-21 retail conditioning (NW33), the `known_safe` timing variant (NW2 found 0.2% of hard articles edited more than an hour after publication), and a decomposition of the short-the-hard-news control by style.
