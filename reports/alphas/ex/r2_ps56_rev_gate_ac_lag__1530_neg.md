# r2_ps56_rev_gate_ac_lag__1530_neg

__1530, the fade side only (rho_1 < 0).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 13% / 10% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 4.65 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 45% |
| event IC (scored names only), mean / t-stat | 0.0076 / 4.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.96 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -1.99 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 17.8% |
| cost-model cost a year | 6.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.39% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.62 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.11 | 0.60 |
| residual Sharpe after momentum and reversal | 0.92 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.66 |
| rank IC x 100 | 0.48 | 0.50 |
| IC t-stat | 4.65 | 3.71 |
| P&L t-stat, gross, unsmoothed | 3.09 | 1.92 |
| Sharpe, gross, best-net half-life | 0.39 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **0.92** | 0.02 | 0.15 | 0.07 |
| unsmoothed (h0) | 1.11 | 0.92 | 0.02 | 0.15 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.31 | 0.01 | -0.09 | 0.06 | 0.17 | -0.59 | -0.45 | -0.22 | -0.32 | 0.26 | 0.33 | 0.20 | 0.21 | -0.13 | 0.66 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.96 | 1.11 | -12.70% | 14.81% | 117.6% |
| 2 | -2.71 | 1.04 | -7.68% | 10.37% | 82.3% |
| 5 | -1.61 | 0.91 | -4.73% | 7.14% | 56.7% |
| 10 | -1.01 | 0.85 | -2.94% | 5.17% | 41.1% |
| 20 | -0.65 | 0.71 | -1.89% | 3.70% | 29.4% |
| 40 | -0.47 | 0.51 | -1.40% | 2.67% | 21.2% |
| 60 | -0.45 | 0.39 | -1.33% | 2.24% | 17.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.00 | -0.08 | 0.01 | -0.18 | -0.15 | 0.06 | -0.05 | -0.00 | -0.15 | -0.04 | 0.03 | 0.06 | 0.06 | -0.01 | -0.07 | -0.00 | 0.05 | -0.02 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.74 | -11.32 | 0.74 | -11.32 | 3.04 | 1.77 |
| 2013 | 0.55 | 1.93 | -9.79 | 1.93 | -9.79 | 1.08 | -0.38 |
| 2014 | 0.44 | 1.02 | -7.91 | 1.02 | -7.91 | 0.14 | -1.10 |
| 2015 | 0.65 | 1.74 | -6.97 | 1.74 | -6.97 | -1.23 | -2.05 |
| 2016 | 0.98 | 2.51 | -4.47 | 2.51 | -4.47 | 1.53 | 0.43 |
| 2017 | 0.63 | 1.40 | -8.83 | 1.40 | -8.83 | -0.18 | -1.37 |
| 2018 | 0.21 | 1.52 | -7.75 | 1.52 | -7.75 | 0.09 | -0.88 |
| 2019 | 0.22 | 0.78 | -8.57 | 0.78 | -8.57 | 0.90 | -0.08 |
| 2020 | 0.58 | 0.37 | -3.28 | 0.37 | -3.28 | 0.64 | 0.20 |
| 2021 | 0.37 | 1.01 | -4.60 | 1.01 | -4.60 | -0.68 | -1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 5% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 2.37% against 2.36%).
- Against the market: long side 1.03% a year (Sharpe 0.89), short side 1.33% (Sharpe 1.12; positive = its names lagged the market); long share 44%. Raw: long 8.92%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.88% | 1.81 | 0.34 |
| mid | 23% | 0.54% | 0.54 | 0.33 |
| high | -3% | -0.07% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.043% | 1.8% | 1951 |
| PAAS@2004-01-02 | PAAS | 0.036% | 1.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.035% | -1.5% | 1491 |
| HA@2004-01-02 | HA | 0.031% | 1.3% | 2370 |
| AVII@2004-01-02 | SRPT | 0.030% | 1.3% | 2327 |
| CHUY@2012-07-24 | CHUY | 0.029% | 1.2% | 2083 |
| PLXS@2004-01-02 | PLXS | 0.029% | 1.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.2% | 1742 |
| ESPR@2013-06-26 | ESPR | 0.028% | 1.2% | 1762 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 1.2% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00089 | 295.4% | 0.2615% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00126 | 171.6% | -0.2162% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1955% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 130.4% | 0.1425% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00130 | 108.0% | 0.1399% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00071 | 193.5% | -0.1365% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00088 | 151.2% | -0.1335% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00138 | 95.2% | -0.1310% | -0.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00127 | 92.4% | -0.1170% | -0.5% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00210 | 53.7% | 0.1127% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.38 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **66,495**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
