# r2_ow23_forced_vs_chosen_selling__forced

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); forced leg alone: FS (long the forced-sold).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.19 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -817% / 16% / -196% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.41% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.03 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | -0.08 | -0.04 |
| residual Sharpe after momentum and reversal | -0.19 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.07 |
| rank IC x 100 | 0.27 | 0.02 |
| IC t-stat | 3.22 | 0.20 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.12 |
| Sharpe, gross, best-net half-life | -0.16 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.27 |
| best-net half-life | 20 | 60 |
| style R² | 0.28 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.08 | **-0.19** | 0.05 | 0.03 | 0.02 |
| unsmoothed (h0) | -0.08 | -0.19 | 0.05 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.11 | 0.07 | 0.12 | -0.14 | 0.42 | 0.13 | -0.18 | 0.09 | 0.02 | -0.15 | 0.01 | -0.04 | 0.13 | 0.11 | 0.28 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.08 | -1.15% | 0.77% | 6.1% |
| 2 | -0.57 | -0.09 | -0.98% | 0.57% | 4.5% |
| 5 | -0.55 | -0.11 | -0.94% | 0.50% | 4.0% |
| 10 | -0.54 | -0.14 | -0.94% | 0.45% | 3.6% |
| 20 | -0.53 | -0.16 | -0.95% | 0.41% | 3.2% |
| 40 | -0.54 | -0.21 | -0.99% | 0.36% | 2.9% |
| 60 | -0.54 | -0.22 | -1.01% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.24 | 0.22 | 0.23 | 0.24 | 0.25 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.26 | 0.27 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | -0.41 | -1.10 | -0.41 | -1.10 | -0.26 | -0.68 |
| 2013 | 0.20 | 1.18 | 0.36 | 1.18 | 0.36 | 1.26 | 0.77 |
| 2014 | 0.50 | -0.90 | -1.52 | -0.90 | -1.52 | -1.30 | -1.69 |
| 2015 | 0.45 | -0.86 | -1.58 | -0.86 | -1.58 | -1.46 | -1.95 |
| 2016 | -0.28 | -1.12 | -1.68 | -1.12 | -1.68 | -1.29 | -1.66 |
| 2017 | 0.54 | 1.14 | 0.56 | 1.14 | 0.56 | 0.67 | 0.31 |
| 2018 | -0.03 | -0.90 | -1.60 | -0.90 | -1.60 | -0.96 | -1.45 |
| 2019 | 0.13 | 0.18 | -0.46 | 0.18 | -0.46 | 0.24 | -0.20 |
| 2020 | 0.27 | 0.47 | 0.06 | 0.47 | 0.06 | 0.61 | 0.37 |
| 2021 | 0.59 | 0.11 | -0.52 | 0.11 | -0.52 | 0.05 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.08

- Top 1% of name-days: -817% of the gross P&L (16% of the absolute contributions); top 10 names: -196%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.11% against -0.14%).
- Against the market: long side -0.33% a year (Sharpe -0.19), short side 0.22% (Sharpe 0.19; positive = its names lagged the market); long share 299%. Raw: long 7.52%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 684% | -0.93% | -0.51 | 0.36 |
| mid | -399% | 0.54% | 0.41 | 0.36 |
| high | -185% | 0.25% | 0.24 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.062% | -45.3% | 1574 |
| CWEI@2004-01-02 |  | 0.044% | -32.0% | 1340 |
| LCC@2005-09-27 | AAL | 0.043% | -31.4% | 2516 |
| ZONA@2004-01-02 | RPRX | -0.042% | 30.8% | 674 |
| X@2004-01-02 | X | 0.041% | -30.3% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.041% | -29.7% | 2181 |
| IPOA@2017-09-29 | SPCE | 0.040% | -29.2% | 545 |
| CLVS@2011-11-16 | CLVS | 0.039% | -28.6% | 1913 |
| DDS@2004-01-02 | DDS | 0.039% | -28.6% | 2517 |
| APPN@2017-05-25 | APPN | -0.039% | 28.3% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00237 | 172.2% | 0.4083% | -30.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00275 | 106.0% | 0.2919% | -21.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00278 | 99.8% | 0.2771% | -20.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00251 | 92.5% | 0.2324% | -17.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2217% | 16.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2132% | 15.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00202 | 103.9% | 0.2098% | -15.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00248 | 83.0% | 0.2058% | -15.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00279 | 72.7% | 0.2030% | -14.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00296 | 68.6% | 0.2028% | -14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.12 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **23,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
