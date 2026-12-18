# r2_fc6_sue_streak__cons

Consistency: share of the last 8 quarters with SD4(revenue_q) > 0 and SD4(op_income_q) > 0 (public by the 10-Q, at least 6), minus 0.5; held 60 sessions from the 10-Q (FC6 e).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.07 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.40 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -329% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 5.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | 0.0067 / 5.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.18 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | 0.13 | -0.05 |
| residual Sharpe after momentum and reversal | 0.07 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.33 |
| rank IC x 100 | 0.60 | 0.78 |
| IC t-stat | 5.67 | 5.75 |
| P&L t-stat, gross, unsmoothed | 0.39 | -0.14 |
| Sharpe, gross, best-net half-life | 0.24 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.04 |
| best-net half-life | 40 | 60 |
| style R² | 0.34 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.27 | **0.07** | 0.13 | 0.05 | 0.12 |
| unsmoothed (h0) | 0.13 | -0.10 | 0.15 | 0.05 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | -0.07 | 0.08 | 0.01 | -0.06 | 0.23 | -0.06 | 0.44 | 0.03 | -0.20 | -0.18 | 0.11 | -0.16 | 0.29 | 0.34 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.13 | -0.93% | 0.92% | 7.3% |
| 2 | -0.25 | 0.22 | -0.45% | 0.60% | 4.7% |
| 5 | -0.13 | 0.27 | -0.23% | 0.47% | 3.7% |
| 10 | -0.11 | 0.20 | -0.20% | 0.30% | 2.4% |
| 20 | -0.08 | 0.22 | -0.14% | 0.27% | 2.1% |
| 40 | -0.07 | 0.24 | -0.12% | 0.26% | 2.1% |
| 60 | -0.08 | 0.23 | -0.13% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.61 | 0.60 | 0.61 | 0.61 | 0.59 | 0.61 | 0.60 | 0.60 | 0.59 | 0.60 | 0.60 | 0.57 | 0.57 | 0.55 | 0.56 | 0.56 | 0.55 | 0.55 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | -0.64 | -1.08 | -0.64 | -1.32 | -0.94 | -1.26 |
| 2013 | 0.16 | -0.65 | -1.26 | -1.24 | -2.21 | -0.89 | -1.31 |
| 2014 | 0.07 | -0.23 | -0.77 | -0.90 | -1.74 | -0.35 | -0.70 |
| 2015 | 1.36 | 3.00 | 2.52 | 2.89 | 2.12 | 3.45 | 3.09 |
| 2016 | -0.09 | -0.88 | -1.29 | -1.05 | -1.71 | -1.04 | -1.35 |
| 2017 | 1.04 | 1.17 | 0.79 | 0.73 | 0.09 | 1.00 | 0.72 |
| 2018 | 0.55 | 0.41 | 0.01 | 0.34 | -0.31 | 0.40 | 0.12 |
| 2019 | 0.61 | 0.64 | 0.16 | 0.16 | -0.64 | 0.91 | 0.56 |
| 2020 | 0.34 | -0.98 | -1.31 | -0.84 | -1.32 | -0.74 | -1.03 |
| 2021 | 1.37 | 1.08 | 0.78 | 1.41 | 0.92 | 0.79 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.27

- Top 1% of name-days: -329% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.69% against 0.48%).
- Against the market: long side 1.12% a year (Sharpe 0.72), short side -0.65% (Sharpe -0.52; positive = its names lagged the market); long share 238%. Raw: long 8.98%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.33% | 0.34 | 0.30 |
| mid | 88% | 0.42% | 0.44 | 0.34 |
| high | -57% | -0.27% | -0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.119% | -24.9% | 2235 |
| TWLO@2016-06-23 | TWLO | -0.057% | -11.8% | 1008 |
| CREE@2004-01-02 | WOLF | -0.048% | -10.0% | 2373 |
| EPAM@2012-02-08 | EPAM | 0.048% | 9.9% | 2052 |
| QDEL@2004-01-02 | QDEL | 0.046% | 9.5% | 2247 |
| BOOT@2014-10-30 | BOOT | 0.045% | 9.3% | 1420 |
| SEDG@2015-03-26 | SEDG | 0.043% | 9.0% | 1337 |
| STMP@2004-01-02 |  | 0.043% | 9.0% | 2184 |
| IDXX@2004-01-02 | IDXX | 0.042% | 8.8% | 2461 |
| IMMU@2004-01-02 |  | -0.042% | -8.8% | 909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00377 | 103.9% | -0.3921% | -8.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00140 | 168.1% | -0.2351% | -4.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2083% | -4.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00114 | 151.2% | -0.1727% | -3.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00180 | -85.4% | 0.1535% | 3.2% | yes |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00217 | 68.6% | -0.1488% | -3.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00132 | 112.2% | -0.1484% | -3.1% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.00306 | -47.8% | -0.1462% | -3.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1423% | -3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00122 | 114.4% | 0.1400% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -714% of the gross P&L (12% of the absolute contributions); top 10 names: -63%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.45% against 0.24%).
- Against the market: long side 1.00% a year (Sharpe 0.63), short side -0.78% (Sharpe -0.60; positive = its names lagged the market); long share 440%. Raw: long 8.87%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 0.29% | 0.30 | 0.30 |
| mid | 186% | 0.45% | 0.45 | 0.34 |
| high | -209% | -0.50% | -0.48 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.112% | -46.7% | 2087 |
| CREE@2004-01-02 | WOLF | -0.059% | -24.5% | 2207 |
| QDEL@2004-01-02 | QDEL | 0.056% | 23.3% | 2092 |
| TWLO@2016-06-23 | TWLO | -0.052% | -21.8% | 953 |
| FLGT@2016-09-29 | FLGT | 0.051% | 21.3% | 403 |
| BOOT@2014-10-30 | BOOT | 0.050% | 20.9% | 1328 |
| STMP@2004-01-02 |  | 0.046% | 19.2% | 2029 |
| NBIX@2004-01-02 | NBIX | -0.044% | -18.5% | 2170 |
| IMMU@2004-01-02 |  | -0.044% | -18.4% | 861 |
| LPSN@2004-01-02 | LPSN | -0.042% | -17.5% | 2037 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00414 | 103.9% | -0.4302% | -17.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00139 | 168.1% | -0.2339% | -9.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00168 | 134.8% | -0.2266% | -9.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00185 | 114.4% | 0.2118% | 8.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00120 | 151.2% | -0.1813% | -7.6% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00368 | 47.5% | -0.1751% | -7.3% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.00529 | -32.0% | 0.1695% | 7.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00337 | 47.2% | -0.1590% | -6.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00139 | 112.2% | -0.1560% | -6.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00104 | 146.0% | 0.1516% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.61 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **29,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
