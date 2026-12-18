# NW8 · `soft_news_reversal`: moves on commentary-only days revert

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: appended to `src/veyra/research/alphas/r2/news.py` (NW1-NW4 and NW7 untouched; NW8 reuses their link table, LIST rule, share-class spread, `z`, `z1530`, `_events`, `_min_live`, `_vs_all`, `_small`, `_av` and the earnings flag). All names start with `r2_nw8_soft_news_reversal`. Benzinga data are used only as article ids, timestamps, ticker links and channel labels (counts). No headline or article text is read or quoted.*

## 1. Mechanism

Trading ideas, option alerts and general commentary draw attention but contain no new fact. A move on a day whose only articles are of this kind should be attention-driven and revert, perhaps more than a move with no article at all. The catalogue's doubt test: soft-only days should not revert less than `NONEWS` days.

**Data and timing.**
- **Which articles count for day k.** The flags of session k use the **R-window** of k: articles published from the close of k−1 to the close of k (16:00, or 13:00 on early closes), New York time. This is the window of the close-to-close return behind `z[k]`.
  - It includes the 15:30-16:00 articles of k, which are public only after the 15:30 decision of k. So every flag of k, and `z[k]`, is used from **row k+1** (decision at 15:30 of k+1, traded at the close of k+1). The first return the position earns is that of k+2.
  - Articles with `id_lag_days` > 7 are dropped, as in NW1.
