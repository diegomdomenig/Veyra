# r2_fc82_early_reporter_nowcast__ctrl_rx_rev1_style

Control: rx_fund_rev1_style (style-kNN peers, 1-day peer-spread reversal) delayed one session.

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.14** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.01 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.20 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 15% / -0% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -2.82 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 30.0% |
| cost-model cost a year | 12.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 1.37% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.99 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.72 | 0.54 |
| residual Sharpe after momentum and reversal | 1.01 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 1.04 |
| rank IC x 100 | -0.01 | -0.06 |
| IC t-stat | -0.16 | -0.60 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.63 |
| Sharpe, gross, best-net half-life | 0.81 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.23 |
| best-net half-life | 20 | 40 |
| style R² | 0.65 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.14 | **1.01** | -0.08 | 0.76 | 0.75 |
| unsmoothed (h0) | 0.72 | 0.27 | 0.00 | 0.40 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.36 | 0.06 | -0.11 | 0.06 | 0.27 | -0.36 | -0.63 | -0.09 | -0.33 | 0.16 | 0.28 | 0.14 | 0.20 | -0.02 | 0.65 | -1.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.66 | 0.72 | -15.29% | 16.69% | 132.5% |
| 2 | -2.34 | 1.06 | -7.22% | 10.23% | 81.2% |
| 5 | -1.07 | 1.14 | -3.54% | 7.04% | 55.9% |
| 10 | -0.56 | 1.06 | -1.87% | 5.16% | 41.0% |
| 20 | -0.38 | 0.81 | -1.29% | 3.79% | 30.0% |
| 40 | -0.40 | 0.47 | -1.41% | 2.83% | 22.5% |
| 60 | -0.44 | 0.29 | -1.63% | 2.45% | 19.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.09 | 0.07 | -0.14 | -0.15 | 0.05 | 0.07 | -0.02 | -0.15 | -0.11 | 0.08 | 0.07 | 0.09 | -0.15 | -0.07 | 0.07 | 0.05 | -0.02 | -0.09 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 3.10 | -0.96 | 2.97 | -8.63 | 2.94 | 1.18 |
| 2013 | -0.03 | 1.38 | -3.62 | 0.40 | -14.30 | 0.71 | -1.51 |
| 2014 | -0.32 | 0.38 | -2.81 | -0.77 | -12.25 | -0.33 | -1.85 |
| 2015 | 0.06 | 0.75 | -2.48 | 0.57 | -10.71 | -0.57 | -1.96 |
| 2016 | -0.27 | 0.41 | -3.12 | 0.10 | -10.21 | 0.88 | -0.80 |
| 2017 | 0.32 | 1.38 | -3.00 | 1.53 | -11.32 | 1.09 | -0.87 |
| 2018 | 0.39 | 1.63 | -2.50 | 2.87 | -9.05 | 0.13 | -1.67 |
| 2019 | -0.66 | -0.14 | -3.77 | -1.63 | -13.49 | 0.69 | -0.99 |
| 2020 | 0.08 | 1.98 | 1.04 | 1.38 | -1.84 | 1.30 | 0.74 |
| 2021 | -0.25 | 1.50 | -0.32 | 0.27 | -5.75 | 1.50 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.14

- Top 1% of name-days: 91% of the gross P&L (15% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 3.80% against 3.75%).
- Against the market: long side 1.99% a year (Sharpe 0.97), short side 1.77% (Sharpe 1.09; positive = its names lagged the market); long share 53%. Raw: long 9.85%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.53% | 0.40 | 0.35 |
| mid | 45% | 1.68% | 1.32 | 0.34 |
| high | 41% | 1.54% | 1.16 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SRNE@2013-10-25 | SRNE | -0.042% | -1.1% | 824 |
| BTE@2006-03-27 | BTE | -0.040% | -1.1% | 945 |
| CVM@2004-01-02 | CVM | 0.040% | 1.1% | 568 |
| ARNA@2004-01-02 | ARNA | 0.040% | 1.1% | 1561 |
| MWK@2019-06-12 | ATER | -0.040% | -1.1% | 148 |
| INSP@2004-01-02 | BCOR | -0.037% | -1.0% | 2517 |
| BZH@2004-01-02 | BZH | 0.037% | 1.0% | 2290 |
| MGNX@2013-10-10 | MGNX | 0.034% | 0.9% | 1723 |
| VECO@2004-01-02 | VECO | 0.034% | 0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.034% | -0.9% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00196 | 171.6% | 0.3360% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00167 | 130.4% | 0.2176% | 0.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00260 | -75.9% | 0.1973% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00134 | 145.0% | 0.1941% | 0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00217 | 85.8% | -0.1864% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1692% | -0.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00172 | 96.0% | -0.1651% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00173 | 95.1% | -0.1646% | -0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1635% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1611% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.70% against 1.65%).
- Against the market: long side 0.87% a year (Sharpe 0.57), short side 0.78% (Sharpe 0.61; positive = its names lagged the market); long share 53%. Raw: long 8.75%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.46% | 0.47 | 0.35 |
| mid | 42% | 0.69% | 0.65 | 0.34 |
| high | 30% | 0.49% | 0.55 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.073% | -4.4% | 2245 |
| OSTK@2004-01-02 | OSTK | -0.044% | -2.7% | 2141 |
| HTI@2004-11-01 | HALO | -0.039% | -2.4% | 2517 |
| GDP@2004-01-02 | GDP | -0.039% | -2.4% | 755 |
| CVNA@2017-04-28 | CVNA | 0.037% | 2.3% | 883 |
| CHRS@2014-11-06 | CHRS | 0.034% | 2.0% | 1471 |
| AXK@2004-01-02 | AXDX | -0.033% | -2.0% | 1281 |
| CWEI@2004-01-02 |  | -0.032% | -2.0% | 1338 |
| LCI@2004-01-02 | LCI | 0.031% | 1.9% | 1618 |
| ZAGG@2009-11-10 | ZAGG | 0.031% | 1.9% | 1049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00115 | 193.5% | 0.2232% | 1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00120 | 172.2% | -0.2063% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1713% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1699% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1498% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1447% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1419% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00098 | 130.0% | -0.1280% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00095 | 134.8% | -0.1274% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00068 | 170.8% | -0.1163% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **90,589**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
