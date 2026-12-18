# r2_pm6_id_mom_term__xmom

Main with the total-return 12-1 T-stat regressed out each day.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.74 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.82 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.98 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | -0.25 |
| residual Sharpe after momentum and reversal | 0.74 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.11 |
| rank IC x 100 | 0.24 | 0.21 |
| IC t-stat | 2.98 | 1.71 |
| P&L t-stat, gross, unsmoothed | 1.45 | -0.70 |
| Sharpe, gross, best-net half-life | 0.79 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.74** | 0.15 | -0.02 | 0.18 |
| unsmoothed (h0) | 0.51 | 0.43 | 0.17 | -0.03 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | -0.20 | 0.04 | -0.02 | -0.29 | 0.39 | 0.07 | 0.14 | 0.16 | -0.14 | -0.17 | 0.03 | -0.08 | -0.01 | 0.33 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.51 | -0.36% | 0.98% | 7.8% |
| 2 | 0.08 | 0.52 | 0.14% | 0.51% | 4.0% |
| 5 | 0.20 | 0.57 | 0.34% | 0.39% | 3.1% |
| 10 | 0.29 | 0.63 | 0.49% | 0.34% | 2.7% |
| 20 | 0.36 | 0.69 | 0.61% | 0.30% | 2.4% |
| 40 | 0.43 | 0.75 | 0.71% | 0.28% | 2.2% |
| 60 | 0.47 | 0.79 | 0.77% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.25 | 0.25 | 0.26 | 0.26 | 0.28 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.30 | 0.31 | 0.32 | 0.32 | 0.33 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.09 | 1.76 | 1.27 | 0.54 | 2.09 | 1.76 |
| 2013 | 0.12 | 2.08 | 1.68 | 1.33 | 0.33 | 2.08 | 1.68 |
| 2014 | 0.06 | 1.01 | 0.60 | 0.92 | -0.12 | 1.01 | 0.60 |
| 2015 | 0.46 | 1.00 | 0.68 | 1.38 | 0.66 | 1.00 | 0.68 |
| 2016 | 0.20 | 1.81 | 1.45 | 1.86 | 1.08 | 1.81 | 1.45 |
| 2017 | 0.02 | 0.73 | 0.38 | 1.21 | 0.36 | 0.73 | 0.38 |
| 2018 | 1.18 | 2.83 | 2.51 | 2.92 | 2.18 | 2.83 | 2.51 |
| 2019 | 0.34 | -0.70 | -0.98 | 0.14 | -0.56 | -0.70 | -0.98 |
| 2020 | -0.11 | -0.41 | -0.70 | -1.75 | -2.25 | -0.41 | -0.70 |
| 2021 | -0.16 | -0.72 | -0.99 | -1.55 | -2.25 | -0.72 | -0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: -19% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.32% against 1.30%).
- Against the market: long side 0.44% a year (Sharpe 0.48), short side 0.85% (Sharpe 0.86; positive = its names lagged the market); long share 34%. Raw: long 8.30%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.96% | 1.09 | 0.34 |
| mid | 36% | 0.46% | 0.53 | 0.33 |
| high | -10% | -0.12% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.056% | -4.3% | 525 |
| NVAX@2004-01-02 | NVAX | -0.047% | -3.6% | 985 |
| TGH@2007-10-10 | TGH | 0.045% | 3.4% | 2517 |
| W@2014-10-02 | W | 0.035% | 2.7% | 1574 |
| MU@2004-01-02 | MU | -0.034% | -2.7% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.034% | 2.6% | 903 |
| AVII@2004-01-02 | SRPT | -0.032% | -2.4% | 2328 |
| CGNX@2004-01-02 | CGNX | 0.031% | 2.4% | 2517 |
| NVR@2004-01-02 | NVR | 0.030% | 2.3% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.030% | 2.3% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00153 | 171.6% | -0.2631% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2330% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00155 | 146.0% | -0.2265% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00209 | 95.2% | -0.1991% | -1.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00191 | 91.1% | -0.1740% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00086 | 199.7% | -0.1713% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1696% | 1.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00155 | 103.9% | -0.1613% | -1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00215 | 74.3% | -0.1602% | -1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00172 | -81.2% | 0.1394% | 1.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -48% of the gross P&L (13% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.88% against 0.88%).
- Against the market: long side 0.37% a year (Sharpe 0.40), short side 0.48% (Sharpe 0.48; positive = its names lagged the market); long share 44%. Raw: long 8.24%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.77% | 0.87 | 0.34 |
| mid | 54% | 0.47% | 0.54 | 0.33 |
| high | -41% | -0.36% | -0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.047% | -5.4% | 985 |
| MRNA@2018-12-07 | MRNA | -0.044% | -5.0% | 525 |
| TDSC@2004-01-02 | DDD | -0.039% | -4.5% | 2434 |
| TGH@2007-10-10 | TGH | 0.035% | 4.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.034% | -3.8% | 2517 |
| MGG@2004-01-02 | MGM | -0.033% | -3.8% | 2517 |
| AVII@2004-01-02 | SRPT | -0.031% | -3.5% | 2328 |
| W@2014-10-02 | W | 0.031% | 3.5% | 1574 |
| APA@2004-01-02 | APA | -0.031% | -3.5% | 2496 |
| NCLH@2013-01-18 | NCLH | -0.030% | -3.4% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00163 | 171.6% | -0.2805% | -3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00187 | 146.0% | -0.2736% | -3.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00200 | 91.1% | -0.1817% | -2.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00084 | 199.7% | -0.1685% | -1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00164 | 95.2% | -0.1563% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00117 | 130.0% | 0.1519% | 1.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00192 | 74.3% | -0.1424% | -1.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00121 | 103.9% | -0.1261% | -1.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00149 | -81.2% | 0.1212% | 1.4% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00124 | -92.8% | 0.1152% | 1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.29 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **4,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
