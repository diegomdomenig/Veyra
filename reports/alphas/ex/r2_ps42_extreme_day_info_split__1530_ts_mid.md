# r2_ps42_extreme_day_info_split__1530_ts_mid

__1530_ts plus the middle-info moves (0.25 <= info < 0.75) followed at ages 1 .. 9.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 17% / 15% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.31.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.97 |
| residual Sharpe after momentum and reversal | 0.78 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.93 |
| rank IC x 100 | 0.11 | 0.14 |
| IC t-stat | 1.88 | 2.09 |
| P&L t-stat, gross, unsmoothed | 2.02 | 2.84 |
| Sharpe, gross, best-net half-life | -0.02 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.26 |
| best-net half-life | 60 | 2 |
| style R² | 0.25 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.78** | 0.04 | -0.20 | 0.02 |
| unsmoothed (h0) | 0.68 | 0.78 | 0.04 | -0.20 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.08 | -0.03 | -0.01 | -0.06 | 0.46 | 0.04 | 0.12 | 0.15 | -0.19 | -0.18 | -0.11 | -0.13 | 0.07 | 0.25 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.68 | -4.24% | 7.55% | 59.9% |
| 2 | -0.68 | 0.39 | -2.47% | 3.63% | 28.8% |
| 5 | -0.76 | 0.15 | -2.03% | 2.18% | 17.3% |
| 10 | -0.82 | -0.02 | -1.66% | 1.37% | 10.9% |
| 20 | -0.75 | -0.10 | -1.30% | 0.87% | 6.9% |
| 40 | -0.60 | -0.07 | -0.95% | 0.59% | 4.7% |
| 60 | -0.50 | -0.02 | -0.78% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.06 | -0.02 | -0.02 | -0.02 | -0.05 | -0.01 | 0.01 | -0.01 | -0.05 | 0.03 | -0.01 | -0.09 | -0.08 | -0.07 | -0.08 | -0.07 | -0.05 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.22 | -1.99 | -0.22 | -1.99 | 0.34 | -0.21 |
| 2013 | 0.30 | 4.01 | 1.67 | 4.01 | 1.67 | 1.35 | 0.79 |
| 2014 | -0.01 | 1.97 | 0.18 | 1.97 | 0.18 | -0.12 | -0.56 |
| 2015 | 0.08 | 1.04 | -0.78 | 1.04 | -0.78 | 0.58 | 0.17 |
| 2016 | 0.07 | -0.28 | -1.84 | -0.28 | -1.84 | -1.56 | -2.09 |
| 2017 | 0.20 | 1.11 | -0.87 | 1.11 | -0.87 | 0.34 | -0.15 |
| 2018 | -0.17 | -1.44 | -3.40 | -1.44 | -3.40 | 0.13 | -0.36 |
| 2019 | 0.18 | 1.68 | 0.24 | 1.68 | 0.24 | -0.22 | -0.68 |
| 2020 | 0.34 | 0.89 | -0.08 | 0.89 | -0.08 | -0.68 | -1.16 |
| 2021 | 0.08 | -0.44 | -1.58 | -0.44 | -1.58 | -0.13 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 15% of the gross P&L (17% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.99% against 3.57%).
- Against the market: long side 0.44% a year (Sharpe 0.10), short side 3.13% (Sharpe 0.76; positive = its names lagged the market); long share 12%. Raw: long 8.26%, short -4.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.27% | -0.08 | 0.35 |
| mid | 67% | 2.40% | 0.75 | 0.34 |
| high | 40% | 1.44% | 0.57 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.420% | 11.8% | 145 |
| RETA@2016-05-26 | RETA | 0.402% | 11.3% | 74 |
| GME@2004-01-02 | GME | 0.206% | 5.8% | 197 |
| MVIS@2004-01-02 | MVIS | -0.187% | -5.3% | 29 |
| PAMT@2012-03-22 | HEAR | 0.161% | 4.5% | 121 |
| MODN@2013-03-20 | MODN | -0.161% | -4.5% | 58 |
| DIOD@2004-01-02 | DIOD | -0.159% | -4.5% | 317 |
| RAD@2004-01-02 | RAD | 0.156% | 4.4% | 145 |
| CVT@2013-08-09 |  | -0.154% | -4.3% | 20 |
| HAQ.U@2005-07-29 | ALT | -0.153% | -4.3% | 37 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04268 | 57.0% | 2.4326% | 6.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.01849 | 106.0% | -1.9596% | -5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00984 | 193.5% | 1.9033% | 5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01358 | 134.8% | 1.8313% | 5.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.02077 | 85.8% | 1.7821% | 5.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.01756 | 85.3% | 1.4981% | 4.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02243 | 65.4% | -1.4666% | -4.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01577 | 87.0% | -1.3720% | -3.9% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02244 | -60.0% | 1.3461% | 3.8% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.01993 | -63.6% | 1.2675% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.24 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **37,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
