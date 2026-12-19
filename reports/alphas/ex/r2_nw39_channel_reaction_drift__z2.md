# r2_nw39_channel_reaction_drift__z2

Composite on the two-day reaction z2 = CAR(k, k+1) / (sigma63 sqrt 2), from row k+2, decayed over 10 rows (variant d).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 24% / 13% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.38% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.32 |
| residual Sharpe after momentum and reversal | 0.44 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.67 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 1.18 | 1.65 |
| P&L t-stat, gross, unsmoothed | -1.07 | -0.97 |
| Sharpe, gross, best-net half-life | 0.55 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.44** | 0.21 | -0.00 | 0.15 |
| unsmoothed (h0) | -0.36 | -0.20 | 0.11 | -0.38 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.02 | 0.16 | 0.00 | -0.04 | 0.05 | 0.39 | -0.01 | 0.17 | 0.05 | -0.17 | -0.13 | -0.19 | -0.10 | 0.16 | 0.18 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | -0.36 | -8.21% | 5.86% | 46.5% |
| 2 | -0.96 | -0.18 | -4.39% | 3.30% | 26.2% |
| 5 | -0.72 | -0.07 | -2.65% | 2.16% | 17.1% |
| 10 | -0.51 | 0.05 | -1.56% | 1.45% | 11.5% |
| 20 | -0.25 | 0.20 | -0.68% | 0.96% | 7.6% |
| 40 | 0.08 | 0.46 | 0.21% | 0.68% | 5.4% |
| 60 | 0.21 | 0.55 | 0.51% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.09 | 0.04 | 0.04 | 0.04 | 0.06 | 0.02 | -0.02 | 0.05 | 0.05 | 0.04 | 0.05 | 0.07 | 0.06 | 0.03 | 0.03 | 0.01 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.23 | 0.82 | -0.28 | -1.59 | 1.23 | 0.82 |
| 2013 | 0.14 | 0.90 | 0.47 | -0.74 | -2.36 | 0.90 | 0.47 |
| 2014 | -0.05 | -0.77 | -1.13 | -0.94 | -2.53 | -0.77 | -1.13 |
| 2015 | 0.19 | 0.01 | -0.38 | -1.69 | -2.97 | 0.01 | -0.38 |
| 2016 | 0.26 | -0.90 | -1.35 | 1.38 | 0.18 | -0.90 | -1.35 |
| 2017 | 0.04 | 2.87 | 2.50 | 0.35 | -0.78 | 2.87 | 2.50 |
| 2018 | -0.17 | 0.39 | 0.04 | -2.19 | -3.32 | 0.39 | 0.04 |
| 2019 | 0.27 | 1.29 | 0.91 | -0.03 | -0.89 | 1.29 | 0.91 |
| 2020 | 0.06 | 0.95 | 0.69 | -0.03 | -0.76 | 0.95 | 0.69 |
| 2021 | -0.14 | -0.23 | -0.51 | -0.26 | -1.02 | -0.23 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -7% of the gross P&L (24% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.44% against 1.34%).
- Against the market: long side 0.93% a year (Sharpe 0.32), short side 0.38% (Sharpe 0.16; positive = its names lagged the market); long share 71%. Raw: long 8.81%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.30% | 0.23 | 0.25 |
| mid | 59% | 0.80% | 0.52 | 0.32 |
| high | 18% | 0.24% | 0.17 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.170% | -12.7% | 1846 |
| IMMU@2004-01-02 |  | 0.130% | 9.7% | 926 |
| BYND@2019-05-02 | BYND | 0.118% | 8.8% | 421 |
| PRTA@2012-12-21 | PRTA | 0.097% | 7.3% | 1892 |
| KRYS@2017-09-20 | KRYS | -0.091% | -6.8% | 568 |
| SI@2019-11-07 | SI | 0.090% | 6.7% | 232 |
| PLUG@2004-01-02 | PLUG | 0.089% | 6.6% | 442 |
| X@2004-01-02 | X | -0.088% | -6.5% | 2517 |
| AMD@2004-01-02 | AMD | -0.085% | -6.3% | 1516 |
| IPOC@2020-06-12 | CLOV | 0.079% | 5.9% | 128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00481 | 295.4% | -1.4225% | -10.6% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.03121 | 26.0% | 0.8116% | 6.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00929 | 64.4% | 0.5981% | 4.5% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.04637 | 11.2% | 0.5184% | 3.9% |  |
| 2021-03-12 | AMRS@2010-09-28 | AMRS | 0.03441 | 14.6% | 0.5021% | 3.7% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00758 | -61.8% | 0.4686% | 3.5% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.02784 | -16.8% | 0.4669% | 3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00308 | 151.2% | 0.4660% | 3.5% |  |
| 2021-03-09 | AMRS@2010-09-28 | AMRS | 0.03431 | 12.1% | 0.4158% | 3.1% |  |
| 2021-01-26 | VTIQ@2018-06-11 | NKLA | -0.01729 | 23.6% | -0.4086% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 168% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -1.33% against -2.10%).
- Against the market: long side -1.21% a year (Sharpe -0.25), short side -0.91% (Sharpe -0.18; positive = its names lagged the market); long share 57%. Raw: long 6.67%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | 0.57% | 0.18 | 0.22 |
| mid | 22% | -0.47% | -0.12 | 0.29 |
| high | 105% | -2.20% | -0.66 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.697% | -33.2% | 96 |
| PCG@2004-01-02 | PCG | -0.346% | 16.5% | 519 |
| GME@2004-01-02 | GME | -0.318% | 15.1% | 170 |
| ATNX@2017-06-14 | ATNX | -0.266% | 12.6% | 101 |
| AVII@2004-01-02 | SRPT | -0.264% | 12.6% | 717 |
| OMER@2009-10-08 | OMER | -0.257% | 12.2% | 424 |
| PTCT@2013-06-20 | PTCT | 0.254% | -12.1% | 418 |
| CCXI@2012-02-08 | CCXI | 0.233% | -11.1% | 59 |
| MMR@2004-01-02 | MMR | -0.227% | 10.8% | 46 |
| TSLA@2010-06-29 | TSLA | 0.226% | -10.8% | 1910 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.06112 | 57.0% | 3.4832% | -16.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.02925 | 87.0% | -2.5443% | 12.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.02064 | 121.7% | -2.5103% | 12.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01480 | 134.8% | -1.9949% | 9.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02945 | -61.9% | 1.8246% | -8.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02398 | 74.6% | -1.7885% | 8.5% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.04163 | -39.7% | -1.6514% | 7.9% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | 0.03750 | -42.1% | -1.5805% | 7.5% |  |
| 2019-11-18 | I@2013-04-18 | I | 0.03896 | -40.1% | -1.5630% | 7.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.01490 | 103.9% | 1.5475% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.02 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **76,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
