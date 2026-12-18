# r2_al32_trial_ph3_start__few5

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; only companies with at most 5 Phase 3 trials known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 237% / 18% / 165% |
| rank IC (1 session ahead), mean | 0.0095 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0126 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 2.50% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.08% / -0.85% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.23 |
| residual Sharpe after momentum and reversal | 0.49 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.55 |
| rank IC x 100 | 0.95 | 0.71 |
| IC t-stat | 3.01 | 2.39 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.73 |
| Sharpe, gross, best-net half-life | 0.49 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.49** | 0.05 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.18 | 0.18 | 0.08 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.04 | 0.01 | -0.01 | 0.07 | 0.03 | 0.07 | 0.08 | -0.02 | -0.07 | -0.08 | -0.02 | -0.07 | 0.06 | 0.03 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.18 | 0.24% | 0.92% | 7.3% |
| 2 | 0.04 | 0.16 | 0.31% | 0.71% | 5.6% |
| 5 | 0.04 | 0.15 | 0.30% | 0.63% | 5.0% |
| 10 | 0.15 | 0.25 | 1.12% | 0.58% | 4.6% |
| 20 | 0.25 | 0.35 | 1.78% | 0.52% | 4.1% |
| 40 | 0.34 | 0.44 | 2.28% | 0.48% | 3.8% |
| 60 | 0.38 | 0.49 | 2.50% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.95 | 0.92 | 0.97 | 1.01 | 0.99 | 0.88 | 0.89 | 0.84 | 0.87 | 0.86 | 0.75 | 0.80 | 0.91 | 0.89 | 0.89 | 0.92 | 0.94 | 0.92 | 0.90 | 0.93 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.34 | 0.12 | 0.02 | 0.43 | 0.25 | 0.12 | 0.02 |
| 2013 | 0.27 | 0.94 | 0.83 | 1.41 | 1.25 | 0.94 | 0.83 |
| 2014 | -0.24 | -0.25 | -0.35 | 0.01 | -0.14 | -0.25 | -0.35 |
| 2015 | 0.57 | 1.72 | 1.61 | 0.45 | 0.27 | 1.72 | 1.61 |
| 2016 | 1.41 | -0.48 | -0.61 | -1.69 | -1.83 | -0.48 | -0.61 |
| 2017 | 1.12 | -0.86 | -0.97 | -0.43 | -0.57 | -0.86 | -0.97 |
| 2018 | 0.86 | 1.82 | 1.69 | 0.49 | 0.33 | 1.82 | 1.69 |
| 2019 | 1.63 | 1.35 | 1.24 | 1.05 | 0.93 | 1.35 | 1.24 |
| 2020 | 0.99 | -0.30 | -0.40 | -0.50 | -0.65 | -0.30 | -0.40 |
| 2021 | 1.42 | 1.06 | 0.97 | 0.85 | 0.72 | 1.06 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 237% of the gross P&L (18% of the absolute contributions); top 10 names: 165%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 3.26% against 3.20%).
- Against the market: long side 4.08% a year (Sharpe 0.38), short side -0.85% (Sharpe -0.09; positive = its names lagged the market); long share 126%. Raw: long 11.92%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.58% | 0.13 | 0.31 |
| mid | 41% | 1.33% | 0.29 | 0.35 |
| high | 40% | 1.29% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.900% | 28.1% | 695 |
| PCYC@2004-01-02 |  | 0.747% | 23.3% | 857 |
| WPI@2004-01-02 |  | 0.615% | 19.2% | 2116 |
| BTAI@2018-03-08 | BTAI | 0.589% | 18.4% | 442 |
| MRNA@2018-12-07 | MRNA | 0.423% | 13.2% | 525 |
| INSY@2013-05-02 | INSY | 0.420% | 13.1% | 1176 |
| ESPR@2013-06-26 | ESPR | 0.414% | 12.9% | 1762 |
| RARE@2014-01-31 | RARE | 0.408% | 12.7% | 1742 |
| SRNE@2013-10-25 | SRNE | 0.394% | 12.3% | 885 |
| TSRO@2012-06-28 |  | 0.379% | 11.8% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04447 | 70.5% | 3.1373% | 9.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01298 | 230.9% | 2.9968% | 9.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02982 | 97.6% | 2.9116% | 9.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03145 | 86.9% | 2.7321% | 8.5% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.04084 | -63.6% | -2.5970% | -8.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00833 | 281.1% | -2.3422% | -7.3% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.05452 | 36.0% | 1.9642% | 6.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00662 | 295.4% | -1.9561% | -6.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00953 | 199.7% | -1.9035% | -5.9% |  |
| 2013-12-23 | UTHR@2004-01-02 | UTHR | 0.06053 | 30.4% | 1.8379% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 614% of the gross P&L (24% of the absolute contributions); top 10 names: 293%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 2.65% against 1.41%).
- Against the market: long side 2.86% a year (Sharpe 0.25), short side -1.44% (Sharpe -0.16; positive = its names lagged the market); long share 201%. Raw: long 10.93%, short -9.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.32% | 0.06 | 0.31 |
| mid | 11% | 0.16% | 0.03 | 0.35 |
| high | 66% | 0.93% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.999% | 70.8% | 824 |
| AXSM@2015-11-19 | AXSM | 0.892% | 63.2% | 695 |
| WPI@2004-01-02 |  | 0.664% | 47.0% | 2083 |
| ESPR@2013-06-26 | ESPR | 0.620% | 43.9% | 1762 |
| SNTA@2007-02-06 | MDGL | -0.566% | -40.1% | 1302 |
| AKBA@2014-03-20 | AKBA | 0.556% | 39.4% | 168 |
| ITCI@2014-01-31 | ITCI | -0.516% | -36.6% | 1595 |
| ISIS@2004-01-02 | IONS | 0.505% | 35.8% | 2484 |
| OPK@2007-06-13 | OPK | 0.491% | 34.8% | 1288 |
| RARE@2014-01-31 | RARE | 0.489% | 34.7% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.04663 | 101.1% | 4.7143% | 33.4% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.07270 | -63.6% | -4.6232% | -32.8% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.07451 | 40.9% | 3.0463% | 21.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04255 | 70.5% | 3.0017% | 21.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.03326 | -75.5% | -2.5108% | -17.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03759 | 64.9% | 2.4382% | 17.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03179 | 74.1% | 2.3568% | 16.7% |  |
| 2014-01-30 | ALXN@2004-01-02 | ALXN | 0.10502 | 21.1% | 2.2201% | 15.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.02395 | -89.9% | -2.1520% | -15.3% | yes |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.02782 | -71.0% | -1.9752% | -14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.06 | 0.84 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **34,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
