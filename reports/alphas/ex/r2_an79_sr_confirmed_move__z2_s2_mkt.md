# r2_an79_sr_confirmed_move__z2_s2_mkt

As z2_s2, market + style neutralisation.

Family AN, catalogue idea AN79; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.83.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.59 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.67 | 0.48 |
| residual Sharpe after momentum and reversal | 0.30 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.65 |
| rank IC x 100 | 0.26 | 0.33 |
| IC t-stat | 3.86 | 4.02 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.56 |
| Sharpe, gross, best-net half-life | 0.59 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.29 |
| best-net half-life | 40 | 60 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.30** | 0.14 | 0.25 | 0.25 |
| unsmoothed (h0) | 0.67 | 0.30 | 0.14 | 0.25 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.04 | 0.08 | 0.01 | -0.02 | 0.09 | 0.26 | -0.15 | 0.14 | 0.01 | -0.15 | -0.05 | 0.01 | -0.00 | 0.17 | 0.13 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.67 | -1.06% | 2.70% | 21.4% |
| 2 | -0.24 | 0.55 | -0.64% | 1.84% | 14.6% |
| 5 | -0.11 | 0.57 | -0.26% | 1.38% | 11.0% |
| 10 | 0.05 | 0.63 | 0.11% | 1.04% | 8.3% |
| 20 | 0.18 | 0.65 | 0.37% | 0.76% | 6.0% |
| 40 | 0.20 | 0.59 | 0.42% | 0.57% | 4.5% |
| 60 | 0.18 | 0.53 | 0.37% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.25 | 0.26 | 0.27 | 0.24 | 0.21 | 0.22 | 0.20 | 0.19 | 0.20 | 0.16 | 0.14 | 0.13 | 0.16 | 0.19 | 0.18 | 0.15 | 0.15 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.48 | -0.91 | 0.48 | -0.91 | 0.85 | 0.42 |
| 2013 | 0.44 | 1.69 | -0.08 | 1.69 | -0.08 | 2.23 | 1.58 |
| 2014 | 0.26 | -0.69 | -2.01 | -0.69 | -2.01 | -0.76 | -1.13 |
| 2015 | -0.30 | -0.60 | -1.75 | -0.60 | -1.75 | -0.32 | -0.71 |
| 2016 | 0.69 | 1.79 | 0.80 | 1.79 | 0.80 | 0.60 | 0.17 |
| 2017 | 0.12 | 0.32 | -0.93 | 0.32 | -0.93 | -0.06 | -0.45 |
| 2018 | -0.02 | -0.46 | -1.89 | -0.46 | -1.89 | 1.92 | 1.47 |
| 2019 | 0.48 | 2.41 | 1.21 | 2.41 | 1.21 | -0.33 | -0.76 |
| 2020 | 0.11 | 0.57 | -0.05 | 0.57 | -0.05 | 1.40 | 1.07 |
| 2021 | 0.57 | 1.33 | 0.44 | 1.33 | 0.44 | 1.03 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -29% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.98% against 1.89%).
- Against the market: long side 0.82% a year (Sharpe 0.33), short side 1.08% (Sharpe 0.54; positive = its names lagged the market); long share 43%. Raw: long 8.68%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.48% | 0.48 | 0.14 |
| mid | 34% | 0.64% | 0.43 | 0.33 |
| high | 41% | 0.78% | 0.43 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.105% | -5.5% | 954 |
| TSLA@2010-06-29 | TSLA | 0.088% | 4.7% | 695 |
| NCLH@2013-01-18 | NCLH | 0.071% | 3.7% | 678 |
| SOLR@2008-07-24 |  | 0.062% | 3.3% | 223 |
| EAT@2004-01-02 | EAT | 0.060% | 3.2% | 1170 |
| UAUA@2006-02-02 | UAL | 0.058% | 3.0% | 1125 |
| MTDR@2012-02-02 | MTDR | -0.055% | -2.9% | 1183 |
| MYOK@2015-10-29 | MYOK | -0.054% | -2.9% | 312 |
| SPLK@2012-04-19 | SPLK | -0.054% | -2.8% | 1005 |
| FD@2004-01-02 | M | -0.052% | -2.8% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00636 | -87.3% | 0.5556% | 2.9% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00503 | -92.8% | 0.4668% | 2.5% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00499 | 74.6% | -0.3724% | -2.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00369 | 92.6% | -0.3417% | -1.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00627 | -51.5% | 0.3225% | 1.7% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.00876 | 35.7% | -0.3127% | -1.7% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.01185 | 26.3% | -0.3115% | -1.6% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00490 | -62.2% | -0.3043% | -1.6% |  |
| 2016-04-29 | STX@2004-01-02 | STX | -0.01562 | -19.1% | 0.2979% | 1.6% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.00620 | 45.6% | -0.2830% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.31 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **94,803**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
