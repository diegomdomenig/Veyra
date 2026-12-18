# r2_ow38_cost_basis_overhang__xpx_rank

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, rank transform.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.02 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.12 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.39 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 4.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.75 |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 1.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.86 | 0.42 |
| residual Sharpe after momentum and reversal | 1.02 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.65 |
| rank IC x 100 | 0.44 | 0.59 |
| IC t-stat | 4.39 | 4.46 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.19 |
| Sharpe, gross, best-net half-life | 1.06 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.75 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.06 | **1.02** | 0.09 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.86 | 0.65 | 0.09 | 0.10 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.00 | 0.11 | -0.04 | -0.12 | 0.23 | 0.02 | 0.66 | 0.04 | -0.34 | -0.32 | -0.13 | -0.27 | 0.23 | 0.55 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.86 | 0.09% | 1.23% | 9.8% |
| 2 | 0.42 | 0.89 | 0.75% | 0.60% | 4.8% |
| 5 | 0.51 | 0.90 | 0.91% | 0.44% | 3.5% |
| 10 | 0.60 | 0.95 | 1.06% | 0.37% | 2.9% |
| 20 | 0.69 | 1.01 | 1.19% | 0.32% | 2.5% |
| 40 | 0.73 | 1.05 | 1.26% | 0.29% | 2.3% |
| 60 | 0.75 | 1.06 | 1.29% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.45 | 0.46 | 0.46 | 0.45 | 0.45 | 0.45 | 0.44 | 0.45 | 0.45 | 0.46 | 0.45 | 0.46 | 0.48 | 0.47 | 0.49 | 0.48 | 0.50 | 0.53 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.38 | -0.01 | -0.45 | -1.52 | 0.38 | -0.01 |
| 2013 | 0.17 | 0.07 | -0.36 | 0.34 | -0.78 | 0.07 | -0.36 |
| 2014 | 0.48 | 1.86 | 1.46 | 1.99 | 0.79 | 1.86 | 1.46 |
| 2015 | 0.27 | 2.52 | 2.09 | 1.24 | 0.09 | 2.52 | 2.09 |
| 2016 | -0.15 | -0.07 | -0.37 | -0.28 | -1.04 | -0.07 | -0.37 |
| 2017 | 0.64 | 1.91 | 1.58 | 2.09 | 1.08 | 1.91 | 1.58 |
| 2018 | 0.32 | 0.42 | 0.10 | 0.19 | -0.69 | 0.42 | 0.10 |
| 2019 | 0.79 | 1.12 | 0.75 | 0.29 | -0.67 | 1.12 | 0.75 |
| 2020 | 0.99 | 2.36 | 2.07 | 3.21 | 2.53 | 2.36 | 2.07 |
| 2021 | 0.76 | 0.63 | 0.43 | 0.03 | -0.49 | 0.63 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.06

- Top 1% of name-days: -17% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.88% against 1.82%).
- Against the market: long side 0.64% a year (Sharpe 0.63), short side 1.17% (Sharpe 1.03; positive = its names lagged the market); long share 35%. Raw: long 8.51%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.22% | 0.25 | 0.34 |
| mid | 57% | 1.03% | 1.11 | 0.34 |
| high | 31% | 0.57% | 0.61 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.045% | 2.5% | 1340 |
| ICPT@2012-10-11 | ICPT | 0.040% | 2.2% | 2014 |
| TGTX@2013-05-30 | TGTX | -0.040% | -2.2% | 1579 |
| SM@2004-01-02 | SM | 0.039% | 2.1% | 2307 |
| CPE@2004-01-02 | CPE | 0.037% | 2.0% | 1426 |
| NFLX@2004-01-02 | NFLX | 0.037% | 2.0% | 2517 |
| STRP@2013-08-01 |  | 0.036% | 2.0% | 565 |
| TUSK@2016-10-14 | TUSK | -0.035% | -1.9% | 294 |
| SDRL@2010-04-15 | SDRL | -0.033% | -1.8% | 1151 |
| ITMN@2004-01-02 |  | -0.032% | -1.8% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00185 | 199.7% | 0.3697% | 2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00127 | 281.1% | 0.3580% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00124 | 170.8% | -0.2124% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2067% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00131 | 151.2% | 0.1986% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1796% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00143 | 121.7% | 0.1736% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00139 | 114.4% | 0.1588% | 0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00227 | 68.6% | -0.1556% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00124 | 112.2% | 0.1389% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: -5% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.58% against 1.57%).
- Against the market: long side 0.80% a year (Sharpe 0.61), short side 0.77% (Sharpe 0.61; positive = its names lagged the market); long share 51%. Raw: long 8.69%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.30% | 0.31 | 0.35 |
| mid | 61% | 0.95% | 0.94 | 0.34 |
| high | 20% | 0.31% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.064% | 4.1% | 2011 |
| SAGE@2014-07-18 | SAGE | 0.046% | 2.9% | 1622 |
| CWEI@2004-01-02 |  | 0.045% | 2.8% | 1337 |
| PBYI@2012-10-19 | PBYI | 0.039% | 2.5% | 1951 |
| AXSM@2015-11-19 | AXSM | -0.035% | -2.2% | 695 |
| MAXR@2017-10-10 | MAXR | -0.034% | -2.2% | 748 |
| ONCE@2015-01-30 |  | -0.034% | -2.1% | 974 |
| ENDP@2004-01-02 | ENDP | 0.034% | 2.1% | 1948 |
| STRP@2013-08-01 |  | 0.033% | 2.1% | 565 |
| CPE@2004-01-02 | CPE | 0.032% | 2.0% | 1426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00104 | 281.1% | 0.2913% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00142 | 199.7% | 0.2836% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00167 | 146.0% | 0.2438% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00160 | 151.2% | 0.2423% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2352% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00101 | 170.8% | -0.1728% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00131 | 121.7% | 0.1597% | 1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00225 | 68.6% | -0.1546% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1317% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00115 | 112.2% | 0.1290% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.39 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **35,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
