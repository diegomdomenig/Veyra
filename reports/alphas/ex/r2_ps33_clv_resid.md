# r2_ps33_clv_resid

Minus 2^(-j/2) over the 3 newest full days (close panel) of CLV net of z, cv/sigma_id and x_on/sigma_on (catalogue main).

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.38 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.38 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 0.82 |
| residual Sharpe after momentum and reversal | 1.11 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 0.81 |
| rank IC x 100 | -0.15 | -0.25 |
| IC t-stat | -2.38 | -3.20 |
| P&L t-stat, gross, unsmoothed | 3.44 | 2.45 |
| Sharpe, gross, best-net half-life | 0.29 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.11** | -0.05 | 0.11 | 0.15 |
| unsmoothed (h0) | 1.22 | 1.11 | -0.05 | 0.11 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.11 | -0.02 | -0.06 | -0.01 | 0.17 | -0.65 | -0.06 | -0.39 | -0.19 | 0.31 | 0.29 | 0.16 | 0.23 | -0.24 | 0.56 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.38 | 1.22 | -8.97% | 10.21% | 81.0% |
| 2 | -3.50 | 0.90 | -4.61% | 5.55% | 44.1% |
| 5 | -1.98 | 0.79 | -2.85% | 3.75% | 29.8% |
| 10 | -1.15 | 0.69 | -1.84% | 2.71% | 21.5% |
| 20 | -0.68 | 0.51 | -1.26% | 1.94% | 15.4% |
| 40 | -0.40 | 0.37 | -0.87% | 1.41% | 11.2% |
| 60 | -0.33 | 0.29 | -0.76% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.16 | -0.23 | -0.26 | -0.19 | -0.11 | -0.12 | -0.19 | -0.15 | -0.10 | -0.10 | -0.14 | -0.11 | -0.05 | -0.03 | -0.07 | -0.10 | -0.14 | -0.15 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 3.39 | -6.21 | 3.39 | -6.21 | 1.39 | 0.72 |
| 2013 | -0.25 | 1.92 | -10.35 | 1.92 | -10.35 | 2.05 | 1.14 |
| 2014 | 0.08 | 2.56 | -8.58 | 2.56 | -8.58 | 0.37 | -0.56 |
| 2015 | -0.11 | 0.20 | -8.52 | 0.20 | -8.52 | -1.12 | -1.69 |
| 2016 | -0.56 | 0.22 | -9.39 | 0.22 | -9.39 | 0.95 | 0.20 |
| 2017 | -0.21 | 0.64 | -10.44 | 0.64 | -10.44 | 0.02 | -0.80 |
| 2018 | -0.00 | 0.64 | -9.45 | 0.64 | -9.45 | -1.00 | -1.71 |
| 2019 | 0.04 | 0.96 | -9.00 | 0.96 | -9.00 | 0.90 | 0.24 |
| 2020 | -0.16 | 1.18 | -4.10 | 1.18 | -4.10 | -0.41 | -0.82 |
| 2021 | -0.40 | 1.40 | -5.62 | 1.40 | -5.62 | 0.88 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 76% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 1.46% against 1.49%).
- Against the market: long side 0.53% a year (Sharpe 0.78), short side 0.96% (Sharpe 1.30; positive = its names lagged the market); long share 36%. Raw: long 8.41%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.41% | 0.54 | 0.34 |
| mid | 23% | 0.34% | 0.46 | 0.33 |
| high | 50% | 0.74% | 1.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.044% | 3.0% | 2283 |
| ICPT@2012-10-11 | ICPT | 0.036% | 2.4% | 2012 |
| AVII@2004-01-02 | SRPT | -0.036% | -2.4% | 2326 |
| CSTM@2013-05-23 | CSTM | 0.031% | 2.1% | 1699 |
| ERI@2014-09-22 | CZR | 0.028% | 1.9% | 1176 |
| REGI@2012-01-19 | REGI | -0.027% | -1.8% | 2097 |
| RETA@2016-05-26 | RETA | 0.026% | 1.8% | 836 |
| FTK@2005-07-27 | FTK | -0.025% | -1.7% | 1447 |
| PTCT@2013-06-20 | PTCT | 0.023% | 1.5% | 1824 |
| IGT@2004-01-02 | IGT | 0.021% | 1.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00086 | 281.1% | 0.2425% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00104 | 199.7% | -0.2070% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00145 | 92.7% | 0.1340% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1289% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00102 | 121.7% | -0.1239% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00081 | 151.2% | -0.1226% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1198% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00067 | 171.6% | -0.1155% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00068 | 170.8% | -0.1153% | -0.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00134 | 84.4% | -0.1130% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.24 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **79,571**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
