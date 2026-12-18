# r2_fc1_growth_accel_sur__z

The main score, winsorised z-score instead of rank (weights the tails).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -31% / 15% / 4% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.05 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 4.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / -0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.39 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.39 |
| residual Sharpe after momentum and reversal | 0.48 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.40 |
| rank IC x 100 | 0.29 | 0.33 |
| IC t-stat | 4.05 | 3.91 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.15 |
| Sharpe, gross, best-net half-life | 0.61 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.48** | 0.29 | -0.00 | 0.41 |
| unsmoothed (h0) | 0.57 | 0.50 | 0.17 | -0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.12 | 0.07 | -0.02 | 0.01 | -0.05 | 0.59 | -0.03 | 0.10 | 0.16 | -0.19 | -0.20 | -0.14 | -0.08 | 0.21 | 0.41 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.57 | -0.33% | 1.01% | 8.0% |
| 2 | -0.21 | 0.37 | -0.35% | 0.72% | 5.7% |
| 5 | -0.16 | 0.31 | -0.29% | 0.60% | 4.8% |
| 10 | -0.02 | 0.39 | -0.04% | 0.51% | 4.0% |
| 20 | 0.13 | 0.50 | 0.26% | 0.45% | 3.6% |
| 40 | 0.26 | 0.59 | 0.53% | 0.41% | 3.2% |
| 60 | 0.30 | 0.61 | 0.62% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.27 | 0.26 | 0.26 | 0.25 | 0.27 | 0.26 | 0.26 | 0.27 | 0.26 | 0.27 | 0.26 | 0.27 | 0.25 | 0.26 | 0.27 | 0.24 | 0.27 | 0.29 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.76 | 1.37 | 0.61 | -0.30 | 1.76 | 1.37 |
| 2013 | 0.41 | 0.95 | 0.48 | 0.71 | -0.40 | 0.95 | 0.48 |
| 2014 | 0.20 | 1.51 | 1.05 | 0.69 | -0.47 | 1.51 | 1.05 |
| 2015 | 0.39 | 0.95 | 0.64 | 1.38 | 0.58 | 0.95 | 0.64 |
| 2016 | 0.33 | -0.80 | -1.17 | 0.02 | -1.01 | -0.80 | -1.17 |
| 2017 | 0.22 | 1.98 | 1.58 | 1.32 | 0.35 | 1.98 | 1.58 |
| 2018 | 0.53 | -0.93 | -1.34 | 1.09 | 0.19 | -0.93 | -1.34 |
| 2019 | 0.20 | 0.18 | -0.17 | 0.51 | -0.39 | 0.18 | -0.17 |
| 2020 | 0.12 | -0.28 | -0.46 | -0.47 | -0.93 | -0.28 | -0.46 |
| 2021 | 0.58 | 2.32 | 2.03 | 1.30 | 0.57 | 2.32 | 2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: -31% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.25% against 1.26%).
- Against the market: long side 1.43% a year (Sharpe 1.03), short side -0.19% (Sharpe -0.15; positive = its names lagged the market); long share 115%. Raw: long 9.30%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.04 | 0.31 |
| mid | 53% | 0.66% | 0.62 | 0.34 |
| high | 44% | 0.55% | 0.55 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.109% | 8.7% | 973 |
| EDMC@2009-10-02 | EDMC | 0.084% | 6.7% | 125 |
| TSLA@2010-06-29 | TSLA | 0.080% | 6.3% | 2305 |
| GME@2004-01-02 | GME | -0.054% | -4.3% | 2285 |
| SGMS@2004-01-02 | SGMS | -0.051% | -4.0% | 2517 |
| NEWR@2014-12-12 | NEWR | -0.046% | -3.6% | 1421 |
| GTXw@2018-09-17 | GTX | -0.041% | -3.2% | 98 |
| SQ@2015-11-19 | SQ | 0.037% | 3.0% | 1111 |
| W@2014-10-02 | W | -0.034% | -2.7% | 1474 |
| EXTR@2004-01-02 | EXTR | -0.034% | -2.7% | 878 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00443 | 62.5% | 0.2769% | 2.2% |  |
| 2015-01-13 | ECOM@2013-05-23 | ECOM | -0.00462 | -53.5% | 0.2475% | 2.0% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.00463 | 46.3% | -0.2144% | -1.7% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00346 | 61.5% | -0.2124% | -1.7% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00439 | 43.1% | 0.1892% | 1.5% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00482 | 37.5% | 0.1805% | 1.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00256 | -69.4% | -0.1777% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00177 | 98.0% | 0.1738% | 1.4% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00365 | -46.8% | 0.1710% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00112 | 151.2% | 0.1697% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -35% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.90% against 0.92%).
- Against the market: long side 1.03% a year (Sharpe 0.90), short side -0.10% (Sharpe -0.08; positive = its names lagged the market); long share 110%. Raw: long 8.89%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.56% | 0.68 | 0.30 |
| mid | 27% | 0.25% | 0.28 | 0.33 |
| high | 12% | 0.11% | 0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.067% | 7.2% | 508 |
| FLGT@2016-09-29 | FLGT | 0.051% | 5.5% | 402 |
| EDMC@2009-10-02 | EDMC | 0.045% | 4.8% | 120 |
| BBBY@2004-01-02 | BBBY | -0.041% | -4.4% | 2327 |
| YELL@2004-01-02 | YRCW | -0.040% | -4.3% | 1300 |
| UNFI@2004-01-02 | UNFI | -0.038% | -4.1% | 2299 |
| SIG@2004-11-16 | SIG | 0.035% | 3.8% | 2267 |
| ERI@2014-09-22 | CZR | 0.035% | 3.8% | 1077 |
| BLNK@2018-02-14 | BLNK | -0.035% | -3.7% | 295 |
| CWEI@2004-01-02 |  | 0.034% | 3.7% | 988 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00290 | 151.2% | 0.4380% | 4.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00289 | 98.0% | 0.2832% | 3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00136 | 168.1% | -0.2280% | -2.5% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00385 | 52.1% | -0.2007% | -2.2% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00451 | 42.6% | 0.1921% | 2.1% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00343 | 45.4% | -0.1558% | -1.7% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00266 | -53.9% | -0.1433% | -1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00125 | 114.4% | 0.1429% | 1.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00260 | 52.7% | 0.1372% | 1.5% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | -0.00337 | -40.6% | 0.1369% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.31 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **57,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
