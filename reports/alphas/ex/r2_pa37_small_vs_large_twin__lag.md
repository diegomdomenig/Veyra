# r2_pa37_small_vs_large_twin__lag

PA37 with the previous formation's replica (every residual at least 21 sessions out of sample).

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.15 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.93 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.72 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 13.9% |
| cost-model cost a year | 6.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.74% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.79 |
| residual Sharpe after momentum and reversal | 0.15 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.81 |
| rank IC x 100 | -0.14 | -0.15 |
| IC t-stat | -0.96 | -0.99 |
| P&L t-stat, gross, unsmoothed | 1.70 | 1.75 |
| Sharpe, gross, best-net half-life | 0.59 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.15** | -0.01 | 0.70 | 0.80 |
| unsmoothed (h0) | 0.76 | 0.15 | -0.01 | 0.70 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.01 | -0.08 | 0.06 | 0.21 | -0.43 | -0.38 | -0.13 | -0.33 | 0.20 | 0.27 | 0.17 | 0.20 | -0.09 | 0.46 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.93 | 0.76 | -5.66% | 7.65% | 60.8% |
| 2 | -0.87 | 0.68 | -2.52% | 4.24% | 33.7% |
| 5 | -0.50 | 0.65 | -1.43% | 3.05% | 24.2% |
| 10 | -0.22 | 0.67 | -0.62% | 2.30% | 18.2% |
| 20 | -0.06 | 0.59 | -0.19% | 1.75% | 13.9% |
| 40 | -0.14 | 0.35 | -0.45% | 1.35% | 10.7% |
| 60 | -0.15 | 0.26 | -0.53% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.12 | -0.18 | -0.25 | -0.26 | -0.22 | -0.14 | -0.02 | 0.08 | 0.13 | 0.15 | 0.12 | 0.04 | -0.06 | -0.01 | 0.03 | -0.09 | -0.12 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.87 | -1.62 | 2.87 | -1.62 | 1.37 | 0.49 |
| 2013 | -0.17 | 1.08 | -3.76 | 1.08 | -3.76 | -0.39 | -1.44 |
| 2014 | -0.34 | -0.15 | -3.86 | -0.15 | -3.86 | 0.19 | -0.61 |
| 2015 | -0.29 | 0.20 | -3.41 | 0.20 | -3.41 | -0.81 | -1.53 |
| 2016 | -0.90 | -1.98 | -5.87 | -1.98 | -5.87 | 0.93 | 0.09 |
| 2017 | 0.05 | -0.11 | -4.38 | -0.11 | -4.38 | 0.98 | 0.10 |
| 2018 | -0.08 | 1.01 | -2.79 | 1.01 | -2.79 | -0.29 | -1.09 |
| 2019 | -0.59 | -1.05 | -5.03 | -1.05 | -5.03 | 1.65 | 0.89 |
| 2020 | 0.48 | 2.42 | 1.18 | 2.42 | 1.18 | 0.63 | 0.28 |
| 2021 | 0.00 | 1.14 | -1.33 | 1.14 | -1.33 | 1.68 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 97% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.27% against 2.24%).
- Against the market: long side 1.16% a year (Sharpe 0.56), short side 1.08% (Sharpe 0.46; positive = its names lagged the market); long share 52%. Raw: long 9.04%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.11% | 0.54 | 0.66 |
| mid | 50% | 1.12% | 0.79 | 0.33 |
| high | 0% | 0.01% | 0.14 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.079% | -3.5% | 1168 |
| MGNX@2013-10-10 | MGNX | 0.062% | 2.8% | 1397 |
| HOLI@2008-08-01 | HOLI | 0.062% | 2.8% | 2366 |
| MXWL@2004-01-02 | MXWL | -0.058% | -2.6% | 879 |
| BZH@2004-01-02 | BZH | 0.057% | 2.5% | 2098 |
| CHRS@2014-11-06 | CHRS | 0.055% | 2.4% | 1446 |
| ESPR@2013-06-26 | ESPR | -0.053% | -2.4% | 1106 |
| KOP@2006-02-01 | KOP | 0.048% | 2.2% | 2485 |
| HYH@2014-11-03 | AVNS | 0.046% | 2.0% | 1511 |
| GTHX@2017-05-17 | GTHX | -0.045% | -2.0% | 837 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00576 | 57.4% | 0.3310% | 1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00278 | 109.7% | 0.3050% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2889% | 1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00263 | 95.1% | -0.2502% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00139 | 171.6% | 0.2391% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00159 | 145.0% | 0.2305% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00169 | 130.4% | 0.2202% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00128 | 170.8% | 0.2183% | 1.0% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00259 | 82.0% | 0.2123% | 0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00252 | 81.1% | -0.2044% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.10 | nan |

## Trials

Trials in this window, every evaluation counted: **80,488**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
