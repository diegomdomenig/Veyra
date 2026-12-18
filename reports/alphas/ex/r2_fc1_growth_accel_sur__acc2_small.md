# r2_fc1_growth_accel_sur__acc2_small

__acc2 in the less liquid half only (names outside at 0).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.18 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.52 |
| residual Sharpe after momentum and reversal | 0.63 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.55 |
| rank IC x 100 | 0.26 | 0.28 |
| IC t-stat | 4.18 | 4.13 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.69 |
| Sharpe, gross, best-net half-life | 0.52 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.08 |
| best-net half-life | 60 | 40 |
| style R² | 0.26 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.63** | 0.19 | -0.04 | 0.17 |
| unsmoothed (h0) | 0.67 | 0.63 | 0.19 | -0.04 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.03 | -0.03 | 0.02 | -0.03 | 0.45 | 0.03 | 0.08 | 0.16 | -0.16 | -0.19 | -0.10 | -0.08 | 0.16 | 0.26 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.67 | 0.01% | 1.15% | 9.1% |
| 2 | 0.03 | 0.51 | 0.06% | 0.76% | 6.0% |
| 5 | 0.04 | 0.44 | 0.09% | 0.59% | 4.7% |
| 10 | 0.09 | 0.44 | 0.20% | 0.49% | 3.9% |
| 20 | 0.19 | 0.50 | 0.42% | 0.43% | 3.4% |
| 40 | 0.24 | 0.53 | 0.55% | 0.39% | 3.1% |
| 60 | 0.24 | 0.52 | 0.56% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.27 | 0.26 | 0.25 | 0.26 | 0.24 | 0.24 | 0.24 | 0.23 | 0.24 | 0.25 | 0.25 | 0.24 | 0.23 | 0.21 | 0.17 | 0.17 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.26 | 1.43 | 2.26 | 1.43 | 2.79 | 2.46 |
| 2013 | 0.27 | 0.62 | -0.30 | 0.62 | -0.30 | 1.30 | 0.94 |
| 2014 | 0.13 | 0.63 | -0.22 | 0.63 | -0.22 | 1.29 | 0.96 |
| 2015 | 0.41 | 1.03 | 0.32 | 1.03 | 0.32 | 0.51 | 0.25 |
| 2016 | 0.26 | -0.20 | -0.96 | -0.20 | -0.96 | -0.62 | -0.90 |
| 2017 | 0.23 | 2.02 | 1.26 | 2.02 | 1.26 | 1.09 | 0.81 |
| 2018 | 0.17 | 0.11 | -0.75 | 0.11 | -0.75 | -2.65 | -3.00 |
| 2019 | 0.15 | 0.44 | -0.21 | 0.44 | -0.21 | -0.25 | -0.55 |
| 2020 | 0.36 | 0.35 | -0.05 | 0.35 | -0.05 | 0.32 | 0.13 |
| 2021 | 0.25 | 0.33 | -0.36 | 0.33 | -0.36 | 1.85 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -24% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.36% against 1.41%).
- Against the market: long side 1.28% a year (Sharpe 0.57), short side 0.12% (Sharpe 0.06; positive = its names lagged the market); long share 91%. Raw: long 9.16%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.94% | 0.55 | 0.66 |
| mid | 33% | 0.47% | 0.40 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.079% | 5.6% | 633 |
| ZONA@2004-01-02 | RPRX | 0.073% | 5.2% | 595 |
| MGNX@2013-10-10 | MGNX | 0.071% | 5.1% | 1474 |
| MNTA@2004-06-22 | MNTA | -0.067% | -4.8% | 1906 |
| GHL@2004-05-06 | GHL | -0.066% | -4.7% | 2111 |
| CENX@2004-01-02 | CENX | 0.065% | 4.6% | 1275 |
| OMER@2009-10-08 | OMER | -0.065% | -4.6% | 1556 |
| OSUR@2004-01-02 | OSUR | 0.062% | 4.4% | 1268 |
| ZOLT@2004-01-02 |  | -0.062% | -4.4% | 455 |
| ENTA@2013-03-21 | ENTA | 0.059% | 4.2% | 1789 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00323 | 230.9% | 0.7456% | 5.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00549 | 130.4% | 0.7156% | 5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00335 | 170.8% | 0.5716% | 4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00323 | 172.2% | 0.5565% | 4.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00401 | 120.1% | -0.4810% | -3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00243 | 151.2% | 0.3678% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00262 | 130.0% | -0.3406% | -2.4% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00539 | -60.9% | -0.3280% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00173 | 168.1% | -0.2908% | -2.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00286 | 95.1% | -0.2714% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.34 | -4.58 |

## Trials

Trials in this window, every evaluation counted: **12,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
