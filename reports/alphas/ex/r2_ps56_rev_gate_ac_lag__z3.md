# r2_ps56_rev_gate_ac_lag__z3

Z_3 to t-1 times clip(mean(rho_2, rho_3, rho_4))/0.3 (catalogue variant).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 11% / 15% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 2.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.70 |
| Sharpe, net, traded one session later | -1.23 |
| Sharpe, net of the cost model ($100M) | -2.71 |
| annual return, net of 5 bps | -1.89% |
| daily turnover | 11.6% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.57 |
| residual Sharpe after momentum and reversal | 0.77 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.61 |
| rank IC x 100 | 0.13 | 0.18 |
| IC t-stat | 2.22 | 2.43 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.87 |
| Sharpe, gross, best-net half-life | -0.11 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 | -1.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.77** | -0.04 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.72 | 0.77 | -0.04 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.02 | -0.06 | -0.02 | 0.05 | -0.01 | -0.48 | 0.00 | -0.21 | -0.16 | 0.22 | 0.18 | 0.09 | 0.09 | -0.19 | 0.28 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.70 | 0.72 | -8.33% | 9.14% | 72.5% |
| 2 | -3.59 | 0.30 | -5.69% | 5.92% | 47.0% |
| 5 | -2.76 | 0.16 | -4.26% | 4.25% | 33.7% |
| 10 | -2.19 | 0.11 | -3.25% | 3.17% | 25.1% |
| 20 | -1.73 | 0.00 | -2.57% | 2.32% | 18.4% |
| 40 | -1.32 | -0.06 | -2.07% | 1.72% | 13.6% |
| 60 | -1.16 | -0.11 | -1.89% | 1.46% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.06 | -0.05 | -0.13 | -0.13 | -0.06 | -0.11 | -0.08 | -0.01 | 0.08 | 0.09 | 0.03 | -0.03 | -0.03 | -0.09 | -0.01 | -0.01 | 0.06 | -0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 3.05 | -7.44 | 3.05 | -7.44 | 0.78 | -0.33 |
| 2013 | 0.18 | 1.03 | -10.72 | 1.03 | -10.72 | 0.50 | -1.12 |
| 2014 | 0.11 | 0.44 | -9.90 | 0.44 | -9.90 | -1.02 | -2.60 |
| 2015 | 0.15 | 0.70 | -8.18 | 0.70 | -8.18 | -0.51 | -1.65 |
| 2016 | 0.07 | 0.91 | -8.57 | 0.91 | -8.57 | 1.03 | -0.18 |
| 2017 | -0.17 | -1.18 | -12.56 | -1.18 | -12.56 | -1.84 | -3.20 |
| 2018 | 0.16 | 2.07 | -8.40 | 2.07 | -8.40 | -0.91 | -2.35 |
| 2019 | -0.06 | 0.52 | -9.32 | 0.52 | -9.32 | 0.27 | -1.03 |
| 2020 | 0.33 | 0.87 | -1.97 | 0.87 | -1.97 | -0.38 | -0.95 |
| 2021 | 0.09 | 0.39 | -4.84 | 0.39 | -4.84 | 0.55 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 26% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.04% against 1.05%).
- Against the market: long side 0.51% a year (Sharpe 0.66), short side 0.55% (Sharpe 0.66; positive = its names lagged the market); long share 48%. Raw: long 8.39%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.46% | 0.62 | 0.33 |
| mid | 33% | 0.35% | 0.44 | 0.33 |
| high | 24% | 0.25% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.031% | -2.9% | 2285 |
| XHR@2015-02-04 | XHR | 0.028% | 2.7% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.028% | 2.7% | 1951 |
| GCO@2004-01-02 | GCO | 0.028% | 2.7% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.028% | 2.6% | 2517 |
| WYNw@2006-07-19 | TNL | 0.028% | 2.6% | 2516 |
| PANL@2004-01-02 | OLED | 0.027% | 2.5% | 2517 |
| DVAX@2004-02-19 | DVAX | -0.026% | -2.5% | 1029 |
| SLCA@2012-02-01 | SLCA | 0.025% | 2.4% | 1740 |
| CHEF@2011-07-28 | CHEF | 0.025% | 2.3% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2181% | 2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1455% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00105 | 121.7% | 0.1272% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00098 | 119.6% | -0.1174% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00069 | 170.8% | 0.1173% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00065 | 172.2% | 0.1113% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1105% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00092 | 120.1% | 0.1100% | 1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00159 | 67.9% | 0.1081% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00052 | 199.7% | 0.1043% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.14 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **66,047**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
