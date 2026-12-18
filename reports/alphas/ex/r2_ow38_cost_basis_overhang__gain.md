# r2_ow38_cost_basis_overhang__gain

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; gain side only: max(zc, 0).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.89** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.97 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 41% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.13 |
| residual Sharpe after momentum and reversal | 0.97 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.58 |
| rank IC x 100 | 0.31 | 0.49 |
| IC t-stat | 2.56 | 3.16 |
| P&L t-stat, gross, unsmoothed | -0.32 | -0.42 |
| Sharpe, gross, best-net half-life | 0.89 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.89 | **0.97** | 0.30 | -0.08 | 0.38 |
| unsmoothed (h0) | -0.11 | 0.17 | 0.19 | -0.32 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.21 | 0.07 | 0.09 | -0.04 | -0.20 | 0.54 | 0.11 | 0.58 | 0.20 | -0.42 | -0.40 | -0.27 | -0.32 | 0.29 | 0.66 | 0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.11 | -2.36% | 1.83% | 14.5% |
| 2 | -0.41 | 0.05 | -0.98% | 0.84% | 6.7% |
| 5 | -0.14 | 0.22 | -0.33% | 0.59% | 4.7% |
| 10 | 0.11 | 0.42 | 0.26% | 0.46% | 3.6% |
| 20 | 0.37 | 0.63 | 0.84% | 0.37% | 2.9% |
| 40 | 0.56 | 0.81 | 1.27% | 0.31% | 2.5% |
| 60 | 0.64 | 0.89 | 1.43% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.32 | 0.33 | 0.35 | 0.36 | 0.40 | 0.42 | 0.42 | 0.43 | 0.44 | 0.44 | 0.48 | 0.50 | 0.52 | 0.52 | 0.55 | 0.54 | 0.54 | 0.57 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.23 | -0.60 | -2.87 | -4.61 | -0.23 | -0.60 |
| 2013 | 0.12 | 0.47 | 0.09 | 0.59 | -0.83 | 0.47 | 0.09 |
| 2014 | -0.08 | 0.82 | 0.50 | 0.24 | -0.93 | 0.82 | 0.50 |
| 2015 | 0.50 | 2.85 | 2.50 | 1.05 | -0.25 | 2.85 | 2.50 |
| 2016 | -0.41 | -1.15 | -1.48 | -1.51 | -2.63 | -1.15 | -1.48 |
| 2017 | 0.42 | 2.09 | 1.81 | 1.21 | 0.03 | 2.09 | 1.81 |
| 2018 | 0.67 | 1.71 | 1.45 | 0.89 | -0.27 | 1.71 | 1.45 |
| 2019 | 0.45 | -0.13 | -0.45 | -0.76 | -2.03 | -0.13 | -0.45 |
| 2020 | 0.45 | 1.28 | 1.11 | -0.19 | -0.65 | 1.28 | 1.11 |
| 2021 | 1.22 | 1.04 | 0.88 | -0.17 | -0.72 | 1.04 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.89

- Top 1% of name-days: 30% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.95% against 1.98%).
- Against the market: long side 1.46% a year (Sharpe 0.88), short side 0.50% (Sharpe 0.59; positive = its names lagged the market); long share 74%. Raw: long 9.33%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.46% | 0.53 | 0.31 |
| mid | 60% | 1.18% | 1.09 | 0.34 |
| high | 17% | 0.33% | 0.27 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.080% | 4.1% | 2014 |
| STRP@2013-08-01 |  | 0.055% | 2.8% | 565 |
| UBNT@2011-10-14 | UI | 0.052% | 2.6% | 2307 |
| STMP@2004-01-02 |  | 0.050% | 2.5% | 2475 |
| IDXX@2004-01-02 | IDXX | 0.049% | 2.5% | 2517 |
| MKTX@2004-11-05 | MKTX | 0.048% | 2.4% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.046% | 2.3% | 2517 |
| CPE@2004-01-02 | CPE | 0.043% | 2.2% | 1426 |
| ABMD@2004-01-02 | ABMD | 0.043% | 2.2% | 2516 |
| AMZN@2004-01-02 | AMZN | 0.042% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00231 | 281.1% | 0.6497% | 3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00251 | 199.7% | 0.5022% | 2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00156 | 151.2% | 0.2355% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00204 | 112.2% | 0.2284% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2198% | -1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00202 | 108.0% | 0.2186% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00180 | 99.8% | 0.1799% | 0.9% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00257 | 65.5% | 0.1685% | 0.9% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00268 | 62.4% | 0.1671% | 0.8% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00237 | -69.3% | -0.1644% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -49% of the gross P&L (13% of the absolute contributions); top 10 names: -108%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.34% against -0.28%).
- Against the market: long side -0.04% a year (Sharpe -0.02), short side -0.26% (Sharpe -0.26; positive = its names lagged the market); long share 13%. Raw: long 7.84%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | -0.16% | -0.17 | 0.32 |
| mid | -83% | 0.23% | 0.21 | 0.34 |
| high | 124% | -0.35% | -0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.083% | -29.6% | 2012 |
| STRP@2013-08-01 |  | 0.062% | -22.1% | 565 |
| BOOT@2014-10-30 | BOOT | 0.043% | -15.4% | 1471 |
| IDXX@2004-01-02 | IDXX | 0.040% | -14.4% | 2517 |
| CWEI@2004-01-02 |  | 0.038% | -13.6% | 1340 |
| GEVA@2011-11-04 |  | 0.038% | -13.5% | 664 |
| BAS@2005-12-09 | BAS | -0.037% | 13.3% | 1383 |
| OMER@2009-10-08 | OMER | -0.037% | 13.2% | 1742 |
| AMC@2013-12-18 | AMC | 0.037% | -13.1% | 1491 |
| UBNT@2011-10-14 | UI | 0.036% | -12.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00172 | 281.1% | 0.4845% | -17.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00268 | 151.2% | 0.4053% | -14.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00165 | 199.7% | 0.3305% | -11.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00206 | 112.2% | 0.2310% | -8.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00198 | 108.0% | 0.2134% | -7.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00209 | -89.9% | -0.1881% | 6.7% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | 5.8% | yes |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00225 | 71.9% | 0.1619% | -5.8% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00244 | 65.5% | 0.1598% | -5.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1537% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.34 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **34,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
