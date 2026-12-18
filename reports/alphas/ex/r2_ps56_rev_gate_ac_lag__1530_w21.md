# r2_ps56_rev_gate_ac_lag__1530_w21

__1530 with rho_1 over the last 21 sessions only (the recent path).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.16** |
| Sharpe, gross, unsmoothed | 2.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.25 / 2.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.31 / 2.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 3.46 |
| IC t-stat (Newey-West, 10 lags) | 9.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 9.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.74 |
| Sharpe, net, traded one session later | -1.22 |
| Sharpe, net of the cost model ($100M) | -3.75 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.16 | 1.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.16 | 1.76 |
| residual Sharpe after momentum and reversal | 2.25 | 1.78 |
| Sharpe, gross, returns clipped at ±30% | 2.31 | 1.87 |
| rank IC x 100 | 0.59 | 0.60 |
| IC t-stat | 9.74 | 8.69 |
| P&L t-stat, gross, unsmoothed | 6.73 | 5.68 |
| Sharpe, gross, best-net half-life | 0.77 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 | -0.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.16 | **2.25** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 2.16 | 2.25 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.10 | 0.03 | 0.00 | 0.02 | 0.10 | -0.27 | -0.12 | -0.08 | -0.20 | 0.04 | 0.10 | 0.00 | 0.04 | -0.03 | 0.13 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.74 | 2.16 | -13.61% | 16.10% | 127.8% |
| 2 | -5.94 | 1.76 | -8.03% | 10.17% | 80.7% |
| 5 | -4.05 | 1.34 | -5.41% | 6.95% | 55.1% |
| 10 | -2.86 | 1.12 | -3.81% | 5.05% | 40.1% |
| 20 | -1.92 | 0.93 | -2.64% | 3.66% | 29.1% |
| 40 | -1.18 | 0.85 | -1.71% | 2.70% | 21.4% |
| 60 | -0.90 | 0.77 | -1.38% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.05 | -0.02 | -0.04 | -0.02 | -0.06 | -0.04 | -0.02 | -0.05 | -0.06 | 0.06 | 0.02 | -0.02 | -0.06 | 0.03 | -0.05 | -0.03 | 0.03 | 0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.18 | -17.14 | 0.18 | -17.14 | 2.41 | 0.45 |
| 2013 | 0.75 | 3.86 | -14.99 | 3.86 | -14.99 | 1.57 | -0.81 |
| 2014 | 0.50 | 1.40 | -14.61 | 1.40 | -14.61 | -0.84 | -2.68 |
| 2015 | 0.82 | 3.17 | -11.20 | 3.17 | -11.20 | 0.85 | -0.84 |
| 2016 | 0.78 | 2.85 | -9.55 | 2.85 | -9.55 | 1.44 | -0.52 |
| 2017 | 0.45 | 0.56 | -17.45 | 0.56 | -17.45 | -0.69 | -2.84 |
| 2018 | 0.52 | 2.37 | -13.30 | 2.37 | -13.30 | 1.79 | -0.13 |
| 2019 | 0.93 | 4.59 | -11.95 | 4.59 | -11.95 | 0.20 | -1.24 |
| 2020 | 0.79 | 2.55 | -4.56 | 2.55 | -4.56 | 1.84 | 0.57 |
| 2021 | 0.12 | 1.15 | -10.22 | 1.15 | -10.22 | -0.39 | -1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.16

- Top 1% of name-days: 12% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 2.31 (return a year 2.81% against 2.74%).
- Against the market: long side 1.08% a year (Sharpe 1.51), short side 1.66% (Sharpe 2.26; positive = its names lagged the market); long share 39%. Raw: long 8.97%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.90% | 2.49 | 0.33 |
| mid | 20% | 0.54% | 0.73 | 0.34 |
| high | 11% | 0.30% | 0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.034% | 1.2% | 1383 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.0% | 2013 |
| AMHC@2004-01-02 | TVTY | 0.028% | 1.0% | 2517 |
| KORS@2011-12-15 | CPRI | 0.026% | 0.9% | 2286 |
| SCHN@2004-01-02 | SCHN | 0.025% | 0.9% | 2517 |
| DVAX@2004-02-19 | DVAX | 0.025% | 0.9% | 1029 |
| CPE@2004-01-02 | CPE | -0.024% | -0.9% | 1426 |
| CJES@2011-07-29 | CJES | 0.024% | 0.9% | 818 |
| RRGB@2004-01-02 | RRGB | 0.024% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1698% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00119 | 134.8% | 0.1601% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1424% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00135 | 95.2% | 0.1284% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00096 | 130.0% | -0.1252% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00097 | 124.5% | 0.1210% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00080 | 151.2% | -0.1206% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00106 | 108.0% | -0.1145% | -0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00108 | 95.9% | -0.1041% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00107 | 92.6% | 0.0991% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.00 | 0.45 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **66,929**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
