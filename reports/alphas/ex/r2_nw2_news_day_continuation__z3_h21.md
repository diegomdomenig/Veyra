# r2_nw2_news_day_continuation__z3_h21

As main with |z[k]| >= 3, decayed over 21 sessions.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.22 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 199% / 29% / 4% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.89 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.51% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | 0.04 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.19 | 0.04 |
| residual Sharpe after momentum and reversal | -0.22 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.06 |
| rank IC x 100 | -0.04 | 0.00 |
| IC t-stat | -0.89 | 0.02 |
| P&L t-stat, gross, unsmoothed | -0.59 | 0.12 |
| Sharpe, gross, best-net half-life | -0.14 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.29 |
| best-net half-life | 60 | 2 |
| style R² | 0.08 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.14 | **-0.22** | 0.22 | -0.03 | 0.07 |
| unsmoothed (h0) | -0.19 | -0.10 | 0.11 | -0.37 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | -0.02 | 0.05 | -0.00 | -0.01 | 0.24 | 0.03 | 0.04 | 0.12 | -0.05 | -0.09 | -0.04 | -0.06 | 0.04 | 0.08 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.19 | -6.05% | 3.92% | 31.1% |
| 2 | -0.53 | -0.23 | -4.50% | 2.31% | 18.4% |
| 5 | -0.49 | -0.23 | -3.56% | 1.66% | 13.2% |
| 10 | -0.55 | -0.31 | -3.33% | 1.20% | 9.5% |
| 20 | -0.35 | -0.14 | -1.84% | 0.85% | 6.7% |
| 40 | -0.35 | -0.15 | -1.49% | 0.61% | 4.8% |
| 60 | -0.34 | -0.14 | -1.31% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.01 | -0.04 | -0.09 | -0.08 | -0.05 | -0.07 | -0.07 | -0.07 | -0.04 | -0.02 | -0.03 | -0.06 | -0.03 | -0.03 | -0.01 | -0.08 | -0.04 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.58 | -0.82 | -0.94 | -1.39 | -0.58 | -0.82 |
| 2013 | -0.05 | 1.71 | 1.49 | 1.12 | 0.39 | 1.71 | 1.49 |
| 2014 | -0.21 | -1.44 | -1.60 | -1.18 | -1.77 | -1.44 | -1.60 |
| 2015 | 0.06 | 0.20 | -0.03 | -1.51 | -2.01 | 0.20 | -0.03 |
| 2016 | -0.08 | -0.67 | -0.91 | 1.11 | 0.73 | -0.67 | -0.91 |
| 2017 | 0.07 | 1.78 | 1.57 | 1.20 | 0.79 | 1.78 | 1.57 |
| 2018 | -0.13 | 0.70 | 0.50 | -0.90 | -1.33 | 0.70 | 0.50 |
| 2019 | -0.07 | -0.39 | -0.58 | 0.27 | -0.16 | -0.39 | -0.58 |
| 2020 | 0.06 | -0.90 | -1.10 | 0.15 | -0.19 | -0.90 | -1.10 |
| 2021 | 0.03 | -1.16 | -1.36 | -1.21 | -1.53 | -1.16 | -1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.14

- Top 1% of name-days: 199% of the gross P&L (29% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.22% against -0.53%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side -0.51% (Sharpe -0.14; positive = its names lagged the market); long share -7%. Raw: long 7.85%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -132% | 0.70% | 0.30 | 0.30 |
| mid | 36% | -0.19% | -0.07 | 0.35 |
| high | 197% | -1.04% | -0.59 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.443% | 83.5% | 1847 |
| PRTA@2012-12-21 | PRTA | 0.335% | -63.2% | 1216 |
| DVAX@2004-02-19 | DVAX | 0.201% | -37.9% | 867 |
| SAGE@2014-07-18 | SAGE | 0.189% | -35.6% | 1378 |
| IMMU@2004-01-02 |  | 0.179% | -33.8% | 879 |
| ITCI@2014-01-31 | ITCI | -0.177% | 33.4% | 1584 |
| SWAV@2019-03-07 | SWAV | -0.158% | 29.7% | 373 |
| CDLX@2018-02-09 | CDLX | -0.155% | 29.2% | 582 |
| PACB@2010-10-27 | PACB | 0.147% | -27.7% | 337 |
| AGIO@2013-07-24 | AGIO | -0.141% | 26.6% | 1555 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01463 | 295.4% | -4.3209% | 81.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.02442 | 76.3% | 1.8643% | -35.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00648 | 193.5% | -1.2530% | 23.6% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01477 | 70.0% | 1.0346% | -19.5% |  |
| 2021-03-11 | OCGN@2019-09-30 | OCGN | 0.05481 | 18.4% | 1.0070% | -19.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00739 | 130.4% | -0.9637% | 18.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01467 | 64.4% | 0.9446% | -17.8% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.08328 | 11.2% | 0.9309% | -17.6% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.05050 | -16.8% | 0.8467% | -16.0% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.01906 | 42.9% | -0.8173% | 15.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 123% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -1.77% against -1.89%).
- Against the market: long side -2.28% a year (Sharpe -0.28), short side 0.41% (Sharpe 0.05; positive = its names lagged the market); long share 122%. Raw: long 4.83%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | 0.44% | 0.07 | 0.27 |
| mid | 41% | -0.77% | -0.12 | 0.34 |
| high | 83% | -1.56% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 1.199% | -63.4% | 82 |
| AVII@2004-01-02 | SRPT | 0.784% | -41.5% | 368 |
| PRVB@2018-07-24 | PRVB | -0.563% | 29.8% | 77 |
| MMR@2004-01-02 | MMR | -0.504% | 26.7% | 42 |
| VVUS@2004-01-02 | VVUS | -0.492% | 26.0% | 86 |
| SAGE@2014-07-18 | SAGE | 0.468% | -24.8% | 164 |
| LBIO@2015-02-26 | IOVA | -0.465% | 24.6% | 92 |
| ALNY@2004-05-28 | ALNY | -0.461% | 24.4% | 269 |
| INSY@2013-05-02 | INSY | 0.461% | -24.4% | 149 |
| OMER@2009-10-08 | OMER | -0.459% | 24.3% | 133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.09535 | 73.9% | 7.0421% | -37.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.05819 | 87.0% | -5.0626% | 26.8% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.17470 | -28.7% | -5.0219% | 26.6% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.10616 | 45.5% | 4.8347% | -25.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.08429 | 57.0% | 4.8040% | -25.4% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.10184 | -38.1% | -3.8751% | 20.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04595 | 77.5% | -3.5630% | 18.9% |  |
| 2018-08-30 | INSY@2013-05-02 | INSY | 0.09194 | 34.0% | 3.1302% | -16.6% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.04329 | 70.0% | 3.0324% | -16.1% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.09277 | -32.3% | 3.0008% | -15.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.11 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **24,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
