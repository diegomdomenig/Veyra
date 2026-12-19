# r2_ma63_subindustry_etf_momentum__oos_top1

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, only the spread with the largest standardised loading.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.42** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.47 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.33 / -0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 16% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.97 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.42 | -0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.59 | -0.70 |
| residual Sharpe after momentum and reversal | -0.47 | -0.40 |
| Sharpe, gross, returns clipped at ±30% | -0.33 | -0.33 |
| rank IC x 100 | -0.04 | -0.08 |
| IC t-stat | -0.80 | -1.08 |
| P&L t-stat, gross, unsmoothed | -1.96 | -2.35 |
| Sharpe, gross, best-net half-life | -0.42 | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.97 | -0.83 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.42 | **-0.47** | 0.05 | -0.01 | 0.05 |
| unsmoothed (h0) | -0.59 | -0.62 | 0.02 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.03 | -0.02 | -0.02 | 0.01 | 0.19 | 0.06 | 0.03 | 0.09 | -0.10 | -0.08 | -0.00 | -0.01 | 0.05 | 0.06 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.80 | -0.59 | -3.09% | 2.20% | 17.5% |
| 2 | -1.83 | -0.55 | -1.99% | 1.14% | 9.1% |
| 5 | -1.61 | -0.60 | -1.75% | 0.84% | 6.7% |
| 10 | -1.43 | -0.60 | -1.58% | 0.67% | 5.3% |
| 20 | -1.24 | -0.55 | -1.40% | 0.53% | 4.2% |
| 40 | -1.06 | -0.47 | -1.20% | 0.42% | 3.3% |
| 60 | -0.97 | -0.42 | -1.10% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | 0.01 | 0.03 | 0.02 | -0.01 | -0.01 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.02 | -0.03 | -0.02 | -0.03 | -0.02 | -0.05 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.86 | -1.40 | -1.37 | -3.35 | -0.86 | -1.40 |
| 2013 | -0.01 | 0.91 | 0.34 | 0.08 | -1.85 | 0.91 | 0.34 |
| 2014 | -0.09 | -1.19 | -1.81 | -1.00 | -4.39 | -1.19 | -1.81 |
| 2015 | 0.06 | -0.17 | -0.75 | -0.03 | -2.83 | -0.17 | -0.75 |
| 2016 | -0.34 | -0.51 | -1.03 | -1.02 | -2.94 | -0.51 | -1.03 |
| 2017 | -0.04 | 0.31 | -0.28 | -1.17 | -3.68 | 0.31 | -0.28 |
| 2018 | -0.02 | -1.47 | -2.14 | -1.05 | -3.70 | -1.47 | -2.14 |
| 2019 | -0.06 | -0.55 | -1.14 | -0.49 | -2.62 | -0.55 | -1.14 |
| 2020 | 0.11 | 0.44 | -0.03 | 0.52 | -1.17 | 0.44 | -0.03 |
| 2021 | -0.02 | -1.47 | -2.01 | -0.96 | -2.97 | -1.47 | -2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.42

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -0.37% against -0.48%).
- Against the market: long side 0.22% a year (Sharpe 0.20), short side -0.71% (Sharpe -0.62; positive = its names lagged the market); long share -46%. Raw: long 8.10%, short -8.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | -0.43% | -0.59 | 0.30 |
| mid | -29% | 0.14% | 0.21 | 0.32 |
| high | 38% | -0.18% | -0.26 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | -0.034% | 7.3% | 691 |
| X@2004-01-02 | X | -0.034% | 7.1% | 2517 |
| CRVL@2004-01-02 | CRVL | -0.034% | 7.1% | 2517 |
| ALB@2004-01-02 | ALB | 0.032% | -6.7% | 2517 |
| LXU@2004-01-02 | LXU | -0.030% | 6.4% | 1592 |
| GME@2004-01-02 | GME | -0.030% | 6.4% | 2285 |
| DCO@2004-01-02 | DCO | 0.028% | -5.9% | 835 |
| MDV@2006-03-15 |  | 0.028% | -5.8% | 1196 |
| QDEL@2004-01-02 | QDEL | -0.027% | 5.8% | 2517 |
| ZBRA@2004-01-02 | ZBRA | 0.026% | -5.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2540% | 5.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00234 | 97.6% | -0.2285% | 4.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00124 | 170.8% | -0.2112% | 4.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00133 | 119.6% | 0.1589% | -3.3% |  |
| 2017-08-08 | FGEN@2014-11-14 | FGEN | 0.00265 | 48.2% | 0.1278% | -2.7% |  |
| 2020-03-19 | CZR@2012-02-08 | CZR | -0.00251 | 42.6% | -0.1068% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00074 | 134.8% | -0.1004% | 2.1% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00210 | 47.8% | -0.1002% | 2.1% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00230 | 43.1% | 0.0991% | -2.1% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.00290 | -33.5% | 0.0971% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.59

- Top 1% of name-days: 97% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.60 (return a year -0.64% against -0.64%).
- Against the market: long side 0.16% a year (Sharpe 0.14), short side -0.80% (Sharpe -0.70; positive = its names lagged the market); long share -25%. Raw: long 8.03%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | -0.47% | -0.66 | 0.30 |
| mid | -2% | 0.01% | 0.02 | 0.32 |
| high | 30% | -0.19% | -0.28 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.033% | -5.1% | 2517 |
| LXU@2004-01-02 | LXU | -0.032% | 4.9% | 1592 |
| SCHN@2004-01-02 | SCHN | -0.029% | 4.5% | 2517 |
| JOYG@2004-01-02 |  | 0.027% | -4.3% | 1340 |
| SPR@2006-11-21 | SPR | 0.027% | -4.2% | 2517 |
| SGMO@2004-01-02 | SGMO | -0.027% | 4.2% | 1890 |
| THO@2004-01-02 | THO | -0.026% | 4.0% | 2517 |
| TROX@2012-06-18 | TROX | -0.026% | 4.0% | 1214 |
| GBX@2004-01-02 | GBX | -0.026% | 4.0% | 2517 |
| MU@2004-01-02 | MU | 0.025% | -3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00193 | 124.5% | -0.2407% | 3.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00205 | 97.6% | -0.1999% | 3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00125 | 119.6% | 0.1491% | -2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00100 | 120.1% | 0.1199% | -1.9% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00168 | -71.0% | 0.1193% | -1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00138 | 83.0% | -0.1147% | 1.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00132 | 81.1% | -0.1074% | 1.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00125 | -84.5% | 0.1055% | -1.6% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00071 | 145.0% | 0.1030% | -1.6% |  |
| 2018-02-22 | MIC@2004-12-16 | MIC | -0.00241 | -41.2% | 0.0992% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.11 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **85,521**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
