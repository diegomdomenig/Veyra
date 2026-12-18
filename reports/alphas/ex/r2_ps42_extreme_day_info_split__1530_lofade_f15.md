# r2_ps42_extreme_day_info_split__1530_lofade_f15

__1530_lofade with the live-name floor at 15.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.14 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.44 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 35% / 22% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.60% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.47 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | -0.10 |
| residual Sharpe after momentum and reversal | 0.14 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.48 |
| rank IC x 100 | 0.10 | 0.08 |
| IC t-stat | 1.40 | 0.87 |
| P&L t-stat, gross, unsmoothed | 0.64 | -0.31 |
| Sharpe, gross, best-net half-life | 0.33 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.31 |
| best-net half-life | 20 | 60 |
| style R² | 0.17 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.41 | **0.14** | 0.07 | 0.38 | 0.11 |
| unsmoothed (h0) | 0.21 | -0.07 | 0.06 | 0.58 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.17 | -0.01 | -0.04 | 0.04 | 0.17 | 0.00 | -0.32 | 0.05 | -0.02 | 0.02 | 0.10 | 0.12 | 0.10 | 0.05 | 0.17 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.21 | -5.72% | 6.95% | 55.2% |
| 2 | -0.31 | 0.36 | -1.84% | 3.74% | 29.7% |
| 5 | -0.13 | 0.41 | -0.59% | 2.19% | 17.4% |
| 10 | -0.20 | 0.20 | -0.78% | 1.32% | 10.5% |
| 20 | 0.01 | 0.33 | 0.02% | 0.81% | 6.4% |
| 40 | -0.16 | 0.17 | -0.36% | 0.51% | 4.0% |
| 60 | -0.10 | 0.22 | -0.21% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.05 | 0.00 | 0.06 | 0.07 | 0.06 | 0.04 | -0.00 | 0.04 | -0.02 | -0.05 | 0.03 | -0.03 | 0.01 | 0.04 | 0.05 | 0.03 | 0.10 | 0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.89 | 0.25 | 0.00 | -1.31 | 0.62 | 0.13 |
| 2013 | -0.21 | -0.13 | -1.08 | -1.00 | -2.99 | 0.20 | -0.41 |
| 2014 | -0.22 | -1.42 | -2.10 | -1.49 | -2.51 | -0.58 | -1.04 |
| 2015 | 0.11 | -0.58 | -1.18 | 0.38 | -0.60 | -0.89 | -1.38 |
| 2016 | 0.15 | -1.03 | -1.60 | 0.48 | -0.46 | -0.41 | -0.86 |
| 2017 | 0.43 | -0.18 | -0.81 | 0.63 | -0.59 | 0.14 | -0.37 |
| 2018 | 0.10 | 0.55 | -0.23 | -0.29 | -1.39 | 0.75 | 0.15 |
| 2019 | 0.17 | -0.04 | -0.53 | 0.78 | -0.12 | -0.35 | -0.75 |
| 2020 | 0.49 | 2.78 | 2.49 | 2.00 | 1.34 | 1.48 | 1.31 |
| 2021 | 0.15 | 1.14 | 0.66 | -0.01 | -1.00 | 0.22 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.41

