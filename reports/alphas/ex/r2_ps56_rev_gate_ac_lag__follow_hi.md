# r2_ps56_rev_gate_ac_lag__follow_hi

+z(t-1) only in the top third of mean(rho_2, rho_3).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.02 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.24 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 833% / 20% / -294% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -2.34% |
| daily turnover | 14.6% |
| cost-model cost a year | 6.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.58% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.14 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.36 | -0.14 |
| residual Sharpe after momentum and reversal | 0.02 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.18 |
| rank IC x 100 | 0.02 | 0.00 |
| IC t-stat | 0.32 | 0.01 |
| P&L t-stat, gross, unsmoothed | -1.05 | -0.50 |
| Sharpe, gross, best-net half-life | -0.06 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.57 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **0.02** | 0.57 | -0.43 | 0.60 |
| unsmoothed (h0) | -0.36 | 0.22 | -0.04 | -0.62 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.30 | 0.03 | 0.07 | -0.04 | -0.16 | 0.58 | 0.37 | 0.23 | 0.29 | -0.26 | -0.34 | -0.24 | -0.25 | 0.16 | 0.59 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.36 | -0.36 | -18.97% | 17.44% | 138.4% |
| 2 | -3.01 | -0.61 | -12.34% | 9.60% | 76.2% |
| 5 | -2.23 | -0.63 | -9.08% | 6.25% | 49.6% |
| 10 | -1.74 | -0.57 | -6.90% | 4.38% | 34.7% |
| 20 | -1.26 | -0.41 | -4.91% | 3.05% | 24.2% |
| 40 | -0.81 | -0.19 | -3.17% | 2.18% | 17.3% |
| 60 | -0.59 | -0.06 | -2.34% | 1.84% | 14.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.07 | -0.05 | 0.13 | 0.04 | -0.04 | -0.02 | -0.01 | 0.13 | 0.03 | -0.03 | -0.03 | -0.03 | 0.14 | 0.00 | 0.00 | -0.12 | 0.08 | 0.12 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.36 | -0.86 | -1.57 | -9.50 | -0.36 | -0.86 |
| 2013 | 0.04 | 0.41 | -0.57 | 0.14 | -9.31 | 0.41 | -0.57 |
| 2014 | 0.30 | 0.92 | 0.39 | 1.79 | -5.49 | 0.92 | 0.39 |
| 2015 | -0.39 | 1.57 | 1.07 | -0.49 | -6.68 | 1.57 | 1.07 |
| 2016 | 0.26 | -1.93 | -2.74 | -0.26 | -6.95 | -1.93 | -2.74 |
| 2017 | -0.17 | -0.91 | -1.73 | -0.63 | -8.01 | -0.91 | -1.73 |
| 2018 | -0.19 | 0.04 | -0.70 | -1.36 | -9.09 | 0.04 | -0.70 |
| 2019 | 0.22 | -0.66 | -1.33 | 0.87 | -5.86 | -0.66 | -1.33 |
| 2020 | -0.18 | -0.54 | -0.83 | -1.81 | -4.24 | -0.54 | -0.83 |
| 2021 | 0.50 | 0.37 | -0.11 | 0.76 | -2.91 | 0.37 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: 833% of the gross P&L (20% of the absolute contributions); top 10 names: -294%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.89% against -0.25%).
- Against the market: long side 0.34% a year (Sharpe 0.13), short side -0.58% (Sharpe -0.28; positive = its names lagged the market); long share -141%. Raw: long 8.20%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | -0.37% | -0.27 | 0.34 |
| mid | -128% | 0.32% | 0.15 | 0.34 |
| high | 79% | -0.20% | -0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.265% | -107.0% | 2014 |
| AVII@2004-01-02 | SRPT | 0.259% | -104.2% | 2328 |
| GME@2004-01-02 | GME | 0.098% | -39.6% | 2285 |
| STRP@2013-08-01 |  | 0.082% | -33.1% | 565 |
| CYH@2004-01-02 | CYH | 0.082% | -33.1% | 1699 |
| DNJR@2018-03-20 | BTBT | -0.079% | 31.8% | 190 |
| ENPH@2012-03-30 | ENPH | 0.077% | -31.2% | 869 |
| ESPR@2013-06-26 | ESPR | 0.074% | -29.9% | 1762 |
| IDIX@2004-07-22 | IDIX | -0.065% | 26.2% | 208 |
| CRBP@2015-04-16 | CRBP | -0.064% | 26.0% | 859 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01570 | 199.7% | 3.1366% | -126.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00942 | 281.1% | 2.6471% | -106.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.02645 | -41.2% | -1.0897% | 44.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00665 | 109.7% | -0.7291% | 29.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00757 | 85.8% | 0.6493% | -26.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00300 | 171.6% | -0.5149% | 20.8% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.01381 | 37.0% | -0.5114% | 20.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00370 | 134.8% | 0.4990% | -20.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00775 | 61.6% | 0.4776% | -19.3% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00517 | -91.8% | 0.4743% | -19.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -1.37% against -1.29%).
- Against the market: long side -0.72% a year (Sharpe -0.36), short side -0.56% (Sharpe -0.26; positive = its names lagged the market); long share 56%. Raw: long 7.16%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.64% | -0.40 | 0.34 |
| mid | 39% | -0.50% | -0.27 | 0.34 |
| high | 11% | -0.14% | -0.09 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.201% | -15.6% | 504 |
| ITCI@2014-01-31 | ITCI | -0.077% | 6.0% | 412 |
| ICPT@2012-10-11 | ICPT | 0.060% | -4.7% | 655 |
| AIMT@2015-08-06 | AIMT | -0.058% | 4.5% | 424 |
| ARNA@2004-01-02 | ARNA | -0.056% | 4.4% | 412 |
| DCPH@2017-09-28 | DCPH | -0.054% | 4.2% | 270 |
| SPR@2006-11-21 | SPR | -0.053% | 4.1% | 663 |
| WLL@2004-01-02 | WLL | 0.052% | -4.0% | 727 |
| MWK@2019-06-12 | ATER | 0.052% | -4.0% | 124 |
| THC@2004-01-02 | THC | -0.051% | 4.0% | 719 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00249 | 281.1% | 0.7005% | -5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00318 | 193.5% | -0.6156% | 4.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00351 | 171.6% | -0.6022% | 4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00362 | 134.8% | 0.4879% | -3.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00444 | 103.9% | 0.4614% | -3.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00389 | 92.7% | 0.3608% | -2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00172 | 172.2% | 0.2968% | -2.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00437 | 67.9% | 0.2967% | -2.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00394 | 74.3% | -0.2926% | 2.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00227 | 124.5% | -0.2828% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.00 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **66,327**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
