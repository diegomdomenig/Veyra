# r2_pm6_id_mom_term__sign_xmom_w378

__sign_xmom over 18-1 months (balance and control both 18-1).

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.75 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -146% / 13% / -9% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 2.70 |
| IC t-stat (Newey-West, 10 lags) | 8.43 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 8.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.52 | 0.22 |
| residual Sharpe after momentum and reversal | 0.62 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.45 |
| rank IC x 100 | 0.58 | 0.70 |
| IC t-stat | 8.43 | 7.34 |
| P&L t-stat, gross, unsmoothed | 1.55 | 0.62 |
| Sharpe, gross, best-net half-life | 0.61 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.62** | 0.10 | -0.05 | 0.09 |
| unsmoothed (h0) | 0.52 | 0.46 | 0.13 | -0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | -0.23 | 0.13 | -0.04 | -0.27 | 0.24 | 0.13 | 0.34 | 0.13 | -0.18 | -0.19 | 0.04 | -0.11 | 0.09 | 0.32 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.52 | -0.26% | 0.89% | 7.0% |
| 2 | 0.12 | 0.54 | 0.21% | 0.45% | 3.6% |
| 5 | 0.20 | 0.56 | 0.34% | 0.36% | 2.8% |
| 10 | 0.22 | 0.56 | 0.37% | 0.31% | 2.5% |
| 20 | 0.24 | 0.56 | 0.39% | 0.28% | 2.3% |
| 40 | 0.26 | 0.58 | 0.43% | 0.27% | 2.1% |
| 60 | 0.30 | 0.61 | 0.49% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.58 | 0.58 | 0.58 | 0.58 | 0.58 | 0.60 | 0.60 | 0.60 | 0.60 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 1.79 | 1.41 | 1.78 | 1.02 | 1.79 | 1.41 |
| 2013 | 0.41 | 0.97 | 0.61 | 0.48 | -0.40 | 0.97 | 0.61 |
| 2014 | 0.53 | 1.15 | 0.72 | 1.16 | 0.15 | 1.15 | 0.72 |
| 2015 | 0.55 | 0.80 | 0.40 | 1.15 | 0.35 | 0.80 | 0.40 |
| 2016 | 0.31 | -0.12 | -0.50 | -0.07 | -0.89 | -0.12 | -0.50 |
| 2017 | 0.59 | 0.76 | 0.37 | 0.97 | 0.11 | 0.76 | 0.37 |
| 2018 | 1.12 | 2.91 | 2.60 | 2.92 | 2.22 | 2.91 | 2.60 |
| 2019 | 0.33 | -1.67 | -1.97 | -1.03 | -1.68 | -1.67 | -1.97 |
| 2020 | 0.74 | 1.07 | 0.79 | 0.22 | -0.29 | 1.07 | 0.79 |
| 2021 | 0.55 | -0.42 | -0.64 | -0.69 | -1.17 | -0.42 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: -146% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.21% against 1.00%).
- Against the market: long side 0.50% a year (Sharpe 0.59), short side 0.50% (Sharpe 0.47; positive = its names lagged the market); long share 50%. Raw: long 8.37%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.62% | 0.67 | 0.34 |
| mid | 33% | 0.34% | 0.34 | 0.34 |
| high | 5% | 0.05% | 0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.058% | -5.8% | 985 |
| CLVS@2011-11-16 | CLVS | 0.041% | 4.1% | 1913 |
| ITMN@2004-01-02 |  | -0.038% | -3.7% | 691 |
| AXSM@2015-11-19 | AXSM | -0.037% | -3.7% | 695 |
| RAME@2006-05-09 | HK | 0.033% | 3.3% | 798 |
| MCP@2010-07-29 | MCP | 0.032% | 3.2% | 524 |
| CREE@2004-01-02 | WOLF | 0.032% | 3.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.031% | -3.1% | 2328 |
| AMC@2013-12-18 | AMC | -0.031% | -3.1% | 1491 |
| GME@2004-01-02 | GME | -0.031% | -3.1% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00181 | 145.0% | 0.2623% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00138 | 170.8% | -0.2355% | -2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00118 | 199.7% | -0.2347% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2322% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00191 | 95.2% | -0.1816% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00144 | 109.7% | -0.1582% | -1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00181 | 87.3% | -0.1576% | -1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00104 | 140.1% | -0.1453% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1387% | -1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00127 | 103.9% | -0.1324% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -198% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.07% against 0.88%).
- Against the market: long side 0.36% a year (Sharpe 0.43), short side 0.51% (Sharpe 0.47; positive = its names lagged the market); long share 41%. Raw: long 8.23%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.56% | 0.62 | 0.34 |
| mid | 37% | 0.33% | 0.34 | 0.34 |
| high | -1% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.056% | -6.4% | 985 |
| GME@2004-01-02 | GME | -0.040% | -4.5% | 2285 |
| CLVS@2011-11-16 | CLVS | 0.039% | 4.4% | 1913 |
| CTRN@2005-05-18 | CTRN | 0.035% | 4.0% | 2517 |
| AVII@2004-01-02 | SRPT | -0.035% | -4.0% | 2328 |
| AMC@2013-12-18 | AMC | -0.034% | -3.9% | 1491 |
| CREE@2004-01-02 | WOLF | 0.034% | 3.9% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.032% | -3.7% | 695 |
| MRNA@2018-12-07 | MRNA | -0.031% | -3.6% | 465 |
| RAME@2006-05-09 | HK | 0.031% | 3.5% | 798 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00124 | 199.7% | -0.2470% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00152 | 145.0% | 0.2210% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2003% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00201 | 95.2% | -0.1914% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00110 | 170.8% | -0.1885% | -2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00110 | 140.1% | -0.1542% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00137 | 109.7% | -0.1505% | -1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00157 | 87.3% | -0.1372% | -1.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00171 | 78.6% | 0.1346% | 1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00147 | -81.2% | 0.1190% | 1.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.62 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **6,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