- Top 1% of name-days: 7% of the gross P&L (35% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.89% against 1.83%).
- Against the market: long side 1.34% a year (Sharpe 0.36), short side 0.49% (Sharpe 0.14; positive = its names lagged the market); long share 73%. Raw: long 7.42%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.30% | 0.43 | 0.35 |
| mid | -1% | -0.03% | -0.01 | 0.30 |
| high | 30% | 0.56% | 0.28 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRBP@2015-04-16 | CRBP | 0.278% | 15.2% | 365 |
| DERM@2014-10-03 | DERM | -0.255% | -13.9% | 350 |
| NTLA@2016-05-06 | NTLA | 0.237% | 13.0% | 469 |
| PBYI@2012-10-19 | PBYI | -0.220% | -12.0% | 889 |
| PCTY@2014-03-19 | PCTY | 0.215% | 11.7% | 325 |
| DIOD@2004-01-02 | DIOD | -0.176% | -9.6% | 1045 |
| QEPw@2010-06-16 | QEP | 0.175% | 9.6% | 517 |
| NTNX@2016-09-30 | NTNX | -0.172% | -9.4% | 198 |
| AIMT@2015-08-06 | AIMT | 0.161% | 8.8% | 602 |
| DO@2004-01-02 | DO | 0.157% | 8.5% | 1293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.02502 | 84.4% | -2.1107% | -11.5% |  |
| 2020-08-27 | QDEL@2004-01-02 | QDEL | -0.06902 | -21.7% | 1.4979% | 8.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01779 | 83.4% | 1.4835% | 8.1% |  |
| 2020-09-09 | NTLA@2016-05-06 | NTLA | 0.18659 | 7.7% | 1.4419% | 7.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.01937 | -72.0% | 1.3946% | 7.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.01065 | 119.6% | -1.2741% | -7.0% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.02167 | -58.4% | -1.2663% | -6.9% |  |
| 2020-01-17 | BHVN@2017-05-04 | BHVN | 0.14826 | 8.3% | 1.2360% | 6.8% |  |
| 2012-09-13 | FMER@2004-01-02 | FMER | -0.10490 | -11.2% | 1.1798% | 6.4% |  |
| 2020-09-14 | NTLA@2016-05-06 | NTLA | 0.12308 | 8.6% | 1.0577% | 5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 28% of the gross P&L (17% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.28% against 1.39%).
- Against the market: long side 0.56% a year (Sharpe 0.10), short side 0.79% (Sharpe 0.16; positive = its names lagged the market); long share 42%. Raw: long 4.13%, short -2.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.80% | 0.17 | 0.23 |
| mid | -20% | -0.28% | -0.06 | 0.20 |
| high | 63% | 0.87% | 0.29 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CJES@2011-07-29 | CJES | -0.365% | -26.2% | 38 |
| GRT@2004-01-02 | GRT | 0.359% | 25.8% | 24 |
| VHC@2007-12-26 | VHC | -0.343% | -24.6% | 1 |
| CLDR@2017-04-28 | CLDR | -0.340% | -24.4% | 18 |
| HTZ@2006-11-16 | HTZ | 0.334% | 24.0% | 17 |
| AMTD@2004-01-02 | AMTD | 0.288% | 20.7% | 57 |
| MNK@2013-07-01 | MNK | -0.288% | -20.7% | 10 |
| EPE@2014-01-17 | EPE | 0.279% | 20.0% | 17 |
| DIOD@2004-01-02 | DIOD | -0.269% | -19.3% | 62 |
| OAS@2010-06-17 | OAS | -0.268% | -19.2% | 58 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-16 | GRT@2004-01-02 | GRT | 0.12549 | 29.8% | 3.7446% | 26.9% |  |
| 2018-09-06 | CLDR@2017-04-28 | CLDR | -0.14646 | 24.4% | -3.5777% | -25.7% |  |
| 2014-09-18 | VHC@2007-12-26 | VHC | 0.11587 | -29.5% | -3.4214% | -24.6% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | -0.10006 | -25.8% | 2.5777% | 18.5% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | -0.06777 | -33.0% | 2.2354% | 16.1% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.02792 | -72.0% | 2.0098% | 14.4% |  |
| 2020-04-17 | UBSH@2004-01-02 | AUB | 0.16569 | 11.7% | 1.9350% | 13.9% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | 0.04938 | 37.3% | 1.8435% | 13.3% |  |
| 2016-03-09 | QEPw@2010-06-16 | QEP | 0.14305 | 12.7% | 1.8156% | 13.1% |  |
| 2021-08-05 | KPTI@2013-11-06 | KPTI | -0.07414 | -24.2% | 1.7920% | 12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.15 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **38,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
