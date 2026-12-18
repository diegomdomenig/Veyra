# r2_ps42_extreme_day_info_split__1530_ts_d0t25

__1530_ts with the age-0 follow on |z| > 2.5 (fade still |z| > 3).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.04 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.06 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 40% / 18% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 1.14 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.95 | 1.12 |
| residual Sharpe after momentum and reversal | 1.04 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 1.14 |
| rank IC x 100 | 0.11 | 0.14 |
| IC t-stat | 1.53 | 1.67 |
| P&L t-stat, gross, unsmoothed | 2.76 | 3.33 |
| Sharpe, gross, best-net half-life | 0.43 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.07 | **1.04** | 0.05 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.95 | 0.89 | 0.01 | 0.18 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.09 | -0.01 | -0.06 | -0.01 | 0.11 | 0.10 | -0.05 | 0.06 | 0.04 | -0.03 | 0.01 | 0.10 | 0.05 | 0.02 | 0.07 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.95 | -9.90% | 17.58% | 139.5% |
| 2 | -0.46 | 1.07 | -1.96% | 6.34% | 50.3% |
| 5 | -0.40 | 0.76 | -1.18% | 3.16% | 25.0% |
| 10 | -0.26 | 0.65 | -0.60% | 1.85% | 14.7% |
| 20 | -0.23 | 0.49 | -0.44% | 1.15% | 9.1% |
| 40 | -0.16 | 0.41 | -0.29% | 0.75% | 6.0% |
| 60 | -0.09 | 0.43 | -0.15% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | -0.05 | 0.10 | 0.02 | 0.06 | 0.08 | 0.06 | 0.02 | -0.03 | 0.04 | 0.00 | -0.02 | 0.01 | 0.02 | 0.11 | 0.01 | 0.06 | -0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.77 | -0.06 | 1.67 | -0.76 | 1.10 | 0.41 |
| 2013 | -0.02 | 2.09 | -0.53 | 2.47 | -0.88 | 0.65 | -0.22 |
| 2014 | -0.23 | 1.55 | -0.43 | 0.29 | -2.35 | -0.35 | -0.95 |
| 2015 | 0.09 | 0.62 | -1.09 | 1.91 | -0.31 | 0.43 | -0.20 |
| 2016 | 0.32 | 1.15 | -0.33 | 1.47 | -0.68 | -0.59 | -1.24 |
| 2017 | 0.09 | -0.36 | -2.31 | 0.78 | -1.46 | 0.86 | 0.32 |
| 2018 | -0.06 | -1.47 | -3.55 | -1.41 | -3.94 | 0.30 | -0.43 |
| 2019 | 0.03 | 2.41 | 0.52 | 1.32 | -0.92 | 0.43 | -0.12 |
| 2020 | 0.51 | 2.29 | 1.39 | 0.75 | -0.68 | 1.06 | 0.75 |
| 2021 | 0.16 | 0.73 | -0.20 | 0.76 | -0.70 | 0.14 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.07

- Top 1% of name-days: 88% of the gross P&L (40% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 4.25% against 4.62%).
- Against the market: long side 1.02% a year (Sharpe 0.31), short side 3.58% (Sharpe 1.11; positive = its names lagged the market); long share 22%. Raw: long 6.79%, short -2.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.35% | 0.53 | 0.33 |
| mid | 34% | 1.56% | 0.62 | 0.33 |
| high | 37% | 1.71% | 0.81 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.263% | 5.7% | 1430 |
| OFG@2004-01-02 | OFG | 0.225% | 4.9% | 2006 |
| CLVS@2011-11-16 | CLVS | 0.163% | 3.5% | 1440 |
| AVII@2004-01-02 | SRPT | -0.155% | -3.4% | 2063 |
| RETA@2016-05-26 | RETA | 0.155% | 3.4% | 569 |
| RYTM@2017-10-05 | RYTM | 0.148% | 3.2% | 304 |
| AER@2006-11-21 | AER | 0.147% | 3.2% | 1994 |
| LE@2014-04-07 | LE | 0.144% | 3.1% | 1206 |
| SBCF@2004-01-02 | SBCF | -0.133% | -2.9% | 930 |
| AUPH@2014-09-02 | AUPH | -0.127% | -2.8% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.02284 | 85.8% | 1.9599% | 4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01231 | 134.8% | 1.6605% | 3.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.02176 | -72.0% | 1.5662% | 3.4% |  |
| 2016-04-06 | BPA@2004-01-02 | ANIP | 0.09484 | 12.8% | 1.2142% | 2.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01271 | -87.3% | 1.1097% | 2.4% | yes |
| 2019-12-05 | CLVS@2011-11-16 | CLVS | -0.03234 | -26.9% | 0.8698% | 1.9% |  |
| 2014-07-10 | LL@2007-11-09 | LL | -0.03981 | -21.5% | 0.8577% | 1.9% |  |
| 2020-08-28 | RYTM@2017-10-05 | RYTM | 0.04888 | 16.8% | 0.8214% | 1.8% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.01835 | -44.3% | -0.8132% | -1.8% |  |
| 2021-06-09 | IPOC@2020-06-12 | CLOV | 0.03324 | -23.6% | -0.7847% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 51% of the gross P&L (17% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 7.58% against 7.90%).
- Against the market: long side 1.05% a year (Sharpe 0.18), short side 6.81% (Sharpe 1.11; positive = its names lagged the market); long share 13%. Raw: long 7.29%, short 0.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 3.48% | 0.70 | 0.32 |
| mid | 31% | 2.47% | 0.50 | 0.31 |
| high | 25% | 1.95% | 0.47 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOC@2020-06-12 | CLOV | 0.316% | 4.0% | 3 |
| HZNP@2011-07-28 | HZNP | 0.307% | 3.9% | 83 |
| ITCI@2014-01-31 | ITCI | 0.275% | 3.5% | 68 |
| ACXM@2004-01-02 | RAMP | 0.267% | 3.4% | 102 |
| LL@2007-11-09 | LL | 0.253% | 3.2% | 52 |
| I@2013-04-18 | I | 0.248% | 3.1% | 13 |
| GME@2004-01-02 | GME | 0.246% | 3.1% | 31 |
| AERI@2013-10-25 | AERI | 0.246% | 3.1% | 71 |
| ICPT@2012-10-11 | ICPT | 0.239% | 3.0% | 103 |
| ANF@2004-01-02 | ANF | 0.238% | 3.0% | 70 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.04937 | 85.8% | 4.2369% | 5.4% |  |
| 2014-07-10 | LL@2007-11-09 | LL | -0.12284 | -21.5% | 2.6462% | 3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01940 | 134.8% | 2.6161% | 3.3% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | 0.06535 | 37.3% | 2.4397% | 3.1% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.05388 | 38.3% | -2.0659% | -2.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.02757 | 74.1% | -2.0443% | -2.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02828 | 72.0% | 2.0372% | 2.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.02421 | 79.9% | -1.9359% | -2.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.02561 | -72.0% | 1.8437% | 2.3% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.05398 | -33.4% | -1.8039% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.14 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **38,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
