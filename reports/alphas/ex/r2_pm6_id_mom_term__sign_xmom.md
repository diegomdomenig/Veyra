# r2_pm6_id_mom_term__sign_xmom

Up/down-day balance (__sign) with the total-return 12-1 T-stat regressed out.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -111% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.63 |
| IC t-stat (Newey-West, 10 lags) | 8.34 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 8.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.58 | 0.18 |
| residual Sharpe after momentum and reversal | 0.70 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.50 |
| rank IC x 100 | 0.56 | 0.64 |
| IC t-stat | 8.34 | 6.98 |
| P&L t-stat, gross, unsmoothed | 1.76 | 0.52 |
| Sharpe, gross, best-net half-life | 0.73 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.70** | 0.15 | -0.03 | 0.17 |
| unsmoothed (h0) | 0.58 | 0.47 | 0.17 | -0.01 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | -0.20 | 0.10 | -0.02 | -0.25 | 0.36 | 0.09 | 0.33 | 0.14 | -0.20 | -0.22 | 0.03 | -0.12 | 0.12 | 0.35 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.58 | -0.39% | 1.11% | 8.8% |
| 2 | 0.13 | 0.60 | 0.21% | 0.54% | 4.3% |
| 5 | 0.26 | 0.65 | 0.42% | 0.41% | 3.2% |
| 10 | 0.33 | 0.69 | 0.54% | 0.34% | 2.7% |
| 20 | 0.38 | 0.72 | 0.62% | 0.31% | 2.4% |
| 40 | 0.40 | 0.73 | 0.66% | 0.28% | 2.3% |
| 60 | 0.41 | 0.73 | 0.68% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.56 | 0.56 | 0.57 | 0.57 | 0.57 | 0.59 | 0.59 | 0.59 | 0.60 | 0.60 | 0.59 | 0.60 | 0.60 | 0.60 | 0.60 | 0.61 | 0.61 | 0.62 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 2.24 | 1.86 | 1.64 | 0.74 | 2.24 | 1.86 |
| 2013 | 0.34 | 0.92 | 0.52 | 0.48 | -0.72 | 0.92 | 0.52 |
| 2014 | 0.51 | 1.26 | 0.80 | 1.14 | -0.14 | 1.26 | 0.80 |
| 2015 | 0.74 | 1.20 | 0.84 | 1.57 | 0.75 | 1.20 | 0.84 |
| 2016 | 0.36 | 0.28 | -0.10 | 0.92 | -0.15 | 0.28 | -0.10 |
| 2017 | 0.53 | 0.85 | 0.46 | 1.03 | 0.05 | 0.85 | 0.46 |
| 2018 | 1.02 | 2.98 | 2.65 | 2.21 | 1.35 | 2.98 | 2.65 |
| 2019 | 0.38 | -1.23 | -1.52 | -0.48 | -1.24 | -1.23 | -1.52 |
| 2020 | 0.63 | 0.83 | 0.56 | -0.17 | -0.74 | 0.83 | 0.56 |
| 2021 | 0.47 | -0.38 | -0.61 | -0.78 | -1.41 | -0.38 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: -111% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.43% against 1.21%).
- Against the market: long side 0.44% a year (Sharpe 0.50), short side 0.77% (Sharpe 0.72; positive = its names lagged the market); long share 36%. Raw: long 8.30%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.71% | 0.82 | 0.34 |
| mid | 31% | 0.37% | 0.39 | 0.34 |
| high | 10% | 0.12% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.054% | -4.5% | 985 |
| CLVS@2011-11-16 | CLVS | 0.040% | 3.3% | 1913 |
| AMC@2013-12-18 | AMC | -0.034% | -2.8% | 1491 |
| UNFI@2004-01-02 | UNFI | 0.032% | 2.7% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.032% | 2.6% | 2517 |
| W@2014-10-02 | W | 0.031% | 2.6% | 1574 |
| AXSM@2015-11-19 | AXSM | -0.031% | -2.5% | 695 |
| AVII@2004-01-02 | SRPT | -0.030% | -2.5% | 2328 |
| MCP@2010-07-29 | MCP | 0.030% | 2.5% | 524 |
| USNA@2004-01-02 | USNA | 0.029% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00135 | 199.7% | -0.2696% | -2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00217 | 87.3% | -0.1891% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1888% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00197 | 95.2% | -0.1873% | -1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00152 | 109.7% | -0.1672% | -1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00105 | 140.1% | -0.1475% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00101 | 146.0% | -0.1473% | -1.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00172 | 85.8% | -0.1473% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00051 | 281.1% | -0.1421% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00082 | 170.8% | -0.1396% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -162% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.13% against 0.96%).
- Against the market: long side 0.26% a year (Sharpe 0.31), short side 0.68% (Sharpe 0.67; positive = its names lagged the market); long share 28%. Raw: long 8.13%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.60% | 0.70 | 0.34 |
| mid | 47% | 0.46% | 0.51 | 0.34 |
| high | -10% | -0.09% | -0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -4.2% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.040% | -4.1% | 985 |
| CLVS@2011-11-16 | CLVS | 0.036% | 3.8% | 1913 |
| AMC@2013-12-18 | AMC | -0.036% | -3.7% | 1491 |
| CTRN@2005-05-18 | CTRN | 0.033% | 3.4% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.030% | 3.1% | 989 |
| UNFI@2004-01-02 | UNFI | 0.028% | 2.9% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.028% | -2.9% | 944 |
| NVDA@2004-01-02 | NVDA | -0.028% | -2.9% | 2517 |
| USNA@2004-01-02 | USNA | 0.027% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00122 | 199.7% | -0.2431% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00124 | 146.0% | -0.1807% | -1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00188 | 95.2% | -0.1790% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1750% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00111 | 140.1% | -0.1556% | -1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00175 | 87.3% | -0.1531% | -1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00136 | 109.7% | -0.1497% | -1.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00149 | 85.8% | -0.1277% | -1.3% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00196 | -62.9% | 0.1235% | 1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00131 | 91.1% | -0.1196% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.70 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **5,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
