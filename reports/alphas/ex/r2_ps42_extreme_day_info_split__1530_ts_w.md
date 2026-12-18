# r2_ps42_extreme_day_info_split__1530_ts_w

__1530_ts with the fade weighted 1 - info/0.35 (continuous; 1 at info 0, 0 from 0.35).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 18% / 32% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 1.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 1.19 |
| residual Sharpe after momentum and reversal | 0.89 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 1.17 |
| rank IC x 100 | 0.08 | 0.13 |
| IC t-stat | 1.20 | 1.60 |
| P&L t-stat, gross, unsmoothed | 2.67 | 3.47 |
| Sharpe, gross, best-net half-life | 0.42 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.89** | -0.01 | 0.16 | 0.01 |
| unsmoothed (h0) | 0.94 | 0.89 | -0.01 | 0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | 0.02 | -0.05 | -0.03 | 0.11 | 0.18 | 0.01 | 0.09 | 0.01 | -0.08 | -0.04 | 0.02 | 0.02 | 0.03 | 0.07 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.94 | -9.42% | 17.18% | 136.3% |
| 2 | -0.53 | 0.91 | -2.47% | 6.50% | 51.6% |
| 5 | -0.54 | 0.62 | -1.65% | 3.29% | 26.1% |
| 10 | -0.39 | 0.52 | -0.93% | 1.92% | 15.2% |
| 20 | -0.39 | 0.32 | -0.80% | 1.19% | 9.4% |
| 40 | -0.15 | 0.43 | -0.26% | 0.77% | 6.1% |
| 60 | -0.10 | 0.42 | -0.17% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.03 | 0.10 | -0.04 | 0.05 | 0.10 | 0.03 | -0.01 | -0.06 | 0.05 | 0.02 | 0.01 | 0.00 | 0.04 | 0.16 | 0.05 | 0.06 | 0.00 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.80 | -1.60 | 0.80 | -1.60 | 1.17 | 0.45 |
| 2013 | 0.22 | 2.55 | -0.75 | 2.55 | -0.75 | 0.31 | -0.49 |
| 2014 | -0.30 | 0.29 | -2.48 | 0.29 | -2.48 | 0.00 | -0.60 |
| 2015 | -0.01 | 2.06 | -0.17 | 2.06 | -0.17 | 0.87 | 0.23 |
| 2016 | -0.00 | 0.45 | -1.36 | 0.45 | -1.36 | -0.52 | -1.19 |
| 2017 | 0.15 | -0.05 | -2.24 | -0.05 | -2.24 | 0.93 | 0.43 |
| 2018 | 0.07 | -0.52 | -3.13 | -0.52 | -3.13 | 0.57 | -0.10 |
| 2019 | -0.18 | 1.66 | -0.53 | 1.66 | -0.53 | -0.38 | -0.93 |
| 2020 | 0.78 | 1.75 | 0.45 | 1.75 | 0.45 | 0.92 | 0.59 |
| 2021 | 0.02 | 0.76 | -0.55 | 0.76 | -0.55 | 0.19 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 58% of the gross P&L (18% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 7.18% against 7.99%).
- Against the market: long side 1.08% a year (Sharpe 0.18), short side 6.88% (Sharpe 1.13; positive = its names lagged the market); long share 14%. Raw: long 7.37%, short 0.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 4.12% | 0.80 | 0.32 |
| mid | 33% | 2.66% | 0.54 | 0.30 |
| high | 15% | 1.21% | 0.29 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.465% | 5.8% | 60 |
| IPOC@2020-06-12 | CLOV | 0.406% | 5.1% | 3 |
| GME@2004-01-02 | GME | 0.315% | 4.0% | 29 |
| AERI@2013-10-25 | AERI | 0.305% | 3.8% | 59 |
| ASPS@2009-08-10 | ASPS | 0.300% | 3.8% | 115 |
| ICPT@2012-10-11 | ICPT | 0.295% | 3.7% | 90 |
| ACXM@2004-01-02 | RAMP | 0.237% | 3.0% | 126 |
| CSTM@2013-05-23 | CSTM | 0.235% | 2.9% | 86 |
| LL@2007-11-09 | LL | 0.227% | 2.8% | 38 |
| INSY@2013-05-02 | INSY | -0.225% | -2.8% | 47 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.06166 | 85.8% | 5.2919% | 6.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02218 | 134.8% | 2.9906% | 3.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.03184 | 72.0% | 2.2934% | 2.9% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.03352 | -63.6% | 2.1316% | 2.7% |  |
| 2014-07-10 | LL@2007-11-09 | LL | -0.09433 | -21.5% | 2.0320% | 2.5% |  |
| 2017-02-14 | CYNO@2005-12-09 | CYNO | -0.07254 | 28.0% | -2.0318% | -2.5% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.07115 | -27.6% | -1.9606% | -2.5% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.06836 | -27.8% | -1.9012% | -2.4% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.02371 | 79.9% | -1.8953% | -2.4% |  |
| 2016-03-15 | CSTM@2013-05-23 | CSTM | -0.05000 | -37.3% | 1.8631% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.14 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **38,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
