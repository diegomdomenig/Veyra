# r2_ma15_overnight_macro_gap__rel_o1530

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__o1530`` only on 08:30 headline release sessions; flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.53 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.67 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.49 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.30 | 0.40 |
| residual Sharpe after momentum and reversal | 0.53 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.52 |
| rank IC x 100 | 0.08 | 0.13 |
| IC t-stat | 0.47 | 0.54 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.28 |
| Sharpe, gross, best-net half-life | 0.64 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.07 |
| best-net half-life | 60 | 40 |
| style R² | 0.47 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.53** | 0.21 | 0.01 | 0.24 |
| unsmoothed (h0) | 0.30 | 0.27 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | 0.26 | 0.02 | -0.00 | 0.06 | 0.45 | -0.03 | 0.46 | -0.05 | -0.32 | -0.38 | -0.36 | -0.35 | 0.34 | 0.47 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.90 | 0.30 | -5.13% | 5.36% | 42.5% |
| 2 | -2.19 | 0.15 | -3.74% | 3.79% | 30.1% |
| 5 | -0.85 | 0.24 | -1.60% | 1.80% | 14.3% |
| 10 | -0.32 | 0.48 | -0.60% | 1.25% | 9.9% |
| 20 | 0.00 | 0.61 | 0.00% | 0.92% | 7.3% |
| 40 | 0.18 | 0.66 | 0.35% | 0.71% | 5.6% |
| 60 | 0.20 | 0.64 | 0.41% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.19 | 0.06 | -0.20 | 0.13 | 0.04 | 0.18 | 0.04 | 0.41 | 0.03 | -0.19 | -0.18 | 0.15 | 0.17 | 0.10 | 0.21 | -0.36 | -0.02 | -0.08 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.54 | -0.51 | 0.53 | -6.91 | 0.12 | -0.81 |
| 2013 | -0.09 | 1.51 | 0.68 | -0.01 | -8.69 | 1.44 | 0.67 |
| 2014 | -0.15 | 0.83 | -0.08 | 0.08 | -9.31 | 0.91 | 0.08 |
| 2015 | 1.31 | 1.81 | 1.36 | 1.93 | -2.72 | 1.80 | 1.37 |
| 2016 | 1.29 | -0.56 | -1.01 | 2.19 | -2.12 | -0.82 | -1.22 |
| 2017 | -0.25 | 0.95 | 0.14 | -0.66 | -7.26 | 1.06 | 0.34 |
| 2018 | -0.37 | 2.30 | 1.50 | -1.38 | -8.33 | 2.35 | 1.65 |
| 2019 | -0.03 | 0.69 | 0.25 | -0.55 | -4.99 | 0.73 | 0.33 |
| 2020 | -0.35 | 1.70 | 1.42 | 0.09 | -3.25 | 1.75 | 1.50 |
| 2021 | -0.49 | -1.30 | -1.61 | -0.40 | -5.14 | -1.24 | -1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.32% against 1.31%).
- Against the market: long side 1.25% a year (Sharpe 1.17), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 95%. Raw: long 9.11%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.20% | 0.22 | 0.30 |
| mid | 27% | 0.35% | 0.36 | 0.33 |
| high | 58% | 0.76% | 0.66 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.074% | -5.7% | 2284 |
| ARWR@2004-09-03 | ARWR | 0.051% | 3.9% | 1107 |
| MCRI@2004-01-02 | MCRI | 0.047% | 3.6% | 440 |
| EXTR@2004-01-02 | EXTR | -0.045% | -3.4% | 750 |
| LPI@2011-12-15 | LPI | 0.040% | 3.0% | 1277 |
| SM@2004-01-02 | SM | -0.037% | -2.9% | 2303 |
| CLNE@2007-05-25 | CLNE | -0.037% | -2.9% | 1132 |
| MWA@2006-05-26 | MWA | 0.037% | 2.8% | 2306 |
| SRNE@2013-10-25 | SRNE | 0.034% | 2.6% | 560 |
| JRCC@2005-01-25 | JRCC | -0.031% | -2.4% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00453 | 76.3% | 0.3459% | 2.6% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00901 | 37.8% | -0.3403% | -2.6% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | 0.01009 | -30.0% | -0.3028% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00179 | 134.8% | -0.2417% | -1.8% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.00946 | 21.9% | 0.2067% | 1.6% |  |
| 2012-11-09 | JRCC@2005-01-25 | JRCC | 0.01009 | -19.6% | -0.1982% | -1.5% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.00994 | -19.7% | 0.1959% | 1.5% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00706 | 26.4% | 0.1865% | 1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00177 | 95.2% | -0.1685% | -1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00179 | 92.7% | -0.1663% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 91% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.31% against 0.29%).
- Against the market: long side 0.08% a year (Sharpe 0.11), short side 0.22% (Sharpe 0.34; positive = its names lagged the market); long share 26%. Raw: long 1.45%, short -1.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.01% | -0.03 | 0.07 |
| mid | 36% | 0.10% | 0.20 | 0.08 |
| high | 68% | 0.20% | 0.36 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.025% | 8.5% | 233 |
| SM@2004-01-02 | SM | -0.024% | -8.2% | 539 |
| DRQ@2004-01-02 | DRQ | 0.016% | 5.4% | 589 |
| GME@2004-01-02 | GME | -0.015% | -5.3% | 533 |
| MTDR@2012-02-02 | MTDR | -0.014% | -4.9% | 389 |
| EXAS@2004-01-02 | EXAS | -0.013% | -4.4% | 577 |
| NOI@2004-01-02 | NOV | 0.012% | 4.3% | 589 |
| NAV@2004-01-02 | NAV | 0.012% | 4.3% | 556 |
| LVS@2004-12-15 | LVS | 0.012% | 4.0% | 589 |
| CHEF@2011-07-28 | CHEF | -0.011% | -3.9% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00192 | -84.5% | 0.1623% | 5.6% | yes |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00150 | -61.3% | -0.0917% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00056 | 151.2% | 0.0851% | 2.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00076 | 99.8% | 0.0763% | 2.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00114 | -64.1% | -0.0728% | -2.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00066 | 108.0% | -0.0713% | -2.5% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | 0.00129 | -53.1% | -0.0686% | -2.4% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00126 | -52.5% | -0.0661% | -2.3% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00089 | 71.9% | 0.0638% | 2.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00074 | 83.9% | -0.0620% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.19 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **25,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
