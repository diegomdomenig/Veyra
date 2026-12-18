# r2_nw4_overnight_news_gap_drift__ctrl_hard_short

Control: -1 on every name with a focused hard article in the OVN slot (not earnings), whatever its gap, held 3 sessions, against every other name at 0.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.53 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.67 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -196% / 19% / -43% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0090 / -3.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.50 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.33 | 0.29 |
| residual Sharpe after momentum and reversal | 0.53 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.58 |
| rank IC x 100 | 0.10 | -0.08 |
| IC t-stat | 0.64 | -0.55 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.89 |
| Sharpe, gross, best-net half-life | 0.17 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.56 | **0.53** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.33 | 0.33 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | -0.11 | 0.16 | -0.19 | -0.15 | -0.00 | -0.04 | -0.04 | 0.06 | -0.00 | 0.04 | 0.17 | 0.04 | -0.07 | 0.11 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.75 | 0.33 | -6.42% | 6.94% | 55.1% |
| 2 | -1.68 | 0.53 | -3.13% | 3.86% | 30.6% |
| 5 | -0.92 | 0.56 | -1.57% | 2.27% | 18.0% |
| 10 | -0.57 | 0.46 | -0.95% | 1.46% | 11.6% |
| 20 | -0.36 | 0.33 | -0.63% | 0.97% | 7.7% |
| 40 | -0.25 | 0.23 | -0.49% | 0.68% | 5.4% |
| 60 | -0.23 | 0.17 | -0.47% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.05 | 0.17 | 0.19 | 0.14 | 0.08 | 0.07 | 0.05 | 0.10 | 0.09 | 0.24 | 0.11 | 0.02 | -0.09 | -0.02 | 0.24 | 0.15 | 0.17 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.77 | -0.97 | 0.09 | -3.67 | 0.44 | -0.06 |
| 2013 | -0.87 | -0.64 | -2.65 | 0.81 | -3.00 | -2.63 | -3.19 |
| 2014 | 0.76 | -0.61 | -1.90 | 1.95 | -2.35 | -1.30 | -1.56 |
| 2015 | 0.41 | 0.72 | -0.88 | -0.51 | -3.82 | -0.26 | -0.75 |
| 2016 | -0.76 | 1.49 | 0.08 | 1.89 | -0.96 | 1.50 | 1.12 |
| 2017 | 0.72 | 1.06 | -0.77 | 0.13 | -3.33 | 1.87 | 1.34 |
| 2018 | 0.57 | 1.25 | -0.47 | 0.89 | -2.19 | 2.26 | 1.76 |
| 2019 | 0.55 | -0.61 | -2.08 | -1.92 | -4.97 | -0.00 | -0.43 |
| 2020 | 0.65 | 1.38 | 0.26 | 0.74 | -1.51 | 0.59 | 0.20 |
| 2021 | -1.10 | 0.61 | -0.68 | -0.38 | -2.99 | -0.03 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.56

- Top 1% of name-days: -196% of the gross P&L (19% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.04% against 0.95%).
- Against the market: long side 0.21% a year (Sharpe 0.20), short side 0.75% (Sharpe 0.41; positive = its names lagged the market); long share 22%. Raw: long 8.08%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.28% | -0.33 | 0.25 |
| mid | 78% | 0.74% | 0.70 | 0.32 |
| high | 51% | 0.49% | 0.47 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.181% | -19.1% | 2014 |
| TSLA@2010-06-29 | TSLA | -0.118% | -12.4% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.078% | -8.2% | 525 |
| MNK@2013-07-01 | MNK | 0.074% | 7.8% | 1302 |
| MDR@2004-01-02 | MDR | 0.068% | 7.2% | 1576 |
| AAPL@2004-01-02 | AAPL | -0.068% | -7.1% | 2517 |
| SAI@2006-10-13 | LDOS | -0.063% | -6.7% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.060% | 6.3% | 885 |
| HLF@2004-12-16 | HLF | -0.054% | -5.7% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.051% | -5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00512 | 281.1% | -1.4405% | -15.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00552 | 74.6% | -0.4118% | -4.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00563 | 61.6% | -0.3466% | -3.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00495 | 69.6% | -0.3449% | -3.6% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | -0.00835 | -35.3% | 0.2949% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00092 | 295.4% | 0.2723% | 2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2579% | -2.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00206 | 124.5% | -0.2566% | -2.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00494 | -51.5% | 0.2542% | 2.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00205 | 121.7% | -0.2500% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -493% of the gross P&L (33% of the absolute contributions); top 10 names: -107%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.87% against 0.77%).
- Against the market: long side -0.13% a year (Sharpe -0.09), short side 0.90% (Sharpe 0.34; positive = its names lagged the market); long share -16%. Raw: long 7.79%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.08% | 0.06 | 0.25 |
| mid | -6% | -0.05% | -0.03 | 0.31 |
| high | 96% | 0.74% | 0.50 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.154% | -20.0% | 2409 |
| SRNE@2013-10-25 | SRNE | 0.124% | 16.1% | 878 |
| TGTX@2013-05-30 | TGTX | -0.109% | -14.1% | 1559 |
| AVII@2004-01-02 | SRPT | -0.104% | -13.5% | 2303 |
| MRNA@2018-12-07 | MRNA | -0.104% | -13.5% | 515 |
| HLF@2004-12-16 | HLF | -0.102% | -13.2% | 2492 |
| CMTL@2004-01-02 | CMTL | -0.099% | -12.8% | 2492 |
| TSLA@2010-06-29 | TSLA | -0.097% | -12.6% | 2492 |
| RETA@2016-05-26 | RETA | -0.094% | -12.2% | 821 |
| ATRA@2014-10-16 | ATRA | -0.091% | -11.8% | 1554 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00618 | 134.8% | -0.8328% | -10.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00509 | 124.5% | -0.6338% | -8.2% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00827 | 69.6% | -0.5758% | -7.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00695 | 74.6% | -0.5188% | -6.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00692 | 73.9% | -0.5110% | -6.6% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00640 | -78.8% | 0.5046% | 6.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00678 | 72.0% | -0.4883% | -6.3% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00799 | -60.9% | 0.4862% | 6.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00799 | 57.0% | -0.4556% | -5.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00666 | 68.1% | -0.4531% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.03 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **42,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
