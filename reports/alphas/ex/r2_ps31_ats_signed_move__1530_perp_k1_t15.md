# r2_ps31_ats_signed_move__1530_perp_k1_t15

__1530_perp_k1 with the tick summary's dollars per continuous trade to 15:30 (opening auction out) net of the same volume shock.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.55** |
| Sharpe, gross, unsmoothed | 1.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.43 / 1.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.55 / 1.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 6.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 6.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.61 |
| Sharpe, net, traded one session later | -1.32 |
| Sharpe, net of the cost model ($100M) | -3.80 |
| annual return, net of 5 bps | -2.04% |
| daily turnover | 18.0% |
| cost-model cost a year | 6.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.55 | 1.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.55 | 1.46 |
| residual Sharpe after momentum and reversal | 1.43 | 1.37 |
| Sharpe, gross, returns clipped at ±30% | 1.55 | 1.47 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 6.09 | 5.75 |
| P&L t-stat, gross, unsmoothed | 4.49 | 4.40 |
| Sharpe, gross, best-net half-life | 0.28 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 | -0.87 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.55 | **1.43** | 0.01 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.55 | 1.43 | 0.01 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.18 | 0.24 | 0.00 | -0.07 | 0.25 | 0.04 | -0.33 | 0.14 | -0.05 | -0.09 | 0.02 | -0.09 | -0.01 | 0.19 | 0.23 | -1.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.61 | 1.55 | -14.99% | 16.58% | 131.6% |
| 2 | -6.26 | 1.30 | -8.49% | 10.00% | 79.4% |
| 5 | -3.93 | 1.03 | -5.60% | 6.82% | 54.1% |
| 10 | -2.69 | 0.83 | -3.98% | 4.96% | 39.4% |
| 20 | -1.86 | 0.61 | -2.91% | 3.60% | 28.6% |
| 40 | -1.37 | 0.38 | -2.29% | 2.66% | 21.1% |
| 60 | -1.17 | 0.28 | -2.04% | 2.27% | 18.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.04 | -0.02 | 0.02 | -0.01 | 0.03 | 0.02 | -0.03 | 0.03 | -0.02 | -0.07 | -0.01 | 0.11 | 0.01 | -0.02 | -0.05 | -0.01 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.58 | -16.85 | 1.58 | -16.85 | -0.42 | -2.49 |
| 2013 | 0.40 | 1.21 | -16.80 | 1.21 | -16.80 | -0.28 | -2.27 |
| 2014 | 0.49 | 1.31 | -14.17 | 1.31 | -14.17 | -1.31 | -2.54 |
| 2015 | 0.11 | -0.04 | -14.48 | -0.04 | -14.48 | -0.68 | -1.92 |
| 2016 | 0.04 | 0.89 | -13.11 | 0.89 | -13.11 | 1.51 | -0.26 |
| 2017 | 0.44 | 2.92 | -15.15 | 2.92 | -15.15 | 0.49 | -1.51 |
| 2018 | 0.70 | 5.21 | -10.60 | 5.21 | -10.60 | 1.32 | -0.61 |
| 2019 | 0.14 | 0.16 | -16.05 | 0.16 | -16.05 | 0.08 | -2.10 |
| 2020 | 0.22 | 0.47 | -8.44 | 0.47 | -8.44 | 1.74 | 0.70 |
| 2021 | 0.37 | 3.09 | -9.75 | 3.09 | -9.75 | 0.31 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.55

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.55 (return a year 1.75% against 1.84%).
- Against the market: long side 0.77% a year (Sharpe 0.98), short side 1.07% (Sharpe 1.48; positive = its names lagged the market); long share 42%. Raw: long 8.66%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.13% | 1.52 | 0.34 |
| mid | 32% | 0.60% | 0.80 | 0.34 |
| high | 6% | 0.12% | 0.16 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | -0.032% | -1.7% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.032% | 1.7% | 1560 |
| HTI@2004-11-01 | HALO | -0.031% | -1.7% | 2502 |
| UIS@2004-01-02 | UIS | 0.031% | 1.7% | 2517 |
| THRX@2004-10-05 | INVA | -0.030% | -1.7% | 2513 |
| CLB@2004-01-02 | CLB | -0.029% | -1.6% | 2517 |
| OVAS@2013-04-30 | OVAS | -0.029% | -1.6% | 428 |
| RARE@2014-01-31 | RARE | -0.027% | -1.5% | 1707 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 1.4% | 1017 |
| SPWRA@2008-09-30 | SPWR | -0.025% | -1.4% | 2261 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00123 | 146.0% | 0.1790% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1747% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00086 | 151.2% | 0.1295% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1160% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00114 | 99.8% | 0.1138% | 0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00112 | 95.9% | -0.1076% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00082 | 130.0% | 0.1067% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00097 | 109.7% | 0.1060% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00113 | 92.6% | 0.1048% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00096 | 108.0% | 0.1033% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.29 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **30,942**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
