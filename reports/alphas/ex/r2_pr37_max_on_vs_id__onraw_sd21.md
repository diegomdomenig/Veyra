# r2_pr37_max_on_vs_id__onraw_sd21

Minus overnight MAX over the 21-session overnight std (same window).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.53 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / -16% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.44 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.41 | 0.42 |
| residual Sharpe after momentum and reversal | 0.49 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.48 |
| rank IC x 100 | -0.04 | -0.07 |
| IC t-stat | -0.56 | -0.74 |
| P&L t-stat, gross, unsmoothed | 1.26 | 1.27 |
| Sharpe, gross, best-net half-life | 0.20 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.29 |
| best-net half-life | 60 | 10 |
| style R² | 0.47 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.45 | **0.49** | -0.12 | 0.08 | 0.16 |
| unsmoothed (h0) | 0.41 | 0.36 | -0.10 | 0.10 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | 0.04 | -0.22 | 0.08 | -0.02 | -0.01 | -0.63 | 0.05 | -0.15 | -0.17 | 0.18 | 0.20 | 0.20 | 0.16 | -0.15 | 0.47 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 0.41 | -2.60% | 2.98% | 23.6% |
| 2 | -0.76 | 0.45 | -1.17% | 1.62% | 12.8% |
| 5 | -0.50 | 0.44 | -0.78% | 1.23% | 9.8% |
| 10 | -0.34 | 0.41 | -0.56% | 0.99% | 7.8% |
| 20 | -0.23 | 0.35 | -0.41% | 0.77% | 6.1% |
| 40 | -0.20 | 0.25 | -0.38% | 0.60% | 4.8% |
| 60 | -0.19 | 0.20 | -0.38% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.01 | -0.04 | -0.09 | -0.09 | -0.14 | -0.12 | -0.13 | -0.11 | -0.10 | -0.10 | -0.11 | -0.14 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.70 | -0.98 | 0.46 | -2.51 | 0.95 | 0.48 |
| 2013 | -0.22 | -1.04 | -2.64 | -1.57 | -4.31 | -0.10 | -0.63 |
| 2014 | 0.00 | 1.43 | -0.16 | 1.10 | -1.71 | 1.85 | 1.40 |
| 2015 | -0.17 | 0.51 | -0.61 | 0.65 | -1.38 | -0.85 | -1.17 |
| 2016 | -0.08 | 1.60 | 0.24 | 1.54 | -0.84 | 1.85 | 1.45 |
| 2017 | -0.19 | 0.57 | -0.82 | 0.64 | -1.86 | -0.57 | -0.98 |
| 2018 | 0.09 | 1.37 | -0.09 | 1.64 | -1.03 | 2.22 | 1.78 |
| 2019 | -0.06 | 0.26 | -1.29 | 0.20 | -2.62 | 1.09 | 0.63 |
| 2020 | 0.19 | 0.43 | -0.37 | 0.68 | -0.68 | -0.56 | -0.87 |
| 2021 | -0.10 | -0.58 | -1.52 | -0.75 | -2.40 | -2.18 | -2.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.45

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.79% against 0.70%).
- Against the market: long side 0.43% a year (Sharpe 0.51), short side 0.27% (Sharpe 0.25; positive = its names lagged the market); long share 61%. Raw: long 8.30%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.17% | -0.21 | 0.34 |
| mid | 67% | 0.47% | 0.57 | 0.34 |
| high | 58% | 0.41% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -7.7% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.048% | 6.8% | 1951 |
| LL@2007-11-09 | LL | 0.042% | 5.9% | 2075 |
| ICPT@2012-10-11 | ICPT | 0.035% | 4.9% | 2014 |
| ITCI@2014-01-31 | ITCI | -0.034% | -4.8% | 1595 |
| SGMO@2004-01-02 | SGMO | -0.032% | -4.5% | 1890 |
| WATT@2014-03-28 | WATT | -0.030% | -4.3% | 669 |
| HTI@2004-11-01 | HALO | -0.028% | -4.0% | 2517 |
| ABMD@2004-01-02 | ABMD | -0.028% | -3.9% | 2516 |
| ANGI@2011-11-17 | ANGI | -0.028% | -3.9% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00092 | 281.1% | 0.2600% | 3.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2178% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2132% | -3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1950% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1788% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00084 | 172.2% | -0.1450% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1394% | -2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1337% | -1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00101 | 130.0% | -0.1312% | -1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00104 | 119.6% | -0.1243% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 29% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.73% against 0.63%).
- Against the market: long side 0.36% a year (Sharpe 0.44), short side 0.26% (Sharpe 0.24; positive = its names lagged the market); long share 58%. Raw: long 8.23%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.18% | -0.22 | 0.33 |
| mid | 69% | 0.43% | 0.53 | 0.34 |
| high | 60% | 0.38% | 0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -9.8% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.043% | 6.8% | 1951 |
| LL@2007-11-09 | LL | 0.035% | 5.6% | 2075 |
| ITCI@2014-01-31 | ITCI | -0.033% | -5.3% | 1595 |
| HTI@2004-11-01 | HALO | -0.032% | -5.0% | 2517 |
| TPX@2004-01-02 | TPX | 0.031% | 4.9% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.030% | -4.8% | 2034 |
| IMMU@2004-01-02 |  | 0.029% | 4.6% | 926 |
| TLRY@2018-07-19 | TLRY | -0.028% | -4.4% | 588 |
| ICPT@2012-10-11 | ICPT | 0.028% | 4.4% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00082 | 281.1% | 0.2296% | 3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2133% | -3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1877% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1835% | -2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00087 | 199.7% | -0.1745% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1377% | 2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00092 | 146.0% | -0.1348% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00104 | 130.0% | -0.1347% | -2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00122 | 95.2% | -0.1166% | -1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00097 | 119.6% | -0.1160% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.13 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **20,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
