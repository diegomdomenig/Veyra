# r2_pm6_id_mom_term__skip42

T-stat of the industry-relative intraday return over t-252..t-43.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.65 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.95% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.08 |
| residual Sharpe after momentum and reversal | 0.46 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.23 |
| rank IC x 100 | 0.67 | 0.81 |
| IC t-stat | 4.65 | 3.83 |
| P&L t-stat, gross, unsmoothed | 1.66 | 0.25 |
| Sharpe, gross, best-net half-life | 0.56 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.46** | 0.61 | 0.00 | 0.76 |
| unsmoothed (h0) | 0.50 | 0.37 | 0.68 | 0.01 | 0.85 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.06 | 0.03 | -0.04 | -0.10 | 0.83 | -0.00 | 0.42 | 0.13 | -0.34 | -0.36 | -0.20 | -0.27 | 0.24 | 0.77 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.50 | 0.16% | 1.26% | 10.0% |
| 2 | 0.22 | 0.48 | 0.75% | 0.60% | 4.8% |
| 5 | 0.28 | 0.48 | 0.92% | 0.45% | 3.5% |
| 10 | 0.30 | 0.49 | 0.99% | 0.37% | 3.0% |
| 20 | 0.32 | 0.50 | 1.04% | 0.33% | 2.6% |
| 40 | 0.35 | 0.52 | 1.13% | 0.30% | 2.4% |
| 60 | 0.39 | 0.56 | 1.24% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.66 | 0.66 | 0.66 | 0.66 | 0.67 | 0.67 | 0.68 | 0.67 | 0.68 | 0.68 | 0.67 | 0.66 | 0.68 | 0.66 | 0.68 | 0.68 | 0.68 | 0.68 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.78 | 1.50 | 1.27 | 1.27 | 0.70 | 1.50 | 1.27 |
| 2013 | 0.59 | 1.52 | 1.26 | 1.30 | 0.57 | 1.52 | 1.26 |
| 2014 | 0.39 | 0.75 | 0.46 | 0.34 | -0.46 | 0.75 | 0.46 |
| 2015 | 1.63 | 1.55 | 1.40 | 1.57 | 1.18 | 1.55 | 1.40 |
| 2016 | 0.06 | -0.57 | -0.74 | -0.49 | -1.07 | -0.57 | -0.74 |
| 2017 | 0.61 | 1.15 | 0.93 | 1.21 | 0.62 | 1.15 | 0.93 |
| 2018 | 1.39 | 1.17 | 0.99 | 1.71 | 1.25 | 1.17 | 0.99 |
| 2019 | 0.14 | -0.53 | -0.67 | -0.62 | -1.04 | -0.53 | -0.67 |
| 2020 | 0.55 | 0.26 | 0.12 | -0.21 | -0.49 | 0.26 | 0.12 |
| 2021 | 0.61 | 0.25 | 0.10 | 0.20 | -0.26 | 0.25 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -49% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.81% against 1.78%).
- Against the market: long side 0.82% a year (Sharpe 0.46), short side 0.95% (Sharpe 0.60; positive = its names lagged the market); long share 46%. Raw: long 8.69%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.81% | 0.72 | 0.33 |
| mid | 49% | 0.87% | 0.60 | 0.34 |
| high | 6% | 0.10% | 0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.053% | -2.9% | 525 |
| AMC@2013-12-18 | AMC | -0.046% | -2.6% | 1491 |
| TGH@2007-10-10 | TGH | 0.037% | 2.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.036% | -2.0% | 985 |
| CVNA@2017-04-28 | CVNA | 0.036% | 2.0% | 903 |
| EHTH@2006-10-13 | EHTH | 0.035% | 2.0% | 1824 |
| ENPH@2012-03-30 | ENPH | 0.035% | 2.0% | 989 |
| WLT@2004-01-02 | WLT | 0.033% | 1.9% | 670 |
| ZONA@2004-01-02 | RPRX | 0.033% | 1.9% | 674 |
| TDW@2004-01-02 | TDW | 0.031% | 1.8% | 1465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00196 | 145.0% | 0.2843% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00117 | 230.9% | -0.2701% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00226 | 95.2% | -0.2151% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1999% | -1.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00209 | 85.8% | -0.1798% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1795% | -1.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00202 | 76.3% | 0.1542% | 0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00206 | 74.3% | -0.1529% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00053 | 281.1% | 0.1493% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00078 | 170.8% | -0.1326% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -59% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.67% against 1.67%).
- Against the market: long side 0.73% a year (Sharpe 0.41), short side 0.92% (Sharpe 0.54; positive = its names lagged the market); long share 44%. Raw: long 8.60%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.71% | 0.61 | 0.33 |
| mid | 54% | 0.90% | 0.63 | 0.34 |
| high | 3% | 0.06% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.039% | -2.3% | 525 |
| TGH@2007-10-10 | TGH | 0.033% | 2.0% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.031% | 1.8% | 989 |
| CAND@2004-01-02 | ICON | 0.030% | 1.8% | 1469 |
| SCST@2004-01-02 | SAIA | 0.029% | 1.7% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.028% | 1.7% | 756 |
| PCYC@2004-01-02 |  | 0.028% | 1.7% | 857 |
| CONN@2004-01-02 | CONN | 0.027% | 1.6% | 1970 |
| TGTX@2013-05-30 | TGTX | 0.026% | 1.5% | 1579 |
| CDLX@2018-02-09 | CDLX | 0.026% | 1.5% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00139 | 171.6% | -0.2384% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00132 | 145.0% | 0.1915% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00117 | 146.0% | -0.1710% | -1.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00208 | 69.2% | 0.1438% | 0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00191 | 74.3% | -0.1418% | -0.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00177 | 76.3% | 0.1354% | 0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00147 | 85.8% | -0.1265% | -0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00118 | 97.6% | -0.1155% | -0.7% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00147 | -73.5% | -0.1084% | -0.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00129 | 83.0% | -0.1069% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.68 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **5,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
