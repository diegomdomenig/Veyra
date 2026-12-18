# r2_ma25_release_day_return_seasonality__ext_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (PPI, retail sales and the advance GDP estimate as further kinds, on their eves too).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.20 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.12 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -840% / 11% / 74% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.36 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | -0.11 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.34 | -0.47 |
| residual Sharpe after momentum and reversal | -0.20 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | -0.03 |
| rank IC x 100 | 0.19 | 0.24 |
| IC t-stat | 2.36 | 2.14 |
| P&L t-stat, gross, unsmoothed | -1.04 | -1.45 |
| Sharpe, gross, best-net half-life | 0.04 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.34 |
| best-net half-life | 10 | 10 |
| style R² | 0.41 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.04 | **-0.20** | 0.22 | -0.02 | 0.39 |
| unsmoothed (h0) | -0.34 | -0.48 | 0.17 | -0.08 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | 0.10 | 0.09 | -0.07 | -0.05 | 0.57 | 0.03 | 0.31 | 0.19 | -0.24 | -0.29 | -0.19 | -0.22 | 0.18 | 0.41 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.52 | -0.34 | -5.39% | 4.69% | 37.2% |
| 2 | -0.38 | 0.00 | -0.60% | 0.35% | 2.8% |
| 5 | -0.31 | 0.04 | -0.49% | 0.31% | 2.4% |
| 10 | -0.29 | 0.04 | -0.46% | 0.28% | 2.2% |
| 20 | -0.29 | 0.03 | -0.46% | 0.26% | 2.0% |
| 40 | -0.33 | -0.00 | -0.50% | 0.24% | 1.9% |
| 60 | -0.35 | -0.03 | -0.53% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.27 | 0.18 | 0.22 | 0.24 | 0.31 | 0.28 | 0.20 | 0.23 | 0.23 | 0.23 | 0.27 | 0.28 | 0.25 | 0.18 | 0.24 | 0.30 | 0.22 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.54 | 0.14 | 0.93 | -3.02 | 0.54 | 0.14 |
| 2013 | -0.00 | -1.42 | -1.92 | -0.07 | -4.94 | -1.42 | -1.92 |
| 2014 | -0.03 | -1.34 | -1.76 | -1.54 | -5.84 | -1.34 | -1.76 |
| 2015 | 0.15 | 0.80 | 0.37 | 0.33 | -4.28 | 0.80 | 0.37 |
| 2016 | 0.02 | -0.06 | -0.48 | -0.69 | -4.63 | -0.06 | -0.48 |
| 2017 | 0.40 | 0.71 | 0.33 | -0.26 | -3.99 | 0.71 | 0.33 |
| 2018 | 0.44 | 0.57 | 0.24 | 0.26 | -3.27 | 0.57 | 0.24 |
| 2019 | 0.01 | -0.23 | -0.47 | -0.39 | -3.12 | -0.23 | -0.47 |
| 2020 | 0.31 | -0.11 | -0.37 | -1.32 | -3.11 | -0.11 | -0.37 |
| 2021 | 0.37 | 0.59 | 0.28 | 0.22 | -3.20 | 0.59 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.04

- Top 1% of name-days: -840% of the gross P&L (11% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.19% against 0.07%).
- Against the market: long side 0.44% a year (Sharpe 0.49), short side -0.36% (Sharpe -0.36; positive = its names lagged the market); long share 600%. Raw: long 8.30%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -113% | -0.08% | -0.08 | 0.32 |
| mid | 126% | 0.09% | 0.10 | 0.33 |
| high | 87% | 0.06% | 0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.036% | -51.1% | 623 |
| WDC@2004-01-02 | WDC | -0.035% | -49.0% | 2517 |
| GME@2004-01-02 | GME | -0.033% | -47.5% | 2285 |
| NTLA@2016-05-06 | NTLA | 0.033% | 46.9% | 734 |
| ENPH@2012-03-30 | ENPH | 0.032% | 45.6% | 758 |
| SM@2004-01-02 | SM | 0.032% | 45.2% | 2307 |
| PRTA@2012-12-21 | PRTA | -0.031% | -44.1% | 1591 |
| MPWR@2004-11-19 | MPWR | 0.031% | 43.9% | 2517 |
| CLR@2007-05-15 | CLR | 0.030% | 42.3% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.029% | 41.5% | 1277 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00112 | 193.5% | 0.2168% | 30.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00125 | 171.6% | -0.2139% | -30.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00104 | 145.0% | -0.1514% | -21.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00085 | 151.2% | 0.1292% | 18.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1284% | -18.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00084 | 146.0% | -0.1223% | -17.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00067 | 172.2% | 0.1160% | 16.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00107 | 108.0% | -0.1158% | -16.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00119 | 92.4% | 0.1104% | 15.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00080 | 134.8% | -0.1077% | -15.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 159% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.40% against -0.51%).
- Against the market: long side 0.05% a year (Sharpe 0.06), short side -0.56% (Sharpe -0.62; positive = its names lagged the market); long share -9%. Raw: long 5.39%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | -0.09% | -0.11 | 0.24 |
| mid | 48% | -0.25% | -0.31 | 0.25 |
| high | 34% | -0.17% | -0.19 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | -0.040% | 7.9% | 1212 |
| CRC@2014-12-01 | CRC | -0.033% | 6.5% | 468 |
| WDC@2004-01-02 | WDC | -0.033% | 6.5% | 1916 |
| SM@2004-01-02 | SM | 0.033% | -6.4% | 1758 |
| CTRN@2005-05-18 | CTRN | 0.032% | -6.2% | 1916 |
| NTLA@2016-05-06 | NTLA | 0.030% | -5.9% | 553 |
| STRP@2013-08-01 |  | 0.029% | -5.7% | 189 |
| ITCI@2014-01-31 | ITCI | 0.028% | -5.5% | 969 |
| PLUG@2004-01-02 | PLUG | 0.026% | -5.0% | 286 |
| PCR@2004-01-02 | TPC | -0.025% | 5.0% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00114 | 193.5% | 0.2201% | -4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2084% | 4.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00127 | 151.2% | 0.1919% | -3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1395% | 2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1341% | 2.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00109 | 119.6% | -0.1309% | 2.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00120 | 92.4% | 0.1113% | -2.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00101 | 108.0% | -0.1087% | 2.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00113 | 89.7% | -0.1015% | 2.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00108 | 92.5% | -0.0998% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.34 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **54,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
