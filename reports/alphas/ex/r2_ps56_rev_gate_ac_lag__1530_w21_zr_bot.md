# r2_ps56_rev_gate_ac_lag__1530_w21_zr_bot

__1530_w21_zr within the less liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.67** |
| Sharpe, gross, unsmoothed | 2.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.68 / 2.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.84 / 2.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 3.56 |
| IC t-stat (Newey-West, 10 lags) | 10.04 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 10.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.39 |
| Sharpe, net, traded one session later | -1.06 |
| Sharpe, net of the cost model ($100M) | -4.50 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 17.6% |
| cost-model cost a year | 9.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.55% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.67 | 2.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.67 | 2.43 |
| residual Sharpe after momentum and reversal | 2.68 | 2.41 |
| Sharpe, gross, returns clipped at ±30% | 2.84 | 2.56 |
| rank IC x 100 | 0.55 | 0.55 |
| IC t-stat | 10.04 | 9.82 |
| P&L t-stat, gross, unsmoothed | 7.64 | 7.32 |
| Sharpe, gross, best-net half-life | 0.58 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.70 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.67 | **2.68** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 2.67 | 2.68 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.08 | 0.02 | -0.02 | 0.01 | 0.13 | -0.23 | -0.11 | -0.06 | -0.15 | 0.03 | 0.06 | 0.01 | 0.02 | -0.02 | 0.10 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.39 | 2.67 | -12.11% | 16.25% | 129.0% |
| 2 | -3.85 | 1.92 | -6.89% | 10.09% | 80.1% |
| 5 | -2.66 | 1.33 | -4.73% | 6.85% | 54.3% |
| 10 | -1.98 | 0.97 | -3.49% | 4.95% | 39.3% |
| 20 | -1.42 | 0.72 | -2.53% | 3.56% | 28.2% |
| 40 | -0.94 | 0.61 | -1.74% | 2.61% | 20.7% |
| 60 | -0.72 | 0.58 | -1.37% | 2.22% | 17.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | -0.02 | -0.03 | -0.01 | -0.03 | -0.07 | -0.06 | -0.05 | -0.01 | -0.06 | 0.03 | -0.01 | -0.02 | -0.03 | -0.03 | -0.08 | -0.01 | -0.06 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.22 | -11.23 | 1.22 | -11.23 | 1.46 | -0.10 |
| 2013 | 0.70 | 4.30 | -9.34 | 4.30 | -9.34 | 1.91 | 0.16 |
| 2014 | 0.18 | -0.18 | -12.21 | -0.18 | -12.21 | -0.58 | -1.88 |
| 2015 | 0.55 | 2.78 | -7.61 | 2.78 | -7.61 | 1.49 | 0.16 |
| 2016 | 0.87 | 3.97 | -4.94 | 3.97 | -4.94 | 0.33 | -1.12 |
| 2017 | 0.40 | 1.15 | -10.74 | 1.15 | -10.74 | -0.39 | -2.17 |
| 2018 | 0.37 | 2.14 | -8.67 | 2.14 | -8.67 | 0.73 | -0.64 |
| 2019 | 0.95 | 4.66 | -5.82 | 4.66 | -5.82 | -0.21 | -1.36 |
| 2020 | 0.85 | 4.19 | -2.60 | 4.19 | -2.60 | 1.53 | 0.62 |
| 2021 | 0.27 | 1.80 | -8.05 | 1.80 | -8.05 | -0.40 | -1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.67

- Top 1% of name-days: 11% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 2.84 (return a year 4.47% against 4.39%).
- Against the market: long side 2.03% a year (Sharpe 1.06), short side 2.36% (Sharpe 1.24; positive = its names lagged the market); long share 46%. Raw: long 9.91%, short -5.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 3.77% | 2.71 | 0.66 |
| mid | 14% | 0.62% | 0.64 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | 0.064% | 1.5% | 2488 |
| GLNG@2004-01-02 | GLNG | 0.062% | 1.4% | 1003 |
| RRGB@2004-01-02 | RRGB | 0.056% | 1.3% | 2513 |
| SCHN@2004-01-02 | SCHN | 0.055% | 1.2% | 2517 |
| DVAX@2004-02-19 | DVAX | 0.051% | 1.2% | 776 |
| PTCT@2013-06-20 | PTCT | -0.050% | -1.1% | 1167 |
| BAS@2005-12-09 | BAS | 0.048% | 1.1% | 1042 |
| VNDA@2006-04-12 | VNDA | -0.048% | -1.1% | 2096 |
| ITCI@2014-01-31 | ITCI | -0.047% | -1.1% | 1395 |
| GHDX@2005-09-29 | GHDX | 0.045% | 1.0% | 1812 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00178 | 171.6% | -0.3060% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2775% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00164 | 168.1% | -0.2763% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00167 | 151.2% | -0.2524% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00154 | 146.0% | 0.2244% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00230 | 95.9% | -0.2206% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00229 | 92.6% | 0.2117% | 0.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00221 | 89.7% | -0.1980% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00155 | 112.4% | -0.1739% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00152 | 109.7% | 0.1662% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.00 | 0.36 | -1.10 |

## Trials

Trials in this window, every evaluation counted: **68,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
