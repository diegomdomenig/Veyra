# r2_ps31_ats_signed_move__1530_perp_k1

__1530_perp with k = 1.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.61** |
| Sharpe, gross, unsmoothed | 1.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.49 / 1.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.62 / 1.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.26 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 6.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.71 |
| Sharpe, net, traded one session later | -1.37 |
| Sharpe, net of the cost model ($100M) | -3.83 |
| annual return, net of 5 bps | -2.08% |
| daily turnover | 18.0% |
| cost-model cost a year | 6.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.61 | 1.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.61 | 1.53 |
| residual Sharpe after momentum and reversal | 1.49 | 1.44 |
| Sharpe, gross, returns clipped at ±30% | 1.62 | 1.54 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 6.26 | 5.86 |
| P&L t-stat, gross, unsmoothed | 4.78 | 4.69 |
| Sharpe, gross, best-net half-life | 0.26 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.20 | -0.81 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.61 | **1.49** | 0.01 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.61 | 1.49 | 0.01 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.18 | 0.27 | -0.00 | -0.08 | 0.32 | 0.03 | -0.34 | 0.11 | -0.06 | -0.09 | 0.03 | -0.10 | -0.01 | 0.18 | 0.27 | -1.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.71 | 1.61 | -14.93% | 16.57% | 131.5% |
| 2 | -6.27 | 1.34 | -8.44% | 9.99% | 79.3% |
| 5 | -3.91 | 1.07 | -5.53% | 6.81% | 54.0% |
| 10 | -2.66 | 0.87 | -3.92% | 4.95% | 39.3% |
| 20 | -1.85 | 0.63 | -2.87% | 3.60% | 28.6% |
| 40 | -1.38 | 0.38 | -2.29% | 2.66% | 21.1% |
| 60 | -1.20 | 0.26 | -2.08% | 2.27% | 18.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.02 | -0.02 | 0.02 | -0.01 | 0.04 | 0.02 | -0.02 | -0.00 | -0.00 | -0.07 | -0.01 | 0.09 | 0.03 | -0.01 | -0.04 | -0.01 | 0.07 | 0.05 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.48 | -17.06 | 1.48 | -17.06 | -0.33 | -2.39 |
| 2013 | 0.43 | 1.08 | -16.75 | 1.08 | -16.75 | -0.26 | -2.27 |
| 2014 | 0.48 | 1.24 | -14.20 | 1.24 | -14.20 | -1.34 | -2.58 |
| 2015 | 0.16 | 0.21 | -14.43 | 0.21 | -14.43 | -0.74 | -2.00 |
| 2016 | 0.03 | 1.12 | -12.95 | 1.12 | -12.95 | 1.28 | -0.42 |
| 2017 | 0.43 | 3.02 | -15.55 | 3.02 | -15.55 | 0.84 | -1.13 |
| 2018 | 0.70 | 5.30 | -10.70 | 5.30 | -10.70 | 0.83 | -1.03 |
| 2019 | 0.19 | 0.57 | -15.86 | 0.57 | -15.86 | 0.01 | -2.16 |
| 2020 | 0.18 | 0.32 | -8.79 | 0.32 | -8.79 | 1.81 | 0.79 |
| 2021 | 0.42 | 3.19 | -9.74 | 3.19 | -9.74 | 0.26 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.61

- Top 1% of name-days: 18% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.62 (return a year 1.80% against 1.89%).
- Against the market: long side 0.84% a year (Sharpe 1.07), short side 1.05% (Sharpe 1.49; positive = its names lagged the market); long share 44%. Raw: long 8.72%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.12% | 1.50 | 0.34 |
| mid | 36% | 0.68% | 0.91 | 0.34 |
| high | 5% | 0.09% | 0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.036% | 1.9% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.032% | -1.7% | 2517 |
| THRX@2004-10-05 | INVA | -0.028% | -1.5% | 2513 |
| OVAS@2013-04-30 | OVAS | -0.028% | -1.5% | 428 |
| ITCI@2014-01-31 | ITCI | 0.027% | 1.4% | 1560 |
| CLB@2004-01-02 | CLB | -0.027% | -1.4% | 2517 |
| RUN@2015-08-05 | RUN | 0.027% | 1.4% | 1265 |
| RARE@2014-01-31 | RARE | -0.026% | -1.4% | 1707 |
| UNT@2004-01-02 | UNT | -0.026% | -1.4% | 1929 |
| SRNE@2013-10-25 | SRNE | -0.026% | -1.4% | 780 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00125 | 146.0% | 0.1823% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1758% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00090 | 151.2% | 0.1364% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1194% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1128% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1094% | 0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00113 | 95.9% | -0.1079% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00115 | 92.6% | 0.1067% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00096 | 108.0% | 0.1042% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00095 | 109.7% | 0.1039% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.31 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **30,284**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
