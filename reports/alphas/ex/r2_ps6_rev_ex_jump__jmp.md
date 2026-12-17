# r2_ps6_rev_ex_jump__jmp

Jump term alone: + sum of z over jump days of the last 5, neutral for names without a jump (does the heavy-volume jump drift or revert?).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 17% / 19% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.23% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.22 |
| residual Sharpe after momentum and reversal | 0.21 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.30 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.57 | -0.16 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.68 |
| Sharpe, gross, best-net half-life | 0.30 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.21** | 0.29 | -0.07 | 0.42 |
| unsmoothed (h0) | 0.23 | 0.48 | 0.13 | -0.72 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.25 | 0.06 | 0.03 | 0.01 | -0.09 | 0.58 | 0.11 | 0.16 | 0.25 | -0.20 | -0.27 | -0.19 | -0.13 | 0.12 | 0.46 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.23 | -7.20% | 8.86% | 70.3% |
| 2 | -0.83 | 0.07 | -4.34% | 4.48% | 35.6% |
| 5 | -0.80 | -0.02 | -2.87% | 2.54% | 20.1% |
| 10 | -0.76 | -0.10 | -2.03% | 1.52% | 12.1% |
| 20 | -0.55 | -0.02 | -1.23% | 0.93% | 7.4% |
| 40 | -0.22 | 0.20 | -0.47% | 0.63% | 5.0% |
| 60 | -0.07 | 0.30 | -0.14% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | 0.03 | 0.01 | -0.05 | -0.02 | -0.00 | -0.02 | 0.03 | 0.01 | 0.04 | 0.07 | 0.04 | 0.00 | -0.05 | -0.07 | -0.09 | -0.10 | -0.13 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.55 | -0.55 | -1.00 | -1.80 | -3.42 | -0.55 | -1.00 |
| 2013 | 0.19 | 1.66 | 1.15 | 2.98 | 0.96 | 1.66 | 1.15 |
| 2014 | 0.07 | 0.79 | 0.38 | 1.56 | 0.14 | 0.79 | 0.38 |
| 2015 | 0.28 | 0.83 | 0.47 | 2.03 | 0.52 | 0.83 | 0.47 |
| 2016 | 0.00 | -1.11 | -1.53 | -0.09 | -1.30 | -1.11 | -1.53 |
| 2017 | 0.04 | 0.82 | 0.42 | 0.37 | -1.14 | 0.82 | 0.42 |
| 2018 | -0.20 | 1.08 | 0.69 | -0.76 | -2.35 | 1.08 | 0.69 |
| 2019 | 0.02 | -0.18 | -0.56 | 0.10 | -1.22 | -0.18 | -0.56 |
| 2020 | -0.09 | -0.81 | -1.11 | 0.72 | 0.15 | -0.81 | -1.11 |
| 2021 | -0.07 | 0.99 | 0.69 | -1.38 | -2.22 | 0.99 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: -12% of the gross P&L (17% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.52% against 0.64%).
- Against the market: long side 0.45% a year (Sharpe 0.27), short side 0.23% (Sharpe 0.16; positive = its names lagged the market); long share 66%. Raw: long 8.26%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.35% | 0.37 | 0.33 |
| mid | 32% | 0.21% | 0.20 | 0.35 |
| high | 13% | 0.09% | 0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.116% | 18.0% | 2235 |
| AVII@2004-01-02 | SRPT | -0.072% | -11.2% | 2325 |
| CCw@2015-06-19 | CC | -0.072% | -11.1% | 1382 |
| PRTA@2012-12-21 | PRTA | 0.071% | 11.1% | 1729 |
| IPOC@2020-06-12 | CLOV | -0.057% | -8.9% | 123 |
| AERI@2013-10-25 | AERI | -0.056% | -8.7% | 1684 |
| IRTC@2016-10-20 | IRTC | 0.056% | 8.7% | 1038 |
| ZS@2018-03-16 | ZS | 0.050% | 7.8% | 715 |
| SOLR@2008-07-24 |  | 0.045% | 7.0% | 471 |
| OSTK@2004-01-02 | OSTK | 0.043% | 6.7% | 2174 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | 0.00533 | 103.9% | 0.5542% | 8.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00154 | 295.4% | -0.4556% | -7.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00673 | -60.0% | -0.4039% | -6.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00296 | 134.8% | 0.3995% | 6.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00356 | -92.8% | 0.3298% | 5.1% | yes |
| 2021-02-04 | GME@2004-01-02 | GME | 0.00731 | -42.1% | -0.3078% | -4.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00180 | 170.8% | -0.3070% | -4.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00443 | 67.9% | 0.3003% | 4.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00300 | 92.7% | 0.2784% | 4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00140 | 193.5% | 0.2705% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 142% of the gross P&L (18% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 2.28% against 1.91%).
- Against the market: long side 0.61% a year (Sharpe 0.10), short side 1.38% (Sharpe 0.21; positive = its names lagged the market); long share 31%. Raw: long 8.49%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.73% | 0.15 | 0.33 |
| mid | 12% | 0.24% | 0.04 | 0.35 |
| high | 49% | 0.94% | 0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | -0.916% | -48.1% | 67 |
| RETA@2016-05-26 | RETA | 0.713% | 37.4% | 54 |
| PRVB@2018-07-24 | PRVB | -0.359% | -18.8% | 26 |
| WVE@2015-11-11 | WVE | 0.342% | 18.0% | 54 |
| CCXI@2012-02-08 | CCXI | -0.340% | -17.9% | 18 |
| CRON@2018-02-27 | CRON | -0.324% | -17.0% | 44 |
| KRYS@2017-09-20 | KRYS | -0.307% | -16.1% | 14 |
| TRIP@2011-12-21 | TRIP | 0.298% | 15.7% | 151 |
| ATRA@2014-10-16 | ATRA | -0.288% | -15.1% | 54 |
| CLVS@2011-11-16 | CLVS | 0.277% | 14.5% | 166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.10503 | 99.8% | -10.4805% | -55.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.02942 | 121.7% | -3.5796% | -18.8% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05557 | 57.0% | 3.1674% | 16.6% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | 0.20382 | -15.4% | -3.1419% | -16.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.02914 | 96.0% | -2.7968% | -14.7% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.09384 | -28.7% | -2.6974% | -14.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.03079 | 85.3% | 2.6266% | 13.8% |  |
| 2020-05-26 | ATRA@2014-10-16 | ATRA | 0.10310 | -23.6% | -2.4297% | -12.8% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.05857 | -38.4% | -2.2484% | -11.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.03392 | 65.4% | 2.2181% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.01 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **2,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
