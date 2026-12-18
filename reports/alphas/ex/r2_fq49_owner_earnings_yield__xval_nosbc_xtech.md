# r2_fq49_owner_earnings_yield__xval_nosbc_xtech

__xval_nosbc outside technology and drugs (names inside at 0).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 1.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.93 |
| residual Sharpe after momentum and reversal | 1.03 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.95 |
| rank IC x 100 | 0.20 | 0.20 |
| IC t-stat | 2.89 | 2.67 |
| P&L t-stat, gross, unsmoothed | 2.61 | 2.74 |
| Sharpe, gross, best-net half-life | 0.86 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.58 |
| best-net half-life | 0 | 0 |
| style R² | 0.26 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **1.03** | -0.06 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.86 | 1.03 | -0.06 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.26 | -0.02 | 0.03 | -0.13 | -0.17 | 0.12 | -0.37 | 0.15 | 0.21 | 0.15 | 0.34 | 0.25 | -0.16 | 0.26 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.86 | 0.93% | 0.53% | 4.2% |
| 2 | 0.43 | 0.74 | 0.84% | 0.37% | 2.9% |
| 5 | 0.37 | 0.66 | 0.73% | 0.33% | 2.6% |
| 10 | 0.33 | 0.61 | 0.65% | 0.31% | 2.4% |
| 20 | 0.27 | 0.54 | 0.53% | 0.29% | 2.3% |
| 40 | 0.18 | 0.44 | 0.37% | 0.27% | 2.2% |
| 60 | 0.13 | 0.38 | 0.26% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.17 | 0.16 | 0.15 | 0.14 | 0.13 | 0.13 | 0.12 | 0.11 | 0.12 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.73 | 0.23 | 0.73 | 0.23 | 0.73 | 0.23 |
| 2013 | 0.50 | 2.64 | 2.12 | 2.64 | 2.12 | 2.64 | 2.12 |
| 2014 | 0.48 | 1.63 | 1.11 | 1.63 | 1.11 | 1.63 | 1.11 |
| 2015 | 0.17 | 0.94 | 0.51 | 0.94 | 0.51 | 0.94 | 0.51 |
| 2016 | 0.44 | 3.07 | 2.64 | 3.07 | 2.64 | 3.07 | 2.64 |
| 2017 | 0.27 | 0.39 | -0.09 | 0.39 | -0.09 | 0.39 | -0.09 |
| 2018 | 0.19 | 0.94 | 0.55 | 0.94 | 0.55 | 0.94 | 0.55 |
| 2019 | -0.53 | -2.72 | -3.15 | -2.72 | -3.15 | -2.72 | -3.15 |
| 2020 | -0.50 | -0.84 | -1.19 | -0.84 | -1.19 | -0.84 | -1.19 |
| 2021 | 0.80 | 2.47 | 2.21 | 2.47 | 2.21 | 2.47 | 2.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 6% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.72% against 1.72%).
- Against the market: long side 0.05% a year (Sharpe 0.02), short side 1.67% (Sharpe 0.81; positive = its names lagged the market); long share 3%. Raw: long 7.93%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.65% | 0.53 | 0.34 |
| mid | 41% | 0.71% | 0.60 | 0.32 |
| high | 21% | 0.35% | 0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.118% | -6.9% | 1471 |
| EXAS@2004-01-02 | EXAS | -0.080% | -4.7% | 2468 |
| CWH@2016-10-07 | CWH | 0.080% | 4.7% | 1070 |
| AMRC@2010-07-22 | AMRC | -0.079% | -4.6% | 442 |
| ESV@2004-01-02 |  | 0.078% | 4.5% | 1658 |
| TRGP@2010-12-07 | TRGP | 0.071% | 4.1% | 2462 |
| ABFS@2004-01-02 | ARCB | 0.070% | 4.1% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.069% | -4.0% | 2496 |
| LYV@2005-12-22 | LYV | 0.065% | 3.8% | 2479 |
| EXEL@2004-01-02 | EXEL | 0.064% | 3.7% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00298 | 124.5% | -0.3705% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00328 | 112.4% | -0.3691% | -2.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00338 | 86.9% | -0.2935% | -1.7% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00419 | 60.2% | -0.2521% | -1.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00330 | 74.6% | -0.2459% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00200 | 114.4% | 0.2285% | 1.3% |  |
| 2014-10-24 | DRIV@2004-01-02 | DRIV | 0.00437 | 47.6% | 0.2079% | 1.2% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00343 | 60.5% | -0.2076% | -1.2% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00304 | -67.2% | 0.2041% | 1.2% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00269 | 70.5% | -0.1898% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.20 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **60,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
