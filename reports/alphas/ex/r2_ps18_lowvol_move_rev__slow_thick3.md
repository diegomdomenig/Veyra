# r2_ps18_lowvol_move_rev__slow_thick3

Only the above-median-volume days of the last 3, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.48** |
| Sharpe, gross, unsmoothed | 1.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.30 / 1.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.48 / 1.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 22% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.05 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.06 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 11.3% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.14% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.48 | 1.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.48 | 1.29 |
| residual Sharpe after momentum and reversal | 1.30 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.29 |
| rank IC x 100 | 0.09 | 0.15 |
| IC t-stat | 1.70 | 2.38 |
| P&L t-stat, gross, unsmoothed | 4.05 | 3.60 |
| Sharpe, gross, best-net half-life | 0.61 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.09 |
| best-net half-life | 40 | 40 |
| style R² | 0.53 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.48 | **1.30** | -0.00 | 0.32 | 0.48 |
| unsmoothed (h0) | 1.48 | 1.30 | -0.00 | 0.32 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | -0.11 | -0.11 | 0.06 | 0.17 | -0.54 | -0.35 | -0.21 | -0.23 | 0.27 | 0.32 | 0.25 | 0.24 | -0.15 | 0.53 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.06 | 1.48 | -7.06% | 9.38% | 74.4% |
| 2 | -1.90 | 1.36 | -3.45% | 5.68% | 45.1% |
| 5 | -1.09 | 1.19 | -1.99% | 3.92% | 31.1% |
| 10 | -0.64 | 1.06 | -1.17% | 2.84% | 22.5% |
| 20 | -0.38 | 0.87 | -0.69% | 2.01% | 15.9% |
| 40 | -0.30 | 0.61 | -0.55% | 1.42% | 11.3% |
| 60 | -0.31 | 0.44 | -0.59% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.05 | 0.02 | -0.04 | 0.03 | 0.08 | -0.02 | -0.03 | 0.04 | 0.06 | 0.01 | 0.01 | 0.01 | 0.07 | 0.04 | 0.04 | -0.04 | -0.01 | -0.08 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 3.18 | -6.09 | 3.18 | -6.09 | 2.25 | 0.93 |
| 2013 | 0.17 | 2.90 | -7.37 | 2.90 | -7.37 | 1.31 | -0.14 |
| 2014 | 0.13 | 1.09 | -7.36 | 1.09 | -7.36 | 0.16 | -1.24 |
| 2015 | 0.05 | 1.52 | -7.23 | 1.52 | -7.23 | -0.85 | -1.84 |
| 2016 | -0.08 | 0.15 | -6.77 | 0.15 | -6.77 | 0.93 | -0.35 |
| 2017 | 0.09 | 2.15 | -7.08 | 2.15 | -7.08 | -0.21 | -1.51 |
| 2018 | 0.11 | 1.73 | -5.84 | 1.73 | -5.84 | -0.46 | -1.63 |
| 2019 | 0.14 | 2.59 | -6.24 | 2.59 | -6.24 | 2.59 | 1.48 |
| 2020 | 0.06 | 2.00 | -0.36 | 2.00 | -0.36 | 0.66 | 0.23 |
| 2021 | -0.04 | 0.62 | -5.33 | 0.62 | -5.33 | 0.71 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.48

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.58% against 2.57%).
- Against the market: long side 1.41% a year (Sharpe 0.48), short side 1.17% (Sharpe 0.33; positive = its names lagged the market); long share 55%. Raw: long 9.29%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.33% | 1.36 | 0.40 |
| mid | 21% | 0.55% | 0.62 | 0.28 |
| high | 27% | 0.69% | 0.82 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FULT@2004-01-02 | FULT | 0.051% | 2.0% | 2454 |
| SYKE@2004-01-02 | SYKE | 0.044% | 1.7% | 1763 |
| SBCF@2004-01-02 | SBCF | 0.044% | 1.7% | 1078 |
| TCB@2004-01-02 |  | 0.042% | 1.7% | 1521 |
| SFBS@2014-05-14 | SFBS | -0.040% | -1.5% | 1491 |
| USM@2004-01-02 | USM | 0.040% | 1.5% | 1833 |
| ROLL@2005-08-10 | ROLL | 0.037% | 1.5% | 2206 |
| ITT@2004-01-02 | ITT | 0.037% | 1.5% | 1363 |
| CME@2004-01-02 | CME | -0.037% | -1.4% | 2185 |
| ZMH@2004-01-02 | ZBH | -0.036% | -1.4% | 1839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00288 | 92.6% | 0.2666% | 1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00290 | 62.9% | -0.1826% | -0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00290 | 47.2% | -0.1371% | -0.5% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | 0.00284 | -45.3% | -0.1290% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00292 | 42.1% | -0.1229% | -0.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00335 | 33.8% | -0.1131% | -0.4% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00338 | -32.8% | 0.1109% | 0.4% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.00362 | 30.3% | -0.1097% | -0.4% |  |
| 2020-08-13 | AZPN@2004-01-02 | AZPN | 0.00372 | 29.1% | 0.1080% | 0.4% |  |
| 2018-05-01 | COMM@2013-10-25 | COMM | 0.00387 | -27.8% | -0.1076% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **21,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
