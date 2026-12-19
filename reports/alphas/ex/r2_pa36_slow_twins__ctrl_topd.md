# r2_pa36_slow_twins__ctrl_topd

Control: the same gap score against the 5 peers with the highest daily residual correlation.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.86 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.92% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.79 |
| residual Sharpe after momentum and reversal | 0.77 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.80 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.06 | 0.10 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.95 |
| Sharpe, gross, best-net half-life | 0.68 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.77** | 0.00 | 0.71 | 0.94 |
| unsmoothed (h0) | 0.96 | 0.77 | 0.00 | 0.71 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | -0.01 | -0.11 | 0.06 | 0.24 | -0.46 | -0.47 | -0.11 | -0.34 | 0.22 | 0.31 | 0.22 | 0.23 | -0.08 | 0.60 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.86 | 0.96 | -5.11% | 7.48% | 59.3% |
| 2 | -0.62 | 0.95 | -1.75% | 4.19% | 33.3% |
| 5 | -0.20 | 0.93 | -0.57% | 3.01% | 23.9% |
| 10 | 0.03 | 0.87 | 0.08% | 2.25% | 17.9% |
| 20 | 0.07 | 0.68 | 0.21% | 1.68% | 13.3% |
| 40 | -0.02 | 0.43 | -0.05% | 1.26% | 10.0% |
| 60 | -0.09 | 0.28 | -0.34% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | 0.01 | -0.06 | -0.08 | -0.09 | -0.04 | 0.01 | 0.04 | 0.06 | 0.04 | 0.01 | -0.01 | -0.06 | -0.06 | 0.01 | -0.09 | -0.16 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.50 | -3.11 | 2.50 | -3.11 | 2.38 | 1.55 |
| 2013 | 0.28 | 2.39 | -4.18 | 2.39 | -4.18 | 0.11 | -1.02 |
| 2014 | -0.26 | -0.27 | -4.50 | -0.27 | -4.50 | -0.22 | -1.03 |
| 2015 | -0.15 | 0.25 | -4.11 | 0.25 | -4.11 | -0.93 | -1.61 |
| 2016 | -0.47 | -0.50 | -4.79 | -0.50 | -4.79 | 1.66 | 0.80 |
| 2017 | 0.28 | 1.50 | -3.89 | 1.50 | -3.89 | 0.60 | -0.32 |
| 2018 | 0.08 | 1.35 | -3.27 | 1.35 | -3.27 | -0.53 | -1.33 |
| 2019 | -0.46 | -0.56 | -4.95 | -0.56 | -4.95 | 1.71 | 0.94 |
| 2020 | 0.44 | 2.10 | 0.89 | 2.10 | 0.89 | 0.99 | 0.69 |
| 2021 | 0.07 | 1.14 | -1.32 | 1.14 | -1.32 | 1.20 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.58% against 2.62%).
- Against the market: long side 1.35% a year (Sharpe 0.99), short side 1.27% (Sharpe 0.85; positive = its names lagged the market); long share 51%. Raw: long 9.23%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.56% | 0.51 | 0.34 |
| mid | 43% | 1.13% | 1.03 | 0.33 |
| high | 36% | 0.93% | 0.80 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.6% | 2272 |
| CWEI@2004-01-02 |  | -0.040% | -1.5% | 1319 |
| MXWL@2004-01-02 | MXWL | -0.031% | -1.2% | 879 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.2% | 1249 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.1% | 2390 |
| BAS@2005-12-09 | BAS | 0.029% | 1.1% | 1363 |
| TEX@2004-01-02 | TEX | 0.027% | 1.0% | 2517 |
| GIII@2004-01-02 | GIII | 0.025% | 1.0% | 2483 |
| SLCA@2012-02-01 | SLCA | 0.025% | 1.0% | 1400 |
| CHRS@2014-11-06 | CHRS | 0.025% | 1.0% | 1215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00105 | 146.0% | 0.1537% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00137 | 99.8% | 0.1370% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00058 | 230.9% | 0.1332% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00075 | 170.8% | 0.1279% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00071 | 171.6% | 0.1224% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1199% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00083 | 145.0% | 0.1197% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1164% | 0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00062 | 172.2% | 0.1068% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00131 | 81.1% | -0.1061% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.01 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **78,045**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
