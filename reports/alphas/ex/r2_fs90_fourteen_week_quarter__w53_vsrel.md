# r2_fs90_fourteen_week_quarter__w53_vsrel

As __w53, ranked only among names with an expected release in the same window; names outside NaN.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 55% / 11% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.89 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0160 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 3.04% |
| daily turnover | 13.4% |
| cost-model cost a year | 9.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.52% / 2.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.52 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.56 | 0.50 |
| residual Sharpe after momentum and reversal | 0.57 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.58 |
| rank IC x 100 | -0.09 | 0.04 |
| IC t-stat | -0.89 | 0.39 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.58 |
| Sharpe, gross, best-net half-life | 0.53 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.40 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.57** | -0.05 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.56 | 0.57 | -0.05 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.03 | 0.02 | -0.00 | -0.01 | -0.01 | 0.05 | 0.00 | -0.02 | 0.02 | 0.01 | 0.01 | 0.00 | -0.03 | 0.01 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.56 | 2.52% | 3.79% | 30.1% |
| 2 | 0.22 | 0.45 | 2.46% | 2.44% | 19.4% |
| 5 | 0.32 | 0.53 | 3.04% | 1.69% | 13.4% |
| 10 | 0.24 | 0.42 | 1.76% | 1.15% | 9.2% |
| 20 | 0.10 | 0.28 | 0.51% | 0.74% | 5.9% |
| 40 | -0.20 | 0.00 | -0.76% | 0.52% | 4.2% |
| 60 | -0.34 | -0.14 | -1.18% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.17 | -0.09 | -0.03 | -0.03 | -0.05 | -0.08 | 0.09 | 0.01 | 0.12 | 0.07 | -0.00 | -0.08 | -0.12 | -0.06 | 0.00 | -0.11 | -0.17 | -0.21 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.85 | 1.38 | 1.85 | 1.38 | 1.42 | 1.15 |
| 2013 | -0.20 | 1.32 | 0.88 | 1.32 | 0.88 | 1.77 | 1.51 |
| 2014 | 0.08 | -0.58 | -0.77 | -0.58 | -0.77 | -0.96 | -1.08 |
| 2015 | 0.43 | 1.34 | 0.82 | 1.34 | 0.82 | 2.07 | 1.80 |
| 2016 | -0.55 | 0.20 | -0.15 | 0.20 | -0.15 | 1.11 | 0.86 |
| 2017 | 0.17 | 0.25 | -0.10 | 0.25 | -0.10 | 0.82 | 0.55 |
| 2018 | 0.22 | 0.26 | -0.07 | 0.26 | -0.07 | -0.80 | -0.95 |
| 2019 | -0.14 | -0.03 | -0.34 | -0.03 | -0.34 | -1.01 | -1.19 |
| 2020 | 0.07 | 1.31 | 0.99 | 1.31 | 0.99 | 1.11 | 0.93 |
| 2021 | -0.82 | 0.96 | 0.55 | 0.96 | 0.55 | 1.23 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 90% of the gross P&L (55% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 6.81% against 6.46%).
- Against the market: long side 6.39% a year (Sharpe 0.82), short side 0.04% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 12.91%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 2.22% | 0.27 | 0.19 |
| mid | 34% | 2.18% | 0.31 | 0.19 |
| high | 32% | 2.06% | 0.35 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.643% | -25.4% | 114 |
| SKY@2004-01-02 | SKY | 1.018% | 15.7% | 83 |
| WGO@2004-01-02 | WGO | 0.755% | 11.7% | 210 |
| SONO@2018-08-02 | SONO | 0.724% | 11.2% | 79 |
| DBRN@2004-01-02 | ASNA | -0.699% | -10.8% | 206 |
| FSLR@2006-11-17 | FSLR | 0.632% | 9.8% | 359 |
| LZB@2004-01-02 | LZB | -0.611% | -9.4% | 160 |
| NTAP@2004-01-02 | NTAP | -0.573% | -8.9% | 351 |
| SCS@2004-01-02 | SCS | 0.571% | 8.8% | 217 |
| WDC@2004-01-02 | WDC | 0.546% | 8.4% | 366 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.33424 | 47.2% | -15.7809% | -24.4% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.37077 | 22.1% | -8.2079% | -12.7% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.41183 | 18.9% | 7.7700% | 12.0% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.22407 | -29.9% | -6.7055% | -10.4% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.18370 | 29.8% | 5.4820% | 8.5% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.19500 | 25.7% | 5.0097% | 7.8% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.28232 | -15.6% | -4.4075% | -6.8% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.32109 | -13.5% | 4.3428% | 6.7% |  |
| 2013-11-12 | HOLX@2004-01-02 | HOLX | -0.41303 | -10.4% | 4.3091% | 6.7% |  |
| 2014-04-24 | LRCX@2004-01-02 | LRCX | -0.35766 | 11.5% | -4.1139% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.21 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **62,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
