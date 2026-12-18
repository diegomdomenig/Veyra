# r2_pm7_tug_resid_z__losers_w378

Main among past losers only, legs over 18-1 (split stays 12-1).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 1.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.38 |
| residual Sharpe after momentum and reversal | 0.95 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.41 |
| rank IC x 100 | 0.23 | 0.35 |
| IC t-stat | 3.80 | 3.72 |
| P&L t-stat, gross, unsmoothed | 2.79 | 1.11 |
| Sharpe, gross, best-net half-life | 0.90 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.15 |
| best-net half-life | 20 | 20 |
| style R² | 0.17 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.95** | 0.06 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.94 | 0.95 | 0.06 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | -0.22 | 0.06 | 0.00 | -0.30 | 0.12 | 0.14 | 0.00 | 0.16 | -0.04 | -0.03 | 0.12 | -0.01 | -0.11 | 0.17 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.94 | -0.16% | 1.70% | 13.5% |
| 2 | 0.36 | 0.93 | 0.68% | 0.82% | 6.5% |
| 5 | 0.48 | 0.93 | 0.88% | 0.58% | 4.6% |
| 10 | 0.52 | 0.91 | 0.94% | 0.45% | 3.6% |
| 20 | 0.54 | 0.90 | 0.96% | 0.37% | 2.9% |
| 40 | 0.54 | 0.88 | 0.93% | 0.32% | 2.5% |
| 60 | 0.54 | 0.86 | 0.90% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.22 | 0.25 | 0.22 | 0.23 | 0.24 | 0.27 | 0.24 | 0.23 | 0.23 | 0.24 | 0.24 | 0.23 | 0.23 | 0.21 | 0.21 | 0.22 | 0.27 | 0.25 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.95 | 0.02 | 0.95 | 0.02 | 1.17 | 0.84 |
| 2013 | 0.27 | 2.04 | 0.78 | 2.04 | 0.78 | 1.87 | 1.47 |
| 2014 | 0.53 | 3.33 | 2.08 | 3.33 | 2.08 | 3.02 | 2.62 |
| 2015 | 0.04 | 0.06 | -0.92 | 0.06 | -0.92 | -0.09 | -0.44 |
| 2016 | 0.30 | 2.07 | 1.00 | 2.07 | 1.00 | 1.81 | 1.46 |
| 2017 | 0.25 | 2.05 | 0.95 | 2.05 | 0.95 | 1.51 | 1.14 |
| 2018 | 0.50 | 1.66 | 0.62 | 1.66 | 0.62 | 1.64 | 1.29 |
| 2019 | -0.03 | -0.27 | -1.37 | -0.27 | -1.37 | -0.64 | -1.04 |
| 2020 | -0.04 | -1.01 | -1.80 | -1.01 | -1.80 | -0.69 | -0.99 |
| 2021 | 0.11 | 0.16 | -0.92 | 0.16 | -0.92 | 0.46 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.72% against 1.80%).
- Against the market: long side 0.22% a year (Sharpe 0.09), short side 1.57% (Sharpe 0.56; positive = its names lagged the market); long share 12%. Raw: long 8.09%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.95% | 0.79 | 0.40 |
| mid | 31% | 0.56% | 0.52 | 0.31 |
| high | 16% | 0.29% | 0.30 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.070% | -3.9% | 506 |
| PBYI@2012-10-19 | PBYI | 0.054% | 3.0% | 1310 |
| ICPT@2012-10-11 | ICPT | 0.051% | 2.8% | 1456 |
| BCEI@2011-12-15 | BCEI | -0.047% | -2.6% | 997 |
| WLL@2004-01-02 | WLL | -0.046% | -2.6% | 1591 |
| HAL@2004-01-02 | HAL | -0.045% | -2.5% | 1748 |
| MNTA@2004-06-22 | MNTA | 0.044% | 2.4% | 1361 |
| KERX@2004-01-02 | KERX | 0.042% | 2.4% | 470 |
| APA@2004-01-02 | APA | -0.042% | -2.3% | 2127 |
| AVII@2004-01-02 | SRPT | -0.042% | -2.3% | 1209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00182 | 281.1% | 0.5106% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00284 | 171.6% | -0.4877% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00255 | 146.0% | -0.3726% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00117 | 295.4% | 0.3471% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00162 | 199.7% | -0.3233% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00129 | 230.9% | -0.2979% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00283 | 95.2% | -0.2696% | -1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00205 | 124.5% | 0.2554% | 1.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00244 | 99.8% | 0.2431% | 1.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00230 | -87.3% | -0.2013% | -1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.18 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **19,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
