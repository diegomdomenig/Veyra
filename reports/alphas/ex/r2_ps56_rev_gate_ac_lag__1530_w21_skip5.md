# r2_ps56_rev_gate_ac_lag__1530_w21_skip5

__1530_w21 with rho_1 from pairs ending 5 sessions earlier.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.09** |
| Sharpe, gross, unsmoothed | 2.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.99 / 1.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.19 / 2.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 2.96 |
| IC t-stat (Newey-West, 10 lags) | 8.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 8.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.73 |
| Sharpe, net, traded one session later | -1.69 |
| Sharpe, net of the cost model ($100M) | -4.17 |
| annual return, net of 5 bps | -2.28% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.09 | 1.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.09 | 1.80 |
| residual Sharpe after momentum and reversal | 1.99 | 1.75 |
| Sharpe, gross, returns clipped at ±30% | 2.19 | 1.87 |
| rank IC x 100 | 0.50 | 0.54 |
| IC t-stat | 8.09 | 7.82 |
| P&L t-stat, gross, unsmoothed | 5.60 | 5.32 |
| Sharpe, gross, best-net half-life | 0.17 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.44 | -1.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.09 | **1.99** | 0.00 | 0.05 | 0.02 |
| unsmoothed (h0) | 2.09 | 1.99 | 0.00 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.09 | 0.05 | -0.02 | 0.00 | 0.07 | -0.25 | -0.17 | -0.07 | -0.17 | 0.06 | 0.13 | 0.04 | 0.05 | -0.04 | 0.13 | -1.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.73 | 2.09 | -13.87% | 16.09% | 127.7% |
| 2 | -6.35 | 1.46 | -8.48% | 10.18% | 80.8% |
| 5 | -4.35 | 0.91 | -5.96% | 6.96% | 55.2% |
| 10 | -3.16 | 0.64 | -4.41% | 5.05% | 40.1% |
| 20 | -2.31 | 0.41 | -3.32% | 3.66% | 29.1% |
| 40 | -1.68 | 0.28 | -2.53% | 2.70% | 21.4% |
| 60 | -1.44 | 0.17 | -2.28% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.03 | -0.07 | -0.05 | -0.04 | -0.09 | -0.01 | -0.00 | -0.06 | -0.04 | 0.03 | 0.03 | -0.05 | -0.06 | 0.03 | -0.07 | -0.03 | 0.04 | -0.00 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.04 | -17.33 | 0.04 | -17.33 | 1.64 | -0.23 |
| 2013 | 0.60 | 2.78 | -16.24 | 2.78 | -16.24 | 1.23 | -1.35 |
| 2014 | 0.26 | -0.09 | -16.46 | -0.09 | -16.46 | -1.78 | -3.66 |
| 2015 | 0.58 | 3.00 | -11.73 | 3.00 | -11.73 | 0.48 | -1.11 |
| 2016 | 0.68 | 3.64 | -10.13 | 3.64 | -10.13 | 1.22 | -0.74 |
| 2017 | 0.51 | 0.74 | -16.14 | 0.74 | -16.14 | 0.00 | -1.92 |
| 2018 | 0.29 | 1.24 | -14.32 | 1.24 | -14.32 | 0.83 | -1.13 |
| 2019 | 0.74 | 3.70 | -11.30 | 3.70 | -11.30 | -0.10 | -1.52 |
| 2020 | 0.79 | 3.44 | -5.73 | 3.44 | -5.73 | 0.50 | -0.73 |
| 2021 | 0.42 | 1.65 | -9.41 | 1.65 | -9.41 | -1.18 | -2.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.09

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 2.19 (return a year 2.51% against 2.47%).
- Against the market: long side 1.04% a year (Sharpe 1.50), short side 1.42% (Sharpe 2.09; positive = its names lagged the market); long share 42%. Raw: long 8.93%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.52% | 2.06 | 0.33 |
| mid | 28% | 0.70% | 0.99 | 0.34 |
| high | 10% | 0.25% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YEXT@2017-04-13 | YEXT | 0.031% | 1.3% | 882 |
| FANG@2012-10-12 | FANG | 0.029% | 1.2% | 2078 |
| DVAX@2004-02-19 | DVAX | 0.029% | 1.2% | 1029 |
| NCLH@2013-01-18 | NCLH | 0.027% | 1.1% | 2014 |
| OPHT@2013-09-25 | OPHT | 0.027% | 1.1% | 544 |
| CPE@2004-01-02 | CPE | -0.026% | -1.1% | 1426 |
| ADS@2004-01-02 | ADS | 0.026% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.0% | 2517 |
| OCN@2004-01-02 | OCN | 0.025% | 1.0% | 1125 |
| NVAX@2004-01-02 | NVAX | -0.025% | -1.0% | 984 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1881% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00115 | 134.8% | 0.1544% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00146 | 95.2% | 0.1392% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00083 | 146.0% | 0.1217% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00080 | 151.2% | -0.1214% | -0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00092 | 130.0% | -0.1201% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00093 | 124.5% | -0.1154% | -0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00118 | 92.7% | 0.1091% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00064 | 168.1% | -0.1079% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 130.4% | -0.1033% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.45 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **68,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
