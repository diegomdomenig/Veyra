# r2_fq53_multiple_residual_quality__sector_plag21

Doubt test on __sector: sector fits with the price input lagged 21 more sessions.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.00 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 12% / -499% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.11 |
| residual Sharpe after momentum and reversal | 0.46 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | 0.06 |
| rank IC x 100 | -0.22 | -0.39 |
| IC t-stat | -1.49 | -2.17 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.33 |
| Sharpe, gross, best-net half-life | 0.03 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.46** | -0.39 | -0.06 | 0.44 |
| unsmoothed (h0) | 0.03 | 0.46 | -0.39 | -0.06 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.36 | -0.03 | 0.07 | -0.08 | -0.62 | 0.05 | -0.52 | 0.03 | 0.39 | 0.43 | 0.48 | 0.46 | -0.33 | 0.68 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.03 | -0.75% | 0.59% | 4.7% |
| 2 | -0.24 | -0.01 | -0.65% | 0.38% | 3.0% |
| 5 | -0.23 | -0.01 | -0.62% | 0.33% | 2.6% |
| 10 | -0.21 | -0.01 | -0.57% | 0.30% | 2.4% |
| 20 | -0.20 | -0.00 | -0.54% | 0.28% | 2.2% |
| 40 | -0.18 | 0.01 | -0.48% | 0.27% | 2.2% |
| 60 | -0.16 | 0.03 | -0.43% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.22 | -0.24 | -0.25 | -0.25 | -0.25 | -0.25 | -0.25 | -0.25 | -0.24 | -0.25 | -0.25 | -0.26 | -0.26 | -0.27 | -0.27 | -0.27 | -0.26 | -0.27 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.48 | -0.00 | 0.48 | -0.00 | 0.26 | -0.04 |
| 2013 | 0.36 | 0.51 | -0.01 | 0.51 | -0.01 | 0.40 | 0.09 |
| 2014 | 0.42 | 1.43 | 0.98 | 1.43 | 0.98 | 1.49 | 1.23 |
| 2015 | -0.56 | -0.60 | -0.93 | -0.60 | -0.93 | -0.51 | -0.73 |
| 2016 | 0.58 | 1.98 | 1.63 | 1.98 | 1.63 | 2.27 | 2.06 |
| 2017 | -0.26 | -0.63 | -1.03 | -0.63 | -1.03 | -1.00 | -1.25 |
| 2018 | -0.58 | -1.05 | -1.38 | -1.05 | -1.38 | -0.89 | -1.10 |
| 2019 | -0.79 | -0.23 | -0.50 | -0.23 | -0.50 | -0.34 | -0.51 |
| 2020 | -1.42 | -1.95 | -2.20 | -1.95 | -2.20 | -1.85 | -2.00 |
| 2021 | 0.17 | 1.46 | 1.25 | 1.46 | 1.25 | 1.45 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: -57% of the gross P&L (12% of the absolute contributions); top 10 names: -499%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against 0.09%).
- Against the market: long side 0.53% a year (Sharpe 0.40), short side -0.44% (Sharpe -0.21; positive = its names lagged the market); long share 604%. Raw: long 8.40%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 425% | 0.37% | 0.39 | 0.32 |
| mid | -355% | -0.31% | -0.22 | 0.34 |
| high | 29% | 0.03% | 0.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.075% | -86.5% | 565 |
| TSLA@2010-06-29 | TSLA | -0.059% | -68.0% | 2478 |
| TWP@2004-01-02 | TREX | -0.059% | -67.3% | 2471 |
| MPWR@2004-11-19 | MPWR | -0.056% | -63.7% | 2468 |
| ENPH@2012-03-30 | ENPH | -0.049% | -56.5% | 989 |
| RUN@2015-08-05 | RUN | -0.048% | -55.3% | 1300 |
| Z@2011-07-20 | Z | 0.046% | 52.9% | 2391 |
| RGEN@2004-01-02 | RGEN | -0.045% | -52.1% | 1911 |
| DXCM@2005-04-14 | DXCM | -0.045% | -51.8% | 2479 |
| ACAD@2004-05-27 | ACAD | -0.044% | -50.6% | 2244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00181 | 168.1% | -0.3037% | -34.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00163 | 151.2% | -0.2463% | -28.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 230.9% | 0.2223% | 25.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00147 | 114.4% | -0.1681% | -19.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00216 | 76.3% | -0.1653% | -19.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00122 | 134.8% | 0.1641% | 18.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00161 | 101.1% | -0.1630% | -18.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00179 | 89.7% | -0.1608% | -18.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00139 | 112.2% | -0.1564% | -18.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1512% | 17.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.28 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **68,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
