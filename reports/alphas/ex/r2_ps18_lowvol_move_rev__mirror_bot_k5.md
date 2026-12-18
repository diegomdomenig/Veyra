# r2_ps18_lowvol_move_rev__mirror_bot_k5

Mirror with k = 5, less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.11 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 11% / 4% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.59 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.57 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 13.4% |
| cost-model cost a year | 6.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.28% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.65 |
| residual Sharpe after momentum and reversal | -0.11 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.69 |
| rank IC x 100 | -0.04 | 0.00 |
| IC t-stat | -0.36 | 0.02 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.57 |
| Sharpe, gross, best-net half-life | 0.35 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.50 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **-0.11** | 0.00 | 0.81 | 0.87 |
| unsmoothed (h0) | 0.69 | -0.11 | 0.00 | 0.81 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | -0.00 | -0.10 | 0.05 | 0.23 | -0.40 | -0.45 | -0.11 | -0.30 | 0.20 | 0.29 | 0.19 | 0.21 | -0.07 | 0.50 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 0.69 | -5.15% | 7.14% | 56.6% |
| 2 | -0.79 | 0.55 | -2.61% | 4.17% | 33.1% |
| 5 | -0.49 | 0.50 | -1.61% | 3.01% | 23.9% |
| 10 | -0.26 | 0.50 | -0.87% | 2.27% | 18.0% |
| 20 | -0.21 | 0.35 | -0.71% | 1.69% | 13.4% |
| 40 | -0.30 | 0.11 | -1.10% | 1.27% | 10.1% |
| 60 | -0.37 | -0.02 | -1.42% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | -0.12 | -0.19 | -0.19 | -0.17 | -0.15 | -0.05 | 0.03 | 0.09 | 0.11 | 0.09 | 0.01 | -0.05 | -0.04 | 0.03 | -0.05 | -0.06 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.81 | -1.57 | 2.81 | -1.57 | 1.54 | 0.73 |
| 2013 | -0.02 | 0.95 | -3.55 | 0.95 | -3.55 | -2.25 | -3.24 |
| 2014 | -0.21 | -1.18 | -4.54 | -1.18 | -4.54 | -0.75 | -1.42 |
| 2015 | -0.28 | -0.02 | -3.15 | -0.02 | -3.15 | -0.83 | -1.42 |
| 2016 | -0.58 | -1.87 | -5.15 | -1.87 | -5.15 | 0.88 | 0.15 |
| 2017 | 0.15 | 0.23 | -3.29 | 0.23 | -3.29 | 0.75 | -0.02 |
| 2018 | 0.14 | 1.48 | -1.99 | 1.48 | -1.99 | -0.28 | -1.02 |
| 2019 | -0.40 | -0.46 | -3.94 | -0.46 | -3.94 | 1.55 | 0.82 |
| 2020 | 0.23 | 2.10 | 1.09 | 2.10 | 1.09 | 0.86 | 0.58 |
| 2021 | 0.22 | 1.25 | -0.89 | 1.25 | -0.89 | 1.08 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 85% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.29% against 2.24%).
- Against the market: long side 1.37% a year (Sharpe 0.58), short side 0.86% (Sharpe 0.38; positive = its names lagged the market); long share 61%. Raw: long 9.25%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.01% | 0.47 | 0.66 |
| mid | 55% | 1.23% | 0.76 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.069% | -3.1% | 1187 |
| CHRS@2014-11-06 | CHRS | 0.060% | 2.7% | 1490 |
| ICPT@2012-10-11 | ICPT | -0.054% | -2.4% | 297 |
| MGNX@2013-10-10 | MGNX | 0.052% | 2.3% | 1648 |
| MXWL@2004-01-02 | MXWL | -0.051% | -2.3% | 901 |
| BZH@2004-01-02 | BZH | 0.050% | 2.3% | 2135 |
| ECPG@2004-01-02 | ECPG | 0.048% | 2.1% | 2517 |
| GTHX@2017-05-17 | GTHX | -0.047% | -2.1% | 860 |
| INSM@2004-01-02 | INSM | 0.046% | 2.0% | 1991 |
| WNC@2004-01-02 | WNC | 0.044% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4152% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00151 | 171.6% | 0.2598% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00215 | 119.6% | 0.2576% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00166 | 145.0% | 0.2410% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00140 | 170.8% | 0.2396% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00121 | 193.5% | 0.2337% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00158 | 130.4% | 0.2065% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00213 | 95.1% | -0.2026% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00162 | 121.7% | 0.1976% | 0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00175 | 112.4% | -0.1971% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.06 | -1.93 |

## Trials

Trials in this window, every evaluation counted: **19,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
