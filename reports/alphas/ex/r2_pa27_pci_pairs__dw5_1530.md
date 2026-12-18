# r2_pa27_pci_pairs__dw5_1530

Same pairs, minus the change of the spread from the close of t-5 to 15:30 of t over sd(dW) sqrt 5 (PA26's best reading).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.60** |
| Sharpe, gross, unsmoothed | 1.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.55 / 1.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.64 / 1.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.74 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 14.1% |
| cost-model cost a year | 4.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 0.84% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.60 | 1.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.60 | 1.50 |
| residual Sharpe after momentum and reversal | 1.55 | 1.53 |
| Sharpe, gross, returns clipped at ±30% | 1.64 | 1.54 |
| rank IC x 100 | 0.38 | 0.39 |
| IC t-stat | 3.42 | 3.23 |
| P&L t-stat, gross, unsmoothed | 4.10 | 3.95 |
| Sharpe, gross, best-net half-life | 1.09 | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.60 | **1.55** | -0.00 | 0.48 | 0.58 |
| unsmoothed (h0) | 1.60 | 1.55 | -0.00 | 0.48 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.29 | -0.04 | -0.07 | 0.06 | 0.19 | -0.42 | -0.40 | -0.12 | -0.31 | 0.21 | 0.28 | 0.19 | 0.22 | -0.10 | 0.46 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 1.60 | -4.08% | 7.58% | 60.1% |
| 2 | -0.59 | 1.50 | -1.29% | 4.30% | 34.1% |
| 5 | -0.15 | 1.47 | -0.32% | 3.13% | 24.8% |
| 10 | 0.06 | 1.33 | 0.12% | 2.41% | 19.2% |
| 20 | 0.17 | 1.09 | 0.38% | 1.78% | 14.1% |
| 40 | 0.06 | 0.71 | 0.13% | 1.31% | 10.4% |
| 60 | 0.05 | 0.59 | 0.12% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.05 | 0.10 | 0.06 | 0.02 | -0.05 | -0.08 | 0.00 | 0.01 | 0.00 | 0.02 | 0.01 | 0.01 | -0.02 | 0.03 | 0.04 | 0.03 | -0.05 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 3.03 | -2.77 | 3.03 | -2.77 | 2.39 | 1.50 |
| 2013 | 0.53 | 2.97 | -4.57 | 2.97 | -4.57 | 1.47 | -0.04 |
| 2014 | 0.19 | 0.03 | -6.05 | 0.03 | -6.05 | -1.03 | -2.30 |
| 2015 | 0.52 | 3.07 | -2.94 | 3.07 | -2.94 | -0.60 | -1.80 |
| 2016 | 0.26 | 1.58 | -3.39 | 1.58 | -3.39 | 2.60 | 1.39 |
| 2017 | 0.73 | 3.55 | -2.64 | 3.55 | -2.64 | 0.76 | -0.59 |
| 2018 | -0.16 | 0.54 | -5.64 | 0.54 | -5.64 | -1.42 | -2.80 |
| 2019 | -0.03 | 0.26 | -5.03 | 0.26 | -5.03 | 0.96 | -0.25 |
| 2020 | 1.04 | 2.62 | 1.22 | 2.62 | 1.22 | 2.41 | 1.94 |
| 2021 | 0.21 | 1.15 | -1.61 | 1.15 | -1.61 | 1.61 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.60

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.64 (return a year 3.69% against 3.75%).
- Against the market: long side 2.29% a year (Sharpe 1.34), short side 1.46% (Sharpe 0.94; positive = its names lagged the market); long share 61%. Raw: long 10.17%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.61% | 1.62 | 0.28 |
| mid | 23% | 0.88% | 0.75 | 0.33 |
| high | 34% | 1.26% | 1.22 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.077% | -2.0% | 1105 |
| SAH@2004-01-02 | SAH | 0.055% | 1.5% | 2349 |
| CENX@2004-01-02 | CENX | 0.052% | 1.4% | 1254 |
| MTW@2004-01-02 | MTW | 0.045% | 1.2% | 2366 |
| GCO@2004-01-02 | GCO | 0.043% | 1.2% | 2265 |
| GES@2004-01-02 | GES | 0.038% | 1.0% | 1572 |
| PBCT@2007-05-14 | PBCT | 0.037% | 1.0% | 2517 |
| FOE@2004-01-02 | FOE | 0.036% | 1.0% | 1528 |
| SHO@2004-10-21 | SHO | 0.034% | 0.9% | 2265 |
| TSRO@2012-06-28 | TSRO | 0.034% | 0.9% | 763 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00203 | 119.6% | 0.2427% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00168 | 121.7% | 0.2046% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00139 | 124.5% | 0.1729% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00138 | 108.0% | 0.1489% | 0.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00225 | -64.1% | -0.1444% | -0.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00185 | 74.1% | 0.1375% | 0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00184 | 74.6% | -0.1371% | -0.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00149 | 91.1% | -0.1360% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1323% | -0.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00123 | 106.0% | 0.1301% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.18 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **67,993**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
