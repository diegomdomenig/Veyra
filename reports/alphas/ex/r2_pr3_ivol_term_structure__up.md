# r2_pr3_ivol_term_structure__up

Minus max(R(21, 252), 0): only a volatility rise is penalised.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.02 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.10 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0041 / -2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.14 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.22 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.04 | -0.05 |
| residual Sharpe after momentum and reversal | 0.02 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.25 |
| rank IC x 100 | 0.00 | 0.15 |
| IC t-stat | 0.04 | 1.61 |
| P&L t-stat, gross, unsmoothed | -0.14 | -0.18 |
| Sharpe, gross, best-net half-life | 0.11 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.51 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.15 | **0.02** | 0.16 | -0.00 | 0.13 |
| unsmoothed (h0) | -0.04 | -0.18 | 0.09 | 0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.45 | -0.09 | 0.00 | 0.35 | 0.42 | -0.00 | 0.26 | -0.24 | -0.33 | -0.33 | -0.42 | -0.36 | 0.31 | 0.51 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | -0.04 | -2.56% | 2.24% | 17.8% |
| 2 | -1.12 | -0.10 | -1.86% | 1.45% | 11.5% |
| 5 | -0.80 | 0.02 | -1.37% | 1.16% | 9.2% |
| 10 | -0.52 | 0.13 | -0.96% | 0.95% | 7.6% |
| 20 | -0.34 | 0.15 | -0.69% | 0.75% | 6.0% |
| 40 | -0.27 | 0.11 | -0.60% | 0.58% | 4.6% |
| 60 | -0.27 | 0.06 | -0.63% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.04 | -0.07 | -0.05 | -0.03 | -0.09 | -0.04 | -0.06 | -0.06 | -0.07 | -0.09 | -0.11 | -0.10 | -0.09 | -0.11 | -0.11 | -0.14 | -0.16 | -0.17 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.82 | 0.00 | -0.77 | -0.30 | -2.32 | -0.27 | -0.88 |
| 2013 | 0.15 | 0.75 | -0.08 | 0.30 | -2.10 | 0.90 | 0.25 |
| 2014 | -0.11 | 0.40 | -0.37 | -0.03 | -2.13 | 0.33 | -0.28 |
| 2015 | 0.17 | 0.32 | -0.18 | -0.30 | -2.10 | 0.40 | 0.04 |
| 2016 | 0.39 | -1.62 | -2.15 | -0.93 | -2.66 | -1.85 | -2.23 |
| 2017 | 0.22 | 0.26 | -0.43 | 0.16 | -1.91 | 0.34 | -0.21 |
| 2018 | -0.03 | 0.24 | -0.37 | -1.00 | -3.12 | 0.34 | -0.11 |
| 2019 | -0.07 | -0.73 | -1.49 | -1.07 | -3.01 | -0.68 | -1.27 |
| 2020 | 0.58 | 1.74 | 1.46 | 1.97 | 1.06 | 1.58 | 1.36 |
| 2021 | -0.44 | -0.89 | -1.26 | -0.94 | -1.98 | -0.93 | -1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.15

- Top 1% of name-days: -20% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.19% against 0.31%).
- Against the market: long side 0.34% a year (Sharpe 0.26), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.19%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -227% | -0.71% | -0.73 | 0.31 |
| mid | 112% | 0.35% | 0.36 | 0.33 |
| high | 216% | 0.67% | 0.65 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.083% | 26.7% | 985 |
| MSTR@2004-01-02 | MSTR | -0.052% | -16.7% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.049% | 15.7% | 2517 |
| ABMD@2004-01-02 | ABMD | 0.042% | 13.5% | 2516 |
| RUBI@2014-04-02 | MGNI | -0.041% | -13.2% | 745 |
| ENPH@2012-03-30 | ENPH | 0.040% | 12.9% | 790 |
| SM@2004-01-02 | SM | -0.038% | -12.2% | 2307 |
| AMC@2013-12-18 | AMC | 0.037% | 11.8% | 1292 |
| APPY@2007-08-28 | RIOT | -0.036% | -11.7% | 251 |
| PBF@2012-12-13 | PBF | -0.036% | -11.6% | 1775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00134 | 172.2% | -0.2313% | -7.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00148 | 145.0% | 0.2147% | 6.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00119 | 151.2% | 0.1806% | 5.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00248 | 64.9% | 0.1609% | 5.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00133 | 119.6% | -0.1596% | -5.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00191 | 83.0% | -0.1586% | -5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00092 | 168.1% | 0.1540% | 5.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00123 | 121.7% | -0.1499% | -4.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00105 | 134.8% | -0.1422% | -4.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00222 | -64.0% | -0.1421% | -4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 2253% of the gross P&L (13% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against -0.07%).
- Against the market: long side 0.21% a year (Sharpe 0.20), short side -0.27% (Sharpe -0.20; positive = its names lagged the market); long share -345%. Raw: long 8.07%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 707% | -0.50% | -0.55 | 0.31 |
| mid | -457% | 0.33% | 0.38 | 0.33 |
| high | -150% | 0.11% | 0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.095% | 133.9% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.059% | -83.0% | 985 |
| CARA@2014-01-31 | CARA | 0.046% | -65.0% | 1279 |
| FEYE@2013-09-20 | MNDT | -0.042% | 59.2% | 1627 |
| CCXI@2012-02-08 | CCXI | 0.039% | -55.0% | 284 |
| RUBI@2014-04-02 | MGNI | -0.037% | 51.8% | 745 |
| NVDA@2004-01-02 | NVDA | 0.036% | -50.6% | 2517 |
| TDSC@2004-01-02 | DDD | -0.035% | 48.5% | 2404 |
| SOLR@2008-07-24 |  | 0.034% | -47.5% | 501 |
| EPZM@2013-05-31 | EPZM | -0.033% | 47.0% | 1585 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00225 | 134.8% | -0.3034% | 42.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00149 | 193.5% | -0.2881% | 40.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2657% | 37.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00310 | -84.5% | 0.2617% | -36.8% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00137 | 172.2% | -0.2352% | 33.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00235 | 92.7% | -0.2176% | 30.6% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00440 | -45.4% | 0.1997% | -28.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00115 | 170.8% | -0.1965% | 27.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00253 | -75.9% | 0.1917% | -27.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00145 | 119.6% | -0.1737% | 24.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.15 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **6,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
