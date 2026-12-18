# r2_pa25_cluster_rel_rev__ctrl_sic_1530

Control: the sic2-demeaned reversal with the partial day t.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / 1.18% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.70 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.94 | 0.66 |
| residual Sharpe after momentum and reversal | 0.50 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.73 |
| rank IC x 100 | 0.38 | 0.36 |
| IC t-stat | 2.32 | 1.88 |
| P&L t-stat, gross, unsmoothed | 2.49 | 1.94 |
| Sharpe, gross, best-net half-life | 0.86 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.14 |
| best-net half-life | 10 | 20 |
| style R² | 0.64 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.50** | 0.02 | 0.89 | 0.76 |
| unsmoothed (h0) | 0.94 | 0.50 | 0.02 | 0.89 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | 0.03 | -0.10 | 0.07 | 0.26 | -0.22 | -0.69 | -0.02 | -0.28 | 0.12 | 0.25 | 0.15 | 0.17 | -0.01 | 0.64 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.94 | -4.10% | 7.39% | 58.7% |
| 2 | -0.22 | 0.92 | -0.85% | 4.18% | 33.2% |
| 5 | 0.06 | 0.90 | 0.22% | 3.01% | 23.9% |
| 10 | 0.21 | 0.86 | 0.82% | 2.27% | 18.0% |
| 20 | 0.18 | 0.66 | 0.71% | 1.69% | 13.4% |
| 40 | 0.04 | 0.40 | 0.15% | 1.27% | 10.1% |
| 60 | -0.07 | 0.24 | -0.29% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.03 | 0.06 | 0.00 | -0.03 | -0.08 | -0.12 | -0.05 | -0.01 | 0.06 | 0.07 | 0.05 | 0.04 | -0.01 | -0.05 | -0.03 | 0.05 | -0.05 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.01 | -2.68 | 2.01 | -2.68 | 2.45 | 1.22 |
| 2013 | 0.49 | 2.37 | -3.34 | 2.37 | -3.34 | 1.00 | -0.51 |
| 2014 | 0.36 | 0.35 | -3.04 | 0.35 | -3.04 | -0.18 | -1.08 |
| 2015 | 0.44 | 0.98 | -2.01 | 0.98 | -2.01 | -0.57 | -1.35 |
| 2016 | 0.05 | 0.58 | -2.38 | 0.58 | -2.38 | 1.38 | 0.45 |
| 2017 | 0.58 | 0.69 | -3.25 | 0.69 | -3.25 | 1.23 | 0.09 |
| 2018 | 0.50 | 1.87 | -1.78 | 1.87 | -1.78 | 0.36 | -0.68 |
| 2019 | -0.32 | -0.69 | -3.88 | -0.69 | -3.88 | 1.67 | 0.69 |
| 2020 | 1.26 | 2.06 | 1.19 | 2.06 | 1.19 | 1.30 | 1.02 |
| 2021 | 0.15 | 0.38 | -1.21 | 0.38 | -1.21 | 1.21 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.60% against 3.55%).
- Against the market: long side 2.06% a year (Sharpe 1.01), short side 1.49% (Sharpe 0.79; positive = its names lagged the market); long share 58%. Raw: long 9.94%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.62% | 1.16 | 0.32 |
| mid | 36% | 1.27% | 0.83 | 0.34 |
| high | 19% | 0.66% | 0.43 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -1.8% | 2279 |
| ICPT@2012-10-11 | ICPT | -0.045% | -1.3% | 2007 |
| GCO@2004-01-02 | GCO | 0.044% | 1.2% | 2517 |
| CWEI@2004-01-02 |  | -0.035% | -1.0% | 1336 |
| KOP@2006-02-01 | KOP | 0.033% | 0.9% | 2501 |
| AMC@2013-12-18 | AMC | -0.030% | -0.8% | 1484 |
| STRP@2013-08-01 |  | -0.029% | -0.8% | 562 |
| IPOA@2017-09-29 | SPCE | -0.029% | -0.8% | 543 |
| SGMS@2004-01-02 | SGMS | -0.025% | -0.7% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.025% | 0.7% | 1083 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2540% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2066% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00140 | 134.8% | -0.1894% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00171 | 95.2% | -0.1631% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1461% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1427% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1334% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00106 | 124.5% | 0.1320% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1219% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1175% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.29 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **47,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
