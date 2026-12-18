# r2_ps18_lowvol_move_rev__1530_ctrl_bot

Plain control at 15:30, less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.77 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.69 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 17.1% |
| cost-model cost a year | 8.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 0.61% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.74 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.95 | 0.60 |
| residual Sharpe after momentum and reversal | 0.56 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.78 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 2.13 | 2.15 |
| P&L t-stat, gross, unsmoothed | 2.49 | 1.84 |
| Sharpe, gross, best-net half-life | 0.57 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.56** | 0.01 | 0.67 | 0.46 |
| unsmoothed (h0) | 0.95 | 0.56 | 0.01 | 0.67 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.06 | -0.11 | 0.05 | 0.23 | -0.34 | -0.62 | -0.08 | -0.32 | 0.16 | 0.28 | 0.16 | 0.19 | -0.03 | 0.62 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | 0.95 | -6.53% | 9.79% | 77.7% |
| 2 | -0.58 | 0.92 | -2.32% | 5.74% | 45.6% |
| 5 | -0.25 | 0.82 | -0.99% | 3.99% | 31.7% |
| 10 | -0.07 | 0.75 | -0.29% | 2.94% | 23.4% |
| 20 | -0.06 | 0.57 | -0.21% | 2.15% | 17.1% |
| 40 | -0.17 | 0.30 | -0.67% | 1.59% | 12.6% |
| 60 | -0.26 | 0.14 | -1.05% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.03 | -0.09 | -0.19 | -0.20 | -0.22 | -0.09 | -0.19 | -0.23 | -0.15 | 0.02 | 0.20 | 0.11 | 0.01 | -0.06 | -0.07 | -0.04 | -0.01 | 0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.33 | -2.87 | 2.33 | -2.87 | 2.09 | 1.11 |
| 2013 | 0.06 | 0.97 | -4.79 | 0.97 | -4.79 | -0.77 | -1.97 |
| 2014 | 0.25 | -0.32 | -4.30 | -0.32 | -4.30 | -0.50 | -1.25 |
| 2015 | 0.06 | -0.21 | -4.15 | -0.21 | -4.15 | -0.64 | -1.31 |
| 2016 | 0.43 | 1.76 | -1.89 | 1.76 | -1.89 | 0.86 | 0.05 |
| 2017 | 0.53 | 0.97 | -3.53 | 0.97 | -3.53 | 0.68 | -0.25 |
| 2018 | 0.27 | 2.15 | -2.18 | 2.15 | -2.18 | 0.11 | -0.81 |
| 2019 | -0.21 | -1.07 | -5.20 | -1.07 | -5.20 | 1.08 | 0.22 |
| 2020 | 1.01 | 2.31 | 1.12 | 2.31 | 1.12 | 1.34 | 1.05 |
| 2021 | -0.15 | 0.19 | -2.29 | 0.19 | -2.29 | 0.81 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 23% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 3.60% against 3.51%).
- Against the market: long side 1.63% a year (Sharpe 0.62), short side 1.88% (Sharpe 0.77; positive = its names lagged the market); long share 46%. Raw: long 9.51%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 2.75% | 1.11 | 0.66 |
| mid | 21% | 0.75% | 0.43 | 0.34 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.062% | -1.8% | 297 |
| ASPS@2009-08-10 | ASPS | -0.059% | -1.7% | 1848 |
| HOLI@2008-08-01 | HOLI | 0.051% | 1.5% | 2390 |
| OMER@2009-10-08 | OMER | -0.051% | -1.4% | 1741 |
| HNI@2004-01-02 | HNI | 0.050% | 1.4% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.047% | 1.3% | 1322 |
| CWEI@2004-01-02 | CWEI | -0.046% | -1.3% | 1187 |
| MBI@2004-01-02 | MBI | -0.045% | -1.3% | 1710 |
| ZONA@2004-01-02 | RPRX | -0.044% | -1.3% | 673 |
| GCO@2004-01-02 | GCO | 0.043% | 1.2% | 2249 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00139 | 281.1% | -0.3918% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00152 | 230.9% | -0.3499% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00190 | 145.0% | 0.2751% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00139 | 193.5% | 0.2691% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00204 | 130.0% | -0.2651% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00207 | 119.6% | 0.2470% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00182 | 130.4% | 0.2376% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00239 | 95.1% | -0.2275% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00178 | 110.5% | 0.1970% | 0.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00271 | -72.0% | -0.1951% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.07 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **19,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
