# r2_pa15_ou_expected_drift__kmed_all

__kmed on every name with 48 of 60 residuals (no OU validity filter).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 1.48% |
| daily turnover | 10.8% |
| cost-model cost a year | 3.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 1.44% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 0.86 |
| residual Sharpe after momentum and reversal | 1.09 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.88 |
| rank IC x 100 | 0.04 | -0.01 |
| IC t-stat | 0.25 | -0.10 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.45 |
| Sharpe, gross, best-net half-life | 1.09 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.39 |
| best-net half-life | 2 | 5 |
| style R² | 0.57 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **1.09** | -0.19 | 0.59 | 0.59 |
| unsmoothed (h0) | 1.15 | 1.09 | -0.19 | 0.59 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | -0.02 | -0.12 | 0.09 | 0.28 | -0.32 | -0.55 | -0.04 | -0.30 | 0.15 | 0.27 | 0.18 | 0.19 | -0.03 | 0.57 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 1.15 | 0.44% | 2.88% | 22.9% |
| 2 | 0.52 | 1.09 | 1.48% | 1.36% | 10.8% |
| 5 | 0.50 | 0.95 | 1.34% | 0.98% | 7.8% |
| 10 | 0.36 | 0.75 | 0.99% | 0.79% | 6.3% |
| 20 | 0.18 | 0.48 | 0.52% | 0.65% | 5.2% |
| 40 | -0.01 | 0.23 | -0.04% | 0.54% | 4.3% |
| 60 | -0.11 | 0.10 | -0.38% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.03 | -0.01 | -0.03 | -0.03 | -0.06 | -0.08 | -0.09 | -0.11 | -0.10 | -0.16 | -0.17 | -0.20 | -0.19 | -0.18 | -0.21 | -0.24 | -0.25 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.68 | 0.96 | 2.68 | 0.96 | 2.40 | 1.54 |
| 2013 | 0.07 | 0.57 | -1.59 | 0.57 | -1.59 | 0.28 | -0.80 |
| 2014 | 0.24 | 0.63 | -1.17 | 0.63 | -1.17 | 0.77 | -0.18 |
| 2015 | -0.58 | -0.42 | -1.96 | -0.42 | -1.96 | -0.71 | -1.50 |
| 2016 | 0.41 | 2.15 | 0.58 | 2.15 | 0.58 | 2.48 | 1.65 |
| 2017 | 0.06 | 0.84 | -1.17 | 0.84 | -1.17 | 0.58 | -0.40 |
| 2018 | -0.41 | 0.57 | -1.13 | 0.57 | -1.13 | -0.12 | -0.97 |
| 2019 | -0.08 | 0.74 | -0.81 | 0.74 | -0.81 | 1.07 | 0.28 |
| 2020 | 0.25 | 2.03 | 1.58 | 2.03 | 1.58 | 1.87 | 1.61 |
| 2021 | -0.02 | 1.98 | 0.92 | 1.98 | 0.92 | 2.08 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 75% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 3.61% against 3.57%).
- Against the market: long side 1.85% a year (Sharpe 1.17), short side 1.72% (Sharpe 1.08; positive = its names lagged the market); long share 52%. Raw: long 9.73%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.89% | 0.85 | 0.33 |
| mid | 40% | 1.43% | 1.15 | 0.33 |
| high | 35% | 1.25% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.045% | 1.3% | 1981 |
| TGI@2004-01-02 | TGI | 0.037% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.034% | 1.0% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.026% | -0.7% | 1419 |
| TDSC@2004-01-02 | DDD | -0.026% | -0.7% | 2382 |
| ASF@2004-01-02 | NSP | -0.025% | -0.7% | 2517 |
| MRTX@2013-07-15 | MRTX | -0.024% | -0.7% | 1011 |
| CLVS@2011-11-16 | CLVS | -0.023% | -0.7% | 1757 |
| FARO@2004-01-02 | FARO | 0.023% | 0.6% | 2517 |
| GCO@2004-01-02 | GCO | 0.023% | 0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00103 | 170.8% | 0.1754% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1694% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1637% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1315% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00115 | 109.7% | 0.1256% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1247% | 0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00096 | 112.4% | -0.1077% | -0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00079 | 130.0% | 0.1026% | 0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00102 | 96.0% | -0.0976% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00102 | 95.1% | -0.0973% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.01 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **29,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
