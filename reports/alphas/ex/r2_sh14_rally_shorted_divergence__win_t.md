# r2_sh14_rally_shorted_divergence__win_t

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; among the top fifth of RR_21 / sigma only, score -T (which winners the short sellers leaned against), not weighted by the size of the rise (gated).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 15% / 22% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.33 | -0.35 |
| residual Sharpe after momentum and reversal | 0.09 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.23 |
| rank IC x 100 | -0.04 | -0.06 |
| IC t-stat | -1.03 | -1.33 |
| P&L t-stat, gross, unsmoothed | -1.07 | -1.15 |
| Sharpe, gross, best-net half-life | 0.25 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.09** | 0.09 | 0.03 | 0.10 |
| unsmoothed (h0) | -0.33 | -0.37 | 0.06 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.19 | 0.04 | 0.04 | -0.05 | 0.09 | 0.26 | -0.09 | 0.01 | 0.20 | -0.11 | -0.09 | -0.09 | -0.06 | 0.13 | 0.19 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.42 | -0.33 | -7.61% | 6.63% | 52.6% |
| 2 | -1.68 | -0.06 | -3.31% | 2.94% | 23.3% |
| 5 | -1.09 | 0.08 | -1.93% | 1.83% | 14.5% |
| 10 | -0.79 | 0.14 | -1.26% | 1.23% | 9.7% |
| 20 | -0.56 | 0.18 | -0.81% | 0.81% | 6.4% |
| 40 | -0.36 | 0.24 | -0.49% | 0.57% | 4.5% |
| 60 | -0.28 | 0.25 | -0.39% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.01 | 0.01 | -0.03 | -0.04 | -0.02 | 0.05 | -0.02 | 0.02 | 0.03 | 0.01 | 0.06 | 0.01 | -0.01 | 0.01 | -0.03 | 0.01 | 0.00 | 0.03 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.39 | -0.22 | -0.30 | -4.13 | 0.39 | -0.22 |
| 2013 | 0.17 | 0.16 | -0.51 | 0.41 | -3.48 | 0.16 | -0.51 |
| 2014 | 0.27 | 0.83 | 0.17 | 1.00 | -2.98 | 0.83 | 0.17 |
| 2015 | -0.02 | 0.12 | -0.48 | 0.45 | -2.70 | 0.12 | -0.48 |
| 2016 | -0.13 | -0.40 | -0.97 | -1.22 | -4.32 | -0.40 | -0.97 |
| 2017 | -0.18 | 0.73 | 0.07 | -0.71 | -4.59 | 0.73 | 0.07 |
| 2018 | 0.02 | 2.24 | 1.62 | 1.81 | -1.69 | 2.24 | 1.62 |
| 2019 | -0.23 | -0.67 | -1.33 | -1.65 | -4.34 | -0.67 | -1.33 |
| 2020 | -0.06 | -0.83 | -1.17 | -0.86 | -3.05 | -0.83 | -1.17 |
| 2021 | -0.23 | 1.24 | 0.72 | -1.07 | -3.70 | 1.24 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: -14% of the gross P&L (15% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.36% against 0.35%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side 0.40% (Sharpe 0.30; positive = its names lagged the market); long share -9%. Raw: long 7.81%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -100% | -0.35% | -0.44 | 0.30 |
| mid | 126% | 0.44% | 0.52 | 0.34 |
| high | 75% | 0.26% | 0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.050% | -14.5% | 2211 |
| IMMU@2004-01-02 |  | 0.050% | 14.2% | 912 |
| SEDG@2015-03-26 | SEDG | 0.043% | 12.4% | 1435 |
| AGIO@2013-07-24 | AGIO | 0.043% | 12.2% | 1842 |
| FVRR@2019-06-13 | FVRR | 0.042% | 12.2% | 365 |
| PINS@2019-04-18 | PINS | -0.042% | -12.0% | 427 |
| ROKU@2017-09-28 | ROKU | -0.041% | -11.9% | 750 |
| SQ@2015-11-19 | SQ | -0.041% | -11.8% | 1265 |
| NVAX@2004-01-02 | NVAX | 0.038% | 10.9% | 912 |
| PPC@2009-12-29 | PPC | 0.036% | 10.4% | 2457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00272 | 98.0% | 0.2664% | 7.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2281% | -6.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00317 | 64.4% | -0.2040% | -5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1794% | 5.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00175 | -92.8% | -0.1626% | -4.7% | yes |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00284 | 56.9% | 0.1616% | 4.6% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.00427 | -35.6% | 0.1522% | 4.4% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00272 | 52.4% | -0.1429% | -4.1% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.00242 | 58.5% | -0.1415% | -4.1% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00318 | -44.2% | -0.1406% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.51% against -0.73%).
- Against the market: long side -1.58% a year (Sharpe -0.44), short side 0.87% (Sharpe 0.26; positive = its names lagged the market); long share 224%. Raw: long 6.27%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | -0.76% | -0.53 | 0.31 |
| mid | 16% | -0.12% | -0.09 | 0.34 |
| high | -20% | 0.14% | 0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.121% | 16.5% | 495 |
| ITCI@2014-01-31 | ITCI | -0.105% | 14.2% | 378 |
| AERI@2013-10-25 | AERI | 0.100% | -13.6% | 308 |
| AVII@2004-01-02 | SRPT | -0.087% | 11.8% | 590 |
| NVAX@2004-01-02 | NVAX | 0.067% | -9.1% | 279 |
| X@2004-01-02 | X | 0.065% | -8.8% | 446 |
| CWEI@2004-01-02 |  | -0.062% | 8.4% | 349 |
| NPTN@2011-02-02 | NPTN | -0.060% | 8.1% | 212 |
| ONCE@2015-01-30 | ONCE | -0.060% | 8.1% | 219 |
| NTLA@2016-05-06 | NTLA | 0.057% | -7.8% | 254 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00735 | 193.5% | -1.4221% | 19.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00529 | 120.1% | -0.6355% | 8.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00576 | 71.6% | 0.4119% | -5.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00543 | 64.4% | -0.3494% | 4.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00457 | -75.9% | 0.3467% | -4.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00421 | 81.1% | 0.3410% | -4.6% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00591 | 56.9% | 0.3365% | -4.6% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00627 | 50.9% | -0.3191% | 4.4% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00570 | 55.9% | -0.3187% | 4.3% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00499 | -63.6% | 0.3173% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.06 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **52,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
