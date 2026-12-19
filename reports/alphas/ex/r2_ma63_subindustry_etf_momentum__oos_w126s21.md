# r2_ma63_subindustry_etf_momentum__oos_w126s21

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, spread sums over rows t-126 .. t-22 (6-1).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 12% / -67% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.18 |
| residual Sharpe after momentum and reversal | 0.05 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.06 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.63 | 0.67 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.56 |
| Sharpe, gross, best-net half-life | 0.20 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.05** | 0.16 | -0.01 | 0.24 |
| unsmoothed (h0) | -0.05 | -0.20 | 0.12 | -0.00 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.01 | 0.00 | -0.00 | -0.05 | 0.44 | 0.05 | 0.10 | 0.10 | -0.18 | -0.18 | -0.12 | -0.09 | 0.12 | 0.23 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | -0.05 | -2.44% | 2.11% | 16.8% |
| 2 | -0.82 | 0.01 | -1.18% | 0.95% | 7.5% |
| 5 | -0.62 | 0.01 | -0.88% | 0.65% | 5.2% |
| 10 | -0.53 | -0.00 | -0.76% | 0.50% | 4.0% |
| 20 | -0.45 | 0.00 | -0.65% | 0.41% | 3.2% |
| 40 | -0.31 | 0.10 | -0.45% | 0.34% | 2.7% |
| 60 | -0.19 | 0.20 | -0.27% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.05 | 0.08 | 0.07 | 0.07 | 0.06 | 0.09 | 0.09 | 0.07 | 0.09 | 0.07 | 0.06 | 0.06 | 0.05 | 0.08 | 0.04 | 0.05 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.44 | -0.85 | -0.75 | -2.63 | -0.44 | -0.85 |
| 2013 | -0.20 | 0.32 | -0.21 | -0.49 | -2.37 | 0.32 | -0.21 |
| 2014 | -0.31 | -0.62 | -1.14 | -1.26 | -3.98 | -0.62 | -1.14 |
| 2015 | 0.98 | 2.16 | 1.84 | 3.01 | 1.40 | 2.16 | 1.84 |
| 2016 | -0.18 | -1.41 | -1.80 | -1.61 | -3.45 | -1.41 | -1.80 |
| 2017 | -0.00 | 0.79 | 0.31 | -0.16 | -1.89 | 0.79 | 0.31 |
| 2018 | 0.14 | 0.64 | 0.23 | 0.60 | -1.16 | 0.64 | 0.23 |
| 2019 | -0.23 | -1.04 | -1.50 | -1.44 | -3.29 | -1.04 | -1.50 |
| 2020 | 0.23 | 0.99 | 0.65 | 0.71 | -0.41 | 0.99 | 0.65 |
| 2021 | 0.02 | -0.19 | -0.51 | -0.23 | -1.42 | -0.19 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.32% against 0.30%).
- Against the market: long side 0.57% a year (Sharpe 0.47), short side -0.29% (Sharpe -0.22; positive = its names lagged the market); long share 206%. Raw: long 8.45%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.15% | 0.18 | 0.29 |
| mid | 36% | 0.11% | 0.13 | 0.32 |
| high | 13% | 0.04% | 0.05 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.044% | -14.9% | 2285 |
| BCEI@2011-12-15 |  | -0.039% | -13.1% | 1149 |
| MANH@2004-01-02 | MANH | -0.035% | -11.7% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.034% | 11.4% | 501 |
| NTLA@2016-05-06 | NTLA | -0.030% | -10.2% | 606 |
| AAPL@2004-01-02 | AAPL | -0.030% | -10.1% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.029% | 9.9% | 2202 |
| QDEL@2004-01-02 | QDEL | -0.029% | -9.7% | 2517 |
| AIR@2004-01-02 | AIR | -0.028% | -9.4% | 2517 |
| XHR@2015-02-04 | XHR | -0.027% | -9.3% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00187 | 97.6% | -0.1826% | -6.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00101 | 170.8% | -0.1724% | -5.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00101 | 124.5% | 0.1254% | 4.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00130 | -84.5% | -0.1095% | -3.7% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00080 | 134.8% | -0.1084% | -3.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00114 | 92.6% | -0.1053% | -3.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00110 | 84.4% | 0.0930% | 3.1% |  |
| 2021-04-19 | HAE@2004-01-02 | HAE | -0.00255 | -36.2% | 0.0924% | 3.1% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00131 | -69.2% | -0.0909% | -3.1% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00237 | 37.9% | -0.0900% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: 121%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.07% against -0.07%).
- Against the market: long side 0.35% a year (Sharpe 0.28), short side -0.45% (Sharpe -0.33; positive = its names lagged the market); long share -362%. Raw: long 8.23%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | -0.08% | -0.10 | 0.29 |
| mid | -64% | 0.05% | 0.06 | 0.32 |
| high | 48% | -0.03% | -0.04 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | 67.0% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.034% | 47.1% | 2517 |
| ALLY@2014-04-10 | ALLY | -0.030% | 41.0% | 1257 |
| JAZZ@2007-06-01 | JAZZ | -0.029% | 40.4% | 2412 |
| NAV@2004-01-02 |  | 0.028% | -38.5% | 2411 |
| LE@2014-04-07 | LE | 0.026% | -36.2% | 1257 |
| HBHC@2004-01-02 | HWC | -0.026% | 36.0% | 2517 |
| ORA@2004-11-11 | ORA | 0.026% | -35.7% | 2517 |
| AIR@2004-01-02 | AIR | -0.025% | 34.6% | 2517 |
| WLP@2004-01-02 | ANTM | 0.025% | -34.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1694% | 23.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00125 | 97.6% | -0.1224% | 17.0% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.00313 | -37.6% | -0.1179% | 16.3% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00265 | -44.4% | 0.1178% | -16.3% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00160 | -71.0% | 0.1136% | -15.8% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00216 | 46.6% | -0.1007% | 14.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00107 | 92.7% | -0.0988% | 13.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00123 | 78.7% | -0.0970% | 13.5% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00201 | 47.9% | 0.0965% | -13.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00053 | 171.6% | 0.0914% | -12.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.07 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **85,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
