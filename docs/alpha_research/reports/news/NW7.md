# NW7 · `large_move_no_news_reversal`: big shocks with no story revert over weeks

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: appended to `src/veyra/research/alphas/r2/news.py` (NW1-NW4 untouched; NW7 reuses their link table, LIST rule, share-class spread, `z`, `z1530`, `_events`, `_min_live`, `_vs_all`, `_small` and `_av`). All names start with `r2_nw7_large_move_no_news_reversal`. Benzinga data are used only as article ids, timestamps, ticker links and channel labels (counts); no headline or article text is read.*

## 1. Mechanism

A shock above 2.5 standard deviations with no article before, on or after it is not information (price pressure, flow, attention) and should reverse over two to four weeks. If the only coverage is a movers list, the list adds attention to a move with no cause and the reversal should be larger. The catalogue's doubt test: large no-news moves should not continue.

**Data and timing.**
- Windows as NW1 (catalogue N2): the **R-window** of session k holds articles published from the close of k−1 to the close of k (16:00, 13:00 on early closes); the **K-window** of row t holds articles published from the 15:30 cut-off of t−1 to the cut-off of t.
- `z[k]` = industry-adjusted close-to-close return of k over its 63-session std (through k−1), clipped at ±6 (NW1's `z`).
- **Catalogue event**, built on the decision row t = k+1: |z[k]| ≥ 2.5, no non-LIST article in the R-windows of k−1 and k, none in the K-window of k+1. LIST articles (6+ tickers or a WRAP channel such as movers) are allowed. Score x = −z[k], `DECAY(x, k+1, 10)`. A newer event of a name replaces the older one. An article after the decision does not end the position.
- **What is knowable at the decision (15:30 of k+1).** The R-windows of k−1 and k end at the close of k. The K-window of k+1 runs from 15:30 of k to 15:30 of k+1, so it holds the 15:30-16:00 articles of k, the evening and the morning of k+1. All three windows are public at 15:30 of k+1, so the catalogue's row k+1 needs no correction; no later window is read.
- **15:30 entry on the move's own day** (`__1530`, `__up_1530_hold42`): the move is z1530[k] (close k−1 → 15:30 of k). At 15:30 of k only the R-window of k−1 and the K-window of k are public. The rest of the catalogue's check (the K-window of k+1) is applied at row k+1 as an exit.
- **Books.**
  - *Gated* (catalogue N6): live event names are standardised among themselves; other names get 0.
  - *Vs all* (`__vsall*`, `__up*`, `__dn*`): ungated; every other universe name scores 0, so each event name is traded against the market (NW3's construction).
  - A session with fewer than 30 live names is NaN for every name (`_min_live`).
- `__hold*` names hold x flat for H sessions; the rest decay linearly (the catalogue's DECAY).
- All use `transform="z"` unless noted.

**Leak checks.**
- `leak.check_alpha` (run by `library.run`) calls the NW7 alphas "untestable": against the synthetic panel the article counts are zero, and the 2.5σ tails rarely reach 30 live names.
- **Seeded checks** (`scale/NW7/leak7.py`): 1,500 synthetic names, with the K-window counts (`r2nw_kx`, `r2nw_kl`) seeded as known at 15:30 and the R-window counts (`r2nw_rx`, `r2nw_rl`, `r2nw_rfc`, `r2nw_rern`) as post-cut-off data, perturbed at row t like the close. The same-day, future-rows and 4-year look-back checks pass for all 41 alphas, with live books on 70-90% of synthetic sessions.
- **Dense event-table check** (FL28 pattern): for 49 values of t, blank the K-window counts after row t and the R-window counts from row t on; the score of rows ≤ t must not change. All 41 pass.
  - A deliberately leaky self-test (the R-window count of the decision day itself used at that row) fails at every t, so the check bites.
- `tests/test_alpha_lookback_static.py` passes. The longest window is σ63 plus a 63-session hold.

**Event study before the first evaluation** (2012-2021, primary universe names, forward windows inside 2021; mean of sign(z[k]) × later industry-adjusted return, in σ63 units; negative = reversal; k+1 is the day before the catalogue's entry):

| Set (\|z[k]\| ≥ 2.5) | events / session | k+1 | k+2..5 | k+2..11 | k+2..22 | bp k+2..22 |
|---|---|---|---|---|---|---|
| A: all (tail control) | 55.2 | +0.029 | −0.047 | −0.044 | −0.111 | −27.7 |
| B: no news (catalogue) | 24.5 | +0.024 | −0.079 | −0.089 | −0.198 | −41.8 |
| B, up moves | 12.9 | −0.001 | −0.105 | −0.129 | −0.265 | −54.6 |
| B, down moves | 11.6 | +0.052 | −0.051 | −0.045 | −0.124 | −27.6 |
| B, LIST-only (variant b) | 2.9 | −0.017 | −0.156 | −0.245 | −0.401 | −104.2 |
| C: news on k | 23.8 | +0.037 | −0.006 | +0.018 | −0.002 | −9.3 |
| D: focused hard news on k (variant e) | 3.2 | +0.062 | +0.029 | +0.028 | −0.045 | −22.8 |
| No article on k, but one in the K-window of k+1 | 2.7 | +0.025 | −0.075 | −0.109 | −0.172 | −43.6 |
| No article on k, but one on k−1 | 4.2 | +0.021 | −0.077 | −0.085 | −0.176 | −39.7 |

- **The doubt test passes.** No-news tails revert (−0.20σ over k+2..22); news tails do not (0.00); all tails sit between (−0.11).
- **The article on k is what matters.** Moves with news on k−1 or in the K-window of k+1 but none on k revert like the catalogue's set. The catalogue's extra windows remove few events and change little.
- **Up moves carry it** (−0.27σ against −0.12σ for down moves): the catalogue's attention-buying prediction holds. The down leg continues on k+1 (+0.05σ).
- **The reversal is slow.** The second ten days (k+12..22) revert as much as the first ten. Over k+23..42 and k+43..63 the up moves keep reverting (−0.25σ and −0.33σ), while the down moves bounce over k+23..42 (+0.13σ).
- **Size of move.** The no-news reversal grows with |z|: −0.04σ for 2-2.5, −0.02σ for 2.5-3, −0.08σ for 3-4 and −0.32σ for 4+, over k+2..11.
- **Era.** k+2..11: 2012-14 +0.01σ, 2015-19 −0.11σ, 2020-21 −0.16σ.
- **LIST-only moves revert most** (−0.40σ over k+2..22), but there are only 2.9 a session.
- **PS42's bar classifier against the news flag.** Within the no-news tails, PS42's information score (gap share and abnormal volume) does not pick out the reverting moves. The highest-information bin (score ≥ 0.75) reverts most (−0.26σ over k+2..11, against −0.05σ for the lowest bin, below 0.25). The news flag and the bar disagree on these moves; section 3 tests it as a book.
- **The 15:30 move of k+1.** When the move had continued by 15:30 of k+1, the later reversal is larger (−0.16σ against −0.08σ when it had already turned).

## 2. Expressions tried (`ex`, 2012-2021)

How to read the table:
- **Styled** (the headline: industry + beta, volatility and size): gross Sharpe at **h0** (decision 14) · gross at the best-gross half-life (h) · residual after momentum and 5-day reversal at h0.
- **Plain** (industry only): h0 · best (h).
- **IC t / ev:** Newey-West IC t over all names / over the live event names.
- **TO:** turnover at the best-gross half-life. **Net:** styled best-net Sharpe.
- **Sess:** share of `ex` sessions with a book. **Live:** median number of live event names a session.
- Book: "g" = gated, "v" = vs all. Controls and contrasts are marked.

**Batch 1: the catalogue's variants (a)-(e), the controls and the 15:30 entries**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t / ev | TO | Net | Sess · Live |
|---|---|---|---|---|---|---|---|---|---|
| (none) | g | catalogue (a): \|z\| ≥ 2.5, no non-LIST article on k−1, k, nor known by 15:30 of k+1; −z[k], DECAY 10 | the formula | −0.03 · 0.84 (20) · −0.47 | −0.00 · 0.59 (20) | 2.68 / 2.49 | 0.07 | 0.36 | 1.00 · 179 |
| `__listonly` | g | LIST-only on k (b) | movers list adds attention | −0.11 · 0.78 (20) · −0.28 | 0.01 · 0.69 (20) | 0.02 / 0.10 | 0.04 | 0.66 | **0.20** · 0 |
| `__nolist` | g | no LIST article either | complement of (b) | −0.17 · 0.69 (20) · −0.56 | −0.03 · 0.53 (60) | 2.33 / 1.45 | 0.07 | 0.25 | 0.99 · 162 |
| `__z2` | g | \|z\| ≥ 2 (c) | threshold | 0.36 · 1.03 (20) · −0.23 | 0.23 · 0.70 (20) | 2.21 / 2.49 | 0.08 | 0.44 | 1.00 · 404 |
| `__z3` | g | \|z\| ≥ 3 (c) | threshold | −0.40 · 0.34 (40) · −0.71 | −0.43 · 0.35 (40) | 2.10 / 1.97 | 0.05 | −0.04 | 0.95 · 83 |
| `__h5` | g | DECAY 5 (d) | horizon | −0.29 · 0.76 (20) · −0.70 | −0.26 · 0.62 (20) | 1.68 / 0.42 | 0.08 | 0.30 | 0.95 · 90 |
| `__h21` | g | DECAY 21 (d) | the event study reverts through k+22 | 0.01 · 0.89 (20) · −0.51 | 0.01 · 0.55 (20) | 3.87 / 3.54 | 0.06 | 0.40 | 1.00 · 363 |
| `__e_hardf` (contrast) | g | +z[k] on focused hard news, not earnings (e) | the drift leg | −0.28 · 0.15 (40) · −0.15 | −0.42 · 0.12 (40) | −0.96 / −1.05 | 0.05 | −0.02 | **0.50** · 30 |
| `__ctrl_all` (control) | g | every \|z\| ≥ 2.5, news or not | tail reversal | 0.03 · 0.69 (10) · −0.62 | −0.07 · 0.40 (10) | 1.68 / 1.01 | 0.11 | 0.12 | 1.00 · 384 |
| `__ctrl_news` (contrast) | g | \|z\| ≥ 2.5 with a non-LIST article on k | thesis: reverts less | 0.07 · 0.20 (5) · −0.28 | −0.12 · 0.07 (10) | −1.26 / −0.48 | 0.16 | −0.50 | 1.00 · 150 |
| `__1530` | g | entered on day k at 15:30 on z1530[k], exit at k+1 on a K-window article | 15:30 version | −0.49 · 0.54 (20) · −0.95 | −0.59 · 0.41 (20) | 2.69 / 2.64 | 0.07 | 0.12 | 0.99 · 162 |
| `__x1530` | g | x = −(z[k] + z1530[k+1]) | fade the k+1 continuation seen by 15:30 | −0.04 · 0.84 (20) · −0.52 | −0.05 · 0.55 (20) | 3.27 / 2.38 | 0.07 | 0.38 | 1.00 · 174 |

**Batch 2: why the gated book is flat at h0 (sizing, the two legs)**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t / ev | TO | Net | Sess · Live |
|---|---|---|---|---|---|---|---|---|---|
| `__sign` | g | x = −sign(z[k]) | the h0 book holds 5-10% in single names | 0.13 · 0.90 (20) · −0.29 | 0.16 · 0.64 (20) | 2.71 / 2.64 | 0.07 | 0.40 | 1.00 · 179 |
| `__rank` | g | rank transform | the same | 0.04 · 0.89 (20) · −0.39 | 0.06 · 0.62 (20) | 2.98 / 2.66 | 0.07 | 0.38 | 1.00 · 179 |
| `__vol` | g | `scale="vol"` | the event names are the most volatile | 0.25 · 1.01 (20) · −0.17 | 0.20 · 0.64 (20) | 2.68 / 2.49 | 0.07 | 0.44 | 1.00 · 179 |
| `__z2_h21` | g | \|z\| ≥ 2, DECAY 21 | breadth and horizon | 0.48 · 1.04 (20) · −0.10 | 0.31 · 0.65 (10) | 3.92 / 3.45 | 0.07 | 0.45 | 1.00 · 733 |
| `__up_h21` | v | up moves only, DECAY 21, vs all | the event study's up leg | 0.64 · 1.20 (40) · 0.24 | 0.41 · 0.91 (40) | 0.07 / 0.56 | 0.04 | 0.65 | 1.00 · 208 |
| `__dn_h21` | v | down moves only, DECAY 21, vs all | the other leg | 0.34 · 0.51 (5) · −0.05 | 0.34 · 0.46 (2) | −1.28 / 0.32 | 0.08 | −0.13 | 0.99 · 182 |
| `__up_hold42` | v | up moves held flat 42 sessions | the up reversal runs through k+63 | **0.93** · 1.12 (10) · **0.60** | 0.59 · 0.96 (20) | −0.58 / 0.54 | 0.05 | 0.51 | 1.00 · 411 |
| `__ctrl_all_up_h21` (control) | v | every z ≥ 2.5 up move, news or not | control for `__up_h21` | 0.45 · 0.60 (10) · −0.07 | 0.25 · 0.44 (20) | 1.34 / 0.25 | 0.08 | −0.06 | 1.00 · 452 |

**Batch 3: both legs against the market; the up leg's horizon and its controls**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t / ev | TO | Net | Sess · Live |
|---|---|---|---|---|---|---|---|---|---|
| `__vsall` | v | main score vs all | the gated book nets event names within industry | 0.41 · 0.88 (20) · −0.13 | 0.28 · 0.57 (20) | −0.65 / 2.98 | 0.07 | 0.29 | 1.00 · 179 |
| `__vsall_h21` | v | DECAY 21 | horizon | 0.49 · 0.99 (20) · −0.03 | 0.31 · 0.60 (10) | 0.34 / 3.93 | 0.06 | 0.43 | 1.00 · 363 |
| `__vsall_hold21` | v | held flat 21 | both legs revert through k+22 | 0.57 · 1.05 (10) · 0.11 | 0.36 · 0.63 (10) | −0.31 / 4.24 | 0.08 | 0.46 | 1.00 · 363 |
| `__ctrl_all_vsall_h21` (control) | v | every \|z\| ≥ 2.5 | control | 0.33 · 0.74 (10) · −0.29 | 0.14 · 0.43 (5) | 1.54 / 1.63 | 0.08 | 0.10 | 1.00 · 766 |
| `__ctrl_news_vsall_h21` (contrast) | v | news on k | contrast | 0.06 · 0.30 (5) · −0.32 | −0.02 · 0.18 (5) | 0.17 / −1.21 | 0.11 | −0.38 | 1.00 · 358 |
| `__up_h10` | v | up leg, DECAY 10 | the catalogue's horizon | 0.64 · 1.12 (40) · 0.27 | 0.50 · 0.86 (60) | −0.35 / 1.10 | 0.05 | 0.57 | 0.98 · 99 |
| `__up_hold21` | v | up leg held 21 | short hold of the main | 0.67 · 1.18 (20) · 0.31 | 0.44 · 0.99 (40) | −0.36 / −0.26 | 0.05 | 0.62 | 1.00 · 208 |
| `__ctrl_all_up_hold42` (control) | v | every z ≥ 2.5 up move, held 42 | control for the main | 0.40 · 0.49 (5) · 0.07 | 0.22 · 0.44 (5) | 0.18 / −1.85 | 0.06 | −0.16 | 1.00 · 877 |
| `__ctrl_news_up_hold42` (contrast) | v | up moves **with** news, held 42 | contrast for the main | −0.25 · −0.21 (2) · −0.40 | −0.18 · −0.12 (5) | −1.15 / −1.38 | 0.06 | −0.85 | 1.00 · 496 |

**Batches 4-5: the movers list, size, volume without news, threshold and horizon of the up leg**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t / ev | TO | Net | Sess · Live |
|---|---|---|---|---|---|---|---|---|---|
| `__listonly_vsall_h21` | v | LIST-only, both legs, DECAY 21 | variant b in a readable book | 0.38 · 0.78 (20) · 0.15 | 0.26 · 0.77 (20) | −0.30 / 1.65 | 0.05 | 0.46 | 0.74 · 39 |
| `__vsall_hold21_small` | v | small half | catalogue prediction | 0.45 · 0.87 (10) · 0.05 | 0.32 · 0.62 (10) | −0.38 / 4.26 | 0.08 | 0.36 | 1.00 · 183 |
| `__vsall_hold21_large` | v | large half | | 0.58 · 0.84 (10) · 0.18 | 0.34 · 0.53 (2) | 0.15 / 3.22 | 0.08 | 0.26 | 0.99 · 179 |
| `__vsall_hold21_hiav` | v | dollar volume of k ≥ 1.5x its mean | PS42 calls these informed | 0.67 · 1.19 (10) · 0.33 | 0.51 · 0.93 (10) | −0.73 / 4.33 | 0.08 | 0.58 | 1.00 · 206 |
| `__vsall_hold21_loav` | v | below 1.5x | complement | 0.16 · 0.74 (60) · −0.24 | 0.01 · 0.44 (60) | −0.31 / 0.93 | 0.04 | 0.23 | 0.99 · 175 |
| `__up_z2_hold42` | v | up leg, z ≥ 2 | threshold plateau | 1.05 · 1.13 (10) · 0.74 | 0.56 · 0.84 (20) | 1.30 / −0.20 | 0.05 | 0.43 | 1.00 · 806 |
| `__up_z3_hold42` | v | up leg, z ≥ 3 | threshold plateau | 0.73 · 0.91 (10) · 0.42 | 0.53 · 0.92 (20) | −1.94 / −0.76 | 0.04 | 0.39 | 1.00 · 208 |
| `__up_hold63` | v | up leg held 63 | the event study's longest window | 1.08 · 1.08 (0) · 0.79 | 0.86 · 0.86 (0) | −0.98 / −0.81 | 0.06 | 0.42 | 1.00 · 600 |
| `__up_hold42_small` | v | small half | catalogue prediction | 0.76 · 0.76 (0) · 0.48 | 0.33 · 0.34 (5) | −1.55 / −1.22 | 0.07 | 0.23 | 1.00 · 203 |
| `__up_hold42_large` | v | large half | | 0.55 · 0.90 (20) · 0.36 | 0.32 · 0.61 (40) | 2.94 / −0.40 | 0.04 | 0.44 | 1.00 · 207 |
| `__up_listonly_hold42` | v | up leg, LIST-only coverage | variant b on the up leg | 0.82 · 1.12 (10) · 0.71 | 0.80 · 1.14 (10) | −2.90 / −2.91 | 0.05 | 0.80 | 0.91 · 46 |
| `__up_1530_hold42` | v | up leg entered on day k at 15:30 | no next-day continuation for up moves in the event study | 0.38 · 0.77 (20) · −0.03 | 0.18 · 0.69 (40) | −0.74 / 1.28 | 0.04 | 0.19 | 1.00 · 371 |

Total: **41 registered alphas**, 33 expressions and 8 controls or contrasts.

**Controls requested by the brief** (daily styled gross P&L at h0 / at each one's best-gross half-life):

| | tail control (`__ctrl_all`) | news contrast (`__ctrl_news`) | variant e (`__e_hardf`) | PS42 main | NW1 main | 1-day rev (`r2_lc11_ctrl_rev1`) | 5-day rev (`…sh12…__rev5_ctrl`) | 21-day rev | `pca_s` |
|---|---|---|---|---|---|---|---|---|---|
| catalogue main | +0.64 / +0.78 | +0.24 / +0.36 | −0.05 / −0.17 | +0.10 / +0.09 | +0.37 / +0.54 | +0.39 / +0.58 | +0.46 / +0.47 | +0.40 / +0.63 | +0.26 / +0.32 |
| `__up_hold42` (main) | +0.40 / +0.36 | +0.22 / +0.12 | −0.10 / −0.07 | +0.05 / +0.04 | +0.35 / +0.25 | +0.38 / +0.26 | +0.46 / +0.21 | +0.48 / +0.30 | +0.22 / +0.16 |
| `__vsall_hold21` | +0.62 / +0.69 | +0.32 / +0.31 | −0.10 / −0.14 | +0.09 / +0.07 | +0.44 / +0.46 | +0.48 / +0.49 | +0.58 / +0.38 | +0.63 / +0.59 | +0.31 / +0.33 |
| `__up_listonly_hold42` | +0.17 / +0.14 | +0.06 / +0.03 | −0.06 / −0.02 | −0.02 / −0.02 | +0.10 / +0.07 | +0.13 / +0.09 | +0.16 / +0.07 | +0.18 / +0.10 | +0.12 / +0.07 |

**Each pick against its controls** (regression of the daily styled gross P&L at h0; residual Sharpe. "All" = its own all-names control, PS42's main, NW1's main, 1-, 5- and 21-day reversal, `pca_s` and the MAX (lottery) book `r2_pr2_lowrisk_short_leg_kink__max`):

| Expression | Own h0 | Single controls (corr → residual) | After all |
|---|---|---|---|
| **`__up_hold42`** | **0.93** | `__ctrl_all_up_hold42` +0.66 → 0.89; `__ctrl_news_up_hold42` +0.16 → 0.99; PS42 +0.05 → 0.88; NW1 +0.35 → 0.79; 5-day rev +0.46 → 0.64; 21-day rev +0.48 → 0.62; 1/5/21-day rev together → 0.61; MAX +0.29 → 0.80; NW4's hard-news short −0.06 → 0.98; NW2 main −0.11 → 1.03 | **0.79** |
| `__vsall_hold21` | 0.57 | `__ctrl_all_vsall_h21` +0.77 → 0.50; `__ctrl_news_vsall_h21` +0.41 → 0.60 | 0.33 |
| `__up_listonly_hold42` | 0.82 | `__up_hold42` +0.43 → 0.47 | 0.75 |
| `__up_hold21` | 0.67 | `__ctrl_all_up_hold42` +0.47 → 0.55 | 0.30 |
| `__up_hold63` | 1.08 | 1/5/21-day rev → 0.79 | 1.03 |
| `__vsall_hold21_hiav` | 0.67 | `__vsall_hold21` +0.85 → 0.35 | 0.43 |
| catalogue main | −0.03 | `__ctrl_all` +0.64 → −0.07; `__ctrl_news` +0.24 → −0.05 | −0.26 (best-h h20: 0.42) |

## 3. What I learned

1. **The catalogue's book is flat at h0, though the event study and the IC agree with the thesis.**
   - Main: −0.03 at h0, 0.84 at h20, IC t 2.7, live every session (about 180 names).
   - Its controls tell the thesis's story only when smoothed: no-news 0.84 (h20), all tails 0.69 (h10), news tails 0.20 (h5).
   - At h0 the book loses on its long side (crashed names: −0.30) and in the least liquid tercile (−0.66). Clipping daily returns at ±30% gives 0.14.
   - It holds 5-10% of gross in single names. The largest losses are no-news spikes that went on up, such as takeovers (AVNR 2014, CVT 2016) and a biotech that kept falling (IMGN 2019).
2. **Why: the gated book nets the event names against each other within industry.**
   - With about 180 live names over some 60 industries, the industry and style neutralisation among the event names leaves a few within-industry pairs. Equal weights (`__sign` 0.13), ranks (0.04) and volatility sizing (0.25) help only a little.
   - Trading each event name against the market fixes it. The same score vs all (`__vsall`) gives 0.41 at h0, and held flat for 21 sessions (`__vsall_hold21`) 0.57.
   - Its same-book controls keep the thesis's order: all tails 0.33, news tails 0.06.
3. **The up leg carries the reversal, as the catalogue predicted (attention buying).**
   - Shorting no-news spikes against the market (`__up_h21`) gives 0.64 at h0, against 0.34 for buying no-news drops (`__dn_h21`).
   - **The news flag splits the up moves cleanly** (held 42 sessions):

     | Up moves of 2.5σ+ | Styled h0 |
     |---|---|
     | no news | **0.93** |
     | any | 0.40 |
     | with news | −0.25 (they keep rising) |

   - Over its all-up-moves control the main keeps 0.89; over every control together it keeps 0.79.
4. **Horizon (event study → hold).**
   - The no-news up moves revert through k+63 in the event study (−0.27σ over k+2..22, then −0.25σ and −0.33σ over k+23..42 and k+43..63).
   - On the up leg: DECAY 10 0.64, hold 21 0.67, hold 42 0.93, hold 63 1.08.
   - The down leg bounces over k+23..42, so the two-leg book stops at 21 sessions.
   - So the long holds follow the event study; they are not smoothing added to lift a slow half-life. The main's half-life profile is flat (0.93 / 0.97 / 1.05 / 1.12 / 1.09 / 0.99 / 0.92 at h0 … h60), so it is not a signal that needs smoothing. Per decision 14, the short hold (`__up_hold21`, 0.67, or `__up_h10`, 0.64) is registered beside it.
5. **The 15:30 entry on the move's own day loses.** `__1530` gives −0.49 at h0 against −0.03, and `__up_1530_hold42` 0.38 against 0.93. Big moves continue for the rest of day k and on k+1 (PS42's finding; +0.024σ on k+1 here). The catalogue's entry at the close of k+1 already skips that day. Fading the k+1 continuation seen by 15:30 (`__x1530`) changes nothing (−0.04).
6. **Volume without news: the news flag beats PS42's bar classifier here.** PS42 reads a big gap and heavy volume as information and follows such moves. Among no-news tails, the heavy-volume ones revert most: `__vsall_hold21_hiav` 0.67 against `__loav` 0.16. That matches NW1's `__av` (no news plus heavy volume). P&L correlation with PS42's main is 0.05-0.10 for every NW7 book: different trades.
7. **Predictions that fail or are unreadable on `ex`.**
   - *Small half:* not stronger. Both legs: 0.45 small, 0.58 large. Up leg: 0.76 small, 0.55 large, with best-h 0.76 / 0.90.
   - *Threshold:* the catalogue's 2.5 is not special. The gated book improves at 2 (0.36) and falls at 3 (−0.40). The up leg has a plateau: 1.05 / 0.93 / 0.73 at 2 / 2.5 / 3.
   - *LIST-only (variant b):*
     - The event study's largest reversal (−0.40σ), but only 2.9 events a session.
     - The gated book is live on 20% of sessions (unreadable). Against the market, both legs give 0.38 (74% live); the up leg gives 0.82 (91% live).
     - The up-leg version keeps 0.75 over all controls and correlates only 0.43 with the main.
   - *Variant e (follow focused hard-news tails):* −0.28 at h0, live on 50% of sessions; NW2 and NW3 cover that leg.
8. **Era.** The catalogue's main is 2020-21 only (−0.50 / −0.38 / 0.80 for 2012-14 / 2015-19 / 2020-21). The main expression is positive in every era (1.64 / 0.41 / 1.37) and in 9 of 10 years.

## 4. Robustness of the chosen ones

- **`__up_hold42` (main):**
  - By year (styled h0), 2012-2021: 2.52 / 0.80 / 1.58 / 1.39 / −1.49 / 0.91 / 1.16 / 0.46 / 1.75 / 0.84. 9 of 10 positive; 2016 is the loss.
  - Plateaus. Threshold 2 / 2.5 / 3: 1.05 / 0.93 / 0.73. Hold 21 / 42 / 63: 0.67 / 0.93 / 1.08. Decay 10 / 21: 0.64 / 0.64.
  - Both neutralisations: styled 0.93, plain 0.59 (best 0.96 at h20).
  - Both sides pay at h0: long (the rest of the market) 0.81, short (the spikes) 0.60.
  - Liquidity terciles 0.48 / 0.81 / 0.37; size halves 0.76 / 0.55.
  - Not concentrated: top 1% of name-days give 15% of absolute P&L, the top 10 names −4% of P&L, and clipping returns at ±30% gives 1.02.
    - The largest name-days are real moves: ITCI December 2019, AMC June 2021, GME January 2021, and the takeovers AVNR and CVT. None is flagged `suspect`.
  - Breadth: live on every `ex` session, median 411 live names (10th percentile 250), about 9 new events a session.
  - Costs: turnover 0.07 at h0, net 0.17 at h0, 0.51 at the best-net half-life.
- **`__vsall_hold21`:**
  - By year (h0): 1.80 / −0.89 / 0.64 / 1.06 / −0.72 / −0.98 / 0.98 / 1.19 / 0.45 / 2.35 (7 of 10).
  - Half-lives 0.57 / 0.80 / 0.95 / 1.05 / 1.05 / 0.89 / 0.79; plain 0.36.
  - Long 0.37, short 0.50. Turnover 0.17 at h0, net −0.37 at h0.
- **`__up_listonly_hold42`:**
  - By year (h0): 1.06 / 0.56 / −1.31 / 0.88 / 0.35 / 0.49 / 2.46 / 2.45 / 1.11 / 0.86 (9 of 10).
  - Plain 0.80 (as strong as styled).
  - Live on 91% of sessions with a median of 46 names; the 10th percentile, 30, sits at the floor.
  - Top 1% of name-days 18% of absolute P&L.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

The main was fixed before `cf` (highest h0 among the expressions that are not the edge of a grid: the 2 and 63 ends of the up leg's plateaus were not picked).

| Expression | Styled: h0 · best (h) · resid h0 · net | Plain: h0 · best (h) | Styled by half-life h0 … h60 | By year, styled (h0 / best-h) | Sides h0 (long / short) |
|---|---|---|---|---|---|
| `__up_hold42` (main) | **−0.83** · −0.39 (10) · −1.00 · −0.86 | −0.43 · −0.12 (20) | −0.83 / −0.56 / −0.40 / −0.39 / −0.44 / −0.45 / −0.45 | 2022 −0.53 / −0.12; 2023 −1.13 / −0.69 | −0.56 / −0.56 |
| `__vsall_hold21` | −0.46 · −0.25 (2) · −0.72 · −0.88 | −0.08 · 0.01 (2) | −0.46 / −0.25 / −0.40 / −0.57 / −0.72 / −0.69 / −0.63 | 2022 −0.59 / −0.17; 2023 −0.30 / −0.34 | 0.33 / −0.99 |
| `__up_listonly_hold42` | −0.68 · 1.52 (60) · −0.76 · 1.23 | −0.10 · 1.27 (60) | −0.68 / −0.39 / −0.02 / 0.38 / 0.72 / 1.26 / 1.52 | 2022 −0.24 / 2.62; 2023 −1.26 / 0.32 | −0.37 / −0.31 |

- **The main fails on `cf`:** −0.83 at h0, negative at every half-life, in both years and in both neutralisations. Clipping returns at ±30% gives −0.64, so it is not a few names. The short side (the no-news spikes) went on rising against the market.
- **The both-legs book fails too** (−0.46). Its long side (no-news drops) earned 0.33; the short side (spikes) lost (−0.99). So the up-leg reversal, the core of the `ex` result, reversed in 2022-23.
- **The movers-list up leg** is −0.68 at h0, but 1.52 at h60 and positive in both years at its best half-life. It is live on 98% of `cf` sessions, so the slow column is not an artefact of dead sessions; on 2 years it may still be noise. Not promoted, per the `cf` rule.
- **The same pattern as NW1 and NW4 on `cf`:** the reversal family weakened in 2022-23 (NW1's styled `__1530_d4` fell to 0.37 at its best half-life and 0.10 at h0, against 1.31 on `ex`), and only slow readings of the news books held up.

## 6. Recommendation

- **Main: `r2_nw7_large_move_no_news_reversal__up_hold42`.**
  - Construction: short every name whose close-to-close move of session k was at least +2.5σ (industry-adjusted, over its own 63-session std) with no non-LIST article on k−1 or k and none known by 15:30 of k+1. The score is −z[k], held flat for 42 sessions from the close of k+1, against every other universe name at 0.
  - `ex`: styled 0.93 at h0 (best 1.12 at h10), residual 0.60 after momentum and reversal, 0.79 after all eight controls; plain 0.59; 9 of 10 years positive.
  - `cf`: −0.83 at h0. Fails.
- **Runner-up 1: `__vsall_hold21`.** The thesis as written (both legs, |z| ≥ 2.5, no news), held 21 sessions against the market. `ex` 0.57 at h0 (residual 0.11; 0.33 after all controls); `cf` −0.46.
- **Runner-up 2: `__up_listonly_hold42`.** Variant b on the up leg: spikes whose only coverage was a movers list or a 6+-ticker article. `ex` 0.82 at h0, plain 0.80, 0.75 after all controls, correlation 0.43 with the main. `cf` −0.68 at h0 but 1.52 at h60. Not promoted.
- **Total:** 41 registered alphas (33 expressions, 8 controls or contrasts); nothing dropped.
- **For the user to judge:**
  1. **On `ex` the thesis holds, and the news flag does real work.** No-news tails revert; news tails do not; up moves with news keep rising (−0.25 when shorted), while up moves without news revert (0.93). This contrast is the cleanest in the news catalogue so far. But it did not hold in 2022-23.
  2. **The catalogue's gated book cannot show it at h0** (−0.03); the vs-all book can. This is NW3's and NW4's point again: for sparse event theses, the gated book with industry and style neutralisation among the event names themselves throws most of the signal away.
  3. **The edge is slow:** 42-63 sessions on the up leg, as the event study says. It is cheap (turnover 0.07 at h0), but the long holds make it partly a "short the recent spikers" book. It correlates 0.46-0.48 with 5- and 21-day reversal and 0.29 with MAX, and keeps 0.79 after them on `ex`.
  4. The `cf` failure of the main and the slow `cf` strength of the movers-list leg are worth one look before NW7 goes into a combination.

## 7. Harness gaps or data problems

- **The leak gate cannot see news counts or reach the 30-name floor on 2.5σ tails** (as in NW1-NW4, PS42). Every NW7 alpha is "untestable" on the stock synthetic panel. I seeded the six count keys by hand on a 1,500-name panel and ran the dense check with a leaky self-test.
- **Gated vs vs-all.** `gated=True` neutralises a sparse event set among itself. For tail events spread over many industries this leaves few within-industry pairs, and the h0 result changes sign against the vs-all book. A harness option to neutralise the event names against the full universe (event names live, others at 0, no `_vs_all` workaround) would make this the default.
- **The 30-live-name floor** makes the gated LIST-only book (20% of sessions) and variant e (50%) unreadable; the Sess column is in every table.
- **Not done:** the `known_safe` timing variant (counts only, as NW1); NWC conditioners (coverage, attention). PS42's information score was compared in the event study and through the volume split, not as a book.
