# r2_nw73_stale_news_fade__1530

[1530] articles known by 15:30 of t (final version known by then), not earnings, |z1530[t]| >= 0.75: -z1530[t] x their mean staleness at row t, then -z[t] x the same staleness decayed over t+1 .. t+4.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.11 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.27 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 21% / -1% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.32% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.27 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.12 | -0.15 |
| residual Sharpe after momentum and reversal | 0.11 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.25 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.73 | 1.36 |
| P&L t-stat, gross, unsmoothed | -0.41 | -0.51 |
| Sharpe, gross, best-net half-life | 0.16 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.30 | **0.11** | -0.16 | 0.25 | 0.28 |
| unsmoothed (h0) | -0.12 | -0.46 | -0.04 | 0.55 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.32 | 0.03 | -0.12 | 0.06 | 0.14 | -0.46 | -0.28 | -0.19 | -0.23 | 0.24 | 0.28 | 0.18 | 0.21 | -0.15 | 0.42 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | -0.12 | -10.75% | 9.86% | 78.2% |
| 2 | -1.44 | -0.08 | -5.27% | 4.72% | 37.5% |
| 5 | -0.93 | 0.11 | -2.71% | 2.80% | 22.2% |
| 10 | -0.53 | 0.27 | -1.34% | 1.78% | 14.1% |
| 20 | -0.31 | 0.30 | -0.71% | 1.14% | 9.1% |
| 40 | -0.29 | 0.19 | -0.63% | 0.80% | 6.3% |
| 60 | -0.26 | 0.16 | -0.58% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.00 | -0.06 | -0.07 | -0.05 | -0.04 | -0.01 | 0.04 | 0.06 | 0.07 | 0.05 | -0.00 | -0.03 | -0.07 | -0.02 | -0.04 | -0.01 | -0.04 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.31 | -0.48 | 1.24 | -1.07 | 0.37 | -0.12 |
| 2013 | -0.05 | -0.16 | -1.00 | -1.71 | -4.73 | -0.25 | -0.78 |
| 2014 | 0.28 | 0.24 | -0.49 | 0.64 | -1.92 | 0.36 | -0.14 |
| 2015 | 0.04 | -0.68 | -1.31 | 0.25 | -1.53 | -1.02 | -1.46 |
| 2016 | 0.15 | 2.36 | 1.67 | 0.61 | -1.33 | 2.74 | 2.26 |
| 2017 | 0.14 | -1.24 | -1.93 | -1.05 | -3.20 | -1.83 | -2.32 |
| 2018 | 0.10 | -0.01 | -0.73 | 0.37 | -1.99 | -0.62 | -1.08 |
| 2019 | -0.12 | 0.49 | -0.25 | -1.79 | -3.81 | 0.23 | -0.27 |
| 2020 | 0.35 | 0.71 | 0.36 | 0.62 | -0.67 | 0.64 | 0.37 |
| 2021 | 0.07 | 0.55 | -0.08 | -0.96 | -2.60 | 0.44 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.30

- Top 1% of name-days: 124% of the gross P&L (21% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.59% against 0.68%).
- Against the market: long side 0.15% a year (Sharpe 0.08), short side 0.53% (Sharpe 0.30; positive = its names lagged the market); long share 22%. Raw: long 8.01%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.26% | -0.28 | 0.19 |
| mid | 12% | 0.08% | 0.07 | 0.32 |
| high | 127% | 0.86% | 0.61 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROKU@2017-09-28 | ROKU | 0.089% | 13.1% | 819 |
| MDCO@2004-01-02 |  | -0.073% | -10.8% | 2034 |
| DVAX@2004-02-19 | DVAX | -0.073% | -10.7% | 901 |
| PBYI@2012-10-19 | PBYI | 0.065% | 9.5% | 1848 |
| OIS@2004-01-02 | OIS | -0.061% | -9.0% | 2075 |
| SGRY@2015-10-01 | SGRY | -0.059% | -8.7% | 463 |
| GMCR@2004-01-02 |  | 0.052% | 7.6% | 1068 |
| PTCT@2013-06-20 | PTCT | 0.049% | 7.3% | 1826 |
| HRTX@2014-01-23 | HRTX | 0.049% | 7.2% | 1583 |
| COUP@2016-10-06 | COUP | -0.047% | -6.9% | 1021 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00697 | 61.6% | -0.4297% | -6.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00783 | 51.7% | 0.4046% | 6.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00544 | 71.9% | 0.3914% | 5.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00131 | 295.4% | 0.3859% | 5.7% |  |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | 0.02826 | 13.2% | 0.3739% | 5.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00371 | 97.6% | 0.3617% | 5.3% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | -0.03120 | 11.2% | -0.3487% | -5.1% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.01595 | -21.1% | -0.3359% | -4.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00385 | -82.8% | 0.3188% | 4.7% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00324 | 87.0% | 0.2818% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 273% of the gross P&L (17% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.74% against -0.65%).
- Against the market: long side -1.71% a year (Sharpe -0.44), short side 1.07% (Sharpe 0.28; positive = its names lagged the market); long share 267%. Raw: long 6.15%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | -0.66% | -0.26 | 0.16 |
| mid | 2% | -0.01% | -0.00 | 0.28 |
| high | -4% | 0.03% | 0.01 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | -0.225% | 34.7% | 497 |
| CLVS@2011-11-16 | CLVS | -0.206% | 31.8% | 344 |
| PTCT@2013-06-20 | PTCT | 0.203% | -31.3% | 333 |
| AERI@2013-10-25 | AERI | -0.195% | 30.1% | 203 |
| GBT@2015-08-12 | GBT | 0.182% | -28.1% | 264 |
| HRTX@2014-01-23 | HRTX | 0.175% | -27.0% | 176 |
| INSY@2013-05-02 | INSY | -0.144% | 22.2% | 232 |
| MDXG@2013-04-25 | MDXG | -0.141% | 21.7% | 221 |
| SQ@2015-11-19 | SQ | -0.140% | 21.7% | 534 |
| SPWRA@2008-09-30 | SPWR | 0.138% | -21.3% | 536 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02103 | 77.5% | 1.6303% | -25.2% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.02145 | 72.0% | -1.5453% | 23.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.02492 | 52.9% | 1.3183% | -20.4% |  |
| 2018-06-19 | PTCT@2013-06-20 | PTCT | -0.04055 | -30.6% | 1.2400% | -19.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.02135 | 57.0% | 1.2166% | -18.8% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.01753 | 68.1% | -1.1934% | 18.5% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | 0.04173 | 28.3% | 1.1819% | -18.3% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.03102 | 35.7% | 1.1064% | -17.1% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.02199 | -49.7% | 1.0923% | -16.9% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | 0.03320 | 32.6% | 1.0827% | -16.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.05 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **84,121**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
