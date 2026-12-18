# r2_ps3_rev_open_to_open__cc1

Benchmark: minus the close-to-close residual return of t-1 over sigma (what PS3 must beat on the close panel).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.38 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 13% / -4% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 21.3% |
| cost-model cost a year | 7.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.36% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.18 |
| residual Sharpe after momentum and reversal | 0.38 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.66 |
| rank IC x 100 | -0.02 | 0.01 |
| IC t-stat | -0.12 | 0.05 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.61 |
| Sharpe, gross, best-net half-life | 0.32 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.20 |
| best-net half-life | 40 | 40 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.38** | -0.11 | 0.99 | 0.83 |
| unsmoothed (h0) | 0.48 | -0.07 | 0.02 | 0.51 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.34 | -0.01 | -0.10 | 0.07 | 0.20 | -0.60 | -0.46 | -0.23 | -0.33 | 0.27 | 0.36 | 0.25 | 0.25 | -0.14 | 0.71 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.44 | 0.48 | -15.79% | 16.91% | 134.2% |
| 2 | -1.91 | 0.81 | -7.27% | 10.12% | 80.3% |
| 5 | -0.94 | 0.82 | -3.83% | 6.91% | 54.9% |
| 10 | -0.51 | 0.77 | -2.11% | 5.04% | 40.0% |
| 20 | -0.35 | 0.58 | -1.46% | 3.66% | 29.0% |
| 40 | -0.34 | 0.32 | -1.51% | 2.68% | 21.3% |
| 60 | -0.38 | 0.17 | -1.74% | 2.28% | 18.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.00 | 0.14 | -0.19 | -0.14 | 0.01 | -0.03 | -0.01 | -0.22 | -0.11 | 0.09 | 0.09 | 0.14 | -0.14 | -0.12 | 0.03 | 0.04 | 0.01 | -0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.03 | -1.50 | 2.61 | -8.10 | 1.58 | 0.68 |
| 2013 | 0.06 | 1.46 | -2.90 | 1.21 | -12.08 | 0.14 | -1.07 |
| 2014 | -0.53 | -0.40 | -2.91 | -1.99 | -11.65 | -0.62 | -1.47 |
| 2015 | 0.21 | 0.20 | -2.16 | 0.57 | -7.22 | -1.25 | -1.86 |
| 2016 | -0.29 | 0.18 | -2.57 | 0.37 | -7.38 | 1.45 | 0.46 |
| 2017 | 0.01 | 1.22 | -2.13 | 0.41 | -9.60 | 0.33 | -0.66 |
| 2018 | 0.39 | 1.29 | -1.81 | 1.91 | -7.44 | -0.34 | -1.21 |
| 2019 | -0.62 | 0.31 | -2.49 | -1.24 | -10.22 | 1.39 | 0.52 |
| 2020 | 0.37 | 1.87 | 1.11 | 1.30 | -1.38 | 0.58 | 0.27 |
| 2021 | -0.33 | 0.49 | -0.90 | -0.17 | -4.56 | 0.40 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 86% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.43% against 3.33%).
- Against the market: long side 1.86% a year (Sharpe 0.83), short side 1.49% (Sharpe 0.75; positive = its names lagged the market); long share 56%. Raw: long 9.72%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.55% | 0.38 | 0.34 |
| mid | 43% | 1.42% | 0.90 | 0.34 |
| high | 41% | 1.36% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -1.4% | 2285 |
| AVII@2004-01-02 | SRPT | -0.046% | -1.4% | 2328 |
| ICPT@2012-10-11 | ICPT | -0.038% | -1.1% | 2014 |
| INSM@2004-01-02 | INSM | 0.038% | 1.1% | 2055 |
| IPOA@2017-09-29 | SPCE | -0.033% | -1.0% | 545 |
| BZH@2004-01-02 | BZH | 0.032% | 1.0% | 2307 |
| MGNX@2013-10-10 | MGNX | 0.029% | 0.9% | 1742 |
| CLF@2004-01-02 | CLF | -0.028% | -0.9% | 2223 |
| CVI@2007-10-23 | CVI | -0.027% | -0.8% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.026% | -0.8% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00224 | 199.7% | -0.4471% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00146 | 281.1% | -0.4095% | -1.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00662 | -41.2% | 0.2727% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00156 | 171.6% | 0.2682% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00183 | 134.8% | -0.2462% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00204 | 95.2% | -0.1947% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00140 | 130.4% | 0.1820% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00127 | 140.1% | 0.1786% | 0.5% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00549 | -29.0% | 0.1590% | 0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00231 | 67.9% | -0.1568% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.38% against 1.38%).
- Against the market: long side 0.65% a year (Sharpe 0.41), short side 0.73% (Sharpe 0.52; positive = its names lagged the market); long share 47%. Raw: long 8.53%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.48% | 0.41 | 0.34 |
| mid | 35% | 0.48% | 0.37 | 0.34 |
| high | 31% | 0.42% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.092% | -6.7% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.034% | -2.5% | 2013 |
| ZAGG@2009-11-10 | ZAGG | 0.030% | 2.2% | 1087 |
| LCI@2004-01-02 | LCI | 0.029% | 2.1% | 1639 |
| WATT@2014-03-28 | WATT | 0.028% | 2.0% | 669 |
| ACHC@2011-11-01 | ACHC | 0.026% | 1.9% | 2266 |
| BWS@2004-01-02 | CAL | 0.026% | 1.9% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.025% | 1.8% | 1491 |
| HOLI@2008-08-01 | HOLI | 0.025% | 1.8% | 2390 |
| OSTK@2004-01-02 | OSTK | -0.024% | -1.8% | 2180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00092 | 281.1% | -0.2575% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2205% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00111 | 168.1% | 0.1865% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00095 | 193.5% | 0.1845% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1765% | 1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00163 | 103.9% | -0.1693% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1551% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00085 | 145.0% | 0.1234% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1227% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00121 | 92.7% | -0.1122% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.05 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **6,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
