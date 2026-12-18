# r2_nw7_large_move_no_news_reversal__up_z3_hold42

__up_hold42 with z[k] >= 3.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.74 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.99 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 17% / 5% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.94 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 1.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.92 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.73 | 0.53 |
| residual Sharpe after momentum and reversal | 0.74 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 1.00 |
| rank IC x 100 | -0.27 | 0.06 |
| IC t-stat | -1.94 | 0.58 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.62 |
| Sharpe, gross, best-net half-life | 0.91 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.52 |
| best-net half-life | 10 | 20 |
| style R² | 0.16 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.91 | **0.74** | 0.03 | 0.08 | 0.05 |
| unsmoothed (h0) | 0.73 | 0.42 | 0.04 | 0.20 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | 0.07 | -0.04 | 0.01 | 0.26 | 0.10 | -0.19 | 0.16 | -0.14 | -0.09 | -0.03 | 0.04 | -0.01 | 0.16 | 0.16 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.73 | 0.13% | 0.99% | 7.8% |
| 2 | 0.21 | 0.77 | 0.37% | 0.73% | 5.8% |
| 5 | 0.33 | 0.87 | 0.55% | 0.64% | 5.1% |
| 10 | 0.39 | 0.91 | 0.60% | 0.56% | 4.5% |
| 20 | 0.34 | 0.84 | 0.49% | 0.48% | 3.8% |
| 40 | 0.26 | 0.73 | 0.35% | 0.40% | 3.2% |
| 60 | 0.21 | 0.67 | 0.29% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.29 | -0.32 | -0.37 | -0.34 | -0.36 | -0.39 | -0.39 | -0.44 | -0.44 | -0.47 | -0.49 | -0.47 | -0.47 | -0.46 | -0.47 | -0.53 | -0.55 | -0.53 | -0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.57 | 1.38 | 0.73 | 1.61 | 0.72 | 1.38 | 0.73 |
| 2013 | -0.41 | 0.36 | -0.33 | 0.08 | -0.88 | 0.36 | -0.33 |
| 2014 | -0.76 | 1.70 | 0.92 | 1.53 | 0.64 | 1.70 | 0.92 |
| 2015 | 0.35 | 0.46 | -0.17 | 0.61 | -0.24 | 0.46 | -0.17 |
| 2016 | 0.31 | -1.03 | -1.56 | -1.77 | -2.56 | -1.03 | -1.56 |
| 2017 | -0.60 | 0.49 | -0.06 | -0.42 | -1.18 | 0.49 | -0.06 |
| 2018 | -0.48 | 0.39 | -0.22 | 0.93 | 0.10 | 0.39 | -0.22 |
| 2019 | -0.40 | 2.12 | 1.58 | 1.75 | 1.06 | 2.12 | 1.58 |
| 2020 | 0.19 | 1.77 | 1.38 | 1.54 | 1.09 | 1.77 | 1.38 |
| 2021 | -0.39 | 1.31 | 0.91 | 1.03 | 0.49 | 1.31 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.91

- Top 1% of name-days: 38% of the gross P&L (17% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.47% against 1.41%).
- Against the market: long side 0.08% a year (Sharpe 0.09), short side 1.35% (Sharpe 0.91; positive = its names lagged the market); long share 6%. Raw: long 7.94%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.58% | 0.58 | 0.39 |
| mid | 26% | 0.37% | 0.38 | 0.34 |
| high | 32% | 0.46% | 0.51 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.054% | 3.8% | 2328 |
| GME@2004-01-02 | GME | -0.052% | -3.7% | 2285 |
| MVIS@2004-01-02 | MVIS | -0.052% | -3.7% | 232 |
| ZGNX@2010-11-23 | ZGNX | -0.050% | -3.6% | 1574 |
| MWK@2019-06-12 | ATER | 0.048% | 3.4% | 169 |
| QURE@2014-02-05 | QURE | 0.042% | 2.9% | 1303 |
| ZONA@2004-01-02 | RPRX | 0.041% | 2.9% | 674 |
| NVAX@2004-01-02 | NVAX | 0.039% | 2.8% | 985 |
| SM@2004-01-02 | SM | -0.039% | -2.8% | 2307 |
| CONN@2004-01-02 | CONN | 0.037% | 2.6% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00208 | 172.2% | -0.3590% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00158 | 193.5% | -0.3052% | -2.2% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00443 | 57.2% | -0.2535% | -1.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00330 | 74.1% | -0.2447% | -1.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00276 | 88.3% | -0.2438% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00178 | 114.4% | -0.2041% | -1.4% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | -0.00338 | 58.5% | -0.1976% | -1.4% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | -0.00395 | -46.8% | 0.1851% | 1.3% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00373 | -48.4% | 0.1807% | 1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00150 | 119.6% | -0.1795% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: -21% of the gross P&L (20% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.50% against 1.37%).
- Against the market: long side 0.47% a year (Sharpe 0.46), short side 0.92% (Sharpe 0.49; positive = its names lagged the market); long share 34%. Raw: long 8.32%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.60% | 0.51 | 0.40 |
| mid | 25% | 0.34% | 0.31 | 0.34 |
| high | 31% | 0.43% | 0.44 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -4.9% | 2285 |
| MVIS@2004-01-02 | MVIS | -0.063% | -4.6% | 232 |
| ZGNX@2010-11-23 | ZGNX | -0.050% | -3.7% | 1574 |
| ESPR@2013-06-26 | ESPR | -0.049% | -3.6% | 1762 |
| PCRX@2011-02-03 | PCRX | -0.047% | -3.4% | 2347 |
| SGMO@2004-01-02 | SGMO | 0.044% | 3.3% | 1890 |
| SM@2004-01-02 | SM | -0.044% | -3.2% | 2307 |
| SAM@2004-01-02 | SAM | -0.043% | -3.2% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.043% | 3.2% | 674 |
| CRON@2018-02-27 | CRON | 0.043% | 3.2% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00350 | 193.5% | -0.6773% | -5.0% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00745 | 57.2% | -0.4263% | -3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00212 | 172.2% | -0.3660% | -2.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00246 | 119.6% | -0.2939% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00165 | 170.8% | -0.2814% | -2.1% |  |
| 2020-07-01 | AXGN@2013-08-09 | AXGN | -0.01040 | 26.9% | -0.2804% | -2.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00327 | 85.3% | -0.2788% | -2.0% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00391 | 68.1% | -0.2660% | -1.9% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.00763 | 34.8% | -0.2657% | -1.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00406 | 65.4% | -0.2652% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.12 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **55,428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
