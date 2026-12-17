# r2_pr17_predicted_jump_premium__mag

Main score times the mean |e| / iv_63 of the matched past events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 241% / 31% / 48% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.45 |
| residual Sharpe after momentum and reversal | 0.56 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.33 |
| rank IC x 100 | 0.19 | -0.02 |
| IC t-stat | 1.16 | -0.16 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.36 |
| Sharpe, gross, best-net half-life | 0.10 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.56** | 0.02 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.56 | 0.02 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | -0.13 | 0.10 | -0.04 | 0.05 | -0.03 | -0.03 | -0.09 | 0.10 | 0.02 | -0.01 | 0.19 | 0.06 | -0.05 | 0.09 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.53 | -3.11% | 4.30% | 34.1% |
| 2 | -0.94 | 0.28 | -2.23% | 2.64% | 21.0% |
| 5 | -0.98 | 0.09 | -1.91% | 1.83% | 14.6% |
| 10 | -1.04 | -0.07 | -1.67% | 1.30% | 10.3% |
| 20 | -0.91 | -0.07 | -1.25% | 0.90% | 7.2% |
| 40 | -0.64 | 0.04 | -0.83% | 0.63% | 5.0% |
| 60 | -0.50 | 0.10 | -0.65% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.13 | 0.11 | 0.10 | 0.14 | 0.02 | -0.03 | -0.12 | -0.14 | -0.11 | -0.05 | -0.16 | -0.03 | 0.02 | 0.03 | 0.09 | 0.06 | 0.07 | 0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.58 | 0.02 | 1.58 | 0.02 | 0.25 | -0.25 |
| 2013 | 0.13 | 0.87 | -1.39 | 0.87 | -1.39 | -0.25 | -0.96 |
| 2014 | 0.76 | 2.48 | 0.13 | 2.48 | 0.13 | 0.43 | -0.20 |
| 2015 | 1.16 | 1.47 | -0.46 | 1.47 | -0.46 | 1.04 | 0.49 |
| 2016 | 0.24 | 1.70 | -0.02 | 1.70 | -0.02 | 1.38 | 0.77 |
| 2017 | 0.08 | 0.24 | -1.64 | 0.24 | -1.64 | 0.07 | -0.65 |
| 2018 | -0.77 | -0.39 | -2.39 | -0.39 | -2.39 | -1.04 | -1.72 |
| 2019 | 0.15 | 0.17 | -1.67 | 0.17 | -1.67 | -0.70 | -1.41 |
| 2020 | -0.50 | 0.74 | -0.49 | 0.74 | -0.49 | -1.15 | -1.67 |
| 2021 | 0.21 | -2.08 | -3.42 | -2.08 | -3.42 | 0.84 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 241% of the gross P&L (31% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.14% against 1.43%).
- Against the market: long side 1.22% a year (Sharpe 0.41), short side 0.23% (Sharpe 0.17; positive = its names lagged the market); long share 84%. Raw: long 9.04%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.05% | 0.03 | 0.30 |
| mid | 55% | 0.79% | 0.45 | 0.33 |
| high | 42% | 0.60% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.261% | 18.2% | 2328 |
| GIII@2004-01-02 | GIII | 0.147% | 10.3% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.140% | 9.8% | 442 |
| FSLR@2006-11-17 | FSLR | 0.139% | 9.7% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.132% | 9.2% | 405 |
| ATU@2004-01-02 | EPAC | -0.130% | -9.1% | 2517 |
| RAD@2004-01-02 | RAD | -0.124% | -8.6% | 1488 |
| WVE@2015-11-11 | WVE | 0.117% | 8.2% | 449 |
| PLAY@2014-10-10 | PLAY | -0.095% | -6.6% | 1391 |
| KRYS@2017-09-20 | KRYS | 0.094% | 6.6% | 405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00879 | 199.7% | 1.7560% | 12.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00951 | 121.7% | 1.1574% | 8.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00756 | 124.5% | 0.9417% | 6.6% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01606 | 58.7% | 0.9417% | 6.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00959 | 84.4% | 0.8086% | 5.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01121 | -69.2% | -0.7752% | -5.4% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01143 | 52.7% | 0.6020% | 4.2% |  |
| 2013-09-30 | EF@2004-01-02 | ACHN | 0.01015 | -58.3% | -0.5918% | -4.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00756 | 72.9% | 0.5507% | 3.8% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.01293 | 40.7% | 0.5257% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.12 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **3,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
