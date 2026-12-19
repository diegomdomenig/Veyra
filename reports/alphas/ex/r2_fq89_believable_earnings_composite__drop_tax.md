# r2_fq89_believable_earnings_composite__drop_tax

Drop-one (variant b): the composite without tax-backed earnings.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 4.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 4.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.02 |
| residual Sharpe after momentum and reversal | 0.49 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.14 |
| rank IC x 100 | 0.48 | 0.81 |
| IC t-stat | 4.96 | 4.43 |
| P&L t-stat, gross, unsmoothed | 1.09 | 0.04 |
| Sharpe, gross, best-net half-life | 0.39 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.14 |
| best-net half-life | 0 | 60 |
| style R² | 0.44 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.49** | -0.06 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.39 | 0.49 | -0.06 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | -0.45 | 0.01 | 0.06 | -0.29 | -0.17 | 0.06 | -0.15 | 0.17 | 0.26 | 0.11 | 0.53 | 0.20 | -0.21 | 0.44 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.39 | 0.07% | 0.39% | 3.1% |
| 2 | -0.00 | 0.31 | -0.00% | 0.31% | 2.5% |
| 5 | -0.03 | 0.27 | -0.05% | 0.29% | 2.3% |
| 10 | -0.05 | 0.24 | -0.10% | 0.28% | 2.2% |
| 20 | -0.06 | 0.23 | -0.10% | 0.27% | 2.1% |
| 40 | -0.02 | 0.28 | -0.03% | 0.26% | 2.1% |
| 60 | 0.00 | 0.30 | 0.00% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.46 | 0.45 | 0.45 | 0.44 | 0.44 | 0.44 | 0.44 | 0.43 | 0.43 | 0.43 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.07 | -0.56 | -0.07 | -0.56 | -0.07 | -0.56 |
| 2013 | 0.28 | -0.68 | -1.21 | -0.68 | -1.21 | -0.68 | -1.21 |
| 2014 | 0.72 | 0.05 | -0.42 | 0.05 | -0.42 | 0.05 | -0.42 |
| 2015 | 0.64 | 1.46 | 1.05 | 1.46 | 1.05 | 1.46 | 1.05 |
| 2016 | 0.61 | 2.01 | 1.59 | 2.01 | 1.59 | 2.01 | 1.59 |
| 2017 | 0.58 | -0.14 | -0.57 | -0.14 | -0.57 | -0.14 | -0.57 |
| 2018 | 0.71 | 1.26 | 0.86 | 1.26 | 0.86 | 1.26 | 0.86 |
| 2019 | 0.01 | -0.80 | -1.23 | -0.80 | -1.23 | -0.80 | -1.23 |
| 2020 | -0.51 | -1.66 | -1.91 | -1.66 | -1.91 | -1.66 | -1.91 |
| 2021 | 1.44 | 2.67 | 2.42 | 2.67 | 2.42 | 2.67 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: -39% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.91% against 0.71%).
- Against the market: long side 0.39% a year (Sharpe 0.36), short side 0.29% (Sharpe 0.21; positive = its names lagged the market); long share 58%. Raw: long 8.27%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 132% | 0.94% | 1.03 | 0.32 |
| mid | 3% | 0.02% | 0.03 | 0.33 |
| high | -35% | -0.25% | -0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.064% | -8.9% | 2478 |
| UBNT@2011-10-14 | UI | 0.060% | 8.4% | 2307 |
| ALNY@2004-05-28 | ALNY | -0.046% | -6.4% | 2517 |
| MED@2004-01-02 | MED | 0.045% | 6.4% | 2465 |
| MANH@2004-01-02 | MANH | 0.045% | 6.3% | 2480 |
| HEES@2006-01-31 | HEES | 0.044% | 6.2% | 2412 |
| STRP@2013-08-01 |  | 0.044% | 6.1% | 565 |
| ALEX@2004-01-02 | MATX | 0.040% | 5.7% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.037% | 5.2% | 695 |
| ITCI@2014-01-31 | ITCI | -0.037% | -5.2% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00158 | 146.0% | 0.2314% | 3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00131 | 171.6% | -0.2239% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00106 | 151.2% | 0.1602% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1505% | -2.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00204 | 70.5% | 0.1439% | 2.0% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00207 | -69.2% | -0.1432% | -2.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00124 | 110.5% | -0.1374% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1327% | -1.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00144 | -89.9% | 0.1296% | 1.8% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00127 | 101.1% | -0.1285% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.47 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **88,839**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
