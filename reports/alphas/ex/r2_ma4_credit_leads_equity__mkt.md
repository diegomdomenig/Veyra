# r2_ma4_credit_leads_equity__mkt

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 3) with the un-demeaned exposure, neutralised to the market (and styles) only, so industries that load on credit can lag it too.

Family MA, catalogue idea MA4; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 14% / 15% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 0.58% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.80.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.48 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.40 | 0.16 |
| residual Sharpe after momentum and reversal | 0.64 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.49 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 0.94 | 0.59 |
| P&L t-stat, gross, unsmoothed | 1.24 | 0.47 |
| Sharpe, gross, best-net half-life | 0.73 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.64** | 0.27 | -0.06 | 0.29 |
| unsmoothed (h0) | 0.40 | 0.44 | 0.03 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | 0.13 | -0.00 | 0.02 | -0.00 | 0.42 | 0.09 | 0.31 | 0.02 | -0.28 | -0.37 | -0.31 | -0.31 | 0.22 | 0.33 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.36 | 0.40 | -6.63% | 7.47% | 59.3% |
| 2 | -1.78 | 0.43 | -4.96% | 5.88% | 46.7% |
| 5 | -1.25 | 0.42 | -3.42% | 4.31% | 34.2% |
| 10 | -1.13 | 0.14 | -3.01% | 3.13% | 24.8% |
| 20 | -0.58 | 0.36 | -1.57% | 2.30% | 18.3% |
| 40 | -0.04 | 0.63 | -0.10% | 1.62% | 12.9% |
| 60 | 0.19 | 0.73 | 0.53% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.04 | 0.32 | -0.02 | -0.01 | -0.20 | 0.00 | 0.04 | 0.05 | -0.02 | -0.10 | -0.00 | -0.08 | -0.04 | -0.08 | 0.04 | -0.09 | -0.07 | -0.01 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.47 | -1.44 | -0.89 | -4.89 | -0.47 | -1.44 |
| 2013 | 0.11 | 0.34 | -0.81 | -0.14 | -5.51 | 0.34 | -0.81 |
| 2014 | 0.14 | 2.10 | 1.33 | 0.75 | -2.87 | 2.10 | 1.33 |
| 2015 | 0.99 | 0.98 | 0.53 | 1.01 | -1.19 | 0.98 | 0.53 |
| 2016 | -0.37 | -0.46 | -1.00 | -0.07 | -2.64 | -0.46 | -1.00 |
| 2017 | 0.08 | 0.83 | 0.30 | 1.13 | -2.15 | 0.83 | 0.30 |
| 2018 | 0.78 | 0.29 | -0.39 | 1.86 | -0.82 | 0.29 | -0.39 |
| 2019 | -0.23 | 0.87 | 0.57 | -0.46 | -2.68 | 0.87 | 0.57 |
| 2020 | 0.21 | 1.54 | 1.28 | 0.59 | -1.19 | 1.54 | 1.28 |
| 2021 | 0.04 | 0.78 | 0.01 | -0.06 | -3.42 | 0.78 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: 30% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.93% against 2.09%).
- Against the market: long side 1.50% a year (Sharpe 1.02), short side 0.58% (Sharpe 0.31; positive = its names lagged the market); long share 72%. Raw: long 9.37%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.53% | 0.49 | 0.32 |
| mid | 30% | 0.62% | 0.48 | 0.33 |
| high | 45% | 0.94% | 0.62 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.205% | 9.8% | 2285 |
| AMC@2013-12-18 | AMC | 0.100% | 4.8% | 1173 |
| JRCC@2005-01-25 | JRCC | 0.070% | 3.4% | 104 |
| CDE@2004-01-02 | CDE | -0.056% | -2.7% | 1968 |
| CARA@2014-01-31 | CARA | 0.051% | 2.4% | 1257 |
| ADPT@2014-06-25 | ADPT | -0.047% | -2.2% | 124 |
| NLS@2004-01-02 | NLS | 0.045% | 2.1% | 793 |
| CCXI@2012-02-08 | CCXI | -0.044% | -2.1% | 162 |
| CLNE@2007-05-25 | CLNE | -0.042% | -2.0% | 1136 |
| XENT@2014-07-24 | XENT | 0.040% | 1.9% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.03049 | -41.2% | 1.2562% | 6.0% |  |
| 2021-02-04 | AMC@2013-12-18 | AMC | -0.02403 | -21.0% | 0.5035% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00480 | 103.9% | 0.4989% | 2.4% |  |
| 2021-02-03 | AMC@2013-12-18 | AMC | -0.02828 | 14.7% | -0.4158% | -2.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00377 | 96.0% | -0.3621% | -1.7% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | -0.01521 | 22.5% | -0.3428% | -1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00341 | 92.7% | 0.3162% | 1.5% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | -0.00985 | -30.0% | 0.2955% | 1.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.00566 | 51.1% | 0.2892% | 1.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00458 | -60.0% | -0.2747% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 31% of the gross P&L (11% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.14% against 1.09%).
- Against the market: long side 1.11% a year (Sharpe 0.71), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.99%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.10% | -0.10 | 0.31 |
| mid | 60% | 0.65% | 0.54 | 0.33 |
| high | 50% | 0.54% | 0.37 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.040% | 3.7% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.034% | 3.1% | 1824 |
| COHR@2004-01-02 | COHR | 0.032% | 2.9% | 2517 |
| EBIX@2004-01-02 | EBIX | 0.029% | 2.7% | 2517 |
| MAT@2004-01-02 | MAT | 0.028% | 2.5% | 2517 |
| WTW@2004-01-02 | WW | 0.027% | 2.5% | 2411 |
| BIIB@2004-01-02 | BIIB | 0.024% | 2.2% | 2514 |
| LAKE@2004-01-02 | LAKE | 0.024% | 2.2% | 379 |
| NVDA@2004-01-02 | NVDA | 0.023% | 2.1% | 2517 |
| RNG@2013-09-27 | RNG | 0.023% | 2.1% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00164 | 134.8% | -0.2218% | -2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00182 | 103.9% | 0.1895% | 1.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00203 | 88.3% | -0.1792% | -1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00203 | -84.5% | -0.1718% | -1.6% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00165 | 92.7% | -0.1525% | -1.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00169 | -86.4% | -0.1459% | -1.3% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00083 | 172.2% | -0.1434% | -1.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00181 | 67.9% | 0.1227% | 1.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00160 | 74.1% | 0.1188% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00069 | 171.6% | -0.1179% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.26 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **15,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
