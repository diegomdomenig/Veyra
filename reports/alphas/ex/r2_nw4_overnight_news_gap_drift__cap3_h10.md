# r2_nw4_overnight_news_gap_drift__cap3_h10

As __h10 with 1 <= |g| < 3 (the event study's continuing range; the z transform puts most weight on |g| >= 3, which does not continue).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.31 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.08 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 29% / 89% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / 1.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.44 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.02 | 0.09 |
| residual Sharpe after momentum and reversal | 0.31 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.26 |
| rank IC x 100 | -0.01 | -0.03 |
| IC t-stat | -0.30 | -0.66 |
| P&L t-stat, gross, unsmoothed | -0.07 | 0.29 |
| Sharpe, gross, best-net half-life | 0.25 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.26 | **0.31** | -0.05 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.02 | -0.00 | 0.00 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.07 | -0.04 | 0.04 | 0.02 | -0.09 | 0.01 | -0.07 | -0.02 | 0.04 | 0.07 | 0.10 | 0.11 | -0.08 | 0.03 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | -0.02 | -6.20% | 5.80% | 46.0% |
| 2 | -0.72 | -0.16 | -4.40% | 3.20% | 25.4% |
| 5 | -0.40 | 0.08 | -1.95% | 2.10% | 16.7% |
| 10 | -0.36 | 0.05 | -1.43% | 1.40% | 11.1% |
| 20 | -0.16 | 0.19 | -0.52% | 0.90% | 7.1% |
| 40 | -0.06 | 0.26 | -0.16% | 0.63% | 5.0% |
| 60 | -0.05 | 0.25 | -0.14% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | 0.04 | 0.03 | -0.00 | 0.04 | 0.03 | 0.01 | 0.01 | 0.01 | 0.02 | 0.04 | 0.05 | -0.01 | -0.01 | 0.00 | 0.02 | 0.03 | -0.05 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.14 | -0.56 | -0.47 | -1.64 | -0.17 | -0.55 |
| 2013 | -0.07 | 0.82 | 0.38 | 1.03 | 0.20 | 0.63 | 0.21 |
| 2014 | -0.05 | 0.81 | 0.42 | 0.49 | -0.59 | 0.93 | 0.58 |
| 2015 | 0.13 | 1.35 | 0.99 | 0.38 | -0.50 | 1.11 | 0.75 |
| 2016 | -0.17 | 1.39 | 1.06 | -0.93 | -1.72 | 1.65 | 1.32 |
| 2017 | -0.09 | -1.18 | -1.46 | 0.18 | -0.62 | -0.88 | -1.13 |
| 2018 | -0.06 | -0.52 | -0.86 | 0.26 | -0.47 | -0.44 | -0.76 |
| 2019 | -0.09 | -0.39 | -0.64 | -0.95 | -1.60 | -0.27 | -0.50 |
| 2020 | -0.13 | 0.60 | 0.34 | -1.69 | -2.33 | 0.60 | 0.34 |
| 2021 | 0.37 | 0.41 | 0.11 | 2.03 | 1.26 | -0.04 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.26

- Top 1% of name-days: 80% of the gross P&L (29% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.21% against 0.71%).
- Against the market: long side -0.74% a year (Sharpe -0.29), short side 1.44% (Sharpe 0.48; positive = its names lagged the market); long share -104%. Raw: long 7.14%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.71% | 0.43 | 0.24 |
| mid | -44% | -0.31% | -0.17 | 0.32 |
| high | 44% | 0.31% | 0.18 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.254% | 35.7% | 1257 |
| AVII@2004-01-02 | SRPT | 0.146% | 20.5% | 2225 |
| ARWR@2004-09-03 | ARWR | 0.117% | 16.5% | 1296 |
| NLNK@2011-11-11 | NLNK | -0.115% | -16.2% | 920 |
| ADPT@2014-06-25 | ADPT | 0.114% | 16.1% | 422 |
| CYTR@2004-01-02 | CYTR | 0.110% | 15.5% | 40 |
| KITE@2014-06-20 |  | 0.107% | 15.1% | 513 |
| AVRO@2018-06-21 | AVRO | -0.102% | -14.3% | 336 |
| DVAX@2004-02-19 | DVAX | -0.101% | -14.2% | 709 |
| ATNX@2017-06-14 | ATNX | 0.101% | 14.2% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-07 | ATNX@2017-06-14 | ATNX | -0.05632 | -20.2% | 1.1395% | 16.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01460 | 72.9% | 1.0635% | 15.0% |  |
| 2020-08-11 | ARCT@2017-11-16 | ARCT | -0.06000 | -16.4% | 0.9839% | 13.9% |  |
| 2017-03-09 | IMMU@2004-01-02 | IMMU | -0.04410 | 19.5% | -0.8592% | -12.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00887 | -82.8% | -0.7346% | -10.3% | yes |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00836 | 72.4% | 0.6054% | 8.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00581 | 103.9% | 0.6042% | 8.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00341 | 172.2% | 0.5877% | 8.3% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02262 | 25.9% | -0.5852% | -8.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00467 | 121.7% | 0.5679% | 8.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 380% of the gross P&L (13% of the absolute contributions); top 10 names: 465%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.09% against -0.16%).
- Against the market: long side -2.35% a year (Sharpe -0.41), short side 2.16% (Sharpe 0.33; positive = its names lagged the market); long share 1206%. Raw: long 4.57%, short -4.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | -0.21% | -0.05 | 0.23 |
| mid | -392% | 0.64% | 0.14 | 0.30 |
| high | 363% | -0.59% | -0.11 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 | ARIA | 0.713% | -440.4% | 218 |
| ATRA@2014-10-16 | ATRA | -0.503% | 310.2% | 125 |
| PCG@2004-01-02 | PCG | -0.475% | 293.2% | 115 |
| MNTA@2004-06-22 | MNTA | -0.432% | 266.4% | 88 |
| VRX@2004-01-02 | BHC | -0.397% | 245.0% | 248 |
| TSLA@2010-06-29 | TSLA | 0.376% | -231.8% | 350 |
| AVII@2004-01-02 | SRPT | -0.342% | 211.3% | 218 |
| ALNY@2004-05-28 | ALNY | -0.341% | 210.6% | 204 |
| SGMO@2004-01-02 | SGMO | 0.324% | -199.9% | 117 |
| CSIQ@2006-11-09 | CSIQ | 0.323% | -199.5% | 247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.06887 | -66.0% | 4.5446% | -280.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.05517 | 74.6% | -4.1151% | 254.3% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | -0.10844 | 27.8% | -3.0157% | 186.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03677 | 73.9% | -2.7154% | 167.8% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | 0.06064 | 40.8% | 2.4744% | -152.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.04324 | -51.5% | -2.2251% | 137.5% |  |
| 2018-11-07 | CNDTw@2016-12-13 | CNDT | -0.07092 | -29.1% | 2.0663% | -127.7% |  |
| 2013-11-06 | ITMN@2004-01-02 | ITMN | -0.17341 | -11.3% | 1.9577% | -121.0% |  |
| 2017-08-03 | OSUR@2004-01-02 | OSUR | 0.11189 | 16.7% | 1.8659% | -115.3% |  |
| 2018-01-02 | INSY@2013-05-02 | INSY | 0.09349 | 19.9% | 1.8562% | -114.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.07 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **43,136**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
