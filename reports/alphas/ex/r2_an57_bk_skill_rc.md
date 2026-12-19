# r2_an57_bk_skill_rc

Rating changes of skilled brokers (Benzinga analyst items, UP +1 / DN -1, named brokers): p = percentile at k of the broker's skill (mean a * CAR(k'+1, k'+21) over its rating changes realised by k-1 within 756 sessions, shrunk n / (n + 30)) among eligible brokers (30+ items in the last 504 sessions); x = a * max(0, 2p - 1), DECAY(x, k, 42) from row k; gated z.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 14% / 15% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.07% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.45 |
| residual Sharpe after momentum and reversal | 0.51 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.56 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 2.17 | 2.74 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.51 |
| Sharpe, gross, best-net half-life | 0.42 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.12 |
| best-net half-life | 5 | 2 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.51** | 0.10 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.54 | 0.51 | 0.10 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.08 | 0.08 | 0.02 | -0.01 | -0.11 | 0.21 | -0.04 | 0.07 | -0.02 | -0.09 | -0.10 | -0.11 | -0.05 | 0.02 | 0.10 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.54 | -0.57% | 1.74% | 13.8% |
| 2 | -0.11 | 0.49 | -0.26% | 1.23% | 9.7% |
| 5 | -0.10 | 0.42 | -0.24% | 0.98% | 7.8% |
| 10 | -0.21 | 0.26 | -0.47% | 0.79% | 6.3% |
| 20 | -0.30 | 0.14 | -0.59% | 0.61% | 4.8% |
| 40 | -0.32 | 0.08 | -0.58% | 0.47% | 3.8% |
| 60 | -0.31 | 0.07 | -0.54% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.08 | 0.10 | 0.08 | 0.10 | 0.08 | 0.06 | 0.06 | 0.05 | 0.06 | 0.04 | 0.08 | 0.05 | 0.05 | 0.02 | 0.02 | -0.02 | -0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.86 | 0.13 | 0.86 | 0.13 | 0.74 | 0.26 |
| 2013 | 0.34 | 2.89 | 1.96 | 2.89 | 1.96 | 1.91 | 1.28 |
| 2014 | -0.06 | 1.40 | 0.50 | 1.40 | 0.50 | 1.31 | 0.70 |
| 2015 | 0.03 | 1.73 | 0.91 | 1.73 | 0.91 | 0.81 | 0.26 |
| 2016 | 0.15 | -0.38 | -1.26 | -0.38 | -1.26 | -0.42 | -1.00 |
| 2017 | 0.14 | 0.68 | -0.19 | 0.68 | -0.19 | 0.96 | 0.36 |
| 2018 | -0.12 | -1.20 | -1.97 | -1.20 | -1.97 | -0.28 | -0.81 |
| 2019 | 0.11 | 0.17 | -0.55 | 0.17 | -0.55 | 0.11 | -0.38 |
| 2020 | 0.24 | 0.19 | -0.42 | 0.19 | -0.42 | -0.58 | -1.01 |
| 2021 | 0.27 | -0.02 | -0.63 | -0.02 | -0.63 | 0.41 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -18% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.59% against 1.42%).
- Against the market: long side 1.46% a year (Sharpe 0.73), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 9.35%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.37% | 0.29 | 0.16 |
| mid | 40% | 0.57% | 0.35 | 0.31 |
| high | 35% | 0.49% | 0.26 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOLD@2007-05-31 | FOLD | 0.143% | 10.1% | 300 |
| XEC@2004-01-02 |  | 0.130% | 9.2% | 1153 |
| GEOY@2006-09-14 | GEOY | -0.119% | -8.4% | 155 |
| GME@2004-01-02 | GME | -0.103% | -7.2% | 618 |
| APA@2004-01-02 | APA | -0.101% | -7.1% | 916 |
| SPWRA@2008-09-30 | SPWR | 0.094% | 6.6% | 775 |
| DK@2006-05-04 | DK | -0.092% | -6.5% | 1034 |
| ANF@2004-01-02 | ANF | 0.091% | 6.4% | 1170 |
| BOLD@2016-07-20 |  | 0.089% | 6.3% | 163 |
| FSLR@2006-11-17 | FSLR | 0.088% | 6.2% | 1076 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01292 | 54.5% | -0.7038% | -5.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00466 | 134.8% | -0.6290% | -4.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00586 | 106.0% | 0.6209% | 4.4% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01091 | -53.5% | 0.5837% | 4.1% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00739 | 62.4% | 0.4610% | 3.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00640 | 70.0% | 0.4485% | 3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00328 | 130.4% | -0.4284% | -3.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00491 | 87.0% | -0.4269% | -3.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00457 | 92.7% | -0.4237% | -3.0% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00779 | -54.2% | 0.4217% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.09 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **93,375**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
