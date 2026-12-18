# r2_pm6_id_mom_term__xon

Main with the industry-relative overnight 12-1 T-stat regressed out each day.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0079 / 4.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.07 |
| residual Sharpe after momentum and reversal | 0.27 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.19 |
| rank IC x 100 | 0.79 | 0.91 |
| IC t-stat | 4.48 | 3.73 |
| P&L t-stat, gross, unsmoothed | 1.25 | 0.24 |
| Sharpe, gross, best-net half-life | 0.46 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.27** | 0.83 | 0.01 | 0.87 |
| unsmoothed (h0) | 0.37 | 0.07 | 0.91 | -0.01 | 0.95 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.12 | 0.02 | -0.04 | -0.06 | 0.89 | -0.01 | 0.44 | 0.15 | -0.36 | -0.38 | -0.24 | -0.29 | 0.29 | 0.86 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.37 | 0.06% | 1.28% | 10.1% |
| 2 | 0.17 | 0.38 | 0.74% | 0.61% | 4.9% |
| 5 | 0.22 | 0.39 | 0.94% | 0.45% | 3.6% |
| 10 | 0.24 | 0.40 | 1.02% | 0.38% | 3.0% |
| 20 | 0.26 | 0.40 | 1.07% | 0.33% | 2.6% |
| 40 | 0.29 | 0.42 | 1.16% | 0.31% | 2.4% |
| 60 | 0.32 | 0.46 | 1.28% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.78 | 0.79 | 0.79 | 0.79 | 0.80 | 0.80 | 0.81 | 0.79 | 0.79 | 0.79 | 0.78 | 0.77 | 0.76 | 0.76 | 0.77 | 0.78 | 0.78 | 0.78 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 0.86 | 0.68 | 0.62 | 0.14 | 0.86 | 0.68 |
| 2013 | 0.66 | 1.10 | 0.89 | 0.89 | 0.31 | 1.10 | 0.89 |
| 2014 | 0.63 | 0.46 | 0.23 | 0.86 | 0.26 | 0.46 | 0.23 |
| 2015 | 1.94 | 1.66 | 1.54 | 1.71 | 1.38 | 1.66 | 1.54 |
| 2016 | -0.02 | -0.88 | -1.03 | -0.73 | -1.22 | -0.88 | -1.03 |
| 2017 | 0.82 | 1.04 | 0.86 | 1.01 | 0.54 | 1.04 | 0.86 |
| 2018 | 1.42 | 0.99 | 0.84 | 1.31 | 0.91 | 0.99 | 0.84 |
| 2019 | 0.20 | -0.51 | -0.63 | -0.51 | -0.87 | -0.51 | -0.63 |
| 2020 | 0.74 | 0.24 | 0.14 | -0.36 | -0.56 | 0.24 | 0.14 |
| 2021 | 0.84 | 0.47 | 0.35 | 0.33 | -0.04 | 0.47 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: -71% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.88% against 1.83%).
- Against the market: long side 1.01% a year (Sharpe 0.45), short side 0.81% (Sharpe 0.41; positive = its names lagged the market); long share 56%. Raw: long 8.88%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.50% | 0.39 | 0.33 |
| mid | 59% | 1.07% | 0.62 | 0.34 |
| high | 14% | 0.26% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.052% | -2.8% | 1491 |
| ENPH@2012-03-30 | ENPH | 0.046% | 2.5% | 989 |
| PCYC@2004-01-02 |  | 0.036% | 2.0% | 857 |
| MRNA@2018-12-07 | MRNA | -0.036% | -2.0% | 525 |
| WLT@2004-01-02 | WLT | 0.035% | 1.9% | 670 |
| CVNA@2017-04-28 | CVNA | 0.035% | 1.9% | 903 |
| EHTH@2006-10-13 | EHTH | 0.035% | 1.9% | 1824 |
| CELH@2017-05-24 | CELH | 0.034% | 1.8% | 293 |
| IMMU@2004-01-02 |  | 0.033% | 1.8% | 926 |
| FLGT@2016-09-29 | FLGT | 0.032% | 1.7% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00122 | 230.9% | -0.2814% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00186 | 145.0% | 0.2693% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00181 | 140.1% | 0.2534% | 1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00236 | 95.2% | -0.2249% | -1.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00207 | 85.8% | -0.1779% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00101 | 146.0% | -0.1475% | -0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00145 | 97.6% | -0.1415% | -0.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00197 | 69.2% | 0.1362% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1321% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00077 | 170.8% | -0.1308% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -82% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.58% against 1.59%).
- Against the market: long side 0.94% a year (Sharpe 0.41), short side 0.64% (Sharpe 0.30; positive = its names lagged the market); long share 59%. Raw: long 8.80%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.31% | 0.24 | 0.33 |
| mid | 68% | 1.08% | 0.63 | 0.34 |
| high | 12% | 0.19% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.043% | 2.7% | 989 |
| LL@2007-11-09 | LL | 0.037% | 2.3% | 2075 |
| PCYC@2004-01-02 |  | 0.036% | 2.3% | 857 |
| SCST@2004-01-02 | SAIA | 0.036% | 2.2% | 2517 |
| ARIA@2004-01-02 |  | 0.034% | 2.1% | 1257 |
| MAXR@2017-10-10 | MAXR | 0.033% | 2.1% | 756 |
| AEGR@2010-10-22 | AEGR | 0.030% | 1.9% | 817 |
| CVNA@2017-04-28 | CVNA | 0.029% | 1.9% | 903 |
| NVDA@2004-01-02 | NVDA | 0.029% | 1.9% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.029% | -1.8% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00145 | 145.0% | 0.2096% | 1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00143 | 140.1% | 0.2003% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1895% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1726% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00140 | 97.6% | -0.1368% | -0.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00186 | 69.2% | 0.1288% | 0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00147 | 83.0% | -0.1216% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00141 | 85.8% | -0.1213% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00066 | 168.1% | -0.1117% | -0.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00148 | 74.3% | -0.1100% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.84 | 0.98 |

## Trials

Trials in this window, every evaluation counted: **5,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
