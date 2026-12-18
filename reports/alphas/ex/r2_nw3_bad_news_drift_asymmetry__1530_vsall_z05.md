# r2_nw3_bad_news_drift_asymmetry__1530_vsall_z05

[1530] __1530_vsall with |z1530| >= 0.5.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.92 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.92 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -127% / 20% / -8% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.78 | 0.70 |
| residual Sharpe after momentum and reversal | 0.92 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.81 |
| rank IC x 100 | 0.20 | 0.02 |
| IC t-stat | 1.53 | 0.20 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.28 |
| Sharpe, gross, best-net half-life | 0.66 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.91 | **0.92** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.78 | 0.80 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.10 | -0.02 | 0.20 | -0.27 | -0.14 | 0.19 | -0.01 | 0.09 | -0.01 | -0.06 | -0.00 | 0.07 | 0.00 | -0.00 | 0.21 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.78 | -1.62% | 2.73% | 21.7% |
| 2 | -0.41 | 0.91 | -0.65% | 1.86% | 14.8% |
| 5 | -0.21 | 0.91 | -0.32% | 1.43% | 11.4% |
| 10 | -0.05 | 0.84 | -0.08% | 1.07% | 8.5% |
| 20 | 0.07 | 0.74 | 0.10% | 0.76% | 6.1% |
| 40 | 0.14 | 0.66 | 0.23% | 0.56% | 4.4% |
| 60 | 0.13 | 0.58 | 0.22% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.16 | 0.18 | 0.14 | 0.11 | 0.08 | 0.10 | 0.13 | 0.14 | 0.13 | 0.16 | 0.16 | 0.20 | 0.20 | 0.23 | 0.25 | 0.24 | 0.24 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.63 | -0.74 | 0.74 | -1.03 | 0.10 | -0.45 |
| 2013 | -0.31 | 0.68 | -1.05 | 1.35 | -0.71 | -2.08 | -2.76 |
| 2014 | 0.67 | 1.73 | -0.10 | 1.66 | -0.71 | 0.52 | -0.16 |
| 2015 | 0.54 | 1.13 | -0.32 | 1.10 | -0.63 | 0.65 | 0.03 |
| 2016 | -0.46 | 0.34 | -0.96 | 0.91 | -0.77 | 0.47 | 0.00 |
| 2017 | 0.82 | 0.71 | -0.82 | 0.68 | -1.30 | 2.27 | 1.68 |
| 2018 | 0.42 | 1.51 | 0.16 | 1.33 | -0.42 | 1.58 | 1.05 |
| 2019 | 0.18 | -1.09 | -2.32 | -2.11 | -3.72 | 0.66 | 0.12 |
| 2020 | 0.34 | 1.91 | 0.90 | 1.16 | -0.20 | 1.58 | 1.17 |
| 2021 | -0.44 | 1.55 | 0.48 | 1.39 | 0.01 | 0.26 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.91

- Top 1% of name-days: -127% of the gross P&L (20% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.40% against 1.46%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 1.47% (Sharpe 0.84; positive = its names lagged the market); long share -1%. Raw: long 7.85%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.21% | -0.24 | 0.23 |
| mid | 73% | 1.06% | 1.04 | 0.31 |
| high | 42% | 0.61% | 0.60 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.116% | -8.0% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.100% | 6.9% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.056% | -3.8% | 525 |
| CSIQ@2006-11-09 | CSIQ | -0.055% | -3.7% | 2142 |
| WFR@2004-01-02 | SUNE | 0.052% | 3.5% | 671 |
| AAPL@2004-01-02 | AAPL | -0.051% | -3.5% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.049% | 3.4% | 1826 |
| WPI@2004-01-02 |  | -0.046% | -3.2% | 2116 |
| CD@2004-01-02 | CAR | 0.045% | 3.1% | 2517 |
| OMER@2009-10-08 | OMER | -0.043% | -3.0% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00422 | 83.9% | -0.3538% | -2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00394 | 87.0% | -0.3424% | -2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00295 | 103.9% | -0.3065% | -2.1% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00458 | -62.3% | 0.2854% | 2.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00467 | -59.5% | 0.2779% | 1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00220 | 124.5% | -0.2734% | -1.9% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00566 | -42.8% | 0.2422% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00198 | 121.7% | -0.2403% | -1.6% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00532 | -44.4% | 0.2364% | 1.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00430 | 51.7% | -0.2222% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: -161% of the gross P&L (22% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.45% against 1.36%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side 1.39% (Sharpe 0.69; positive = its names lagged the market); long share -2%. Raw: long 7.83%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.07% | -0.08 | 0.23 |
| mid | 64% | 0.87% | 0.78 | 0.31 |
| high | 41% | 0.56% | 0.51 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.130% | -9.5% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.086% | 6.3% | 2517 |
| IMMU@2004-01-02 |  | -0.080% | -5.8% | 926 |
| RETA@2016-05-26 | RETA | -0.065% | -4.8% | 838 |
| AAPL@2004-01-02 | AAPL | -0.057% | -4.2% | 2517 |
| OMER@2009-10-08 | OMER | -0.054% | -3.9% | 1742 |
| CODX@2017-07-12 | CODX | 0.051% | 3.8% | 442 |
| UNFI@2004-01-02 | UNFI | 0.049% | 3.6% | 2517 |
| HA@2004-01-02 | HA | 0.049% | 3.6% | 2370 |
| CBI@2004-01-02 |  | -0.049% | -3.6% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00381 | 124.5% | -0.4746% | -3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00324 | 134.8% | -0.4366% | -3.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00416 | 83.9% | -0.3488% | -2.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00341 | 99.8% | -0.3400% | -2.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00376 | 87.0% | -0.3275% | -2.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00570 | 57.0% | -0.3249% | -2.4% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00441 | 72.0% | -0.3179% | -2.3% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00502 | -62.8% | 0.3157% | 2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00298 | 103.9% | -0.3095% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00247 | 121.7% | -0.3009% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.05 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **34,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
