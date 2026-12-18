# r2_ps56_rev_gate_ac_lag__1530_lo

-z at 15:30 only in the bottom third of rho_1 (a gate, not a tilt).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 4.54 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0085 / 5.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.35 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 17.0% |
| cost-model cost a year | 6.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.60% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.79 |
| residual Sharpe after momentum and reversal | 0.90 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.80 |
| rank IC x 100 | 0.41 | 0.47 |
| IC t-stat | 4.54 | 4.47 |
| P&L t-stat, gross, unsmoothed | 3.04 | 2.49 |
| Sharpe, gross, best-net half-life | 0.56 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.03 |
| best-net half-life | 40 | 60 |
| style R² | 0.61 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **0.90** | 0.04 | 0.22 | 0.07 |
| unsmoothed (h0) | 1.09 | 0.90 | 0.04 | 0.22 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.34 | 0.02 | -0.10 | 0.07 | 0.19 | -0.49 | -0.52 | -0.15 | -0.31 | 0.22 | 0.30 | 0.19 | 0.19 | -0.09 | 0.61 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.35 | 1.09 | -14.09% | 17.38% | 137.9% |
| 2 | -1.73 | 1.06 | -6.20% | 9.75% | 77.4% |
| 5 | -0.99 | 0.87 | -3.50% | 6.33% | 50.2% |
| 10 | -0.57 | 0.80 | -1.95% | 4.41% | 35.0% |
| 20 | -0.30 | 0.70 | -0.99% | 3.04% | 24.2% |
| 40 | -0.20 | 0.56 | -0.62% | 2.14% | 17.0% |
| 60 | -0.20 | 0.45 | -0.62% | 1.78% | 14.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.03 | -0.06 | -0.00 | -0.14 | -0.12 | -0.03 | -0.04 | -0.05 | -0.18 | -0.06 | -0.07 | 0.08 | 0.12 | -0.08 | -0.10 | -0.01 | 0.04 | -0.03 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.80 | -8.59 | 0.80 | -8.59 | 2.77 | 1.64 |
| 2013 | 0.46 | 1.79 | -7.31 | 1.79 | -7.31 | 0.26 | -1.12 |
| 2014 | 0.30 | 0.40 | -6.74 | 0.40 | -6.74 | -0.42 | -1.40 |
| 2015 | 0.64 | 1.49 | -5.80 | 1.49 | -5.80 | -0.03 | -0.87 |
| 2016 | 0.70 | 3.03 | -2.44 | 3.03 | -2.44 | 1.46 | 0.47 |
| 2017 | 0.45 | 1.31 | -6.74 | 1.31 | -6.74 | 0.83 | -0.34 |
| 2018 | 0.31 | 1.38 | -5.62 | 1.38 | -5.62 | 0.51 | -0.42 |
| 2019 | 0.51 | 1.52 | -5.63 | 1.52 | -5.63 | 0.79 | -0.08 |
| 2020 | 0.25 | 0.39 | -2.36 | 0.39 | -2.36 | 0.77 | 0.39 |
| 2021 | 0.43 | 0.84 | -3.52 | 0.84 | -3.52 | -0.40 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.50% against 3.54%).
- Against the market: long side 1.05% a year (Sharpe 0.54), short side 2.49% (Sharpe 1.32; positive = its names lagged the market); long share 30%. Raw: long 8.93%, short -5.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 2.97% | 1.83 | 0.35 |
| mid | 17% | 0.61% | 0.38 | 0.33 |
| high | -1% | -0.04% | -0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.100% | 2.8% | 840 |
| AMC@2013-12-18 | AMC | -0.068% | -1.9% | 521 |
| VDSI@2004-01-02 | OSPN | 0.061% | 1.7% | 853 |
| MGNX@2013-10-10 | MGNX | 0.058% | 1.6% | 760 |
| GDOT@2010-07-22 | GDOT | 0.056% | 1.6% | 1262 |
| TIVO@2004-01-02 | TIVO | 0.051% | 1.4% | 1212 |
| CRON@2018-02-27 | CRON | 0.051% | 1.4% | 441 |
| PLXS@2004-01-02 | PLXS | 0.050% | 1.4% | 1173 |
| CATY@2004-01-02 | CATY | 0.050% | 1.4% | 1525 |
| PETS@2004-01-23 | PETS | 0.049% | 1.4% | 1370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00350 | 171.6% | -0.6007% | -1.7% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00754 | 53.7% | 0.4050% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00422 | 95.2% | -0.4019% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00159 | 199.7% | 0.3171% | 0.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00352 | 83.4% | 0.2935% | 0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00290 | 92.6% | 0.2689% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00203 | 130.4% | 0.2648% | 0.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00328 | 79.9% | 0.2620% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00376 | 69.2% | -0.2602% | -0.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00349 | 73.9% | 0.2581% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.28 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **67,223**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
