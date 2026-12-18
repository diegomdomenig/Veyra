# r2_ps11_voltime_rev__drop

PS11 main with the boundary day left out.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.95 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 14.9% |
| cost-model cost a year | 4.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.77% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.69 |
| residual Sharpe after momentum and reversal | 0.33 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.71 |
| rank IC x 100 | 0.00 | 0.12 |
| IC t-stat | 0.03 | 0.64 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.96 |
| Sharpe, gross, best-net half-life | 0.53 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.33** | -0.00 | 0.79 | 0.86 |
| unsmoothed (h0) | 0.85 | 0.33 | -0.00 | 0.79 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.04 | -0.13 | 0.07 | 0.26 | -0.46 | -0.51 | -0.16 | -0.32 | 0.23 | 0.32 | 0.21 | 0.22 | -0.10 | 0.62 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.85 | -6.18% | 8.63% | 68.5% |
| 2 | -0.63 | 0.84 | -2.18% | 4.85% | 38.5% |
| 5 | -0.26 | 0.77 | -0.93% | 3.43% | 27.2% |
| 10 | -0.06 | 0.71 | -0.21% | 2.56% | 20.3% |
| 20 | -0.04 | 0.53 | -0.14% | 1.88% | 14.9% |
| 40 | -0.12 | 0.29 | -0.49% | 1.39% | 11.1% |
| 60 | -0.20 | 0.15 | -0.82% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.01 | -0.04 | -0.15 | -0.15 | -0.08 | -0.15 | -0.12 | -0.07 | 0.04 | 0.14 | 0.05 | -0.06 | -0.14 | -0.08 | -0.02 | -0.06 | -0.05 | -0.09 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.72 | -3.15 | 2.72 | -3.15 | 1.76 | 0.88 |
| 2013 | 0.27 | 2.43 | -4.48 | 2.43 | -4.48 | 0.09 | -1.02 |
| 2014 | -0.32 | -0.57 | -5.32 | -0.57 | -5.32 | -0.63 | -1.35 |
| 2015 | -0.08 | 0.69 | -3.22 | 0.69 | -3.22 | -1.03 | -1.59 |
| 2016 | -0.50 | -0.53 | -4.60 | -0.53 | -4.60 | 1.22 | 0.43 |
| 2017 | 0.10 | 0.54 | -4.61 | 0.54 | -4.61 | 0.84 | -0.07 |
| 2018 | 0.19 | 1.05 | -3.69 | 1.05 | -3.69 | -0.04 | -0.82 |
| 2019 | -0.60 | -0.77 | -5.00 | -0.77 | -5.00 | 2.09 | 1.32 |
| 2020 | 0.81 | 2.37 | 1.15 | 2.37 | 1.15 | 0.83 | 0.56 |
| 2021 | -0.10 | 0.34 | -1.88 | 0.34 | -1.88 | 0.87 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.65% against 2.69%).
- Against the market: long side 1.40% a year (Sharpe 0.80), short side 1.30% (Sharpe 0.85; positive = its names lagged the market); long share 52%. Raw: long 9.28%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.50% | 0.41 | 0.34 |
| mid | 42% | 1.13% | 0.86 | 0.34 |
| high | 39% | 1.06% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -2.5% | 2285 |
| VRX@2004-01-02 | BHC | 0.035% | 1.3% | 2517 |
| GCO@2004-01-02 | GCO | 0.035% | 1.3% | 2517 |
| CWEI@2004-01-02 |  | -0.032% | -1.2% | 1337 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.1% | 1702 |
| SLCA@2012-02-01 | SLCA | 0.029% | 1.1% | 1740 |
| CVI@2007-10-23 | CVI | -0.027% | -1.0% | 2517 |
| HYH@2014-11-03 | AVNS | 0.027% | 1.0% | 1552 |
| CAKE@2004-01-02 | CAKE | 0.026% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.9% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1678% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1498% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00052 | 281.1% | -0.1448% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00107 | 134.8% | -0.1447% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00115 | 109.7% | 0.1266% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00085 | 145.0% | 0.1238% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1137% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00114 | 92.7% | -0.1057% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00101 | 103.9% | -0.1051% | -0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00119 | -87.3% | -0.1036% | -0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | 0.06 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **8,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
