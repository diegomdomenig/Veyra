# r2_pm6_id_mom_term__raw

T-stat of the raw intraday return, 12-1 (is industry-relative better?).

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 4.45 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 4.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 1.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.07 |
| residual Sharpe after momentum and reversal | 0.56 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.21 |
| rank IC x 100 | 0.72 | 0.87 |
| IC t-stat | 4.45 | 3.89 |
| P&L t-stat, gross, unsmoothed | 1.56 | 0.21 |
| Sharpe, gross, best-net half-life | 0.57 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.82 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.56** | 0.69 | -0.00 | 0.82 |
| unsmoothed (h0) | 0.48 | 0.43 | 0.76 | -0.02 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.10 | 0.03 | -0.04 | -0.09 | 0.86 | 0.00 | 0.44 | 0.15 | -0.36 | -0.38 | -0.24 | -0.29 | 0.26 | 0.82 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.48 | 0.27% | 1.21% | 9.6% |
| 2 | 0.26 | 0.49 | 0.93% | 0.59% | 4.7% |
| 5 | 0.31 | 0.50 | 1.11% | 0.44% | 3.5% |
| 10 | 0.33 | 0.51 | 1.19% | 0.37% | 2.9% |
| 20 | 0.35 | 0.51 | 1.23% | 0.32% | 2.6% |
| 40 | 0.38 | 0.54 | 1.33% | 0.30% | 2.4% |
| 60 | 0.42 | 0.57 | 1.44% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.71 | 0.72 | 0.72 | 0.72 | 0.73 | 0.73 | 0.74 | 0.72 | 0.72 | 0.72 | 0.71 | 0.70 | 0.70 | 0.70 | 0.71 | 0.71 | 0.72 | 0.72 | 0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 1.33 | 1.12 | 0.86 | 0.33 | 1.33 | 1.12 |
| 2013 | 0.60 | 1.37 | 1.12 | 1.09 | 0.43 | 1.37 | 1.12 |
| 2014 | 0.53 | 0.84 | 0.56 | 1.23 | 0.53 | 0.84 | 0.56 |
| 2015 | 1.73 | 1.62 | 1.47 | 1.71 | 1.34 | 1.62 | 1.47 |
| 2016 | 0.01 | -0.48 | -0.66 | -0.26 | -0.81 | -0.48 | -0.66 |
| 2017 | 0.63 | 1.41 | 1.20 | 1.22 | 0.70 | 1.41 | 1.20 |
| 2018 | 1.41 | 1.19 | 1.02 | 1.50 | 1.08 | 1.19 | 1.02 |
| 2019 | 0.25 | -0.49 | -0.62 | -0.45 | -0.82 | -0.49 | -0.62 |
| 2020 | 0.71 | 0.21 | 0.10 | -0.37 | -0.60 | 0.21 | 0.10 |
| 2021 | 0.69 | 0.33 | 0.19 | 0.06 | -0.36 | 0.33 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -40% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.96% against 1.98%).
- Against the market: long side 0.86% a year (Sharpe 0.42), short side 1.10% (Sharpe 0.65; positive = its names lagged the market); long share 44%. Raw: long 8.73%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.81% | 0.71 | 0.34 |
| mid | 52% | 1.02% | 0.67 | 0.34 |
| high | 8% | 0.15% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.049% | -2.5% | 525 |
| AMC@2013-12-18 | AMC | -0.047% | -2.4% | 1491 |
| ENPH@2012-03-30 | ENPH | 0.043% | 2.2% | 989 |
| TGH@2007-10-10 | TGH | 0.042% | 2.1% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.041% | 2.1% | 903 |
| IMMU@2004-01-02 |  | 0.040% | 2.0% | 926 |
| NVAX@2004-01-02 | NVAX | -0.039% | -2.0% | 985 |
| ARWR@2004-09-03 | ARWR | 0.037% | 1.9% | 1429 |
| PCYC@2004-01-02 |  | 0.036% | 1.8% | 857 |
| NTN@2004-01-02 | BTX | -0.034% | -1.7% | 127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00221 | 145.0% | 0.3205% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 230.9% | -0.2511% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00138 | 171.6% | -0.2370% | -1.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00253 | 85.8% | -0.2169% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00227 | 95.2% | -0.2163% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00137 | 140.1% | 0.1922% | 1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00227 | 74.3% | -0.1687% | -0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00145 | 101.1% | 0.1462% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00051 | 281.1% | 0.1435% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00200 | 69.2% | 0.1383% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -58% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.69% against 1.73%).
- Against the market: long side 0.85% a year (Sharpe 0.41), short side 0.87% (Sharpe 0.49; positive = its names lagged the market); long share 49%. Raw: long 8.72%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.65% | 0.55 | 0.33 |
| mid | 58% | 1.01% | 0.68 | 0.34 |
| high | 4% | 0.08% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.041% | 2.4% | 989 |
| PCYC@2004-01-02 |  | 0.038% | 2.2% | 857 |
| MRNA@2018-12-07 | MRNA | -0.036% | -2.1% | 525 |
| CVNA@2017-04-28 | CVNA | 0.036% | 2.1% | 903 |
| TGH@2007-10-10 | TGH | 0.036% | 2.0% | 2517 |
| TREE@2008-08-21 | TREE | 0.033% | 1.9% | 1742 |
| AMC@2013-12-18 | AMC | -0.030% | -1.8% | 1491 |
| CONN@2004-01-02 | CONN | 0.030% | 1.7% | 1970 |
| SAM@2004-01-02 | SAM | 0.030% | 1.7% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.029% | 1.7% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00182 | 171.6% | -0.3119% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00163 | 145.0% | 0.2367% | 1.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00185 | 85.8% | -0.1591% | -0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00206 | 74.3% | -0.1532% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00156 | 97.6% | -0.1528% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00098 | 140.1% | 0.1379% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00047 | 281.1% | 0.1330% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00076 | 168.1% | -0.1285% | -0.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00152 | 84.2% | -0.1277% | -0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00184 | 69.2% | 0.1270% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.73 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **4,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
