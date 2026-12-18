# r2_fc3_fund_breadth__xesue_vs

__xesue sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 10% / 5% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.06 |
| IC t-stat (Newey-West, 10 lags) | 5.96 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 5.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.59 |
| residual Sharpe after momentum and reversal | 0.51 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.62 |
| rank IC x 100 | 0.57 | 0.60 |
| IC t-stat | 5.96 | 5.81 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.78 |
| Sharpe, gross, best-net half-life | 0.55 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.51** | 0.23 | 0.02 | 0.47 |
| unsmoothed (h0) | 0.67 | 0.51 | 0.23 | 0.02 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.13 | 0.04 | -0.02 | 0.01 | 0.60 | -0.08 | 0.35 | 0.13 | -0.33 | -0.30 | -0.22 | -0.20 | 0.47 | 0.53 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.67 | 0.00% | 0.74% | 5.9% |
| 2 | 0.04 | 0.57 | 0.06% | 0.56% | 4.5% |
| 5 | 0.04 | 0.54 | 0.07% | 0.51% | 4.0% |
| 10 | 0.06 | 0.52 | 0.09% | 0.47% | 3.7% |
| 20 | 0.08 | 0.50 | 0.12% | 0.43% | 3.4% |
| 40 | 0.13 | 0.52 | 0.22% | 0.39% | 3.1% |
| 60 | 0.18 | 0.55 | 0.30% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.54 | 0.51 | 0.51 | 0.51 | 0.49 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 | 0.47 | 0.46 | 0.45 | 0.44 | 0.45 | 0.44 | 0.43 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 1.74 | 0.93 | 1.74 | 0.93 | 1.07 | 0.59 |
| 2013 | 0.26 | 0.92 | -0.16 | 0.92 | -0.16 | 0.70 | 0.13 |
| 2014 | 0.58 | 1.35 | 0.28 | 1.35 | 0.28 | 0.98 | 0.35 |
| 2015 | 0.85 | 1.42 | 0.68 | 1.42 | 0.68 | 1.57 | 1.15 |
| 2016 | 0.08 | -1.81 | -2.45 | -1.81 | -2.45 | -1.66 | -2.00 |
| 2017 | 1.42 | 2.96 | 2.22 | 2.96 | 2.22 | 2.68 | 2.32 |
| 2018 | 0.66 | 1.35 | 0.56 | 1.35 | 0.56 | 1.28 | 0.85 |
| 2019 | 0.09 | 0.13 | -0.58 | 0.13 | -0.58 | -1.05 | -1.46 |
| 2020 | 0.33 | -0.49 | -0.90 | -0.49 | -0.90 | -0.50 | -0.75 |
| 2021 | 0.70 | 1.53 | 0.91 | 1.53 | 0.91 | 1.98 | 1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -65% of the gross P&L (10% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.04% against 1.00%).
- Against the market: long side 0.74% a year (Sharpe 0.44), short side 0.25% (Sharpe 0.19; positive = its names lagged the market); long share 75%. Raw: long 8.61%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.21% | 0.31 | 0.29 |
| mid | 48% | 0.48% | 0.66 | 0.32 |
| high | 31% | 0.30% | 0.39 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FIZ@2004-01-02 | FIZZ | 0.031% | 3.2% | 1471 |
| REGN@2004-01-02 | REGN | -0.026% | -2.6% | 2517 |
| CSC@2004-01-02 |  | -0.025% | -2.5% | 1340 |
| BECN@2004-09-23 | BECN | 0.025% | 2.5% | 2517 |
| SEE@2004-01-02 | SEE | 0.024% | 2.4% | 2517 |
| NOC@2004-01-02 | NOC | -0.024% | -2.4% | 2517 |
| VRSN@2004-01-02 | VRSN | 0.024% | 2.4% | 2517 |
| GME@2004-01-02 | GME | -0.023% | -2.3% | 2285 |
| DXCM@2005-04-14 | DXCM | 0.023% | 2.3% | 2517 |
| HUBS@2014-10-09 | HUBS | 0.023% | 2.3% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00046 | 230.9% | 0.1073% | 1.1% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00246 | 42.1% | -0.1034% | -1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00162 | 62.9% | 0.1018% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00083 | 112.4% | -0.0936% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00053 | 172.2% | 0.0905% | 0.9% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00147 | -57.8% | 0.0847% | 0.9% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00172 | -48.9% | 0.0841% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00087 | 95.1% | -0.0824% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00068 | 120.1% | 0.0816% | 0.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00175 | -44.4% | 0.0778% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.57 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **21,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
