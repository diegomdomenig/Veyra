# r2_sh4_svr_trend__s42_vwx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), volume-weighted short window, the earnings-reaction days (the five sessions from each release) out of every input.

Family SH, catalogue idea SH4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.22** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.22 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.56 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.91% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.91 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.77 | 0.44 |
| residual Sharpe after momentum and reversal | 1.22 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 1.56 | 1.11 |
| rank IC x 100 | 0.11 | 0.08 |
| IC t-stat | 0.87 | 0.55 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.66 |
| Sharpe, gross, best-net half-life | 1.22 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.22 | **1.22** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.77 | 0.79 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.09 | -0.04 | 0.06 | 0.02 | -0.20 | -0.05 | -0.10 | -0.16 | 0.20 | -0.17 | -0.01 | -0.13 | -0.01 | -0.07 | 0.19 | 0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.77 | -0.31% | 1.08% | 8.6% |
| 2 | 0.08 | 0.83 | 0.10% | 0.73% | 5.8% |
| 5 | 0.20 | 0.86 | 0.25% | 0.62% | 4.9% |
| 10 | 0.27 | 0.88 | 0.35% | 0.55% | 4.4% |
| 20 | 0.33 | 0.89 | 0.44% | 0.49% | 3.9% |
| 40 | 0.53 | 1.03 | 0.73% | 0.44% | 3.5% |
| 60 | 0.76 | 1.22 | 1.09% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.12 | 0.13 | 0.14 | 0.12 | 0.12 | 0.14 | 0.15 | 0.14 | 0.13 | 0.15 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.25 | 1.78 | 1.31 | 0.96 | 0.00 | 1.78 | 1.31 |
| 2023 | -0.03 | 0.62 | 0.16 | 0.56 | -0.52 | 0.62 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.22

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.56 (return a year 2.18% against 1.76%).
- Against the market: long side 0.86% a year (Sharpe 0.96), short side 0.91% (Sharpe 0.90; positive = its names lagged the market); long share 48%. Raw: long 1.75%, short 0.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.48% | 0.37 | 0.34 |
| mid | 25% | 0.43% | 0.41 | 0.34 |
| high | 48% | 0.85% | 1.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.144% | -8.2% | 501 |
| MOTV@2021-02-01 | FRGE | 0.119% | 6.7% | 64 |
| SI@2019-11-07 | SI | 0.108% | 6.2% | 314 |
| HYFM@2020-12-10 | HYFM | -0.095% | -5.4% | 125 |
| WFRD@2021-06-02 | WFRD | -0.095% | -5.4% | 397 |
| PSAC@2020-09-02 | FFIE | 0.094% | 5.4% | 20 |
| RIVN@2021-11-10 | RIVN | -0.093% | -5.3% | 291 |
| GSAH@2018-07-30 | VRT | 0.089% | 5.0% | 501 |
| EBIX@2004-01-02 | EBIX | 0.085% | 4.8% | 482 |
| NAKD@2015-12-18 | CENN | 0.084% | 4.8% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00085 | 268.1% | -0.2274% | -6.5% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00154 | 81.8% | -0.1259% | -3.6% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00136 | 71.8% | 0.0978% | 2.8% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00119 | 79.2% | -0.0942% | -2.7% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00185 | 49.4% | -0.0914% | -2.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00073 | 124.8% | -0.0914% | -2.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00106 | -83.1% | -0.0881% | -2.5% | yes |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00043 | 198.9% | -0.0854% | -2.4% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00123 | 66.3% | 0.0817% | 2.3% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00148 | -54.8% | -0.0812% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: -27% of the gross P&L (10% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.26% against 1.01%).
- Against the market: long side 0.62% a year (Sharpe 0.89), short side 0.39% (Sharpe 0.51; positive = its names lagged the market); long share 61%. Raw: long 1.53%, short -0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.14% | 0.14 | 0.33 |
| mid | -2% | -0.02% | -0.02 | 0.34 |
| high | 88% | 0.89% | 1.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CENX@2004-01-02 | CENX | -0.091% | -9.0% | 480 |
| CDLX@2018-02-09 | CDLX | -0.084% | -8.3% | 293 |
| YMAB@2018-09-21 | YMAB | -0.080% | -7.9% | 210 |
| EBIX@2004-01-02 | EBIX | 0.080% | 7.9% | 482 |
| SNTA@2007-02-06 | MDGL | -0.080% | -7.8% | 501 |
| PAGS@2018-01-24 | PAGS | 0.076% | 7.5% | 501 |
| MOTV@2021-02-01 | FRGE | 0.074% | 7.3% | 64 |
| PRTA@2012-12-21 | PRTA | 0.072% | 7.1% | 501 |
| WAL@2005-06-30 | WAL | 0.069% | 6.8% | 501 |
| SWTX@2019-09-13 | SWTX | 0.066% | 6.5% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00051 | 268.1% | -0.1365% | -6.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00091 | 97.0% | -0.0880% | -4.4% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00087 | 99.7% | -0.0864% | -4.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00092 | 87.5% | 0.0805% | 4.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00094 | 79.2% | -0.0741% | -3.7% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00091 | -80.6% | -0.0730% | -3.6% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00061 | 118.4% | -0.0721% | -3.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00042 | 165.7% | -0.0701% | -3.5% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00085 | 81.8% | -0.0693% | -3.4% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00074 | 92.9% | 0.0692% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.21 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **4,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
