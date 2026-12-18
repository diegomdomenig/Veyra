# r2_ps18_lowvol_move_rev__k5

PS18 main with k = 5.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.62 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 13.0% |
| cost-model cost a year | 4.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.66% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.65 |
| residual Sharpe after momentum and reversal | 0.11 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.66 |
| rank IC x 100 | -0.13 | -0.02 |
| IC t-stat | -0.88 | -0.11 |
| P&L t-stat, gross, unsmoothed | 1.94 | 1.69 |
| Sharpe, gross, best-net half-life | 0.46 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.11** | 0.01 | 0.85 | 0.94 |
| unsmoothed (h0) | 0.79 | 0.11 | 0.01 | 0.85 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.36 | 0.04 | -0.13 | 0.06 | 0.25 | -0.44 | -0.49 | -0.15 | -0.31 | 0.22 | 0.31 | 0.21 | 0.23 | -0.09 | 0.58 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.79 | -5.30% | 7.63% | 60.6% |
| 2 | -0.64 | 0.69 | -2.14% | 4.19% | 33.2% |
| 5 | -0.29 | 0.66 | -1.00% | 2.98% | 23.6% |
| 10 | -0.08 | 0.63 | -0.28% | 2.23% | 17.7% |
| 20 | -0.06 | 0.46 | -0.22% | 1.64% | 13.0% |
| 40 | -0.15 | 0.24 | -0.56% | 1.22% | 9.7% |
| 60 | -0.21 | 0.12 | -0.83% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.08 | -0.11 | -0.16 | -0.19 | -0.18 | -0.14 | -0.08 | -0.04 | 0.06 | 0.01 | -0.01 | -0.07 | -0.12 | -0.05 | 0.01 | -0.09 | -0.13 | -0.14 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 2.00 | -3.14 | 2.00 | -3.14 | 1.68 | 0.84 |
| 2013 | 0.13 | 2.12 | -3.71 | 2.12 | -3.71 | 0.22 | -0.77 |
| 2014 | -0.47 | -0.75 | -4.44 | -0.75 | -4.44 | -0.72 | -1.35 |
| 2015 | -0.36 | 0.37 | -2.85 | 0.37 | -2.85 | -1.30 | -1.82 |
| 2016 | -0.68 | -0.63 | -3.97 | -0.63 | -3.97 | 1.46 | 0.75 |
| 2017 | 0.04 | 1.12 | -3.19 | 1.12 | -3.19 | 0.95 | 0.08 |
| 2018 | 0.03 | 0.73 | -3.20 | 0.73 | -3.20 | -0.14 | -0.85 |
| 2019 | -0.69 | -0.91 | -4.48 | -0.91 | -4.48 | 2.02 | 1.32 |
| 2020 | 0.65 | 2.23 | 1.16 | 2.23 | 1.16 | 0.62 | 0.36 |
| 2021 | 0.05 | 0.91 | -1.05 | 0.91 | -1.05 | 0.85 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 84% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.51% against 2.58%).
- Against the market: long side 1.45% a year (Sharpe 0.79), short side 1.14% (Sharpe 0.74; positive = its names lagged the market); long share 56%. Raw: long 9.32%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.27% | 0.21 | 0.34 |
| mid | 47% | 1.22% | 0.89 | 0.34 |
| high | 42% | 1.09% | 0.84 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.036% | -1.4% | 2285 |
| HOLI@2008-08-01 | HOLI | 0.032% | 1.2% | 2390 |
| PTLA@2013-05-22 |  | 0.030% | 1.2% | 1427 |
| GCO@2004-01-02 | GCO | 0.029% | 1.1% | 2517 |
| CWEI@2004-01-02 |  | -0.028% | -1.1% | 1338 |
| AVII@2004-01-02 | SRPT | -0.024% | -0.9% | 2327 |
| BWS@2004-01-02 | CAL | 0.024% | 0.9% | 2517 |
| CVI@2007-10-23 | CVI | -0.024% | -0.9% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.022% | 0.9% | 2517 |
| VRX@2004-01-02 | BHC | 0.022% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1731% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00132 | 109.7% | 0.1445% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1443% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1365% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1276% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00060 | 199.7% | -0.1206% | -0.5% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00127 | 82.0% | 0.1044% | 0.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00101 | 97.6% | 0.0990% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00102 | 95.1% | -0.0968% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00107 | 89.7% | -0.0960% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.09 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **17,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
