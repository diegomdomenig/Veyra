# r2_nw4_overnight_news_gap_drift__pre_h10

As __h10 with the article on t's calendar day before 09:30 only (PRE slot).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.09 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.16 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -111% / 47% / 154% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.66 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0036 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -2.78% |
| daily turnover | 16.7% |
| cost-model cost a year | 10.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.05% / 1.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | 0.16 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.15 | -0.01 |
| residual Sharpe after momentum and reversal | -0.09 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | 0.05 |
| rank IC x 100 | -0.08 | -0.06 |
| IC t-stat | -1.66 | -1.27 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.02 |
| Sharpe, gross, best-net half-life | -0.07 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.19 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.07 | **-0.09** | 0.11 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.15 | -0.12 | 0.05 | -0.14 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.00 | 0.02 | -0.00 | 0.01 | 0.09 | 0.04 | 0.05 | 0.02 | -0.06 | -0.05 | -0.02 | -0.03 | 0.00 | 0.01 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.15 | -7.52% | 5.85% | 46.4% |
| 2 | -0.53 | -0.07 | -4.00% | 3.20% | 25.4% |
| 5 | -0.47 | -0.07 | -2.78% | 2.10% | 16.7% |
| 10 | -0.50 | -0.14 | -2.32% | 1.40% | 11.1% |
| 20 | -0.52 | -0.21 | -1.97% | 0.92% | 7.3% |
| 40 | -0.52 | -0.24 | -1.67% | 0.65% | 5.1% |
| 60 | -0.53 | -0.27 | -1.65% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | 0.02 | -0.03 | -0.08 | -0.03 | -0.03 | -0.01 | 0.02 | 0.01 | 0.00 | 0.01 | -0.01 | 0.07 | 0.02 | -0.03 | 0.03 | 0.06 | 0.09 | 0.01 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.17 | -0.70 | -0.30 | -1.25 | -0.17 | -0.70 |
| 2013 | -0.09 | 2.01 | 1.59 | 1.68 | 0.91 | 2.01 | 1.59 |
| 2014 | -0.21 | -1.24 | -1.72 | -0.78 | -1.45 | -1.24 | -1.72 |
| 2015 | 0.12 | 0.19 | -0.28 | 0.61 | -0.17 | 0.19 | -0.28 |
| 2016 | -0.20 | -0.74 | -1.09 | -0.54 | -1.06 | -0.74 | -1.09 |
| 2017 | -0.23 | 0.13 | -0.24 | -0.26 | -0.84 | 0.13 | -0.24 |
| 2018 | -0.02 | 0.41 | 0.03 | -0.06 | -0.78 | 0.41 | 0.03 |
| 2019 | -0.02 | -0.71 | -1.05 | -0.60 | -1.12 | -0.71 | -1.05 |
| 2020 | 0.04 | 0.26 | -0.09 | 0.00 | -0.62 | 0.26 | -0.09 |
| 2021 | 0.01 | -0.85 | -1.22 | -0.72 | -1.28 | -0.85 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.07

- Top 1% of name-days: -111% of the gross P&L (47% of the absolute contributions); top 10 names: 154%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.91% against -0.43%).
- Against the market: long side -2.05% a year (Sharpe -0.40), short side 1.61% (Sharpe 0.29; positive = its names lagged the market); long share 470%. Raw: long 6.07%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -347% | 1.48% | 0.40 | 0.25 |
| mid | 18% | -0.08% | -0.02 | 0.34 |
| high | 429% | -1.83% | -0.49 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.393% | 92.0% | 2243 |
| ARIA@2004-01-02 |  | 0.341% | -79.9% | 1135 |
| ATRA@2014-10-16 | ATRA | -0.323% | 75.6% | 1371 |
| MCRB@2015-06-26 | MCRB | 0.301% | -70.4% | 518 |
| ADXS@2013-10-17 | ADXS | -0.300% | 70.2% | 611 |
| ACOR@2006-02-10 | ACOR | -0.292% | 68.3% | 1765 |
| MPET@2004-01-02 | TELL | 0.284% | -66.4% | 236 |
| CLVS@2011-11-16 | CLVS | -0.272% | 63.7% | 1567 |
| FSLR@2006-11-17 | FSLR | -0.261% | 61.1% | 1719 |
| ZYNE@2015-08-05 | ZYNE | 0.255% | -59.7% | 363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.06814 | -44.4% | 3.0285% | -70.9% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.05937 | -40.7% | 2.4143% | -56.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.04622 | 51.7% | -2.3896% | 56.0% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | -0.04479 | -41.8% | 1.8727% | -43.9% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.03356 | -50.9% | -1.7085% | 40.0% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | 0.03917 | -43.2% | -1.6920% | 39.6% |  |
| 2019-08-01 | VNDA@2006-04-12 | VNDA | -0.06185 | 26.8% | -1.6594% | 38.9% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.05046 | 31.3% | -1.5809% | 37.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02078 | 73.9% | 1.5348% | -36.0% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.03416 | 43.1% | -1.4711% | 34.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 104% of the gross P&L (14% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -1.81% against -1.43%).
- Against the market: long side -3.75% a year (Sharpe -0.50), short side 2.31% (Sharpe 0.30; positive = its names lagged the market); long share 260%. Raw: long 3.29%, short -4.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -140% | 2.00% | 0.33 | 0.24 |
| mid | 12% | -0.17% | -0.03 | 0.32 |
| high | 228% | -3.26% | -0.59 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACOR@2006-02-10 | ACOR | -0.640% | 44.7% | 171 |
| ATRA@2014-10-16 | ATRA | -0.595% | 41.6% | 128 |
| RETA@2016-05-26 | RETA | 0.594% | -41.5% | 40 |
| ARIA@2004-01-02 | ARIA | 0.496% | -34.7% | 233 |
| ICPT@2012-10-11 | ICPT | 0.486% | -34.0% | 138 |
| GBT@2015-08-12 | GBT | -0.479% | 33.5% | 118 |
| ALNY@2004-05-28 | ALNY | -0.446% | 31.2% | 248 |
| NVAX@2004-01-02 | NVAX | -0.410% | 28.7% | 150 |
| AAC@2014-10-02 | AAC | -0.405% | 28.3% | 12 |
| ARDX@2014-06-19 | ARDX | 0.401% | -28.0% | 27 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | VNDA@2006-04-12 | VNDA | -0.13834 | 26.8% | -3.7113% | 26.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.08883 | -40.7% | 3.6123% | -25.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.06068 | 57.0% | 3.4587% | -24.2% |  |
| 2017-08-25 | ADMS@2014-04-10 | ADMS | 0.08392 | 40.1% | 3.3616% | -23.5% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.06564 | -50.9% | -3.3417% | 23.4% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.05748 | 51.7% | -2.9719% | 20.8% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.06381 | 45.9% | -2.9295% | 20.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.05591 | -51.5% | -2.8774% | 20.1% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.06929 | -39.7% | -2.7489% | 19.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.04459 | 61.6% | 2.7472% | -19.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.07 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **41,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
