# r2_fc1_growth_accel_sur__z

The main score, winsorised z-score instead of rank (weights the tails).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 15% / 10% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / -0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.37 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.37 |
| residual Sharpe after momentum and reversal | 0.43 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.38 |
| rank IC x 100 | 0.28 | 0.33 |
| IC t-stat | 3.86 | 3.80 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.07 |
| Sharpe, gross, best-net half-life | 0.57 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.43** | 0.29 | 0.00 | 0.40 |
| unsmoothed (h0) | 0.54 | 0.46 | 0.17 | -0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.12 | 0.07 | -0.02 | 0.01 | -0.05 | 0.58 | -0.04 | 0.10 | 0.17 | -0.19 | -0.20 | -0.13 | -0.07 | 0.21 | 0.41 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.54 | -0.38% | 1.01% | 8.0% |
| 2 | -0.23 | 0.35 | -0.39% | 0.72% | 5.7% |
| 5 | -0.18 | 0.29 | -0.33% | 0.60% | 4.8% |
| 10 | -0.06 | 0.35 | -0.10% | 0.51% | 4.0% |
| 20 | 0.10 | 0.47 | 0.19% | 0.46% | 3.6% |
| 40 | 0.23 | 0.56 | 0.46% | 0.41% | 3.2% |
| 60 | 0.26 | 0.57 | 0.54% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.26 | 0.25 | 0.25 | 0.24 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.25 | 0.26 | 0.24 | 0.25 | 0.26 | 0.24 | 0.26 | 0.28 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 2.07 | 1.68 | 0.58 | -0.33 | 2.07 | 1.68 |
| 2013 | 0.39 | 0.76 | 0.29 | 0.54 | -0.57 | 0.76 | 0.29 |
| 2014 | 0.20 | 1.07 | 0.61 | 0.59 | -0.56 | 1.07 | 0.61 |
| 2015 | 0.38 | 0.87 | 0.56 | 1.19 | 0.39 | 0.87 | 0.56 |
| 2016 | 0.33 | -0.86 | -1.22 | -0.00 | -1.02 | -0.86 | -1.22 |
| 2017 | 0.24 | 2.13 | 1.74 | 1.39 | 0.42 | 2.13 | 1.74 |
| 2018 | 0.55 | -1.06 | -1.47 | 1.19 | 0.28 | -1.06 | -1.47 |
| 2019 | 0.17 | -0.06 | -0.41 | 0.40 | -0.50 | -0.06 | -0.41 |
| 2020 | 0.11 | -0.33 | -0.51 | -0.44 | -0.90 | -0.33 | -0.51 |
| 2021 | 0.57 | 2.50 | 2.21 | 1.29 | 0.56 | 2.50 | 2.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -40% of the gross P&L (15% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.17% against 1.17%).
- Against the market: long side 1.32% a year (Sharpe 0.95), short side -0.16% (Sharpe -0.13; positive = its names lagged the market); long share 114%. Raw: long 9.19%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.02 | 0.31 |
| mid | 56% | 0.66% | 0.61 | 0.34 |
| high | 45% | 0.53% | 0.53 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.110% | 9.4% | 973 |
| EDMC@2009-10-02 | EDMC | 0.084% | 7.2% | 125 |
| TSLA@2010-06-29 | TSLA | 0.063% | 5.4% | 2374 |
| GME@2004-01-02 | GME | -0.054% | -4.6% | 2285 |
| SGMS@2004-01-02 | SGMS | -0.050% | -4.2% | 2517 |
| NEWR@2014-12-12 | NEWR | -0.046% | -3.9% | 1421 |
| MSTR@2004-01-02 | MSTR | 0.039% | 3.3% | 2369 |
| SQ@2015-11-19 | SQ | 0.037% | 3.2% | 1111 |
| GTXw@2018-09-17 | GTX | -0.036% | -3.1% | 146 |
| W@2014-10-02 | W | -0.035% | -3.0% | 1474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00446 | 62.5% | 0.2789% | 2.4% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00370 | 72.4% | -0.2678% | -2.3% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00350 | 61.5% | -0.2150% | -1.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.00463 | 46.3% | -0.2147% | -1.8% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00438 | 43.1% | 0.1886% | 1.6% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00484 | 37.5% | 0.1814% | 1.5% |  |
| 2019-12-03 | CARA@2014-01-31 | CARA | -0.00503 | -34.6% | 0.1740% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00176 | 98.0% | 0.1725% | 1.5% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00368 | -46.8% | 0.1722% | 1.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00197 | 86.9% | 0.1710% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -43% of the gross P&L (14% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.85% against 0.87%).
- Against the market: long side 0.97% a year (Sharpe 0.85), short side -0.08% (Sharpe -0.07; positive = its names lagged the market); long share 110%. Raw: long 8.83%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.53% | 0.64 | 0.30 |
| mid | 27% | 0.24% | 0.28 | 0.33 |
| high | 12% | 0.10% | 0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.067% | 7.7% | 508 |
| FLGT@2016-09-29 | FLGT | 0.052% | 5.9% | 402 |
| EDMC@2009-10-02 | EDMC | 0.045% | 5.1% | 120 |
| BBBY@2004-01-02 | BBBY | -0.041% | -4.7% | 2327 |
| YELL@2004-01-02 | YRCW | -0.040% | -4.6% | 1300 |
| UNFI@2004-01-02 | UNFI | -0.038% | -4.4% | 2299 |
| SIG@2004-11-16 | SIG | 0.035% | 4.0% | 2267 |
| ERI@2014-09-22 | CZR | 0.035% | 4.0% | 1077 |
| CWEI@2004-01-02 |  | 0.035% | 4.0% | 988 |
| BLNK@2018-02-14 | BLNK | -0.035% | -4.0% | 295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00290 | 151.2% | 0.4385% | 5.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00282 | 98.0% | 0.2763% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00137 | 168.1% | -0.2305% | -2.6% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00384 | 52.1% | -0.2004% | -2.3% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00429 | 42.6% | 0.1827% | 2.1% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00342 | 45.4% | -0.1552% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00124 | 114.4% | 0.1424% | 1.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00149 | 95.1% | -0.1418% | -1.6% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | -0.00337 | -40.6% | 0.1369% | 1.6% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00259 | 52.7% | 0.1364% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.32 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **11,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
