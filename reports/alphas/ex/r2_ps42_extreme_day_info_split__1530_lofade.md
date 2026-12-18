# r2_ps42_extreme_day_info_split__1530_lofade

Low-info big moves (info < 0.25: little gap, light 09:30-15:30 volume) faded at ages 1 .. 5 (skip the day they continue), flat weight.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.03 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.35 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 21% / 13% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 6.1% |
| cost-model cost a year | 3.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.90% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.46 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | -0.05 |
| residual Sharpe after momentum and reversal | 0.03 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.46 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 1.46 | 1.08 |
| P&L t-stat, gross, unsmoothed | 0.30 | -0.13 |
| Sharpe, gross, best-net half-life | 0.33 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.32 |
| best-net half-life | 20 | 60 |
| style R² | 0.23 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.33 | **0.03** | 0.02 | 0.29 | 0.15 |
| unsmoothed (h0) | 0.10 | -0.23 | 0.07 | 0.54 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.18 | 0.02 | -0.08 | 0.03 | 0.21 | 0.04 | -0.36 | 0.06 | -0.03 | 0.03 | 0.10 | 0.13 | 0.12 | 0.10 | 0.23 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.10 | -4.67% | 5.11% | 40.5% |
| 2 | -0.77 | -0.14 | -3.65% | 2.84% | 22.5% |
| 5 | -0.56 | -0.08 | -2.39% | 1.88% | 14.9% |
| 10 | -0.34 | 0.05 | -1.23% | 1.20% | 9.6% |
| 20 | -0.02 | 0.33 | -0.05% | 0.77% | 6.1% |
| 40 | -0.04 | 0.26 | -0.09% | 0.45% | 3.5% |
| 60 | -0.08 | 0.22 | -0.16% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.09 | -0.01 | 0.01 | 0.04 | 0.00 | 0.09 | 0.03 | 0.01 | -0.09 | -0.11 | -0.05 | 0.00 | -0.02 | 0.04 | 0.10 | 0.07 | 0.06 | -0.00 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.94 | 1.57 | -0.25 | -1.33 | 1.94 | 1.57 |
| 2013 | -0.25 | 0.04 | -0.48 | -0.84 | -2.46 | 0.04 | -0.48 |
| 2014 | -0.30 | -1.17 | -1.56 | -2.12 | -3.11 | -1.17 | -1.56 |
| 2015 | -0.01 | -1.13 | -1.57 | -0.08 | -1.11 | -1.13 | -1.57 |
| 2016 | 0.25 | -0.16 | -0.60 | 0.06 | -0.76 | -0.16 | -0.60 |
| 2017 | 0.23 | 0.19 | -0.22 | -0.17 | -1.21 | 0.19 | -0.22 |
| 2018 | 0.39 | 0.56 | -0.01 | 1.12 | -0.24 | 0.56 | -0.01 |
| 2019 | 0.36 | 0.44 | 0.06 | 0.68 | -0.17 | 0.44 | 0.06 |
| 2020 | 1.15 | 1.31 | 1.07 | 1.50 | 1.01 | 1.31 | 1.07 |
| 2021 | 0.10 | -0.13 | -0.47 | 0.69 | -0.18 | -0.13 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.33

