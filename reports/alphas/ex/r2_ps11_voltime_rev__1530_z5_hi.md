# r2_ps11_voltime_rev__1530_z5_hi

-Z_5 at 15:30 only after heavy volume (av_5 > 0.5: the volume clock is shorter) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.21 / -0.55 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.56 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 24% / -7% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.88% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.35 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.05 | -0.10 |
| residual Sharpe after momentum and reversal | 0.21 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.44 |
| rank IC x 100 | 0.06 | 0.07 |
| IC t-stat | 0.87 | 1.06 |
| P&L t-stat, gross, unsmoothed | 0.13 | -0.30 |
| Sharpe, gross, best-net half-life | 0.35 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.20 |
| best-net half-life | 20 | 10 |
| style R² | 0.41 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.48 | **0.21** | -0.18 | 0.45 | 0.37 |
| unsmoothed (h0) | 0.05 | -0.55 | 0.01 | 1.07 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | -0.07 | -0.06 | 0.02 | 0.13 | -0.39 | -0.38 | -0.08 | -0.28 | 0.15 | 0.24 | 0.19 | 0.09 | -0.08 | 0.41 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | 0.05 | -10.39% | 10.44% | 82.9% |
| 2 | -0.77 | 0.28 | -3.78% | 4.91% | 38.9% |
| 5 | -0.38 | 0.45 | -1.42% | 2.87% | 22.8% |
| 10 | -0.19 | 0.48 | -0.57% | 1.79% | 14.2% |
| 20 | -0.17 | 0.35 | -0.46% | 1.14% | 9.1% |
| 40 | -0.29 | 0.11 | -0.78% | 0.81% | 6.4% |
| 60 | -0.35 | 0.00 | -0.96% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.04 | 0.01 | -0.03 | -0.01 | 0.02 | -0.01 | -0.01 | 0.05 | 0.04 | 0.02 | 0.01 | 0.03 | -0.05 | 0.02 | 0.04 | 0.16 | 0.08 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.85 | 0.96 | 0.46 | -2.31 | 1.62 | 0.99 |
| 2013 | -0.06 | -2.28 | -3.39 | -2.39 | -5.22 | -1.94 | -2.73 |
| 2014 | 0.28 | -0.24 | -1.12 | -0.30 | -2.67 | -0.54 | -1.19 |
| 2015 | 0.00 | -1.27 | -2.07 | -0.94 | -3.09 | -1.17 | -1.73 |
| 2016 | 0.01 | 0.38 | -0.43 | 0.79 | -1.23 | 0.52 | -0.09 |
| 2017 | -0.17 | 1.13 | 0.21 | -1.49 | -4.02 | 0.79 | 0.14 |
| 2018 | 0.54 | 0.61 | -0.21 | 3.24 | 0.96 | -0.24 | -0.84 |
| 2019 | -0.04 | 0.23 | -0.59 | -0.64 | -2.73 | 0.71 | 0.09 |
| 2020 | -0.08 | 1.25 | 0.86 | 0.15 | -0.78 | 1.20 | 0.86 |
| 2021 | 0.01 | 1.39 | 0.90 | 0.42 | -0.67 | 1.02 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.48

- Top 1% of name-days: 130% of the gross P&L (24% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.64% against 1.48%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 1.43% (Sharpe 0.50; positive = its names lagged the market); long share 3%. Raw: long 7.87%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.30% | 0.21 | 0.35 |
| mid | 14% | 0.21% | 0.13 | 0.36 |
| high | 65% | 0.96% | 0.67 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.127% | -8.6% | 838 |
| OSTK@2004-01-02 | OSTK | -0.093% | -6.3% | 2179 |
| ITCI@2014-01-31 | ITCI | -0.089% | -6.0% | 1592 |
| INHX@2004-06-04 |  | 0.076% | 5.2% | 38 |
| AVII@2004-01-02 | SRPT | 0.074% | 5.0% | 2326 |
| EROS@2013-11-13 | EROS | -0.073% | -4.9% | 947 |
| FCEL@2004-01-02 | FCEL | 0.066% | 4.5% | 251 |
| CARA@2014-01-31 | CARA | 0.065% | 4.4% | 1299 |
| GPRO@2014-06-26 | GPRO | 0.064% | 4.3% | 1184 |
| GME@2004-01-02 | GME | -0.063% | -4.3% | 2215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00538 | 140.1% | 0.7536% | 5.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00329 | 193.5% | -0.6363% | -4.3% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01417 | -41.2% | 0.5837% | 4.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00603 | 74.6% | 0.4497% | 3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00328 | 134.8% | -0.4420% | -3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00451 | 95.2% | -0.4298% | -2.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00365 | 112.4% | -0.4100% | -2.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00335 | 121.7% | 0.4081% | 2.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00633 | -62.2% | -0.3933% | -2.7% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.00669 | 58.5% | -0.3909% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -319% of the gross P&L (13% of the absolute contributions); top 10 names: -58%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.54% against 0.30%).
- Against the market: long side -0.77% a year (Sharpe -0.19), short side 1.06% (Sharpe 0.19; positive = its names lagged the market); long share -257%. Raw: long 7.09%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.17% | 0.05 | 0.37 |
| mid | 185% | 0.55% | 0.16 | 0.36 |
| high | -144% | -0.43% | -0.15 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRYS@2017-09-20 | KRYS | 0.207% | 69.5% | 83 |
| IMMU@2004-01-02 |  | 0.184% | 61.9% | 212 |
| ITCI@2014-01-31 | ITCI | 0.164% | 55.1% | 246 |
| BLUE@2013-06-19 | BLUE | -0.150% | -50.5% | 288 |
| AER@2006-11-21 | AER | -0.150% | -50.4% | 274 |
| RETA@2016-05-26 | RETA | -0.145% | -48.8% | 142 |
| OSTK@2004-01-02 | OSTK | -0.141% | -47.4% | 416 |
| SGMS@2004-01-02 | SGMS | -0.134% | -45.1% | 430 |
| RIMM@2004-01-02 | BB | -0.130% | -43.7% | 439 |
| AXK@2004-01-02 | AXDX | 0.124% | 41.6% | 186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01923 | 99.8% | 1.9193% | 64.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00937 | 193.5% | 1.8122% | 60.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01380 | 121.7% | 1.6787% | 56.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01656 | 96.0% | -1.5892% | -53.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01479 | 95.2% | -1.4084% | -47.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01488 | -84.5% | 1.2581% | 42.3% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01029 | 112.4% | -1.1564% | -38.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.01633 | 57.0% | -0.9304% | -31.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01189 | 67.9% | -0.8072% | -27.1% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.01085 | 72.4% | -0.7853% | -26.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.03 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **3,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
