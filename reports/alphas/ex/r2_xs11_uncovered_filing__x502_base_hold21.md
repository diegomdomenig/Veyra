# r2_xs11_uncovered_filing__x502_base_hold21

Base of __x502_hold21: covered or not, z0 held flat 21 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 21% / 56% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.75% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.16 |
| residual Sharpe after momentum and reversal | 0.49 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.33 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 1.15 | 0.75 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.46 |
| Sharpe, gross, best-net half-life | 0.50 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.49** | 0.12 | -0.04 | 0.09 |
| unsmoothed (h0) | 0.37 | 0.50 | 0.06 | -0.18 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.20 | -0.09 | 0.10 | -0.05 | -0.13 | 0.24 | 0.07 | 0.09 | 0.21 | -0.07 | -0.10 | -0.02 | -0.07 | 0.06 | 0.14 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.37 | -1.74% | 2.72% | 21.6% |
| 2 | -0.31 | 0.36 | -0.96% | 1.82% | 14.5% |
| 5 | -0.22 | 0.37 | -0.62% | 1.42% | 11.3% |
| 10 | -0.15 | 0.38 | -0.37% | 1.08% | 8.6% |
| 20 | -0.06 | 0.40 | -0.13% | 0.78% | 6.2% |
| 40 | 0.04 | 0.45 | 0.07% | 0.57% | 4.5% |
| 60 | 0.11 | 0.50 | 0.21% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.09 | 0.09 | 0.09 | 0.12 | 0.11 | 0.14 | 0.13 | 0.09 | 0.07 | 0.04 | 0.06 | 0.09 | 0.08 | 0.07 | 0.08 | 0.09 | 0.08 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.80 | 0.42 | 0.66 | -0.28 | 0.80 | 0.42 |
| 2013 | -0.16 | 1.17 | 0.63 | 1.09 | -0.23 | 1.17 | 0.63 |
| 2014 | 0.01 | 1.94 | 1.49 | 1.05 | -0.08 | 1.94 | 1.49 |
| 2015 | 0.10 | 1.23 | 0.83 | 1.90 | 0.87 | 1.23 | 0.83 |
| 2016 | -0.06 | 1.06 | 0.62 | 0.85 | -0.05 | 1.06 | 0.62 |
| 2017 | 0.05 | 1.86 | 1.45 | -0.46 | -1.34 | 1.86 | 1.45 |
| 2018 | 0.31 | 1.29 | 0.93 | 1.42 | 0.58 | 1.29 | 0.93 |
| 2019 | 0.15 | -1.67 | -2.08 | 0.28 | -0.55 | -1.67 | -2.08 |
| 2020 | 0.22 | -0.05 | -0.37 | 0.15 | -0.47 | -0.05 | -0.37 |
| 2021 | -0.09 | -1.57 | -1.93 | -2.42 | -3.27 | -1.57 | -1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 59% of the gross P&L (21% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.74% against 0.96%).
- Against the market: long side 0.26% a year (Sharpe 0.18), short side 0.75% (Sharpe 0.47; positive = its names lagged the market); long share 26%. Raw: long 8.05%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.39% | 0.33 | 0.30 |
| mid | 86% | 0.82% | 0.66 | 0.35 |
| high | -27% | -0.25% | -0.25 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KEYW@2010-10-01 | KEYW | 0.114% | 12.0% | 462 |
| GME@2004-01-02 | GME | 0.105% | 11.0% | 2276 |
| IMMU@2004-01-02 |  | 0.101% | 10.6% | 926 |
| WLL@2004-01-02 | WLL | -0.095% | -10.0% | 1971 |
| BYND@2019-05-02 | BYND | 0.092% | 9.6% | 421 |
| BCEI@2011-12-15 |  | 0.080% | 8.4% | 1476 |
| TRWH@2019-03-29 | BALY | -0.079% | -8.3% | 442 |
| ANAC@2010-11-24 |  | 0.074% | 7.8% | 568 |
| PLUG@2004-01-02 | PLUG | 0.072% | 7.5% | 442 |
| NVAX@2004-01-02 | NVAX | 0.067% | 7.0% | 786 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00402 | 199.7% | 0.8021% | 8.4% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.02184 | 35.5% | 0.7762% | 8.1% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.01876 | 26.0% | 0.4880% | 5.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00538 | 74.6% | -0.4015% | -4.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00522 | -75.9% | 0.3958% | 4.1% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00575 | -68.8% | -0.3955% | -4.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00244 | 151.2% | 0.3694% | 3.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00480 | 72.5% | -0.3480% | -3.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00116 | 295.4% | 0.3436% | 3.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00273 | 121.7% | 0.3318% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -0% of the gross P&L (14% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.12% against 1.23%).
- Against the market: long side -1.04% a year (Sharpe -0.42), short side 2.23% (Sharpe 0.79; positive = its names lagged the market); long share -87%. Raw: long 6.76%, short -5.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.84% | 0.39 | 0.28 |
| mid | 87% | 1.08% | 0.50 | 0.35 |
| high | -55% | -0.68% | -0.36 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | -0.188% | -15.3% | 683 |
| FOSL@2004-01-02 | FOSL | -0.177% | -14.3% | 210 |
| PRTA@2012-12-21 | PRTA | -0.164% | -13.3% | 227 |
| TWOU@2014-03-28 | TWOU | 0.147% | 11.9% | 252 |
| ERI@2014-09-22 | CZR | -0.140% | -11.3% | 390 |
| ZGNX@2010-11-23 | ZGNX | -0.135% | -11.0% | 308 |
| IMMU@2004-01-02 | IMMU | 0.130% | 10.6% | 370 |
| MNTA@2004-06-22 | MNTA | -0.127% | -10.3% | 278 |
| NVAX@2004-01-02 | NVAX | 0.121% | 9.8% | 339 |
| VVUS@2004-01-02 | VVUS | 0.121% | 9.8% | 203 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00983 | 172.2% | -1.6924% | -13.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01569 | 77.5% | 1.2164% | 9.9% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.01721 | -68.8% | -1.1837% | -9.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01529 | 74.6% | -1.1404% | -9.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01191 | 87.7% | -1.0447% | -8.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00954 | 84.4% | 0.8047% | 6.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01432 | 55.7% | 0.7971% | 6.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01372 | 57.0% | 0.7822% | 6.4% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01279 | -54.2% | 0.6927% | 5.6% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.01143 | 51.8% | 0.5918% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.10 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **18,342**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
