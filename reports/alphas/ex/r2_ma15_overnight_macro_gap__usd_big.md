# r2_ma15_overnight_macro_gap__usd_big

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the USD term only on sessions with a large overnight dollar shock (|z| > 1); flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.62 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.31 | 0.15 |
| residual Sharpe after momentum and reversal | 0.40 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.61 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 1.30 | 1.09 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.52 |
| Sharpe, gross, best-net half-life | 0.40 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.40** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.31 | 0.31 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.06 | -0.05 | 0.12 | -0.10 | 0.06 | 0.00 | -0.02 | -0.02 | 0.03 | -0.01 | -0.04 | -0.04 | -0.03 | -0.09 | 0.04 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.35 | 0.31 | -5.66% | 5.83% | 46.2% |
| 2 | -2.67 | 0.09 | -3.55% | 3.47% | 27.5% |
| 5 | -1.51 | 0.27 | -2.09% | 2.22% | 17.6% |
| 10 | -0.90 | 0.24 | -1.28% | 1.36% | 10.8% |
| 20 | -0.56 | 0.32 | -0.78% | 0.97% | 7.7% |
| 40 | -0.37 | 0.36 | -0.49% | 0.73% | 5.8% |
| 60 | -0.27 | 0.40 | -0.35% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.09 | 0.11 | 0.02 | -0.11 | 0.03 | 0.28 | 0.08 | 0.08 | -0.05 | -0.14 | 0.08 | -0.15 | 0.03 | 0.00 | 0.13 | -0.14 | -0.10 | 0.19 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.58 | -1.34 | 0.08 | -7.06 | -0.58 | -1.34 |
| 2013 | -0.24 | 1.74 | 0.92 | -0.46 | -9.76 | 1.74 | 0.92 |
| 2014 | 0.14 | -0.08 | -0.62 | 0.69 | -8.35 | -0.08 | -0.62 |
| 2015 | 0.89 | 1.57 | 0.84 | 2.47 | -8.60 | 1.57 | 0.84 |
| 2016 | -0.46 | -0.58 | -1.30 | -0.16 | -6.39 | -0.58 | -1.30 |
| 2017 | 0.38 | -0.54 | -1.40 | 0.01 | -8.14 | -0.54 | -1.40 |
| 2018 | 0.38 | 0.34 | -0.75 | 0.39 | -7.68 | 0.34 | -0.75 |
| 2019 | 1.05 | -0.20 | -0.82 | 1.49 | -4.69 | -0.20 | -0.82 |
| 2020 | -0.42 | 0.76 | 0.31 | -0.52 | -4.69 | 0.76 | 0.31 |
| 2021 | 0.20 | 1.59 | 0.89 | 0.72 | -5.42 | 1.59 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.38% against 0.53%).
- Against the market: long side 0.85% a year (Sharpe 0.71), short side -0.33% (Sharpe -0.30; positive = its names lagged the market); long share 164%. Raw: long 8.72%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -87% | -0.46% | -0.48 | 0.31 |
| mid | 90% | 0.48% | 0.55 | 0.33 |
| high | 96% | 0.51% | 0.62 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.129% | 24.5% | 2284 |
| COWN@2006-07-13 | COWN | 0.081% | 15.4% | 442 |
| OSTK@2004-01-02 | OSTK | -0.060% | -11.4% | 2172 |
| ENDP@2004-01-02 | ENDP | -0.049% | -9.3% | 1945 |
| WLL@2004-01-02 | WLL | -0.044% | -8.4% | 2075 |
| SPAR@2004-01-02 | SHYF | -0.043% | -8.1% | 442 |
| GERN@2004-01-02 | GERN | 0.042% | 8.0% | 79 |
| PLUG@2004-01-02 | PLUG | -0.040% | -7.5% | 377 |
| CRK@2004-01-02 | CRK | 0.039% | 7.5% | 836 |
| LAKE@2004-01-02 | LAKE | 0.037% | 7.0% | 379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-11 | OSTK@2004-01-02 | OSTK | -0.01687 | 22.0% | -0.3714% | -7.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00567 | -62.9% | 0.3566% | 6.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00229 | 134.8% | 0.3087% | 5.9% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | 0.00625 | 41.0% | 0.2561% | 4.9% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00901 | 26.4% | 0.2379% | 4.5% |  |
| 2017-12-13 | OSTK@2004-01-02 | OSTK | -0.01685 | 13.9% | -0.2348% | -4.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00219 | 103.9% | 0.2274% | 4.3% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.00978 | 23.1% | 0.2260% | 4.3% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00509 | 43.1% | 0.2193% | 4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00228 | 92.7% | 0.2113% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.17% against 0.23%).
- Against the market: long side 0.36% a year (Sharpe 0.53), short side -0.12% (Sharpe -0.19; positive = its names lagged the market); long share 152%. Raw: long 1.15%, short -0.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.15% | 0.31 | 0.08 |
| mid | 54% | 0.13% | 0.30 | 0.09 |
| high | -16% | -0.04% | -0.09 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCC@2005-09-27 | AAL | 0.028% | 11.8% | 696 |
| SABR@2014-04-17 | SABR | -0.023% | -9.6% | 367 |
| MBI@2004-01-02 | MBI | 0.018% | 7.8% | 696 |
| UNM@2004-01-02 | UNM | 0.016% | 6.9% | 696 |
| RNT@2004-01-02 | PRG | 0.016% | 6.8% | 695 |
| ABMD@2004-01-02 | ABMD | -0.015% | -6.5% | 696 |
| STX@2004-01-02 | STX | 0.015% | 6.4% | 696 |
| JBLU@2004-01-02 | JBLU | -0.015% | -6.4% | 682 |
| PDX@2004-01-02 | MD | 0.015% | 6.3% | 696 |
| UAUA@2006-02-02 | UAL | -0.014% | -6.0% | 696 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00117 | 114.4% | 0.1341% | 5.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00068 | 171.6% | 0.1159% | 4.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00074 | 130.0% | 0.0956% | 4.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00079 | 112.4% | 0.0886% | 3.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00073 | 108.0% | -0.0793% | -3.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00084 | 87.0% | -0.0728% | -3.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00084 | 83.0% | -0.0696% | -3.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00076 | 87.7% | 0.0665% | 2.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00108 | -61.3% | 0.0661% | 2.8% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00111 | 55.2% | -0.0610% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.21 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **25,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
