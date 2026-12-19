# r2_ma63_subindustry_etf_momentum__orth

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: the main orthogonal to the stock's own residual momentum (e summed over rows t-126 .. t-1), each day over the universe.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.08 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -292% / 13% / 61% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.39 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | -0.18 | -0.39 |
| residual Sharpe after momentum and reversal | -0.08 | -0.48 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.40 |
| rank IC x 100 | -0.14 | -0.15 |
| IC t-stat | -1.64 | -1.21 |
| P&L t-stat, gross, unsmoothed | -0.55 | -1.24 |
| Sharpe, gross, best-net half-life | -0.06 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.71 |
| best-net half-life | 60 | 40 |
| style R² | 0.07 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **-0.08** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.18 | -0.35 | 0.04 | 0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | -0.15 | -0.05 | 0.08 | -0.09 | -0.08 | -0.01 | -0.12 | -0.05 | 0.01 | 0.03 | 0.01 | 0.08 | -0.06 | 0.07 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | -0.18 | -2.61% | 2.05% | 16.3% |
| 2 | -0.87 | -0.16 | -1.44% | 0.92% | 7.3% |
| 5 | -0.74 | -0.20 | -1.21% | 0.64% | 5.1% |
| 10 | -0.67 | -0.20 | -1.07% | 0.50% | 3.9% |
| 20 | -0.57 | -0.15 | -0.89% | 0.40% | 3.2% |
| 40 | -0.47 | -0.09 | -0.72% | 0.34% | 2.7% |
| 60 | -0.42 | -0.06 | -0.66% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.12 | -0.12 | -0.10 | -0.10 | -0.10 | -0.08 | -0.09 | -0.10 | -0.11 | -0.10 | -0.09 | -0.08 | -0.07 | -0.09 | -0.08 | -0.10 | -0.10 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.12 | -0.47 | -0.39 | -2.16 | -0.12 | -0.47 |
| 2013 | -0.55 | -0.50 | -0.99 | -2.48 | -4.53 | -0.50 | -0.99 |
| 2014 | -0.05 | -0.37 | -0.90 | -0.29 | -2.84 | -0.37 | -0.90 |
| 2015 | 0.40 | 1.97 | 1.59 | 2.22 | 0.67 | 1.97 | 1.59 |
| 2016 | -0.17 | -0.67 | -1.07 | -0.78 | -2.51 | -0.67 | -1.07 |
| 2017 | -0.25 | -1.83 | -2.24 | -1.55 | -3.21 | -1.83 | -2.24 |
| 2018 | -0.19 | 1.12 | 0.69 | -0.65 | -2.35 | 1.12 | 0.69 |
| 2019 | -0.18 | 0.05 | -0.36 | -0.01 | -1.68 | 0.05 | -0.36 |
| 2020 | -0.04 | 0.32 | -0.02 | 0.16 | -0.60 | 0.32 | -0.02 |
| 2021 | -0.15 | -0.60 | -0.84 | 0.26 | -0.47 | -0.60 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: -292% of the gross P&L (13% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.12% against -0.09%).
- Against the market: long side 0.57% a year (Sharpe 0.54), short side -0.69% (Sharpe -0.62; positive = its names lagged the market); long share -514%. Raw: long 8.45%, short -8.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -661% | 0.60% | 0.50 | 0.30 |
| mid | 551% | -0.50% | -0.48 | 0.32 |
| high | 210% | -0.19% | -0.20 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.089% | 97.7% | 985 |
| ENPH@2012-03-30 | ENPH | -0.057% | 62.7% | 758 |
| MGNX@2013-10-10 | MGNX | 0.053% | -58.0% | 1425 |
| AVII@2004-01-02 | SRPT | 0.041% | -45.6% | 2007 |
| OSTK@2004-01-02 | OSTK | 0.039% | -43.3% | 2175 |
| BCEI@2011-12-15 |  | -0.037% | 41.3% | 1275 |
| KERX@2004-01-02 | KERX | -0.037% | 41.0% | 991 |
| GEB@2004-01-02 | INO | -0.035% | 38.8% | 987 |
| TLRY@2018-07-19 | TLRY | 0.034% | -37.4% | 291 |
| PTLA@2013-05-22 |  | 0.033% | -36.1% | 1131 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 230.9% | 0.3165% | -35.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00173 | 145.0% | -0.2505% | 27.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00170 | 130.0% | 0.2207% | -24.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00125 | 171.6% | 0.2137% | -23.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00199 | 92.5% | 0.1840% | -20.3% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00278 | 62.5% | -0.1738% | 19.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00159 | 95.9% | -0.1521% | 16.8% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00241 | 60.2% | 0.1450% | -16.0% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00176 | 69.6% | -0.1228% | 13.6% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00298 | 41.0% | -0.1221% | 13.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: -146% of the gross P&L (13% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.35% against -0.31%).
- Against the market: long side 0.16% a year (Sharpe 0.14), short side -0.47% (Sharpe -0.40; positive = its names lagged the market); long share -51%. Raw: long 8.04%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | 0.13% | 0.12 | 0.30 |
| mid | 28% | -0.09% | -0.09 | 0.32 |
| high | 113% | -0.35% | -0.33 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.047% | 15.3% | 975 |
| PCG@2004-01-02 | PCG | 0.041% | -13.3% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.036% | -11.5% | 1425 |
| LE@2014-04-07 | LE | 0.031% | -10.0% | 1383 |
| SGMO@2004-01-02 | SGMO | 0.029% | -9.4% | 1890 |
| FSLR@2006-11-17 | FSLR | -0.029% | 9.3% | 2517 |
| CLB@2004-01-02 | CLB | 0.029% | -9.2% | 2517 |
| HAL@2004-01-02 | HAL | -0.028% | 8.9% | 2517 |
| YELL@2004-01-02 | YRCW | 0.027% | -8.7% | 1386 |
| FNF@2006-10-25 | FNF | -0.027% | 8.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00314 | 74.6% | 0.2339% | -7.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00150 | 146.0% | 0.2185% | -7.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1743% | -5.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1664% | -5.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00130 | 112.2% | 0.1463% | -4.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00185 | 74.6% | 0.1381% | -4.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00100 | 130.0% | 0.1306% | -4.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00086 | 145.0% | -0.1242% | 4.0% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | 0.00330 | 37.3% | 0.1232% | -4.0% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00215 | 56.9% | 0.1221% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.09 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **84,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
