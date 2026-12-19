# r2_fq90_profit_threshold_cross__fcf_dn

Free-cash-flow crossing, down-events only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -203% / 40% / 15% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0037 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 0.97% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.43 |
| residual Sharpe after momentum and reversal | 0.59 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.40 |
| rank IC x 100 | 0.14 | 0.33 |
| IC t-stat | 1.00 | 2.73 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.35 |
| Sharpe, gross, best-net half-life | 0.72 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.15 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.59** | 0.22 | 0.04 | 0.12 |
| unsmoothed (h0) | 0.72 | 0.59 | 0.22 | 0.04 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.09 | -0.02 | -0.02 | 0.06 | 0.30 | -0.06 | 0.05 | 0.08 | -0.12 | -0.16 | -0.04 | -0.16 | 0.20 | 0.15 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 0.72 | 1.33% | 0.59% | 4.7% |
| 2 | 0.34 | 0.58 | 1.00% | 0.46% | 3.7% |
| 5 | 0.25 | 0.48 | 0.72% | 0.42% | 3.3% |
| 10 | 0.16 | 0.38 | 0.45% | 0.38% | 3.0% |
| 20 | 0.05 | 0.27 | 0.14% | 0.35% | 2.8% |
| 40 | -0.00 | 0.23 | -0.00% | 0.32% | 2.6% |
| 60 | 0.02 | 0.25 | 0.04% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.12 | 0.12 | 0.13 | 0.13 | 0.14 | 0.16 | 0.13 | 0.15 | 0.14 | 0.13 | 0.10 | 0.09 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.65 | 1.00 | 0.74 | 1.00 | 0.74 | 1.00 | 0.74 |
| 2013 | -0.19 | 3.50 | 3.14 | 3.50 | 3.14 | 3.50 | 3.14 |
| 2014 | -0.06 | 2.55 | 2.14 | 2.55 | 2.14 | 2.55 | 2.14 |
| 2015 | 0.62 | 0.08 | -0.23 | 0.08 | -0.23 | 0.08 | -0.23 |
| 2016 | 0.54 | 0.49 | 0.18 | 0.49 | 0.18 | 0.49 | 0.18 |
| 2017 | -0.31 | 0.56 | 0.24 | 0.56 | 0.24 | 0.56 | 0.24 |
| 2018 | -0.40 | 0.63 | 0.31 | 0.63 | 0.31 | 0.63 | 0.31 |
| 2019 | 0.30 | 1.23 | 0.94 | 1.23 | 0.94 | 1.23 | 0.94 |
| 2020 | 0.26 | -0.33 | -0.51 | -0.33 | -0.51 | -0.33 | -0.51 |
| 2021 | 0.98 | -0.10 | -0.42 | -0.10 | -0.42 | -0.10 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -203% of the gross P&L (40% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.95% against 2.16%).
- Against the market: long side 1.19% a year (Sharpe 0.74), short side 0.97% (Sharpe 0.27; positive = its names lagged the market); long share 55%. Raw: long 8.57%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.54% | 0.80 | 0.36 |
| mid | -1% | -0.02% | -0.01 | 0.32 |
| high | 29% | 0.63% | 0.37 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.183% | 8.5% | 39 |
| ENDP@2004-01-02 | ENDP | 0.155% | 7.2% | 1836 |
| TWGP@2004-10-21 | TWGP | 0.131% | 6.1% | 354 |
| HUN@2005-02-11 | HUN | -0.124% | -5.7% | 2405 |
| BOBE@2004-01-02 |  | -0.117% | -5.4% | 1419 |
| FRED@2004-01-02 | FRED | -0.109% | -5.1% | 1357 |
| CLF@2004-01-02 | CLF | 0.108% | 5.0% | 2115 |
| PRTY@2015-04-16 | PRTY | 0.106% | 4.9% | 776 |
| ARGN@2004-01-02 | THRM | -0.105% | -4.9% | 2405 |
| SAVE@2011-05-26 | SAVE | 0.101% | 4.7% | 2404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01279 | 81.1% | -1.0372% | -4.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00993 | -72.3% | 0.7182% | 3.3% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.01154 | 59.8% | -0.6901% | -3.2% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.01009 | -67.2% | 0.6784% | 3.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00768 | -87.3% | 0.6708% | 3.1% | yes |
| 2019-06-17 | BID@2004-01-02 | BID | -0.01118 | 58.6% | -0.6554% | -3.0% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01011 | -58.7% | 0.5938% | 2.8% |  |
| 2020-02-14 | CCw@2015-06-19 | CC | -0.02376 | 23.5% | -0.5591% | -2.6% |  |
| 2016-02-10 | OSTK@2004-01-02 | OSTK | -0.02111 | 26.0% | -0.5481% | -2.5% |  |
| 2020-03-19 | PLT@2004-01-02 | PLT | -0.01501 | 33.9% | -0.5091% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.27 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **91,443**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
