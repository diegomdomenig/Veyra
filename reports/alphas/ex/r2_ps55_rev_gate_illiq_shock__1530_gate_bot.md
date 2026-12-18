# r2_ps55_rev_gate_illiq_shock__1530_gate_bot

__1530_gate within the less liquid half.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.83** |
| Sharpe, gross, unsmoothed | 1.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.86 / 1.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.84 / 1.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.93 |
| IC t-stat (Newey-West, 10 lags) | 5.97 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 6.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.88 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -2.56 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 11.9% |
| cost-model cost a year | 5.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.83 | 1.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.83 | 1.67 |
| residual Sharpe after momentum and reversal | 1.86 | 1.72 |
| Sharpe, gross, returns clipped at ±30% | 1.84 | 1.68 |
| rank IC x 100 | 0.28 | 0.27 |
| IC t-stat | 5.97 | 5.64 |
| P&L t-stat, gross, unsmoothed | 5.38 | 5.01 |
| Sharpe, gross, best-net half-life | 0.56 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.83 | **1.86** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.83 | 1.86 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | 0.10 | -0.02 | 0.01 | -0.05 | 0.25 | 0.05 | 0.09 | 0.11 | -0.07 | -0.10 | -0.05 | -0.09 | 0.06 | 0.08 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.88 | 1.83 | -8.85% | 11.34% | 90.0% |
| 2 | -2.68 | 1.54 | -4.38% | 6.64% | 52.7% |
| 5 | -1.70 | 1.15 | -2.86% | 4.54% | 36.0% |
| 10 | -1.21 | 0.87 | -2.06% | 3.30% | 26.2% |
| 20 | -0.82 | 0.67 | -1.46% | 2.38% | 18.9% |
| 40 | -0.48 | 0.58 | -0.90% | 1.75% | 13.9% |
| 60 | -0.32 | 0.56 | -0.63% | 1.49% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.20 | 0.10 | 0.09 | 0.02 | 0.03 | 0.05 | 0.02 | -0.08 | -0.05 | 0.02 | -0.02 | -0.02 | -0.08 | -0.04 | 0.01 | 0.02 | 0.01 | 0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.73 | -7.32 | 1.73 | -7.32 | 1.00 | -0.06 |
| 2013 | 0.16 | 1.79 | -8.34 | 1.79 | -8.34 | 0.47 | -0.72 |
| 2014 | 0.12 | 1.84 | -7.40 | 1.84 | -7.40 | 1.49 | 0.89 |
| 2015 | 0.29 | 2.08 | -5.87 | 2.08 | -5.87 | -0.92 | -1.85 |
| 2016 | 0.26 | 1.27 | -5.88 | 1.27 | -5.88 | 1.11 | -0.04 |
| 2017 | 0.17 | 2.70 | -5.91 | 2.70 | -5.91 | 0.40 | -0.59 |
| 2018 | 0.04 | -0.11 | -8.83 | -0.11 | -8.83 | 1.74 | 0.77 |
| 2019 | 0.55 | 1.90 | -5.41 | 1.90 | -5.41 | 0.01 | -0.85 |
| 2020 | 0.55 | 3.71 | -1.60 | 3.71 | -1.60 | 0.25 | -0.49 |
| 2021 | 0.28 | 0.73 | -7.07 | 0.73 | -7.07 | -0.00 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.83

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.84 (return a year 2.63% against 2.75%).
- Against the market: long side 1.62% a year (Sharpe 0.86), short side 1.13% (Sharpe 0.61; positive = its names lagged the market); long share 59%. Raw: long 9.50%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 2.29% | 1.76 | 0.66 |
| mid | 17% | 0.46% | 0.50 | 0.34 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.061% | 2.2% | 1782 |
| UCO@2004-01-02 | AROC | 0.056% | 2.0% | 1741 |
| ATRA@2014-10-16 | ATRA | 0.055% | 2.0% | 1547 |
| TMSTw@2014-06-19 | TMST | -0.051% | -1.9% | 1173 |
| VVI@2004-01-02 | VVI | 0.051% | 1.8% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.050% | 1.8% | 2480 |
| ALDR@2014-05-08 | ALDR | 0.050% | 1.8% | 962 |
| ICPT@2012-10-11 | ICPT | 0.049% | 1.8% | 297 |
| ITCI@2014-01-31 | ITCI | -0.048% | -1.7% | 1395 |
| AMKR@2004-01-02 | AMKR | -0.045% | -1.6% | 1876 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00182 | 281.1% | 0.5107% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00208 | 193.5% | -0.4026% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00178 | 151.2% | 0.2691% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00202 | 119.6% | 0.2418% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00181 | 130.4% | -0.2366% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00153 | 145.0% | -0.2217% | -0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00216 | 92.6% | -0.1996% | -0.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00250 | -75.9% | -0.1894% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00195 | 95.1% | -0.1850% | -0.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00218 | 79.9% | -0.1744% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.18 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **59,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
