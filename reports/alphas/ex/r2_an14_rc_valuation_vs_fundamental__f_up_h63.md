# r2_an14_rc_valuation_vs_fundamental__f_up_h63

As f_up, DECAY 63.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.82 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 114% / 16% / 39% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0048 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.73 | 0.47 |
| residual Sharpe after momentum and reversal | 0.72 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.59 |
| rank IC x 100 | -0.13 | 0.17 |
| IC t-stat | -0.99 | 1.52 |
| P&L t-stat, gross, unsmoothed | 2.38 | 1.65 |
| Sharpe, gross, best-net half-life | 0.84 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.84 | **0.72** | 0.11 | 0.01 | 0.13 |
| unsmoothed (h0) | 0.73 | 0.69 | 0.09 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.10 | 0.13 | -0.07 | 0.11 | 0.29 | -0.05 | -0.05 | 0.19 | -0.13 | -0.06 | -0.01 | -0.00 | 0.05 | 0.20 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.73 | 0.08% | 0.73% | 5.8% |
| 2 | 0.13 | 0.68 | 0.19% | 0.56% | 4.4% |
| 5 | 0.22 | 0.71 | 0.32% | 0.48% | 3.8% |
| 10 | 0.22 | 0.68 | 0.33% | 0.43% | 3.4% |
| 20 | 0.19 | 0.63 | 0.27% | 0.38% | 3.0% |
| 40 | 0.33 | 0.75 | 0.45% | 0.33% | 2.7% |
| 60 | 0.43 | 0.84 | 0.58% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.12 | -0.16 | -0.14 | -0.14 | -0.15 | -0.14 | -0.15 | -0.14 | -0.12 | -0.12 | -0.12 | -0.12 | -0.13 | -0.12 | -0.13 | -0.14 | -0.13 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.57 | 0.07 | 1.49 | 0.74 | 0.57 | 0.07 |
| 2013 | 0.20 | 1.45 | 0.89 | 1.96 | 1.10 | 1.45 | 0.89 |
| 2014 | -0.13 | 0.73 | 0.17 | 1.22 | 0.32 | 0.73 | 0.17 |
| 2015 | -0.21 | 0.14 | -0.36 | 0.89 | 0.19 | 0.14 | -0.36 |
| 2016 | 0.25 | -0.47 | -0.86 | -0.84 | -1.47 | -0.47 | -0.86 |
| 2017 | -0.88 | -0.47 | -0.89 | -0.71 | -1.53 | -0.47 | -0.89 |
| 2018 | -0.19 | 1.19 | 0.81 | 0.88 | 0.29 | 1.19 | 0.81 |
| 2019 | -0.40 | 1.34 | 0.93 | 1.11 | 0.50 | 1.34 | 0.93 |
| 2020 | -0.16 | 0.88 | 0.57 | 0.47 | -0.06 | 0.88 | 0.57 |
| 2021 | -0.14 | 2.86 | 2.48 | 1.75 | 1.14 | 2.86 | 2.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.84

- Top 1% of name-days: 114% of the gross P&L (16% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.10% against 1.14%).
- Against the market: long side 0.71% a year (Sharpe 0.48), short side 0.43% (Sharpe 0.55; positive = its names lagged the market); long share 62%. Raw: long 8.58%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.07% | -0.09 | 0.19 |
| mid | 34% | 0.39% | 0.47 | 0.32 |
| high | 72% | 0.82% | 0.74 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.096% | 8.4% | 985 |
| CVNA@2017-04-28 | CVNA | 0.071% | 6.2% | 903 |
| SQ@2015-11-19 | SQ | 0.056% | 4.9% | 1279 |
| AMD@2004-01-02 | AMD | 0.054% | 4.7% | 1532 |
| NFLX@2004-01-02 | NFLX | 0.047% | 4.1% | 2517 |
| GME@2004-01-02 | GME | 0.045% | 4.0% | 2285 |
| CMG@2006-01-26 | CMG | 0.041% | 3.6% | 2517 |
| GPRO@2014-06-26 | GPRO | -0.039% | -3.5% | 1244 |
| RNG@2013-09-27 | RNG | 0.039% | 3.4% | 1616 |
| TSLA@2010-06-29 | TSLA | 0.039% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00200 | 120.1% | 0.2406% | 2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00180 | 124.5% | 0.2246% | 2.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00300 | 73.9% | 0.2217% | 1.9% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00275 | 74.6% | 0.2055% | 1.8% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00327 | 62.5% | 0.2047% | 1.8% |  |
| 2018-09-06 | ARWR@2004-09-03 | ARWR | 0.00530 | 37.5% | 0.1989% | 1.7% |  |
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.00747 | 24.0% | 0.1794% | 1.6% |  |
| 2018-07-27 | TWTR@2013-11-07 | TWTR | 0.00859 | -20.5% | -0.1765% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00145 | 121.7% | 0.1763% | 1.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00182 | 96.0% | 0.1751% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 229% of the gross P&L (20% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.10% against 1.06%).
- Against the market: long side 0.68% a year (Sharpe 0.37), short side 0.36% (Sharpe 0.35; positive = its names lagged the market); long share 66%. Raw: long 8.22%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.20% | 0.26 | 0.17 |
| mid | 26% | 0.28% | 0.30 | 0.30 |
| high | 55% | 0.58% | 0.49 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.085% | 8.0% | 2468 |
| TWTR@2013-11-07 | TWTR | 0.073% | 6.9% | 1754 |
| MTSI@2012-03-15 | MTSI | -0.067% | -6.3% | 1674 |
| MU@2004-01-02 | MU | 0.061% | 5.7% | 2468 |
| GGC@2004-01-02 |  | 0.059% | 5.6% | 1175 |
| ARWR@2004-09-03 | ARWR | 0.057% | 5.4% | 1429 |
| BRKS@2004-01-02 | AZTA | 0.056% | 5.3% | 2468 |
| CVNA@2017-04-28 | CVNA | 0.053% | 5.0% | 903 |
| CMC@2004-01-02 | CMC | 0.052% | 4.9% | 2468 |
| NVCR@2015-10-02 | NVCR | 0.050% | 4.7% | 1067 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-10-27 | FSLR@2006-11-17 | FSLR | 0.01739 | 20.3% | 0.3538% | 3.3% |  |
| 2018-02-07 | MTSI@2012-03-15 | MTSI | 0.00920 | -36.7% | -0.3377% | -3.2% |  |
| 2012-01-13 | GGC@2004-01-02 | GGC | 0.00878 | 34.5% | 0.3031% | 2.9% |  |
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.01190 | 24.0% | 0.2860% | 2.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00210 | 124.5% | 0.2614% | 2.5% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00367 | -71.0% | -0.2608% | -2.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00235 | 108.3% | 0.2546% | 2.4% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | 0.00576 | -41.2% | -0.2375% | -2.2% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00278 | -74.4% | -0.2064% | -1.9% |  |
| 2018-04-26 | NVCR@2015-10-02 | NVCR | 0.01788 | 9.7% | 0.1740% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.22 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **90,001**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
