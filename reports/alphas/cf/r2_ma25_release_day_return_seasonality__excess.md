# r2_ma25_release_day_return_seasonality__excess

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the event mean minus the stock's mean e over all of the last 750 sessions, over the event mean's standard error (seasonal part only).

Family MA, catalogue idea MA25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.80 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.96 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 10% / 4% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.55 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -2.71 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 16.3% |
| cost-model cost a year | 5.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.69% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.93 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.06 | 0.61 |
| residual Sharpe after momentum and reversal | 0.80 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 1.03 |
| rank IC x 100 | 0.56 | 0.77 |
| IC t-stat | 1.42 | 1.28 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.78 |
| Sharpe, gross, best-net half-life | 0.80 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.05 |
| best-net half-life | 5 | 5 |
| style R² | 0.28 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.80 | **0.80** | 0.13 | -0.03 | 0.18 |
| unsmoothed (h0) | 0.06 | 0.03 | 0.02 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.14 | 0.12 | 0.02 | -0.01 | -0.20 | 0.44 | 0.13 | -0.05 | 0.14 | 0.10 | 0.19 | 0.04 | 0.09 | -0.01 | 0.28 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.21 | 0.06 | -3.17% | 3.18% | 25.2% |
| 2 | -1.99 | 0.10 | -2.57% | 2.56% | 20.3% |
| 5 | -0.57 | 0.80 | -0.94% | 2.05% | 16.3% |
| 10 | -0.65 | -0.23 | -1.08% | 0.44% | 3.5% |
| 20 | -0.82 | -0.43 | -1.30% | 0.37% | 2.9% |
| 40 | -0.93 | -0.54 | -1.40% | 0.34% | 2.7% |
| 60 | -0.93 | -0.54 | -1.40% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | -0.49 | -0.19 | -0.16 | 0.70 | 0.41 | 0.84 | -0.35 | 0.19 | 0.58 | 0.17 | 0.43 | 0.97 | -1.26 | -0.56 | -0.48 | 0.32 | -0.13 | -0.18 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.78 | 0.82 | -0.37 | 0.46 | -3.66 | 0.82 | -0.37 |
| 2023 | 0.34 | 0.80 | -0.84 | -0.41 | -4.83 | 0.80 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.80

- Top 1% of name-days: -64% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.56% against 1.32%).
- Against the market: long side 1.69% a year (Sharpe 1.35), short side -0.37% (Sharpe -0.37; positive = its names lagged the market); long share 128%. Raw: long 0.95%, short 0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.28% | -0.30 | 0.26 |
| mid | 60% | 0.80% | 0.80 | 0.28 |
| high | 61% | 0.81% | 1.08 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTI@2004-01-02 | FTI | 0.123% | 9.3% | 423 |
| NVAX@2004-01-02 | NVAX | 0.121% | 9.1% | 423 |
| AVYA@2018-01-17 | AVYA | -0.110% | -8.3% | 87 |
| INSW@2016-12-01 | INSW | 0.101% | 7.7% | 423 |
| RETA@2016-05-26 |  | -0.093% | -7.0% | 372 |
| ELF@2016-09-22 | ELF | -0.092% | -7.0% | 423 |
| CDXS@2010-04-22 | CDXS | -0.087% | -6.6% | 214 |
| RDFN@2017-07-28 | RDFN | 0.086% | 6.5% | 352 |
| BYND@2019-05-02 | BYND | 0.079% | 6.0% | 421 |
| MYOV@2016-10-27 |  | -0.076% | -5.7% | 266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00075 | 198.9% | -0.1492% | -5.7% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00162 | 81.7% | -0.1326% | -5.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00151 | -83.1% | -0.1255% | -4.8% | yes |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00135 | 82.5% | 0.1115% | 4.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00037 | 268.1% | -0.0997% | -3.8% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00164 | 52.6% | 0.0862% | 3.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00069 | 124.8% | -0.0856% | -3.3% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.00168 | 50.7% | -0.0850% | -3.2% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00114 | -70.5% | -0.0806% | -3.1% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.00156 | -50.6% | 0.0791% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -2066% of the gross P&L (10% of the absolute contributions); top 10 names: -589%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.16% against 0.04%).
- Against the market: long side -0.11% a year (Sharpe -0.24), short side 0.15% (Sharpe 0.35; positive = its names lagged the market); long share -318%. Raw: long 4.27%, short -4.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -263% | -0.11% | -0.26 | 0.04 |
| mid | 75% | 0.03% | 0.10 | 0.04 |
| high | 288% | 0.12% | 0.41 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWOU@2014-03-28 | TWOU | -0.071% | -176.2% | 45 |
| CVNA@2017-04-28 | CVNA | -0.055% | -135.0% | 61 |
| TDS@2004-01-02 | TDS | -0.052% | -129.0% | 64 |
| BILL@2019-12-12 | BILL | -0.051% | -126.8% | 51 |
| USM@2004-01-02 | USM | -0.051% | -124.6% | 64 |
| PACB@2010-10-27 | PACB | -0.049% | -119.8% | 59 |
| LTHM@2018-10-11 | LTHM | 0.048% | 117.9% | 64 |
| TXG@2019-09-12 | TXG | -0.044% | -109.7% | 59 |
| CLB@2004-01-02 | CLB | 0.044% | 107.9% | 64 |
| RNG@2013-09-27 | RNG | 0.043% | 106.5% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | -0.00094 | 92.9% | -0.0875% | -108.5% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00089 | 87.8% | -0.0785% | -97.5% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00118 | 58.8% | 0.0694% | 86.2% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00102 | 63.4% | 0.0643% | 79.8% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00065 | 81.7% | -0.0533% | -66.1% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | -0.00095 | 55.7% | -0.0530% | -65.8% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | 0.00109 | -47.9% | -0.0524% | -65.0% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00106 | 49.2% | -0.0520% | -64.5% |  |
| 2022-11-10 | EBIX@2004-01-02 | EBIX | 0.00120 | 42.1% | 0.0504% | 62.5% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00083 | 57.7% | -0.0479% | -59.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.66 | 0.84 |

## Trials

Trials in this window, every evaluation counted: **3,998**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
