# rx_stat_lagbeta_mkt

Dimson lag beta on the market: gamma of r_i,t on the EW market at t-1 (252d, contemporaneous partialled out) times today's market return (propagate).

Family B, catalogue idea B2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 13% / 10% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.54 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 4.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.84 |
| Sharpe, net, traded one session later | -1.41 |
| Sharpe, net of the cost model ($100M) | -4.42 |
| annual return, net of 5 bps | -2.80% |
| daily turnover | 24.8% |
| cost-model cost a year | 12.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.99** | -0.02 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.91 | 0.99 | -0.02 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | -0.09 | -0.06 | 0.04 | -0.02 | -0.24 | 0.07 | -0.21 | -0.07 | 0.12 | 0.10 | 0.12 | 0.10 | -0.23 | 0.12 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.84 | 0.91 | -11.04% | 13.33% | 105.8% |
| 2 | -3.05 | 0.64 | -8.01% | 9.41% | 74.7% |
| 5 | -2.35 | 0.35 | -5.92% | 6.54% | 51.9% |
| 10 | -1.64 | 0.41 | -4.10% | 4.86% | 38.6% |
| 20 | -1.13 | 0.23 | -2.80% | 3.12% | 24.8% |
| 40 | -1.15 | -0.23 | -3.05% | 2.19% | 17.4% |
| 60 | -1.19 | -0.42 | -3.32% | 1.90% | 15.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | -0.23 | -0.10 | -0.07 | 0.08 | -0.28 | -0.05 | 0.19 | 0.01 | 0.11 | -0.16 | 0.01 | -0.26 | 0.03 | 0.04 | 0.12 | -0.03 | 0.02 | -0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.38 | 2.05 | -3.68 | 2.05 | -3.68 | -0.06 | -1.50 |
| 2013 | 1.43 | 5.23 | -4.50 | 5.23 | -4.50 | 0.42 | -1.42 |
| 2014 | 0.99 | 3.26 | -4.79 | 3.26 | -4.79 | 0.24 | -1.38 |
| 2015 | 0.43 | 1.34 | -4.45 | 1.34 | -4.45 | 0.61 | -1.32 |
| 2016 | 0.39 | 0.71 | -5.90 | 0.71 | -5.90 | -0.99 | -2.28 |
| 2017 | 0.65 | 1.97 | -4.70 | 1.97 | -4.70 | 0.82 | -1.24 |
| 2018 | 0.40 | 0.66 | -6.16 | 0.66 | -6.16 | -0.70 | -1.88 |
| 2019 | -0.04 | -0.51 | -7.38 | -0.51 | -7.38 | 0.24 | -1.69 |
| 2020 | 0.05 | -0.01 | -2.25 | -0.01 | -2.25 | 0.53 | 0.03 |
| 2021 | -0.23 | 0.12 | -4.73 | 0.12 | -4.73 | 0.86 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 5% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.68% against 2.54%).
- Against the market: long side 1.04% a year (Sharpe 0.66), short side 1.51% (Sharpe 0.90; positive = its names lagged the market); long share 41%. Raw: long 8.90%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.32% | 1.00 | 0.36 |
| mid | 42% | 1.06% | 0.73 | 0.34 |
| high | 6% | 0.16% | 0.11 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.056% | 2.2% | 1951 |
| IRTC@2016-10-20 | IRTC | 0.043% | 1.7% | 1048 |
| ACAD@2004-05-27 | ACAD | 0.042% | 1.6% | 2245 |
| CRUS@2004-01-02 | CRUS | 0.041% | 1.6% | 2517 |
| MNTA@2004-06-22 |  | 0.040% | 1.6% | 2224 |
| GME@2004-01-02 | GME | -0.039% | -1.5% | 2285 |
| AVII@2004-01-02 | SRPT | -0.039% | -1.5% | 2328 |
| CRVL@2004-01-02 | CRVL | 0.039% | 1.5% | 2517 |
| MDXG@2013-04-25 | MDXG | 0.039% | 1.5% | 964 |
| ARWR@2004-09-03 | ARWR | 0.036% | 1.4% | 1429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2382% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00127 | 168.1% | 0.2137% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00094 | 199.7% | -0.1884% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00102 | 170.8% | -0.1748% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00109 | 145.0% | -0.1585% | -0.6% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00199 | 74.3% | -0.1483% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1481% | -0.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00162 | 88.3% | -0.1428% | -0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00124 | 114.4% | -0.1417% | -0.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00159 | -81.2% | 0.1288% | 0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.55 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **90,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
