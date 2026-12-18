# r2_nw4_overnight_news_gap_drift

g[t] (industry-adjusted overnight gap of t over its sigma63) where a focused hard corporate article (one-ticker non-LIST CORP) was published between the close of t-1 and 09:30 of t, no NARROW earnings article known on t or t-1, |g| >= 1; held over rows t .. t+2 (catalogue variant a), standardised among live event names.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.53** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.54 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.58 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 26% / 22% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0060 / -0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.28 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 5.7% |
| cost-model cost a year | 4.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.03% / 0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.37 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.38 | -0.02 |
| residual Sharpe after momentum and reversal | 0.54 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.43 |
| rank IC x 100 | -0.09 | 0.09 |
| IC t-stat | -0.99 | 1.00 |
| P&L t-stat, gross, unsmoothed | -1.28 | -0.05 |
| Sharpe, gross, best-net half-life | 0.53 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.53 | **0.54** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.38 | -0.38 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | 0.05 | -0.00 | 0.02 | 0.04 | -0.00 | -0.00 | 0.02 | 0.01 | -0.02 | -0.04 | 0.00 | -0.04 | -0.02 | 0.01 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.38 | -6.38% | 3.98% | 31.6% |
| 2 | -0.79 | -0.36 | -4.79% | 2.46% | 19.6% |
| 5 | -0.63 | -0.32 | -3.81% | 1.70% | 13.5% |
| 10 | -0.53 | -0.27 | -2.69% | 1.14% | 9.1% |
| 20 | 0.30 | 0.53 | 1.21% | 0.72% | 5.7% |
| 40 | 0.02 | 0.25 | 0.06% | 0.49% | 3.9% |
| 60 | -0.27 | -0.05 | -0.84% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.00 | 0.00 | -0.19 | 0.07 | 0.14 | -0.12 | -0.12 | -0.10 | -0.01 | 0.01 | 0.00 | 0.21 | 0.09 | 0.01 | -0.12 | -0.03 | 0.01 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.63 | -0.90 | 0.18 | -0.52 | -0.63 | -0.90 |
| 2013 | 0.01 | 2.41 | 2.08 | 2.36 | 1.53 | 2.41 | 2.08 |
| 2014 | -0.26 | -0.50 | -0.72 | -1.08 | -2.04 | -0.50 | -0.72 |
| 2015 | -0.07 | -0.62 | -0.91 | -0.65 | -1.40 | -0.62 | -0.91 |
| 2016 | -0.49 | 0.24 | -0.01 | -2.12 | -2.68 | 0.24 | -0.01 |
| 2017 | -0.37 | 1.49 | 1.27 | -1.28 | -1.79 | 1.49 | 1.27 |
| 2018 | -0.09 | 0.05 | -0.20 | -1.66 | -2.37 | 0.05 | -0.20 |
| 2019 | -0.50 | 1.02 | 0.83 | 0.81 | 0.34 | 1.02 | 0.83 |
| 2020 | 0.15 | 0.84 | 0.63 | 0.93 | 0.45 | 0.84 | 0.63 |
| 2021 | 0.15 | 0.59 | 0.33 | -0.42 | -1.02 | 0.59 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.53

- Top 1% of name-days: 56% of the gross P&L (26% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.17% against 2.17%).
- Against the market: long side 2.03% a year (Sharpe 0.50), short side 0.14% (Sharpe 0.03; positive = its names lagged the market); long share 94%. Raw: long 9.78%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.38% | 0.59 | 0.23 |
| mid | 2% | 0.05% | 0.02 | 0.32 |
| high | 34% | 0.73% | 0.29 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.572% | 26.4% | 1341 |
| QRVO@2015-01-02 | QRVO | 0.478% | 22.1% | 791 |
| MCHP@2004-01-02 | MCHP | -0.348% | -16.1% | 1914 |
| ALNY@2004-05-28 | ALNY | -0.337% | -15.6% | 1656 |
| ARRY@2004-01-02 |  | 0.298% | 13.8% | 397 |
| AVII@2004-01-02 | SRPT | 0.256% | 11.8% | 1417 |
| PTCT@2013-06-20 | PTCT | -0.236% | -10.9% | 1229 |
| MCRB@2015-06-26 | MCRB | 0.227% | 10.5% | 348 |
| CSIQ@2006-11-09 | CSIQ | -0.219% | -10.1% | 1237 |
| PBYI@2012-10-19 | PBYI | -0.218% | -10.0% | 1183 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.05908 | 51.7% | -3.0546% | -14.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.02990 | 61.6% | 1.8422% | 8.5% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.05730 | -30.0% | -1.7178% | -7.9% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.03002 | 56.9% | 1.7095% | 7.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01906 | 88.3% | -1.6837% | -7.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00540 | 295.4% | -1.5956% | -7.4% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.03439 | 45.5% | 1.5660% | 7.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01842 | 77.5% | 1.4279% | 6.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01771 | 73.9% | 1.3083% | 6.0% |  |
| 2020-11-05 | QRVO@2015-01-02 | QRVO | 0.12894 | 9.7% | 1.2486% | 5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 92% of the gross P&L (13% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -2.21% against -2.33%).
- Against the market: long side -2.20% a year (Sharpe -0.46), short side -0.18% (Sharpe -0.04; positive = its names lagged the market); long share 93%. Raw: long -0.05%, short -2.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -57% | 1.32% | 0.35 | 0.06 |
| mid | 81% | -1.88% | -0.44 | 0.08 |
| high | 76% | -1.77% | -0.48 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RVNC@2014-02-06 | RVNC | -0.524% | 22.5% | 20 |
| ONXX@2004-01-02 | ONXX | -0.512% | 21.9% | 10 |
| NLNK@2011-11-11 | NLNK | 0.427% | -18.3% | 6 |
| LBIO@2015-02-26 | IOVA | -0.407% | 17.4% | 7 |
| DXC@2017-04-03 | DXC | -0.384% | 16.5% | 6 |
| CHEF@2011-07-28 | CHEF | 0.383% | -16.4% | 6 |
| ESPR@2013-06-26 | ESPR | -0.354% | 15.1% | 11 |
| OMER@2009-10-08 | OMER | 0.340% | -14.6% | 28 |
| BPMC@2015-04-30 | BPMC | -0.308% | 13.2% | 14 |
| EDIT@2016-02-03 | EDIT | 0.299% | -12.8% | 25 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.12079 | 43.1% | -5.2023% | 22.3% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.08949 | -39.2% | -3.5070% | 15.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.04656 | 61.6% | 2.8683% | -12.3% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.18902 | 14.8% | -2.8012% | 12.0% |  |
| 2020-03-16 | DXC@2017-04-03 | DXC | 0.09348 | -28.3% | -2.6489% | 11.4% |  |
| 2021-02-23 | EBIX@2004-01-02 | EBIX | -0.10683 | -23.9% | 2.5570% | -11.0% |  |
| 2021-10-13 | ALLO@2018-10-11 | ALLO | -0.12501 | 18.7% | -2.3364% | 10.0% |  |
| 2014-10-22 | NLNK@2011-11-11 | NLNK | 0.12786 | 15.4% | 1.9716% | -8.5% |  |
| 2020-04-06 | PRTA@2012-12-21 | PRTA | -0.13256 | 14.7% | -1.9468% | 8.4% |  |
| 2017-12-06 | TROX@2012-06-18 | TROX | 0.07185 | -27.0% | -1.9418% | 8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.10 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **41,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