- **Channel groups** (catalogue N3/N4, among non-LIST articles; LIST = 6+ tickers or a WRAP channel):
  - `SOFTONLY[k]`: at least one non-LIST article; none with a CORP channel (earnings, guidance, m&a, asset sales, offerings, financing, buybacks, dividends, stock split, management, contracts, fda, legal); none with an analyst channel (`ANA`).
    - Rumour, short-seller, insider, hedge-fund and IPO items are neither CORP nor ANA, so they count as soft (catalogue N4). `__strict` drops days with any of them.
  - `PROMO` (variant b): `SOFTONLY` and every non-LIST article carries trading ideas, long ideas, penny stocks, small cap or options.
  - `ANAONLY` (variant c): at least one non-LIST article, every one an analyst item.
  - `NONEWS`: no non-LIST and no LIST article (NW1's flag). `LISTONLY`: only LIST articles.
  - Shares of 2012-2021 primary name-days: SOFTONLY 2.2%, PROMO 0.4%, ANAONLY 2.8%, LISTONLY 4.2%, hard-news days 4.2%, NONEWS 86%.
  - About 26% of SOFTONLY days have |z| ≥ 1, so there are about 11 events a session.
- **Score** (catalogue): `x = −z[k]` for SOFTONLY days with |z[k]| ≥ 1, `DECAY(x, k+1, 5)`. A newer event of a name replaces the older one.
  - `z[k]` = industry-adjusted return of k over its 63-session std through k−1, clipped at ±6 (NW1).
- **15:30 version** (`__1530`). The event is read on day t itself:
  - a non-LIST article known by 15:30 of t (K-window: published from 15:30 of t−1 to 15:30 of t), none of them CORP or ANA;
  - the move is `z1530[t]` (close of t−1 to 15:30 of t).
  - Row t scores −`z1530[t]`. Rows t+1 .. t+4 score −`z[t]` decayed, but only if the full R-window of t, known at 15:30 of t+1, is SOFTONLY as well.
- **Books.**
  - *Gated* (catalogue N6): live names are standardised among themselves; others get 0.
  - *Vs all* (`__*vsall`): ungated; every other universe name scores 0 (NW3/NW7's construction).
  - Sessions with fewer than 30 live names are NaN for every name, except `__dn_f10_vsall`, `__up_f10_vsall` and `__promo_up_h10_vsall`, which use a floor of 10.
- **Channel version of the old LLM idea** (`__att*`). The catalogue names `dx_attention_no_materiality` as the origin. At row t, over the sessions t−w .. t−1:
  - abnormal article count: log(1 + articles) − log(1 + w × the 60-session mean before the window);
  - channel materiality of a session: 2 for a CORP article, 1 for an analyst item, 0 for soft or no news. Its window maximum is ranked across names, and quiet = 0.5 − rank;
  - names with a positive industry-adjusted w-session return score −(rank(abnormal count) + 1) × quiet; every other name scores 0;
  - rank transform, ungated, w = 3.
  - The dx original used LLM (Jev) materiality, Wikipedia views and raw returns.
- All books use `transform="z"`, except `__rank` and `__att*` (rank).

**Leak checks.**
- `leak.check_alpha` (run by `library.run`) calls every NW8 alpha that reads articles "untestable": on the synthetic panel the article counts are zero.
- **Seeded checks** (`scale/NW8/leak8.py`, NW7's script) on a 1,500-name synthetic panel:
  - the K-window counts (`r2nw_kx`, `r2nw_kl`, `r2nw_kc`, `r2nw8_ka`) are seeded as known at 15:30;
  - the R-window counts (`r2nw_rx`, `r2nw_rl`, `r2nw_rc`, `r2nw_rxa`, `r2nw_rern`, `r2nw8_ra`, `r2nw8_rnp`, `r2nw8_rnm`) are seeded as post-cut-off data, perturbed at row t like the close;
  - the same-day, future-rows and 4-year look-back checks pass for all 47 alphas, with books live on about 90% of synthetic sessions.
- **Dense event-table check** (FL28 pattern): for 49 values of t, blank the K-window counts after row t and the R-window counts from row t on; the score of rows ≤ t must not change. All 47 pass.
  - A deliberately leaky self-test (SOFTONLY of the decision day itself used at its own row) fails both the seeded same-day check and the dense check at every t. So the checks bite.
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass. The longest window is σ63 plus a 21-session hold, or a 60-session mean plus 6 sessions for `__att_w6`.

**Event study before the first evaluation** (`es1.py`, `es2.py`). Event day k in 2012-2021, primary universe names, forward windows kept inside 2021. Each cell is the mean of sign(z[k]) × later industry-adjusted return, in σ63 units; negative = reversal. k+1 is the day the catalogue's entry misses.

| Set (\|z[k]\| ≥ 1) | events / session | k+1 | k+2..3 | k+2..6 | k+2..11 | k+2..22 |
|---|---|---|---|---|---|---|
| SOFTONLY (catalogue) | 11.2 | +0.019 | −0.020 | −0.017 | −0.031 | −0.029 |
| SOFTONLY, up moves | 6.1 | +0.012 | −0.005 | +0.018 | −0.011 | +0.031 |
| SOFTONLY, down moves | 5.0 | +0.027 | −0.038 | −0.060 | −0.057 | −0.103 |
| SOFTONLY, 2012-2019 / 2020-2021 | 8.7 / 2.5 | +0.021 / +0.009 | | −0.014 / −0.026 | −0.003 / −0.128 | −0.008 / −0.101 |
| SOFTONLY, volume ≥ 1.5x / < 1.5x | 3.7 / 7.5 | | | +0.028 / −0.039 | +0.017 / −0.055 | −0.008 / −0.040 |
| PROMO (variant b) | 1.8 | −0.008 | −0.025 | −0.000 | −0.028 | +0.022 |
| PROMO up / down | 1.0 / 0.8 | | | −0.023 / +0.027 | −0.080 / +0.035 | −0.050 / +0.110 |
| ANAONLY (variant c) | 20.6 | +0.013 | −0.020 | −0.029 | −0.012 | −0.004 |
| LISTONLY | 25.3 | −0.013 | +0.010 | −0.040 | −0.061 | −0.145 |
| LISTONLY, 2012-2019 / 2020-2021 | 15.9 / 9.4 | | | +0.004 / −0.115 | −0.007 / −0.151 | −0.069 / −0.274 |
| NONEWS (the doubt test's comparison) | 367 | −0.002 | −0.012 | −0.026 | −0.020 | −0.047 |
| NONEWS, up / down | 182 / 185 | | | −0.028 / −0.024 | −0.027 / −0.014 | −0.062 / −0.032 |
| Hard news (a CORP article) | 39.7 | +0.025 | +0.002 | −0.000 | +0.019 | +0.006 |
| All names | 465 | +0.001 | −0.010 | −0.025 | −0.019 | −0.045 |

- **The doubt test fails in the event study.** Soft-only moves revert less than no-news moves at every horizon (−0.017σ against −0.026σ over k+2..6, −0.029σ against −0.047σ over 22 sessions). They revert more than hard-news moves, which do not revert at all.
- **Up and down moves split, against the catalogue's prediction.** Soft-news rises *continue* (+0.031σ over 22 sessions). Soft-news drops revert two to three times as much as no-news drops (−0.103σ against −0.032σ). The catalogue expected the reversal to be stronger for up moves.
- **Soft days continue on k+1** (+0.019σ; +0.021σ to 15:30 of k+1), so an entry on the move's own day would lose that day.
- **Heavy volume marks information here.** Soft days on heavy volume continue (+0.028σ over k+2..6), and those on ordinary volume revert (−0.039σ). This is the opposite of NW1/NW7, where volume without news reverted most.
- **Era.** In 2012-2019 soft days do not revert beyond the first days; in 2020-2021 they revert strongly (−0.128σ over k+2..11, against −0.002σ for no-news days). LIST-only days show the same split: −0.069σ in 2012-19 and −0.274σ in 2020-21 over k+2..22. The retail-era prediction holds in σ units.
- **PROMO days are too rare to trade gated** (1.8 a session): a median of 7 live names at H = 5.
- Size halves: no clear difference (soft small −0.024σ, large −0.014σ over k+2..6).

## 2. Expressions tried (`ex`, 2012-2021)

How to read the tables:
- **Styled** (the headline: industry + beta, volatility and size): gross Sharpe at **h0** (decision 14) · at the best-gross half-life (h) · residual after momentum and 5-day reversal at h0.
- **Plain** (industry only): h0 · best (h).
- **IC t:** styled Newey-West IC t over all names. **TO:** turnover at the best-gross half-life. **Net:** styled best-net Sharpe. **Sess:** share of `ex` sessions with a book.
- Book: "g" = gated, "v" = vs all, "d" = dense. Controls and contrasts are marked.

**Batch 1: the catalogue's variants (a)-(e), the doubt-test controls, book shapes, the 15:30 entry**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| (none) | g | catalogue (a): SOFTONLY, \|z\| ≥ 1, −z[k], DECAY 5 | the formula | −0.17 · 0.06 (20) · −0.31 | 0.07 · 0.07 (0) | −1.54 | 0.08 | −0.29 | 0.86 |
| `__promo` | g | every article promotional (b) | catalogue's expected best | −0.02 · 0.25 (40) · −0.06 | 0.29 · 0.29 (0) | −0.27 | 0.01 | 0.20 | **0.02** |
| `__anaonly` | g | ANAONLY days (c), same sign | sign unclear (Savor: drift) | −0.13 · −0.13 (0) · −0.41 | −0.10 · −0.10 (0) | 0.83 | 0.81 | −0.64 | 0.99 |
| `__h3` | g | DECAY 3 (d) | horizon | 0.17 · 0.40 (40) · 0.02 | 0.15 · 0.52 (40) | 1.34 | 0.05 | 0.10 | 0.42 |
| `__h10` | g | DECAY 10 (d) | horizon | −0.37 · −0.07 (40) · −0.56 | −0.23 · −0.11 (20) | 0.47 | 0.05 | −0.42 | 1.00 |
| `__nx` | g | −z × log2(1 + articles on k) (e) | more chatter, more overshoot | −0.23 · −0.01 (20) · −0.38 | 0.04 · 0.07 (40) | −1.50 | 0.08 | −0.35 | 0.86 |
| `__strict` | g | no rumour, short, insider, hedge-fund or IPO item | commentary only | −0.36 · 0.18 (40) · −0.51 | −0.03 · 0.16 (40) | −1.22 | 0.05 | −0.14 | 0.68 |
| `__small` | g | small half | catalogue prediction | −0.26 · 0.32 (40) · −0.29 | −0.18 · 0.16 (40) | −0.15 | 0.02 | 0.26 | **0.05** |
| `__large` | g | large half | | −0.33 · −0.08 (20) · −0.49 | −0.26 · 0.05 (20) | −1.29 | 0.07 | −0.43 | 0.59 |
| `__vsall` | v | main vs all | NW7: the gated book nets event names within industry | −0.17 · −0.01 (40) · −0.48 | −0.04 · 0.05 (40) | −1.98 | 0.06 | −0.43 | 0.86 |
| `__up_vsall` | v | up leg (short the soft-news rises) | catalogue: stronger for up moves | −0.55 · 0.17 (20) · −0.81 | −0.36 · 0.24 (20) | −0.15 | 0.05 | −0.17 | 0.35 |
| `__dn_vsall` | v | down leg (buy the soft-news drops) | the event study's reverting leg | 0.27 · 0.40 (2) · 0.00 | 0.23 · 0.37 (2) | −1.28 | 0.09 | 0.02 | 0.22 |
| `__1530` | g | entered on day t at 15:30 on z1530[t] | 15:30 version | 0.10 · 0.10 (0) · −0.04 | 0.18 · 0.18 (0) | −0.38 | 0.79 | −0.56 | 0.83 |
| `__ctrl_nonews` (contrast) | g | the same score on NONEWS days | the doubt test | **0.83** · 1.10 (2) · 0.32 | 0.68 · 0.88 (2) | 1.55 | 0.40 | 0.08 | 1.00 |
| `__ctrl_all` (control) | g | every name with \|z\| ≥ 1 | plain reversal | 0.57 · 0.96 (5) · −0.14 | 0.38 · 0.71 (2) | 1.23 | 0.28 | 0.14 | 1.00 |
| `__ctrl_hard` (contrast) | g | days with a CORP article | hard news | 0.17 · 0.43 (5) · −0.11 | 0.12 · 0.40 (5) | −0.15 | 0.20 | −0.56 | 0.99 |
| `__ctrl_nonews_vsall` (contrast) | v | NONEWS vs all | contrast for `__vsall` | 0.81 · 1.10 (2) · 0.28 | 0.65 · 0.86 (2) | 0.48 | 0.39 | 0.08 | 1.00 |
| `__ctrl_nonews_dn_vsall` (contrast) | v | NONEWS drops vs all | contrast for `__dn_vsall` | 0.74 · 0.90 (2) · 0.20 | 0.75 · 0.89 (2) | −0.76 | 0.30 | −0.22 | 1.00 |

**Batch 2: the down leg on its event-study horizon, its controls, the promotional up leg, post-earnings soft days, sizing**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| `__dn_hold21_vsall` | v | down leg held flat 21 | soft drops revert through k+22 | 0.16 · 0.16 (0) · −0.00 | 0.10 · 0.10 (0) | −1.99 | 0.12 | −0.29 | 1.00 |
| `__dn_h10_vsall` | v | down leg, DECAY 10 | horizon | 0.17 · 0.18 (60) · −0.04 | 0.10 · 0.10 (0) | −1.51 | 0.03 | −0.20 | 0.79 |
| `__dn_f10_vsall` | v | down leg, DECAY 5, floor 10 | read on more sessions | 0.31 · 0.31 (0) · 0.14 | 0.32 · 0.32 (0) | −2.21 | 0.44 | −0.34 | 0.94 |
| `__strict_dn_hold21_vsall` | v | strict soft drops, held 21 | commentary only | −0.02 · 0.25 (60) · −0.17 | −0.07 · 0.09 (60) | −2.05 | 0.03 | −0.15 | 1.00 |
| `__dn_x1530_hold21_vsall` | v | −(z[k] + z1530[k+1]), held 21 | soft drops keep falling on k+1 | 0.03 · 0.06 (60) · −0.17 | 0.01 · 0.02 (60) | −2.47 | 0.03 | −0.32 | 1.00 |
| `__anaonly_dn_hold21_vsall` | v | ANAONLY drops, held 21 (variant c) | analyst-only drops revert in the event study | 0.29 · 0.29 (0) · 0.08 | 0.25 · 0.25 (20) | −1.64 | 0.12 | −0.25 | 1.00 |
| `__promo_up_h10_vsall` | v | PROMO rises, DECAY 10, floor 10 (variant b) | promotional rises revert over k+2..11 | 0.07 · 0.61 (20) · −0.03 | 0.03 · 0.57 (20) | 1.14 | 0.04 | 0.30 | 0.39 |
| `__noern` | g | main, no earnings article on k−1 either | do post-earnings soft days drift? | −0.10 · 0.18 (20) · −0.23 | 0.08 · 0.11 (40) | −1.67 | 0.08 | −0.18 | 0.83 |
| `__up_noern_vsall` | v | up leg, no earnings on k−1 | is the rise continuation earnings drift? | −0.55 · 0.13 (60) · −0.81 | −0.34 · 0.19 (20) | −0.52 | 0.03 | −0.17 | 0.33 |
| `__kquiet` | g | main, no CORP article known by 15:30 of k+1 | no hard story arrived after the move | 0.12 · 0.15 (20) · −0.02 | 0.34 · 0.34 (0) | −0.35 | 0.07 | −0.19 | 0.79 |
| `__rank` | g | main, rank transform | z puts the book on 2-3σ moves, which continue | −0.18 · 0.06 (40) · −0.33 | 0.09 · 0.11 (40) | −1.13 | 0.06 | −0.29 | 0.86 |
| `__ctrl_nonews_dn_hold21_vsall` (contrast) | v | NONEWS drops, held 21 | contrast for the down leg | 0.31 · 0.43 (2) · −0.11 | 0.37 · 0.48 (2) | 1.10 | 0.15 | −0.49 | 1.00 |
| `__ctrl_all_dn_hold21_vsall` (control) | v | every drop, held 21 | control for the down leg | 0.21 · 0.48 (5) · −0.15 | 0.12 · 0.41 (5) | −0.52 | 0.13 | −0.31 | 1.00 |
| `__ctrl_soft_long_hold21_vsall` (control) | v | +1 on every SOFTONLY name, any move, held 21 | style check: the move or the coverage? | 0.38 · 0.38 (0) · 0.39 | 0.13 · 0.13 (0) | −2.63 | 0.10 | −0.19 | 1.00 |

**Batch 3: written about but nothing hard (LIST-only and soft-or-list days), ordinary volume, the channel version of the LLM idea**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| `__listonly` | g | LIST-only days (movers lists, wraps), DECAY 5 | event study: −0.145σ over k+2..22 | −0.33 · 0.33 (20) · −0.63 | −0.38 · 0.40 (20) | −0.85 | 0.09 | −0.15 | 1.00 |
| `__listonly_hold21_vsall` | v | LIST-only, both legs, held 21 | its event-study horizon | **0.36** · 0.74 (5) · −0.03 | 0.22 · 0.55 (10) | 0.04 | 0.10 | 0.05 | 1.00 |
| `__softlist` | g | SOFTONLY or LIST-only, DECAY 5 | written about, nothing hard or analyst | −0.44 · 0.25 (20) · −0.83 | −0.40 · 0.29 (20) | −0.81 | 0.09 | −0.24 | 1.00 |
| `__softlist_hold21_vsall` | v | the same, held 21 | | −0.06 · 0.37 (20) · −0.59 | −0.07 · 0.31 (20) | −0.30 | 0.06 | −0.24 | 1.00 |
| `__lowav` | g | main, volume of k < 1.5x its mean | heavy-volume soft days continue | −0.04 · −0.04 (0) · −0.18 | 0.34 · 0.34 (0) | −0.58 | 0.47 | −0.51 | 0.48 |
| `__up_f10_vsall` | v | up leg, floor 10 | read the soft-rise leg on most sessions | −0.43 · −0.03 (60) · −0.64 | −0.30 · 0.03 (40) | 0.33 | 0.04 | −0.39 | 0.98 |
| **`__att`** | d | channel version of `dx_attention_no_materiality`, w = 3 | the catalogue's origin, channels instead of the LLM | **1.00** · 1.01 (2) · **0.64** | 0.78 · 0.80 (2) | 0.32 | 0.50 | 0.05 | 1.00 |
| `__att_soft` | d | `__att` only where the window holds a SOFTONLY day and no CORP or analyst item | the soft-day part of it | 0.43 · 0.43 (0) · 0.17 | 0.43 · 0.43 (0) | 0.50 | 0.90 | −0.49 | 1.00 |
| `__ctrl_nonews_hold21_vsall` (contrast) | v | NONEWS moves, held 21 | contrast for the hold-21 books | 0.96 · 0.96 (0) · 0.56 | 0.71 · 0.71 (0) | 1.65 | 0.34 | −0.09 | 1.00 |
| `__ctrl_all_hold21_vsall` (control) | v | every \|z\| ≥ 1 move, held 21 | control | 0.77 · 0.95 (10) · 0.22 | 0.50 · 0.69 (2) | 1.48 | 0.14 | 0.19 | 1.00 |

**Batch 4: which part of `__att` earns, and its window**

| Suffix | Book | What is different | Why | Styled h0 · best (h) · resid h0 | Plain h0 · best (h) | IC t | TO | Net | Sess |
|---|---|---|---|---|---|---|---|---|---|
| `__att_w2` | d | w = 2 | window plateau | 0.75 · 1.00 (2) · 0.27 | 0.50 · 0.78 (2) | 0.04 | 0.60 | 0.04 | 1.00 |
| `__att_w6` | d | w = 6 | window plateau | 0.84 · 0.84 (0) · 0.28 | 0.63 · 0.63 (0) | 0.07 | 0.55 | 0.06 | 1.00 |
| `__att_nomat` | d | no channel materiality (attention only) | which input earns? | 0.93 · 0.96 (2) · 0.50 | 0.73 · 0.77 (2) | 0.68 | 0.49 | −0.08 | 1.00 |
| `__att_noatt` | d | no attention rank (materiality only) | which input earns? | 0.99 · 0.99 (2) · 0.62 | 0.77 · 0.79 (2) | 0.08 | 0.51 | −0.15 | 1.00 |
| `__ctrl_att_up` (control) | d | −1 on every 3-session riser, no news input | plain short of the risers | 0.95 · 0.96 (2) · 0.55 | 0.74 · 0.77 (2) | 0.09 | 0.51 | −0.20 | 1.00 |

Total: **47 registered alphas**, 36 expressions and 11 controls or contrasts. For the comparison I also evaluated the old `dx_attention_no_materiality` once on `ex` on the current panel (it had no run on it): 1.13 at h0, 1.33 at h2, residual 0.84 at h0. It is a single-version dx alpha.

**Correlations** (daily styled gross P&L, at h0 / at each one's best-gross half-life):

| | catalogue main | NONEWS contrast | all-moves control | NW7 main (`__up_hold42`) | NW1 main (`__1530_d4`) | 1-day rev (`r2_lc11_ctrl_rev1`) | 5-day rev (`…sh12…__rev5_ctrl`) | 21-day rev | `dx_attention_no_materiality` |
|---|---|---|---|---|---|---|---|---|---|
| catalogue main | 1 | +0.14 / +0.22 | +0.21 / +0.30 | +0.07 / +0.11 | +0.11 / +0.14 | +0.18 / +0.27 | +0.17 / +0.23 | +0.15 / +0.30 | +0.13 / +0.23 |
| `__att` (main) | +0.17 / +0.25 | +0.86 / +0.91 | +0.87 / +0.90 | +0.43 / +0.24 | +0.83 / +0.69 | +0.74 / +0.92 | +0.85 / +0.94 | +0.65 / +0.68 | +0.74 / +0.88 |
| `__att_soft` | +0.24 / +0.17 | +0.32 / +0.31 | +0.35 / +0.31 | +0.17 / +0.05 | +0.30 / +0.30 | +0.29 / +0.34 | +0.34 / +0.34 | +0.27 / +0.21 | +0.29 / +0.32 |
| `__listonly_hold21_vsall` | +0.11 / +0.20 | +0.42 / +0.35 | +0.50 / +0.51 | +0.39 / +0.23 | +0.37 / +0.21 | +0.41 / +0.48 | +0.52 / +0.37 | +0.58 / +0.56 | +0.39 / +0.35 |
| `__dn_vsall` | +0.21 / +0.26 | +0.30 / +0.33 | +0.32 / +0.36 | +0.24 / +0.19 | +0.28 / +0.27 | +0.29 / +0.34 | +0.33 / +0.35 | +0.31 / +0.29 | +0.27 / +0.36 |
| `__ctrl_soft_long_hold21_vsall` | +0.03 / −0.03 | −0.05 / −0.06 | −0.07 / −0.09 | +0.07 / +0.15 | −0.02 / −0.02 | −0.04 / −0.08 | −0.04 / −0.04 | −0.08 / −0.08 | −0.05 / −0.01 |

**Each pick against its controls** (regression of the daily styled gross P&L at h0; residual Sharpe; `resid.py`):

| Expression | Own h0 | Single controls (corr → residual) | Together |
|---|---|---|---|
| **`__att`** | **1.00** | `__ctrl_att_up` +0.99 → 0.43; 1-day rev +0.74 → 1.10; 5-day rev +0.85 → 0.63; 21-day rev +0.65 → 0.63; `dx_attention_no_materiality` +0.74 → 0.24; NW7 main +0.43 → 0.66; NW1 main +0.83 → −0.16; `__ctrl_nonews` +0.86 → 0.56 | `__ctrl_att_up` + 1- and 5-day rev → 0.44; plus 21-day rev, dx, NW7, NW1 and `pca_s` → **0.31** (h2: −0.02) |
| `__att_noatt` / `__att_nomat` | 0.99 / 0.93 | `__ctrl_att_up` +1.00 → 0.46 / +0.99 → −0.08 | |
| `__att_soft` | 0.43 | `__ctrl_att_up` +0.38 → 0.07; `__att` +0.41 → 0.01; 1- and 5-day rev → 0.19 | all → 0.04 |
| `__listonly_hold21_vsall` | 0.36 | `__ctrl_nonews_hold21_vsall` +0.50 → −0.13; `__ctrl_all_hold21_vsall` +0.56 → −0.08; 1- and 5-day rev → −0.02; NW7 main +0.39 → −0.00 | −0.22 (at h5: 0.74 own → 0.30) |
| catalogue main | −0.17 | `__ctrl_nonews` +0.14 → −0.29; `__ctrl_all` +0.21 → −0.29; 1- and 5-day rev → −0.29 | |
| `__ctrl_soft_long_hold21_vsall` | 0.38 | NW4's hard-news short (`__ctrl_hard_short_h21`) −0.27 → 0.60; NW3's (`__ctrl_1530_hard_short`) −0.27 → 0.57; 1- and 5-day rev → 0.40 | |
| `dx_attention_no_materiality` (reference) | 1.13 | 1- and 5-day rev → 1.02; `__ctrl_att_up` +0.74 → 0.64; `__att` +0.74 → 0.58 | |

## 3. What I learned

1. **The catalogue's formula is flat, and the doubt test fails.**
   - The main is −0.17 at h0 (0.06 at h20), IC t −1.5, live on 86% of sessions.
   - Side by side, with the same |z| ≥ 1 filter, book and decay:

     | Moves of \|z\| ≥ 1, DECAY 5 | Styled h0 | best (h) |
     |---|---|---|
     | no article (NONEWS) | **0.83** | 1.10 (2) |
     | every name | 0.57 | 0.96 (5) |
     | hard-news days | 0.17 | 0.43 (5) |
     | soft-only days (catalogue) | −0.17 | 0.06 (20) |
     | analyst-only days | −0.13 | −0.13 (0) |

   - So soft-only moves do not revert more than no-news moves. They revert less than every other set, hard news included. The event study (−0.017σ against −0.026σ over k+2..6) and the books agree.
   - The vs-all book does not change it (−0.17, against 0.81 for its NONEWS contrast). Neither do the rank transform (−0.18), the chatter weight (−0.23), the strict soft set (−0.36), H = 3 / 10 (0.17, live on 42% of sessions / −0.37) or the post-earnings filter (−0.10).
2. **Why: soft-news rises continue, and only the drops revert.**
   - Shorting the soft-news rises against the market loses: `__up_vsall` −0.55, and −0.43 when read on 98% of sessions (`__up_f10_vsall`). They are not earnings drift: excluding earnings on k−1 leaves −0.55.
   - Buying the soft-news drops earns a little: `__dn_vsall` 0.27 (live on 22% of sessions), `__dn_f10_vsall` 0.31.
   - The catalogue predicted the up leg would be the stronger one. In this data a soft story on a rising day behaves like news (attention that keeps buying), not like noise.
   - The down leg does not beat its own controls. Held 21 it gives 0.16, against 0.31 for NONEWS drops and 0.21 for all drops. Its residual after momentum and reversal is about 0.
   - The event study's bigger σ-unit reversal of soft drops does not show up in dollars.
3. **Heavy volume on a soft day marks information**, but trading the ordinary-volume soft days (`__lowav`) gives only −0.04 at h0 (plain 0.34), on 48% of sessions.
4. **Variants (b) and (c).**
   - **PROMO (b)** is too rare to trade: gated, the book is live on 2% of sessions.
     - Its up leg against the market with a 10-name floor (`__promo_up_h10_vsall`) gives 0.07 at h0 and 0.61 at h20, live on 39% of sessions. The smoothed number is mostly the EWMA filling dead sessions (NW4's caveat).
     - In the event study promotional rises revert (−0.080σ over k+2..11) and promotional drops continue (+0.110σ over k+2..22): the catalogue's attention story, but on about one event a session.
   - **ANAONLY (c)**, sign reported: on the main's construction the reversal sign gives −0.13 at h0, so analyst-only moves drift slightly (+0.13 if followed). This matches Savor and NW69's prior.
     - Its down leg held 21 (`__anaonly_dn_hold21_vsall`) gives +0.29 (reversal of analyst-only drops), 1.15 in 2020-21 and about 0 before.
5. **Written about, nothing hard: LIST-only days revert, but slowly.**
   - In the event study LIST-only moves revert most of all sets (−0.145σ over k+2..22; −0.274σ in 2020-21).
   - As a book held 21 against the market (`__listonly_hold21_vsall`) they give 0.36 at h0 and 0.74 at h5. At h0 they add nothing over NONEWS moves held the same way (0.96; residual −0.13).
   - Smoothed they keep something (h5 residual 0.44 over the NONEWS control, 0.30 over all controls).
   - Adding the soft days to them (`__softlist*`) makes both books worse: the soft days dilute the list-only reversal.
6. **The channel version of the old LLM idea (`__att`) earns 1.00 at h0, but it is mostly a short of the 3-session risers.**
   - The plain riser short (`__ctrl_att_up`, no news input) gives 0.95, with correlation 0.99.
   - The pieces:
     - the attention rank adds nothing (`__att_nomat`, attention only: residual −0.08 over the riser short);
     - the channel materiality adds a little (`__att_noatt`, materiality only: 0.99, residual 0.46). Risers with hard or analyst news in the window get less short weight, and risers without them more.
   - That increment is NW1/NW7's "no hard news, more reversal", not soft news. Restricted to windows with a soft day (`__att_soft`), the book gives 0.43, with residual 0.07 over the riser short.
   - The LLM original keeps more (1.13; residual 0.64 over the riser short, against 0.43 for the channel version). Channels recover the reversal but not most of what the LLM's materiality and the Wikipedia views added.
7. **Style check (the NW3/NW4 warning).** Holding *every* soft-only name long against the market for 21 sessions (`__ctrl_soft_long_hold21_vsall`), whatever its move, earns 0.38 styled but only 0.13 plain.
   - It correlates −0.27 with NW3's and NW4's "short the hard-news names" controls, and keeps 0.57-0.60 over them.
   - So news-day books carry a coverage effect, with opposite signs for soft and hard coverage.
   - It explains the slow down leg: `__dn_hold21_vsall` correlates 0.40 with it and keeps 0.01 over it. It does not explain the five-session one: `__dn_vsall` correlates 0.15 and keeps 0.22.
   - It should go to the strategy level as a control, like the hard-news short.
8. **The 15:30 entry** (`__1530`) gives 0.10 at h0 at turnover 0.79. Soft days continue to the close of k and on k+1, so the earlier entry pays that continuation.

## 4. Robustness of the chosen ones

- **`__att` (main, by decision 14):**
  - By year (styled h0), 2012-2021: 4.73 / 3.22 / −0.49 / 1.22 / −0.37 / 1.28 / 1.16 / −1.25 / 2.20 / 0.17. 7 of 10 positive.
  - Eras: 2.16 (2012-14), 0.40 (2015-19), 1.43 (2020-21).
  - Half-lives 1.00 / 1.01 / 0.96 / 0.93 / 0.81 / 0.62 / 0.52 (h0 … h60).
  - Window plateau: w = 2 / 3 / 6 give 0.75 / 1.00 / 0.84.
  - Both neutralisations: styled 1.00, plain 0.78.
  - Both sides pay (long 0.91, short 1.00). Liquidity terciles 0.63 / 1.05 / 0.68.
  - Not concentrated: top 1% of name-days give 11% of absolute P&L, the top 10 names −2% of P&L, and clipping returns at ±30% gives 1.04. The largest name-days are biotech jumps (MGNX, ZGNX, ITCI, PTLA, PBYI, 2014-2020). One best-half-life name-day (NVAX, 2016-09-16, −85%) carries the `suspect` flag and is a real trial failure.
  - Costs: turnover 0.73 at h0, net −2.78 at h0 and 0.05 at h40. It is a fast reversal book.
- **`__att_soft`:** 6 of 10 years positive; eras 0.49 / 0.21 / 0.76. Its gross falls with smoothing (0.43 at h0, −0.20 at h10). Turnover 0.90.
- **`__listonly_hold21_vsall`:**
  - Eras 0.16 / 0.20 / 0.81 at h0; 6 of 10 years positive. Half-lives 0.36 / 0.65 / 0.74 / 0.73 / 0.64 / 0.43 / 0.33.
  - Plain 0.22 (h0) / 0.55 (h10).
  - All on the short side (short 0.66, long −0.20).
  - Clipping returns at ±30% gives 0.81 at the best half-life. Turnover 0.10.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

The main was fixed before `cf` by decision 14: the highest styled h0 among the non-control expressions (`__att`, 1.00; `__att_noatt` 0.99 is the same book). The runners-up are the next two genuinely different readings: `__att_soft` (0.43) and `__listonly_hold21_vsall` (0.36).

| Expression | Styled: h0 · best (h) · resid h0 / best · net | Plain: h0 · best (h) · net | Styled by half-life h0 … h60 | By year, styled (h0 / best-h) | Sides h0 (long / short) |
|---|---|---|---|---|---|
| `__att` (main) | **−0.03** · 0.06 (2) · −0.31 / −0.24 · −0.37 | **1.15** · 1.15 (0) · −0.08 | −0.03 / 0.06 / −0.00 / −0.01 / 0.02 / −0.01 / 0.02 | 2022 −0.54 / −0.25; 2023 0.71 / 0.51 | −0.20 / 0.20 |
| `__att_soft` | −0.29 · 1.28 (60) · −0.40 / 1.25 · 0.87 | 0.53 · 1.00 (20) · 0.70 | −0.29 / 0.15 / 0.61 / 0.90 / 1.09 / 1.20 / 1.28 | 2022 −1.04 / 1.95; 2023 0.51 / 0.48 | −0.97 / 0.32 |
| `__listonly_hold21_vsall` | **0.40** · 0.95 (10) · 0.36 / 1.04 · 0.49 | 0.50 · 1.12 (40) · 0.78 | 0.40 / 0.64 / 0.87 / 0.95 / 0.94 / 0.93 / 0.71 | 2022 −0.40 / 0.68; 2023 1.34 / 1.34 | 0.39 / −0.02 |

- **The main is flat styled on `cf`** (−0.03 at h0, about 0 at every half-life) **but strong plain** (1.15 at h0).
  - This is the NW1 pattern on `cf`: in 2022-23 the reversal of risers ran through the style exposures (volatility, size) that the styled version removes.
  - Clipped, the styled h0 is −0.08, so it is not a few names.
- **`__listonly_hold21_vsall` holds best:** 0.40 at h0, 0.95 at h10, residual 0.36 / 1.04, plain 0.50 / 1.12. Not promoted, per the `cf` rule.
- **`__att_soft`** is −0.29 at h0 but 1.28 at h60, mostly 2022 at the slow half-lives. With turnover 0.90 at h0, the slow number is a different trade from the h0 one. Not promoted.

## 6. Recommendation

- **Main: `r2_nw8_soft_news_reversal__att`** (by decision 14).
  - Construction: on names whose industry-adjusted return over the last 3 sessions is positive, score −(rank of the abnormal article count + 1) × (0.5 − rank of the window's highest channel materiality: 2 for a hard corporate article, 1 for an analyst item, 0 for soft or no news). Other names score 0; rank transform; traded at the close of t on articles published up to the close of t−1.
  - `ex`: styled 1.00 at h0 (best 1.01 at h2), residual 0.64; plain 0.78; 7 of 10 years positive.
  - `cf`: styled −0.03, plain 1.15.
  - **I argue against it as the NW8 feature.** It is a short of the 3-session risers (correlation 0.99 with `__ctrl_att_up`, 0.95). Its news content is the materiality weight: residual 0.43 over the riser short, and that weight is about hard news, not soft.
- **Runner-up 1: `__listonly_hold21_vsall`.** Moves whose only coverage was a movers list, a wrap or a 6+-ticker item, faded and held 21 sessions against the market.
  - `ex` 0.36 at h0 (0.74 at h5); `cf` 0.40 at h0, 0.95 at h10.
  - The most distinct reading (correlation 0.11 with the catalogue main, 0.39 with NW7's main) and the one that held best on `cf`. This is the one I would argue for as the thesis's feature: attention without a story, as the catalogue intends, read through the movers lists rather than the soft channels.
- **Runner-up 2: `__att_soft`.** The channel book only on windows with a soft day and no hard or analyst item. `ex` 0.43; `cf` −0.29 at h0, 1.28 at h60.
- **Total:** 47 registered alphas (36 expressions, 11 controls or contrasts); nothing dropped.
- **For the user to judge:**
  1. **The thesis as written fails its own doubt test on `ex`.** Soft-only moves revert less than no-news moves, and even less than hard-news moves (−0.17 against 0.83 / 0.17 at h0). Soft rises continue; only the drops revert, and no more than no-news drops in a dollar book.
  2. **The 2020-21 retail-era prediction holds in σ units** (soft days −0.128σ over k+2..11 against −0.003σ in 2012-19; LIST-only days likewise). It is also visible in most books' 2020-21 column: 1.23 for `__h3`, 1.12-1.40 for the down legs, 0.81 for the LIST-only book. Before 2020 the soft days carry no reversal.
  3. **The coverage effect:** long every soft-news name (0.38 styled, 0.13 plain), against NW3/NW4's short every hard-news name. Both should be settled as style or coverage controls at the strategy level before news alphas are combined.
  4. **Channels do not replace the LLM** in the old `dx_attention_no_materiality`: the channel version is the riser short plus a hard-news materiality weight, and keeps less than the original over the riser short (0.43 against 0.64).

## 7. Harness gaps or data problems

- **The leak gate cannot see news counts** (as in NW1-NW7): every NW8 alpha that reads articles is "untestable" on the stock synthetic panel. I seeded the twelve count keys by hand and ran the dense check with a leaky self-test.
  - The channel flags (`promo`, `named`) come from the same `news.parquet` channel lists as NW1's, joined on the article id. The seeded tests replace the counts and so do not cover that join.
- **`dx_attention_no_materiality`'s leak check errors** in `library.run`: "an alpha wrote into the data root" (a dx cache file, `alt_news_n.*.tmp.npy`). It still evaluated. The guard is right, but dx alphas that cache to disk cannot pass it.
- **The 30-live-name floor** makes the gated PROMO (2% of sessions) and small-half (5%) books unreadable, and the one-leg H = 5 books live on 22-35% of sessions. The Sess column is in every table. I used a 10-name floor for three books.
- **Gated vs vs-all** (NW7's point) did not change this thesis's answer: both books are flat for the catalogue's events.
- **Process slip:** one edit of `_reg8` referred to a function defined later in the module, and the registry failed to import for under a minute until I fixed it. Another agent importing then would have failed once.
- **Not done:** the `known_safe` timing variant (counts and channels only, as NW1); NWC7 (retail media share) as a conditioner. The event study's trailing PROMO-share split was inconclusive (0.9 events a session in the top bucket).