- Top 1% of name-days: 70% of the gross P&L (21% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.00% against 0.95%).
- Against the market: long side 0.07% a year (Sharpe 0.03), short side 0.90% (Sharpe 0.41; positive = its names lagged the market); long share 7%. Raw: long 7.58%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.16% | 0.09 | 0.34 |
| mid | -6% | -0.06% | -0.03 | 0.30 |
| high | 89% | 0.84% | 0.70 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| THLD@2005-02-04 | MTEM | 0.192% | 20.2% | 200 |
| GTI@2004-01-02 | GTI | 0.164% | 17.2% | 624 |
| ASGN@2004-01-02 | ASGN | -0.148% | -15.5% | 1016 |
| WOR@2004-01-02 | WOR | 0.127% | 13.3% | 1292 |
| DIOD@2004-01-02 | DIOD | -0.126% | -13.3% | 1399 |
| RIG@2004-01-02 | RIG | 0.095% | 10.0% | 1014 |
| NWBI@2009-12-18 | NWBI | 0.094% | 9.9% | 1776 |
| BOH@2004-01-02 | BOH | -0.093% | -9.8% | 998 |
| CASH@2005-01-12 | CASH | -0.091% | -9.6% | 384 |
| ATRA@2014-10-16 | ATRA | -0.090% | -9.5% | 665 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-31 | ASGN@2004-01-02 | ASGN | 0.05181 | -22.6% | -1.1712% | -12.3% |  |
| 2020-09-21 | THLD@2005-02-04 | MTEM | -0.08392 | -12.7% | 1.0626% | 11.2% |  |
| 2014-08-07 | THOR@2004-01-02 | THOR | -0.02359 | -30.2% | 0.7121% | 7.5% |  |
| 2020-09-21 | NWBI@2009-12-18 | NWBI | -0.11680 | -6.0% | 0.7043% | 7.4% |  |
| 2012-02-23 | GTI@2004-01-02 | GTI | -0.04999 | -14.1% | 0.7035% | 7.4% |  |
| 2020-09-22 | DTIL@2019-03-28 | DTIL | -0.08746 | -7.9% | 0.6943% | 7.3% |  |
| 2017-03-02 | KPTI@2013-11-06 | KPTI | 0.02272 | 25.5% | 0.5788% | 6.1% |  |
| 2012-02-27 | OSIS@2004-01-02 | OSIS | 0.04397 | 11.6% | 0.5113% | 5.4% |  |
| 2012-01-26 | CRK@2004-01-02 | CRK | 0.05483 | -9.3% | -0.5109% | -5.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00678 | -72.0% | 0.4882% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -126% of the gross P&L (16% of the absolute contributions); top 10 names: -98%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.48% against 0.56%).
- Against the market: long side -0.53% a year (Sharpe -0.12), short side 1.05% (Sharpe 0.27; positive = its names lagged the market); long share -102%. Raw: long 1.89%, short -1.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.40% | 0.11 | 0.18 |
| mid | -94% | -0.52% | -0.16 | 0.15 |
| high | 122% | 0.68% | 0.28 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VHC@2007-12-26 | VHC | -0.343% | -61.6% | 1 |
| HTZ@2006-11-16 | HTZ | 0.281% | 50.5% | 16 |
| OAS@2010-06-17 | OAS | -0.248% | -44.5% | 54 |
| NAK@2004-11-04 | NAK | 0.243% | 43.6% | 5 |
| PBYI@2012-10-19 | PBYI | -0.239% | -43.0% | 30 |
| SM@2004-01-02 | SM | -0.236% | -42.4% | 75 |
| CJES@2011-07-29 | CJES | -0.223% | -40.1% | 35 |
| ACAT@2004-01-02 | ACAT | 0.218% | 39.2% | 16 |
| PRGS@2004-01-02 | PRGS | 0.189% | 34.0% | 37 |
| ESPR@2013-06-26 | ESPR | -0.187% | -33.5% | 29 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-18 | VHC@2007-12-26 | VHC | 0.11587 | -29.5% | -3.4214% | -61.6% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | -0.06777 | -33.0% | 2.2354% | 40.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.02792 | -72.0% | 2.0098% | 36.2% |  |
| 2021-08-05 | KPTI@2013-11-06 | KPTI | -0.07414 | -24.2% | 1.7920% | 32.2% |  |
| 2015-08-24 | CJES@2011-07-29 | CJES | 0.07884 | -21.9% | -1.7282% | -31.1% |  |
| 2015-10-23 | ACAT@2004-01-02 | ACAT | 0.08667 | 19.6% | 1.6980% | 30.5% |  |
| 2016-03-01 | RMTI@2004-01-02 | RMTI | -0.04772 | -34.3% | 1.6353% | 29.4% |  |
| 2019-08-30 | MNK@2013-07-01 | MNK | 0.10081 | -15.9% | -1.6037% | -28.9% |  |
| 2014-02-14 | RATE@2011-06-17 | RATE | -0.07795 | 19.5% | -1.5232% | -27.4% |  |
| 2018-06-28 | PRGS@2004-01-02 | PRGS | 0.08262 | 17.6% | 1.4554% | 26.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.20 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **37,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
