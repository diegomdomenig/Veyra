# r2_nw4_overnight_news_gap_drift__ah_h10

As __h10 with the article after the close of t-1 only (AH slot, variant c).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.78 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.03 / -0.74 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.00 / -0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 28% / 189% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -1.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0087 / -2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / -0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.78 | -0.80 |
| residual Sharpe after momentum and reversal | 0.03 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | -0.10 |
| rank IC x 100 | -0.10 | -0.11 |
| IC t-stat | -1.69 | -1.81 |
| P&L t-stat, gross, unsmoothed | -2.52 | -2.50 |
| Sharpe, gross, best-net half-life | 0.06 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **0.03** | 0.00 | 0.04 | 0.00 |
| unsmoothed (h0) | -0.78 | -0.74 | -0.03 | -0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.01 | -0.01 | 0.03 | 0.06 | 0.00 | -0.04 | -0.01 | 0.04 | -0.03 | 0.04 | 0.08 | 0.02 | 0.03 | 0.02 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | -0.78 | -10.66% | 4.50% | 35.8% |
| 2 | -0.86 | -0.47 | -6.09% | 2.56% | 20.3% |
| 5 | -0.45 | -0.13 | -2.87% | 1.80% | 14.3% |
| 10 | -0.42 | -0.16 | -2.34% | 1.20% | 9.5% |
| 20 | -0.23 | -0.01 | -1.04% | 0.76% | 6.1% |
| 40 | -0.20 | 0.01 | -0.73% | 0.53% | 4.2% |
| 60 | -0.15 | 0.06 | -0.52% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.05 | -0.02 | -0.07 | 0.01 | -0.01 | -0.02 | 0.01 | 0.01 | 0.09 | 0.11 | 0.01 | 0.11 | 0.07 | 0.04 | 0.08 | -0.03 | -0.01 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.57 | -0.13 | -0.37 | -2.30 | -3.00 | -0.13 | -0.37 |
| 2013 | -0.25 | 0.72 | 0.42 | -1.01 | -2.13 | 0.72 | 0.42 |
| 2014 | -0.30 | -2.48 | -2.78 | -1.95 | -2.79 | -2.48 | -2.78 |
| 2015 | 0.15 | -0.48 | -0.76 | -0.77 | -1.41 | -0.48 | -0.76 |
| 2016 | -0.35 | 0.30 | 0.05 | -2.05 | -2.67 | 0.30 | 0.05 |
| 2017 | 0.09 | 1.34 | 1.12 | 0.90 | 0.36 | 1.34 | 1.12 |
| 2018 | 0.10 | 1.45 | 1.24 | 0.46 | -0.10 | 1.45 | 1.24 |
| 2019 | 0.04 | 0.02 | -0.11 | -0.08 | -0.57 | 0.02 | -0.11 |
| 2020 | 0.24 | -1.06 | -1.25 | -0.74 | -1.12 | -1.06 | -1.25 |
| 2021 | 0.16 | 1.02 | 0.80 | -0.36 | -0.82 | 1.02 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -58% of the gross P&L (28% of the absolute contributions); top 10 names: 189%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.20%).
- Against the market: long side 1.01% a year (Sharpe 0.32), short side -0.80% (Sharpe -0.24; positive = its names lagged the market); long share 485%. Raw: long 8.88%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 426% | 0.87% | 0.37 | 0.27 |
| mid | -279% | -0.57% | -0.26 | 0.36 |
| high | -47% | -0.10% | -0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDLX@2018-02-09 | CDLX | -0.324% | -158.4% | 583 |
| ITCI@2014-01-31 | ITCI | 0.288% | 140.9% | 1323 |
| FLGT@2016-09-29 | FLGT | 0.240% | 117.5% | 389 |
| TNDM@2013-11-14 | TNDM | 0.237% | 115.9% | 888 |
| FCEL@2004-01-02 | FCEL | -0.225% | -110.0% | 268 |
| AVRO@2018-06-21 | AVRO | -0.180% | -87.9% | 336 |
| SNTS@2004-04-01 |  | 0.178% | 87.0% | 348 |
| AVII@2004-01-02 | SRPT | 0.176% | 85.9% | 2195 |
| RARE@2014-01-31 | RARE | -0.172% | -84.2% | 1740 |
| EOLS@2018-02-08 | EOLS | 0.169% | 82.6% | 217 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.01395 | 193.5% | 2.6994% | 132.2% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.03552 | 42.9% | -1.5234% | -74.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01116 | 130.4% | -1.4557% | -71.3% |  |
| 2016-11-03 | GBT@2015-08-12 | GBT | 0.07717 | -14.2% | -1.0931% | -53.5% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | -0.06385 | 16.2% | -1.0346% | -50.7% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.05439 | -16.8% | 0.9119% | 44.7% |  |
| 2019-05-28 | EOLS@2018-02-08 | EOLS | -0.08970 | -9.8% | 0.8758% | 42.9% |  |
| 2014-03-05 | ARWR@2004-09-03 | ARWR | -0.03469 | 24.5% | -0.8485% | -41.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00993 | 81.6% | 0.8099% | 39.7% |  |
| 2020-04-02 | AVRO@2018-06-21 | AVRO | -0.08122 | 9.4% | -0.7662% | -37.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.78

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.79 (return a year -5.98% against -6.01%).
- Against the market: long side -2.79% a year (Sharpe -0.47), short side -3.23% (Sharpe -0.52; positive = its names lagged the market); long share 46%. Raw: long 1.52%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.44% | 0.11 | 0.15 |
| mid | 79% | -4.72% | -0.79 | 0.21 |
| high | 29% | -1.73% | -0.35 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARE@2014-01-31 | RARE | 0.525% | -8.7% | 50 |
| RLYP@2013-11-15 | RLYP | -0.459% | 7.6% | 23 |
| AVII@2004-01-02 | SRPT | -0.456% | 7.6% | 140 |
| LBIO@2015-02-26 | IOVA | -0.441% | 7.3% | 35 |
| AL@2011-04-19 | AL | -0.397% | 6.6% | 52 |
| OCGN@2019-09-30 | OCGN | -0.361% | 6.0% | 18 |
| SGMS@2004-01-02 | SGMS | 0.348% | -5.8% | 83 |
| ALKS@2004-01-02 | ALKS | -0.345% | 5.7% | 50 |
| TK@2004-01-02 | TK | -0.335% | 5.6% | 28 |
| GME@2004-01-02 | GME | -0.335% | 5.6% | 2 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-21 | AGIO@2013-07-24 | AGIO | -0.13161 | 28.3% | -3.7292% | 6.2% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.08091 | 45.4% | -3.6700% | 6.1% |  |
| 2021-02-04 | GME@2004-01-02 | GME | 0.08306 | -42.1% | -3.4971% | 5.8% |  |
| 2015-09-10 | TTPH@2013-03-20 | TTPH | -0.28767 | -11.9% | 3.4254% | -5.7% |  |
| 2020-03-19 | AL@2011-04-19 | AL | -0.07614 | 38.0% | -2.8950% | 4.8% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.05800 | -48.5% | 2.8125% | -4.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03704 | 73.9% | -2.7357% | 4.6% |  |
| 2021-12-21 | ACAD@2004-05-27 | ACAD | 0.12444 | -20.8% | -2.5907% | 4.3% |  |
| 2015-01-15 | PODD@2007-05-15 | PODD | -0.13187 | -17.2% | 2.2743% | -3.8% |  |
| 2016-09-21 | NVAX@2004-01-02 | NVAX | -0.06777 | 32.9% | -2.2279% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.15 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **41,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
