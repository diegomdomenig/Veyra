# r2_ps56_rev_gate_ac_lag__1530_rho2

Doubt test at 15:30: the mismatched lag, z at 15:30 times clip(rho_2)/0.3.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 3.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.20 |
| Sharpe, net, traded one session later | -1.53 |
| Sharpe, net of the cost model ($100M) | -4.58 |
| annual return, net of 5 bps | -2.33% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.72 |
| residual Sharpe after momentum and reversal | 0.87 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.77 |
| rank IC x 100 | 0.19 | 0.21 |
| IC t-stat | 3.83 | 3.56 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.48 |
| Sharpe, gross, best-net half-life | 0.15 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.60 | -1.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.87** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.85 | 0.87 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.03 | -0.03 | 0.01 | 0.01 | 0.10 | -0.16 | -0.08 | 0.04 | -0.09 | 0.04 | 0.05 | 0.02 | 0.04 | 0.04 | 0.06 | -1.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.20 | 0.85 | -14.98% | 15.78% | 125.2% |
| 2 | -6.91 | 0.78 | -9.44% | 10.26% | 81.4% |
| 5 | -4.90 | 0.59 | -6.51% | 7.05% | 55.9% |
| 10 | -3.59 | 0.53 | -4.69% | 5.13% | 40.7% |
| 20 | -2.58 | 0.43 | -3.39% | 3.70% | 29.4% |
| 40 | -1.92 | 0.24 | -2.63% | 2.71% | 21.5% |
| 60 | -1.60 | 0.15 | -2.33% | 2.29% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.03 | 0.02 | 0.05 | -0.02 | -0.11 | -0.02 | 0.00 | -0.04 | 0.02 | -0.02 | 0.04 | -0.03 | 0.01 | 0.03 | -0.02 | 0.05 | 0.01 | 0.06 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.24 | -17.11 | 1.24 | -17.11 | 1.97 | 0.23 |
| 2013 | 0.01 | -1.13 | -20.08 | -1.13 | -20.08 | 0.66 | -1.67 |
| 2014 | 0.39 | 1.48 | -16.48 | 1.48 | -16.48 | 0.27 | -1.75 |
| 2015 | 0.14 | 0.89 | -15.44 | 0.89 | -15.44 | -0.85 | -2.79 |
| 2016 | 0.33 | 0.94 | -12.82 | 0.94 | -12.82 | -0.04 | -2.29 |
| 2017 | 0.19 | -0.09 | -17.30 | -0.09 | -17.30 | -1.02 | -3.14 |
| 2018 | -0.02 | 0.58 | -17.77 | 0.58 | -17.77 | 0.18 | -1.89 |
| 2019 | 0.44 | 2.07 | -14.40 | 2.07 | -14.40 | 0.68 | -0.96 |
| 2020 | 0.14 | 1.09 | -5.60 | 1.09 | -5.60 | -0.86 | -2.24 |
| 2021 | 0.23 | 1.37 | -9.61 | 1.37 | -9.61 | 0.46 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 29% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.02% against 1.05%).
- Against the market: long side 0.24% a year (Sharpe 0.34), short side 0.81% (Sharpe 1.14; positive = its names lagged the market); long share 23%. Raw: long 8.12%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.63% | 0.93 | 0.33 |
| mid | -3% | -0.03% | -0.04 | 0.34 |
| high | 42% | 0.44% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | 0.029% | 2.8% | 1488 |
| PTLA@2013-05-22 |  | -0.027% | -2.5% | 1425 |
| BAS@2005-12-09 | BAS | -0.026% | -2.5% | 1383 |
| Z@2011-07-20 | Z | -0.026% | -2.4% | 2391 |
| NLNK@2011-11-11 | NLNK | 0.025% | 2.4% | 1049 |
| CONN@2004-01-02 | CONN | -0.025% | -2.3% | 1970 |
| ZAGG@2009-11-10 | ZAGG | 0.024% | 2.3% | 1087 |
| RRGB@2004-01-02 | RRGB | 0.024% | 2.3% | 2517 |
| CWEI@2004-01-02 |  | 0.024% | 2.3% | 1336 |
| BLUE@2013-06-19 | BLUE | 0.023% | 2.2% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00087 | 168.1% | -0.1463% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00078 | 146.0% | -0.1137% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1122% | -1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00108 | 99.8% | 0.1075% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00087 | 121.7% | 0.1063% | 1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00160 | 65.2% | 0.1045% | 1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00149 | 67.9% | -0.1014% | -1.0% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00141 | 69.1% | 0.0976% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00102 | 95.2% | 0.0970% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00077 | 119.6% | -0.0924% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.13 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **66,579**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
