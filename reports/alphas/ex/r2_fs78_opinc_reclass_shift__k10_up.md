# r2_fs78_opinc_reclass_shift__k10_up

Upward leg only, recasts first shown in a 10-K, catalogue sign (-ro): the event study says these drift up, so expect a negative Sharpe.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.16 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.11 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1458% / 49% / 582% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0136 / -1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.32% / -0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.12 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.22 | -0.22 |
| residual Sharpe after momentum and reversal | -0.16 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.13 |
| rank IC x 100 | 0.15 | 0.06 |
| IC t-stat | 0.71 | 0.26 |
| P&L t-stat, gross, unsmoothed | -0.70 | -0.70 |
| Sharpe, gross, best-net half-life | -0.10 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.10 | **-0.16** | 0.13 | 0.00 | 0.02 |
| unsmoothed (h0) | -0.22 | -0.27 | 0.12 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | 0.08 | -0.05 | 0.01 | 0.02 | 0.15 | -0.02 | 0.10 | -0.04 | -0.04 | -0.08 | -0.08 | -0.05 | 0.14 | 0.05 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.22 | -1.40% | 0.43% | 3.4% |
| 2 | -0.37 | -0.22 | -1.37% | 0.39% | 3.1% |
| 5 | -0.36 | -0.22 | -1.39% | 0.35% | 2.8% |
| 10 | -0.29 | -0.15 | -1.13% | 0.34% | 2.7% |
| 20 | -0.23 | -0.10 | -0.94% | 0.34% | 2.7% |
| 40 | -0.26 | -0.13 | -1.05% | 0.32% | 2.5% |
| 60 | -0.33 | -0.21 | -1.46% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.07 | 0.10 | 0.10 | 0.13 | 0.15 | 0.16 | 0.15 | 0.17 | 0.13 | 0.13 | 0.09 | 0.11 | 0.10 | 0.08 | 0.07 | 0.13 | 0.19 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.64 | -0.63 | -0.80 | -0.41 | -0.60 | -0.63 | -0.80 |
| 2013 | -0.49 | 0.41 | 0.19 | -1.64 | -1.97 | 0.41 | 0.19 |
| 2014 | 0.58 | 0.22 | 0.04 | 0.25 | 0.04 | 0.22 | 0.04 |
| 2015 | 0.96 | 0.11 | -0.06 | 0.23 | 0.04 | 0.11 | -0.06 |
| 2016 | -0.07 | -0.63 | -0.76 | -1.38 | -1.54 | -0.63 | -0.76 |
| 2017 | 0.21 | -0.42 | -0.54 | 0.39 | 0.18 | -0.42 | -0.54 |
| 2018 | 0.43 | -0.83 | -1.04 | -0.69 | -0.93 | -0.83 | -1.04 |
| 2019 | 0.72 | 0.51 | 0.35 | 0.24 | 0.05 | 0.51 | 0.35 |
| 2020 | -0.25 | 0.21 | 0.12 | 0.29 | 0.20 | 0.21 | 0.12 |
| 2021 | -0.26 | 0.42 | 0.35 | 1.02 | 0.96 | 0.42 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.10

