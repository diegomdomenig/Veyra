# r2_ps18_lowvol_move_rev__1530_mirror_bot

Mirror at 15:30, less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.86 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 17.3% |
| cost-model cost a year | 8.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 0.53% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.75 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.95 | 0.62 |
| residual Sharpe after momentum and reversal | 0.56 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.81 |
| rank IC x 100 | 0.30 | 0.31 |
| IC t-stat | 2.69 | 2.57 |
| P&L t-stat, gross, unsmoothed | 2.48 | 1.88 |
| Sharpe, gross, best-net half-life | 0.50 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.56** | 0.01 | 0.63 | 0.46 |
| unsmoothed (h0) | 0.95 | 0.56 | 0.01 | 0.63 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.35 | 0.05 | -0.11 | 0.05 | 0.23 | -0.34 | -0.61 | -0.08 | -0.31 | 0.17 | 0.28 | 0.16 | 0.19 | -0.03 | 0.60 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.86 | 0.95 | -6.49% | 9.55% | 75.8% |
| 2 | -0.65 | 0.92 | -2.48% | 5.75% | 45.7% |
| 5 | -0.32 | 0.80 | -1.23% | 4.03% | 32.0% |
| 10 | -0.16 | 0.70 | -0.60% | 2.97% | 23.6% |
| 20 | -0.15 | 0.50 | -0.57% | 2.18% | 17.3% |
| 40 | -0.28 | 0.21 | -1.05% | 1.61% | 12.8% |
| 60 | -0.37 | 0.05 | -1.43% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.06 | -0.08 | -0.15 | -0.17 | -0.20 | -0.06 | -0.17 | -0.19 | -0.15 | 0.03 | 0.18 | 0.13 | 0.04 | -0.03 | -0.07 | -0.00 | 0.04 | 0.02 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.77 | -2.49 | 2.77 | -2.49 | 2.11 | 1.09 |
| 2013 | 0.21 | 1.63 | -4.20 | 1.63 | -4.20 | -1.04 | -2.26 |
| 2014 | 0.24 | -0.31 | -4.40 | -0.31 | -4.40 | -0.77 | -1.55 |
| 2015 | 0.07 | -0.32 | -4.49 | -0.32 | -4.49 | -0.62 | -1.32 |
| 2016 | 0.52 | 1.83 | -1.99 | 1.83 | -1.99 | 0.68 | -0.19 |
| 2017 | 0.64 | 0.89 | -3.61 | 0.89 | -3.61 | 0.58 | -0.37 |
| 2018 | 0.29 | 2.10 | -2.23 | 2.10 | -2.23 | -0.06 | -0.99 |
| 2019 | -0.29 | -1.20 | -5.38 | -1.20 | -5.38 | 1.03 | 0.13 |
| 2020 | 0.96 | 2.25 | 1.02 | 2.25 | 1.02 | 1.39 | 1.08 |
| 2021 | -0.09 | -0.06 | -2.61 | -0.06 | -2.61 | 0.76 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 9% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.45% against 3.31%).
- Against the market: long side 1.49% a year (Sharpe 0.60), short side 1.82% (Sharpe 0.76; positive = its names lagged the market); long share 45%. Raw: long 9.38%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 2.59% | 1.11 | 0.66 |
| mid | 22% | 0.72% | 0.42 | 0.34 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.068% | -2.1% | 297 |
| ASPS@2009-08-10 | ASPS | -0.056% | -1.7% | 1848 |
| HNI@2004-01-02 | HNI | 0.054% | 1.6% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.054% | 1.6% | 2390 |
| ZONA@2004-01-02 | RPRX | -0.052% | -1.6% | 673 |
| CWEI@2004-01-02 | CWEI | -0.048% | -1.4% | 1187 |
| KRYS@2017-09-20 | KRYS | 0.046% | 1.4% | 587 |
| CHRS@2014-11-06 | CHRS | 0.044% | 1.3% | 1490 |
| WNC@2004-01-02 | WNC | 0.044% | 1.3% | 2517 |
| MBI@2004-01-02 | MBI | -0.044% | -1.3% | 1710 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00162 | 281.1% | -0.4559% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00159 | 230.9% | -0.3671% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00181 | 193.5% | 0.3506% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00194 | 145.0% | 0.2810% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00191 | 130.4% | 0.2494% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00204 | 119.6% | 0.2441% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00174 | 130.0% | -0.2257% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00229 | 95.1% | -0.2176% | -0.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00297 | -72.0% | -0.2137% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00209 | 92.6% | 0.1935% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.19 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **19,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
