# r2_ps11_voltime_rev__mean_exj

__mean with PS6's jump days' moves left out (as __exj).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 17.0% |
| cost-model cost a year | 5.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 1.08% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.77 |
| residual Sharpe after momentum and reversal | 0.90 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.77 |
| rank IC x 100 | 0.02 | 0.11 |
| IC t-stat | 0.17 | 0.56 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.08 |
| Sharpe, gross, best-net half-life | 0.72 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.56 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.90** | 0.00 | 0.84 | 0.91 |
| unsmoothed (h0) | 0.98 | 0.90 | 0.00 | 0.84 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.08 | -0.14 | 0.07 | 0.25 | -0.27 | -0.60 | -0.09 | -0.26 | 0.14 | 0.25 | 0.15 | 0.06 | -0.04 | 0.56 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.98 | -3.80% | 6.80% | 54.0% |
| 2 | -0.38 | 0.84 | -1.30% | 3.90% | 31.0% |
| 5 | -0.11 | 0.77 | -0.37% | 2.82% | 22.4% |
| 10 | 0.05 | 0.72 | 0.20% | 2.14% | 17.0% |
| 20 | 0.03 | 0.53 | 0.12% | 1.59% | 12.6% |
| 40 | -0.09 | 0.27 | -0.36% | 1.20% | 9.5% |
| 60 | -0.18 | 0.13 | -0.73% | 1.03% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.00 | -0.06 | -0.16 | -0.09 | -0.06 | -0.09 | -0.07 | -0.04 | 0.09 | 0.10 | 0.02 | -0.07 | -0.14 | -0.06 | -0.03 | -0.04 | -0.07 | -0.12 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 2.10 | -2.46 | 2.10 | -2.46 | 1.29 | 0.15 |
| 2013 | 0.27 | 2.95 | -2.34 | 2.95 | -2.34 | 0.68 | -0.73 |
| 2014 | -0.27 | -0.17 | -3.60 | -0.17 | -3.60 | -0.59 | -1.47 |
| 2015 | -0.17 | 0.79 | -2.20 | 0.79 | -2.20 | -0.43 | -1.18 |
| 2016 | -0.31 | -0.21 | -3.37 | -0.21 | -3.37 | 1.31 | 0.37 |
| 2017 | 0.35 | 1.22 | -2.65 | 1.22 | -2.65 | 1.65 | 0.47 |
| 2018 | 0.20 | 1.08 | -2.47 | 1.08 | -2.47 | -0.00 | -1.03 |
| 2019 | -0.55 | -0.25 | -3.34 | -0.25 | -3.34 | 2.07 | 1.12 |
| 2020 | 0.72 | 2.32 | 1.38 | 2.32 | 1.38 | 1.00 | 0.70 |
| 2021 | -0.02 | 0.60 | -1.14 | 0.60 | -1.14 | 1.21 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.17% against 3.25%).
- Against the market: long side 1.75% a year (Sharpe 0.96), short side 1.51% (Sharpe 0.95; positive = its names lagged the market); long share 54%. Raw: long 9.60%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.72% | 0.56 | 0.34 |
| mid | 41% | 1.35% | 1.01 | 0.34 |
| high | 36% | 1.18% | 0.90 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.0% | 2285 |
| CVI@2007-10-23 | CVI | -0.031% | -1.0% | 2517 |
| BWS@2004-01-02 | CAL | 0.029% | 0.9% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.029% | 0.9% | 1742 |
| CENX@2004-01-02 | CENX | 0.028% | 0.9% | 2078 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.8% | 2390 |
| BZH@2004-01-02 | BZH | 0.027% | 0.8% | 2307 |
| GCO@2004-01-02 | GCO | 0.027% | 0.8% | 2517 |
| VRX@2004-01-02 | BHC | 0.026% | 0.8% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.025% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1788% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00074 | 229.0% | -0.1700% | -0.5% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00060 | 281.1% | -0.1686% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1435% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1195% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1168% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00058 | 199.7% | -0.1158% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1151% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00079 | 140.1% | 0.1114% | 0.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1080% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.05 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **4,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