- Top 1% of name-days: 1458% of the gross P&L (49% of the absolute contributions); top 10 names: 582%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.43% against -0.40%).
- Against the market: long side -0.32% a year (Sharpe -0.16), short side -0.06% (Sharpe -0.01; positive = its names lagged the market); long share 83%. Raw: long 7.27%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | -0.23% | -0.07 | 0.25 |
| mid | 239% | -0.96% | -0.36 | 0.28 |
| high | -197% | 0.79% | 0.37 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.542% | 135.0% | 1996 |
| BCEI@2011-12-15 | BCEI | -0.458% | 114.1% | 1016 |
| EGHT@2004-01-02 | EGHT | -0.394% | 98.1% | 1827 |
| JOYG@2004-01-02 |  | -0.371% | 92.5% | 1289 |
| AXK@2004-01-02 | AXDX | -0.368% | 91.7% | 1001 |
| CLF@2004-01-02 | CLF | 0.306% | -76.2% | 1702 |
| ENDP@2004-01-02 | ENDP | 0.296% | -73.8% | 1738 |
| NGVT@2016-05-16 | NGVT | -0.293% | 72.9% | 698 |
| OSK@2004-01-02 | OSK | -0.264% | 65.7% | 1996 |
| SCHN@2004-01-02 | SCHN | -0.248% | 61.8% | 1996 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.04492 | 74.6% | -3.3499% | 83.6% |  |
| 2020-03-09 | BCEI@2011-12-15 | BCEI | -0.04883 | -33.0% | 1.6110% | -40.2% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.04169 | 38.3% | -1.5971% | 39.8% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.04471 | 34.7% | -1.5513% | 38.7% |  |
| 2017-09-08 | NLNK@2011-11-11 | NLNK | -0.04492 | 29.9% | -1.3444% | 33.5% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.02848 | -42.6% | 1.2127% | -30.2% |  |
| 2020-03-31 | BCEI@2011-12-15 | BCEI | -0.04724 | 23.0% | -1.0842% | 27.0% |  |
| 2020-11-09 | BCEI@2011-12-15 | BCEI | -0.04336 | 22.6% | -0.9788% | 24.4% |  |
| 2020-03-09 | NGVT@2016-05-16 | NGVT | -0.04980 | -19.6% | 0.9772% | -24.4% |  |
| 2020-03-18 | DAR@2004-01-02 | DAR | -0.04848 | -20.1% | 0.9746% | -24.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 613% of the gross P&L (50% of the absolute contributions); top 10 names: 417%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.95% against -0.81%).
- Against the market: long side -0.14% a year (Sharpe -0.07), short side -0.66% (Sharpe -0.16; positive = its names lagged the market); long share 18%. Raw: long 5.56%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | 0.32% | 0.12 | 0.21 |
| mid | 179% | -1.44% | -0.55 | 0.23 |
| high | -39% | 0.32% | 0.15 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.527% | 65.1% | 1683 |
| EGHT@2004-01-02 | EGHT | -0.466% | 57.6% | 1514 |
| JOYG@2004-01-02 | JOY | -0.385% | 47.6% | 1145 |
| RICE@2014-01-24 |  | -0.377% | 46.6% | 519 |
| BCEI@2011-12-15 | BCEI | -0.329% | 40.6% | 865 |
| AXK@2004-01-02 | AXDX | -0.296% | 36.6% | 787 |
| NGVT@2016-05-16 | NGVT | -0.269% | 33.2% | 538 |
| CSTR@2004-01-02 |  | -0.258% | 31.9% | 1046 |
| OSK@2004-01-02 | OSK | -0.237% | 29.3% | 1683 |
| MU@2004-01-02 | MU | -0.226% | 28.0% | 1683 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.04526 | 38.3% | -1.7337% | 21.5% |  |
| 2020-03-09 | BCEI@2011-12-15 | BCEI | -0.04887 | -33.0% | 1.6121% | -20.0% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.04506 | 34.7% | -1.5634% | 19.4% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.02924 | -42.6% | 1.2451% | -15.4% |  |
| 2020-03-31 | BCEI@2011-12-15 | BCEI | -0.04729 | 23.0% | -1.0853% | 13.4% |  |
| 2020-11-09 | BCEI@2011-12-15 | BCEI | -0.04338 | 22.6% | -0.9792% | 12.1% |  |
| 2020-03-09 | NGVT@2016-05-16 | NGVT | -0.04984 | -19.6% | 0.9779% | -12.1% |  |
| 2020-03-18 | DAR@2004-01-02 | DAR | -0.04857 | -20.1% | 0.9763% | -12.1% |  |
| 2016-06-15 | AXK@2004-01-02 | AXDX | -0.04100 | 23.3% | -0.9560% | 11.8% |  |
| 2020-03-12 | DAR@2004-01-02 | DAR | -0.04931 | -19.1% | 0.9436% | -11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.28 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **39,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
