# r2_ps56_rev_gate_ac_lag__1530_w21_bot

__1530_w21 within the less liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.45** |
| Sharpe, gross, unsmoothed | 2.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.51 / 2.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.65 / 2.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 3.52 |
| IC t-stat (Newey-West, 10 lags) | 9.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 10.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.13 |
| Sharpe, net, traded one session later | -1.08 |
| Sharpe, net of the cost model ($100M) | -4.58 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 17.6% |
| cost-model cost a year | 9.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.45 | 2.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.45 | 2.22 |
| residual Sharpe after momentum and reversal | 2.51 | 2.24 |
| Sharpe, gross, returns clipped at ±30% | 2.65 | 2.38 |
| rank IC x 100 | 0.54 | 0.54 |
| IC t-stat | 9.88 | 9.75 |
| P&L t-stat, gross, unsmoothed | 7.26 | 6.98 |
| Sharpe, gross, best-net half-life | 0.56 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.71 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.45 | **2.51** | -0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 2.45 | 2.51 | -0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.07 | 0.02 | -0.01 | -0.00 | 0.13 | -0.23 | -0.11 | -0.06 | -0.16 | 0.03 | 0.07 | 0.00 | 0.02 | -0.01 | 0.10 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.13 | 2.45 | -12.27% | 16.24% | 128.9% |
| 2 | -3.77 | 1.84 | -6.95% | 10.10% | 80.2% |
| 5 | -2.63 | 1.33 | -4.72% | 6.86% | 54.4% |
| 10 | -1.98 | 0.99 | -3.47% | 4.95% | 39.3% |
| 20 | -1.44 | 0.72 | -2.54% | 3.56% | 28.3% |
| 40 | -0.97 | 0.60 | -1.78% | 2.61% | 20.7% |
| 60 | -0.75 | 0.56 | -1.42% | 2.22% | 17.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | -0.03 | -0.00 | -0.00 | -0.04 | -0.08 | -0.04 | -0.05 | 0.01 | -0.07 | 0.04 | -0.02 | -0.01 | -0.02 | -0.02 | -0.08 | 0.00 | -0.06 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.61 | -11.96 | 0.61 | -11.96 | 1.48 | -0.08 |
| 2013 | 0.67 | 3.97 | -9.50 | 3.97 | -9.50 | 1.85 | 0.10 |
| 2014 | 0.17 | -0.25 | -12.45 | -0.25 | -12.45 | -0.78 | -2.09 |
| 2015 | 0.62 | 2.62 | -7.67 | 2.62 | -7.67 | 1.43 | 0.04 |
| 2016 | 0.91 | 4.04 | -4.88 | 4.04 | -4.88 | 0.16 | -1.34 |
| 2017 | 0.35 | 0.99 | -11.01 | 0.99 | -11.01 | -0.43 | -2.19 |
| 2018 | 0.39 | 2.25 | -8.49 | 2.25 | -8.49 | 0.46 | -0.91 |
| 2019 | 0.99 | 4.91 | -5.52 | 4.91 | -5.52 | 0.20 | -0.97 |
| 2020 | 0.76 | 3.24 | -2.39 | 3.24 | -2.39 | 1.61 | 0.69 |
| 2021 | 0.25 | 1.77 | -8.02 | 1.77 | -8.02 | -0.43 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.45

- Top 1% of name-days: 8% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 2.65 (return a year 4.33% against 4.22%).
- Against the market: long side 1.92% a year (Sharpe 1.01), short side 2.30% (Sharpe 1.18; positive = its names lagged the market); long share 46%. Raw: long 9.80%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 3.58% | 2.48 | 0.66 |
| mid | 15% | 0.64% | 0.64 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.059% | 1.4% | 1003 |
| SCHN@2004-01-02 | SCHN | 0.055% | 1.3% | 2517 |
| RRGB@2004-01-02 | RRGB | 0.053% | 1.3% | 2513 |
| AMHC@2004-01-02 | TVTY | 0.052% | 1.2% | 2488 |
| DVAX@2004-02-19 | DVAX | 0.050% | 1.2% | 776 |
| BAS@2005-12-09 | BAS | 0.049% | 1.2% | 1042 |
| PTCT@2013-06-20 | PTCT | -0.048% | -1.1% | 1167 |
| RDYN@2006-06-28 | CSII | 0.048% | 1.1% | 1615 |
| GHDX@2005-09-29 | GHDX | 0.047% | 1.1% | 1812 |
| WOR@2004-01-02 | WOR | 0.044% | 1.1% | 2419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00266 | 124.5% | 0.3308% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00185 | 171.6% | -0.3183% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00166 | 168.1% | -0.2786% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00168 | 151.2% | -0.2545% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2518% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00192 | 130.0% | -0.2499% | -0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00236 | 95.9% | -0.2268% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00227 | 92.6% | 0.2102% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00173 | 121.7% | 0.2099% | 0.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00222 | 89.7% | -0.1989% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.96 | 0.37 | -1.10 |

## Trials

Trials in this window, every evaluation counted: **67,713**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
