# r2_pa26_sparse_basket_coint__blend_1530_lag

Equal blend of the ranks of __1530 (the current fit's level) and __d5_1530_lag (the previous fit's 5-session change).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.80** |
| Sharpe, gross, unsmoothed | 1.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.80 / 1.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.86 / 1.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / 14% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.61 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 8.7% |
| cost-model cost a year | 2.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.60% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.80 | 1.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.80 | 1.68 |
| residual Sharpe after momentum and reversal | 1.80 | 1.67 |
| Sharpe, gross, returns clipped at ±30% | 1.86 | 1.72 |
| rank IC x 100 | 0.29 | 0.26 |
| IC t-stat | 2.47 | 2.13 |
| P&L t-stat, gross, unsmoothed | 4.25 | 4.25 |
| Sharpe, gross, best-net half-life | 0.72 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.47 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.80 | **1.80** | -0.07 | 0.33 | 0.42 |
| unsmoothed (h0) | 1.80 | 1.80 | -0.07 | 0.33 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.25 | -0.06 | -0.05 | 0.07 | 0.16 | -0.55 | -0.20 | -0.15 | -0.34 | 0.22 | 0.25 | 0.18 | 0.18 | -0.12 | 0.47 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | 1.80 | -3.15% | 6.44% | 51.1% |
| 2 | -0.44 | 1.32 | -0.86% | 3.22% | 25.5% |
| 5 | -0.09 | 1.14 | -0.16% | 2.09% | 16.6% |
| 10 | -0.03 | 0.86 | -0.06% | 1.40% | 11.1% |
| 20 | 0.01 | 0.72 | 0.02% | 1.09% | 8.7% |
| 40 | -0.25 | 0.25 | -0.51% | 0.77% | 6.1% |
| 60 | -0.27 | 0.16 | -0.57% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | -0.05 | -0.03 | -0.05 | -0.10 | -0.06 | -0.07 | -0.04 | -0.12 | -0.10 | -0.06 | -0.05 | -0.10 | -0.07 | -0.12 | -0.11 | -0.09 | -0.19 | -0.23 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 3.18 | -1.56 | 3.18 | -1.56 | 2.61 | 1.86 |
| 2013 | 0.24 | 2.03 | -3.66 | 2.03 | -3.66 | 0.33 | -0.76 |
| 2014 | 0.33 | 1.92 | -3.37 | 1.92 | -3.37 | 1.09 | 0.02 |
| 2015 | 0.19 | 1.11 | -3.83 | 1.11 | -3.83 | -0.28 | -1.18 |
| 2016 | 0.54 | 2.91 | -1.39 | 2.91 | -1.39 | 2.63 | 1.76 |
| 2017 | 0.62 | 3.31 | -2.55 | 3.31 | -2.55 | -0.05 | -1.06 |
| 2018 | 0.10 | 1.70 | -3.01 | 1.70 | -3.01 | -0.90 | -1.81 |
| 2019 | -0.03 | -0.37 | -4.66 | -0.37 | -4.66 | -0.36 | -1.11 |
| 2020 | 0.58 | 2.71 | 1.00 | 2.71 | 1.00 | 1.20 | 0.80 |
| 2021 | -0.13 | 1.31 | -1.30 | 1.31 | -1.30 | 0.64 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.80

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.86 (return a year 3.59% against 3.54%).
- Against the market: long side 2.00% a year (Sharpe 1.62), short side 1.54% (Sharpe 1.18; positive = its names lagged the market); long share 56%. Raw: long 9.88%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.31% | 1.16 | 0.29 |
| mid | 36% | 1.28% | 1.20 | 0.34 |
| high | 27% | 0.96% | 1.07 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AEIS@2004-01-02 | AEIS | 0.072% | 2.0% | 1948 |
| RVNC@2014-02-06 | RVNC | 0.064% | 1.8% | 1115 |
| ROLL@2005-08-10 | ROLL | 0.051% | 1.4% | 1359 |
| PETQ@2017-07-21 | PETQ | 0.050% | 1.4% | 545 |
| CUB@2004-01-02 | CUB | 0.047% | 1.3% | 1434 |
| ATNX@2017-06-14 | ATNX | 0.047% | 1.3% | 265 |
| VRX@2004-01-02 | BHC | 0.046% | 1.3% | 1489 |
| AVLR@2018-06-15 | AVLR | 0.045% | 1.3% | 597 |
| BMI@2004-01-02 | BMI | 0.044% | 1.3% | 1519 |
| CCMP@2004-01-02 | CCMP | 0.043% | 1.2% | 1963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | CUB@2004-01-02 | CUB | 0.02252 | 16.7% | 0.3770% | 1.1% |  |
| 2020-03-24 | CSTM@2013-05-23 | CSTM | -0.00980 | 35.7% | -0.3502% | -1.0% |  |
| 2020-03-24 | FCX@2004-01-02 | FCX | 0.01045 | 29.7% | 0.3101% | 0.9% |  |
| 2020-04-06 | ELF@2016-09-22 | ELF | 0.01854 | 15.5% | 0.2869% | 0.8% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | -0.00560 | 49.4% | -0.2762% | -0.8% |  |
| 2020-03-24 | ROLL@2005-08-10 | ROLL | 0.01229 | 22.2% | 0.2726% | 0.8% |  |
| 2020-04-01 | AKBA@2014-03-20 | AKBA | -0.02054 | -12.0% | 0.2466% | 0.7% |  |
| 2020-03-24 | HIBB@2004-01-02 | HIBB | 0.00770 | 31.2% | 0.2406% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00176 | 130.4% | 0.2295% | 0.6% |  |
| 2020-04-06 | SSNC@2010-03-31 | SSNC | -0.02044 | 11.1% | -0.2267% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.17 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **61,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
