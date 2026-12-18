# r2_fl73_surprisal_warning_score__brd1

FL73 breadth bucket: -1 for a firm with exactly 1 distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -171% / 11% / -12% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.42 |
| residual Sharpe after momentum and reversal | 0.49 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.39 |
| rank IC x 100 | 0.23 | 0.21 |
| IC t-stat | 3.69 | 3.27 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.30 |
| Sharpe, gross, best-net half-life | 0.41 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.22 |
| best-net half-life | 40 | 2 |
| style R² | 0.14 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.49** | 0.05 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.53 | 0.49 | 0.05 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.04 | 0.16 | 0.05 | -0.09 | 0.04 | 0.30 | 0.03 | 0.14 | 0.07 | -0.10 | -0.14 | -0.16 | -0.19 | 0.12 | 0.14 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.53 | -0.17% | 0.39% | 3.1% |
| 2 | -0.15 | 0.51 | -0.13% | 0.34% | 2.7% |
| 5 | -0.16 | 0.47 | -0.15% | 0.32% | 2.5% |
| 10 | -0.16 | 0.45 | -0.15% | 0.30% | 2.4% |
| 20 | -0.14 | 0.44 | -0.13% | 0.29% | 2.3% |
| 40 | -0.14 | 0.41 | -0.13% | 0.27% | 2.2% |
| 60 | -0.17 | 0.37 | -0.16% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.25 | 0.25 | 0.26 | 0.24 | 0.23 | 0.22 | 0.22 | 0.21 | 0.21 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 | 0.23 | 0.23 | 0.23 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.22 | 0.36 | 1.22 | 0.36 | 0.91 | 0.29 |
| 2013 | -0.00 | -2.06 | -2.93 | -2.06 | -2.93 | -2.05 | -2.73 |
| 2014 | 0.15 | 0.84 | 0.06 | 0.84 | 0.06 | 1.37 | 0.77 |
| 2015 | 0.28 | 1.32 | 0.56 | 1.32 | 0.56 | 0.99 | 0.42 |
| 2016 | 0.07 | 0.18 | -0.61 | 0.18 | -0.61 | -0.26 | -0.87 |
| 2017 | 0.34 | -0.47 | -1.23 | -0.47 | -1.23 | -0.07 | -0.71 |
| 2018 | -0.04 | 0.26 | -0.46 | 0.26 | -0.46 | -0.42 | -1.01 |
| 2019 | 0.13 | 0.99 | 0.30 | 0.99 | 0.30 | 1.24 | 0.72 |
| 2020 | 0.52 | 1.56 | 0.97 | 1.56 | 0.97 | 1.42 | 0.96 |
| 2021 | 0.55 | 0.56 | -0.06 | 0.56 | -0.06 | -0.03 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -171% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.43% against 0.47%).
- Against the market: long side 0.32% a year (Sharpe 0.80), short side 0.14% (Sharpe 0.20; positive = its names lagged the market); long share 70%. Raw: long 8.19%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 0.50% | 0.86 | 0.33 |
| mid | 24% | 0.11% | 0.20 | 0.33 |
| high | -31% | -0.14% | -0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -7.2% | 2285 |
| BCEI@2011-12-15 |  | -0.028% | -5.9% | 1590 |
| PBYI@2012-10-19 | PBYI | 0.028% | 5.9% | 1951 |
| INGN@2014-02-14 | INGN | 0.026% | 5.5% | 1616 |
| SGMS@2004-01-02 | SGMS | -0.025% | -5.4% | 2517 |
| MED@2004-01-02 | MED | -0.024% | -5.2% | 2517 |
| CWEI@2004-01-02 |  | -0.024% | -5.1% | 1340 |
| PRTA@2012-12-21 | PRTA | 0.024% | 5.0% | 1911 |
| AKS@2004-01-02 | AKS | 0.023% | 5.0% | 881 |
| STMP@2004-01-02 |  | -0.023% | -4.9% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2226% | -4.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00086 | 170.8% | -0.1472% | -3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1351% | 2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00036 | 281.1% | 0.1022% | 2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00089 | 112.4% | -0.1000% | -2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00082 | 121.7% | -0.0999% | -2.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00091 | 106.0% | -0.0960% | -2.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00086 | 108.0% | -0.0927% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00045 | 199.7% | 0.0906% | 1.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00086 | 103.9% | -0.0898% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.25 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **63,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
