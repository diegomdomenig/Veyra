# r2_pa20_midspectrum_pc_flow__n5

PA20 on 5-session factor returns (n = 5).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6946% / 16% / 772% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.88 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.43 |
| residual Sharpe after momentum and reversal | 0.01 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.05 |
| rank IC x 100 | -0.01 | -0.03 |
| IC t-stat | -0.20 | -0.38 |
| P&L t-stat, gross, unsmoothed | -1.14 | -1.31 |
| Sharpe, gross, best-net half-life | 0.01 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.01** | 0.19 | -0.11 | 0.25 |
| unsmoothed (h0) | -0.36 | 0.07 | -0.05 | -0.21 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.17 | 0.00 | 0.04 | -0.04 | -0.09 | 0.42 | 0.18 | 0.09 | 0.24 | -0.14 | -0.22 | -0.09 | -0.12 | 0.08 | 0.26 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.15 | -0.36 | -8.45% | 7.61% | 60.4% |
| 2 | -3.11 | -0.48 | -5.35% | 4.28% | 33.9% |
| 5 | -2.39 | -0.47 | -4.11% | 3.06% | 24.3% |
| 10 | -1.94 | -0.45 | -3.31% | 2.30% | 18.2% |
| 20 | -1.42 | -0.31 | -2.49% | 1.70% | 13.5% |
| 40 | -0.96 | -0.13 | -1.77% | 1.28% | 10.2% |
| 60 | -0.69 | 0.01 | -1.34% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | 0.00 | -0.05 | -0.08 | 0.02 | 0.03 | 0.03 | -0.01 | 0.03 | 0.07 | 0.08 | 0.08 | 0.14 | 0.11 | 0.06 | 0.02 | -0.03 | -0.10 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.63 | -1.53 | -1.07 | -7.76 | -0.63 | -1.53 |
| 2013 | -0.10 | 1.34 | 0.44 | -0.55 | -7.81 | 1.34 | 0.44 |
| 2014 | 0.28 | -0.02 | -0.84 | 0.53 | -5.34 | -0.02 | -0.84 |
| 2015 | 0.02 | 1.17 | 0.42 | -0.08 | -6.19 | 1.17 | 0.42 |
| 2016 | -0.07 | -1.63 | -2.60 | -1.02 | -6.57 | -1.63 | -2.60 |
| 2017 | 0.02 | 0.28 | -0.62 | 0.61 | -5.66 | 0.28 | -0.62 |
| 2018 | -0.28 | 2.52 | 1.78 | -1.11 | -7.26 | 2.52 | 1.78 |
| 2019 | 0.10 | -0.56 | -1.27 | -0.02 | -5.17 | -0.56 | -1.27 |
| 2020 | -0.14 | -1.05 | -1.51 | -0.85 | -3.52 | -1.05 | -1.51 |
| 2021 | 0.19 | -0.40 | -0.99 | 0.02 | -3.74 | -0.40 | -0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -6946% of the gross P&L (16% of the absolute contributions); top 10 names: 772%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.26% against 0.02%).
- Against the market: long side -0.24% a year (Sharpe -0.17), short side 0.27% (Sharpe 0.19; positive = its names lagged the market); long share -775%. Raw: long 7.62%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1193% | 0.24% | 0.23 | 0.36 |
| mid | -904% | -0.18% | -0.17 | 0.34 |
| high | -189% | -0.04% | -0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.061% | -298.7% | 2013 |
| MRTX@2013-07-15 | MRTX | 0.056% | 275.0% | 1107 |
| GME@2004-01-02 | GME | 0.053% | 261.0% | 2283 |
| SDRL@2010-04-15 | SDRL | 0.048% | 238.2% | 1150 |
| NVAX@2004-01-02 | NVAX | -0.047% | -228.8% | 958 |
| SRNE@2013-10-25 | SRNE | -0.045% | -221.8% | 875 |
| CWEI@2004-01-02 |  | 0.040% | 195.1% | 1340 |
| AQMS@2015-07-31 | AQMS | 0.038% | 186.5% | 125 |
| DVAX@2004-02-19 | DVAX | 0.038% | 185.2% | 996 |
| ENDP@2004-01-02 | ENDP | 0.037% | 180.6% | 1942 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00213 | 281.1% | -0.5996% | -295.3% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00883 | 37.8% | -0.3338% | -164.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00332 | 86.9% | 0.2888% | 142.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00095 | 295.4% | -0.2813% | -138.6% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00489 | -48.6% | -0.2374% | -116.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00173 | 134.8% | 0.2336% | 115.1% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00543 | -42.5% | 0.2310% | 113.8% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.00622 | 35.5% | 0.2212% | 108.9% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00683 | 31.8% | 0.2175% | 107.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00148 | 145.0% | -0.2141% | -105.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 119% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.54% against -0.59%).
- Against the market: long side -0.36% a year (Sharpe -0.32), short side -0.23% (Sharpe -0.20; positive = its names lagged the market); long share 60%. Raw: long 7.52%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -56% | 0.33% | 0.35 | 0.35 |
| mid | 97% | -0.57% | -0.66 | 0.34 |
| high | 59% | -0.35% | -0.42 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.040% | 6.7% | 1901 |
| AERI@2013-10-25 | AERI | -0.040% | 6.7% | 1719 |
| OMER@2009-10-08 | OMER | -0.038% | 6.5% | 1740 |
| WATT@2014-03-28 | WATT | -0.037% | 6.3% | 668 |
| PBYI@2012-10-19 | PBYI | -0.037% | 6.3% | 1950 |
| CVNA@2017-04-28 | CVNA | -0.033% | 5.6% | 900 |
| PLAY@2014-10-10 | PLAY | -0.029% | 5.0% | 1572 |
| NBIX@2004-01-02 | NBIX | 0.029% | -4.9% | 2433 |
| IMMU@2004-01-02 | IMMU | 0.029% | -4.9% | 900 |
| PTLA@2013-05-22 | PTLA | -0.028% | 4.7% | 1355 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2903% | 4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2277% | 3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00105 | 172.2% | 0.1805% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00104 | 168.1% | -0.1756% | 3.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1613% | 2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00086 | 145.0% | -0.1251% | 2.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00105 | 119.6% | -0.1251% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00091 | 134.8% | 0.1226% | -2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00095 | 120.1% | 0.1138% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00115 | 97.6% | 0.1123% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.03 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **36,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
