# r2_lc11_passenger_rev__hold5

As the main [D] score, held 5 sessions with weights 1, .6, .4, .3, .2.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.15 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.08 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 787% / 32% / 754% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0040 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.48% / 0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.07 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | -0.17 | -0.07 |
| residual Sharpe after momentum and reversal | -0.15 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | 0.10 |
| rank IC x 100 | -0.17 | -0.03 |
| IC t-stat | -0.96 | -0.20 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.22 |
| Sharpe, gross, best-net half-life | -0.11 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.40 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.05 | **-0.15** | -0.06 | 0.12 | 0.04 |
| unsmoothed (h0) | -0.17 | -0.28 | 0.05 | 0.16 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | -0.05 | 0.03 | -0.02 | -0.00 | -0.17 | -0.11 | 0.01 | -0.10 | 0.02 | 0.08 | 0.10 | 0.10 | -0.01 | 0.07 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | -0.17 | -8.19% | 7.08% | 56.2% |
| 2 | -1.08 | -0.06 | -4.54% | 4.02% | 31.9% |
| 5 | -0.92 | -0.12 | -3.19% | 2.54% | 20.1% |
| 10 | -0.73 | -0.09 | -2.17% | 1.64% | 13.0% |
| 20 | -0.56 | -0.05 | -1.43% | 1.04% | 8.3% |
| 40 | -0.52 | -0.11 | -1.20% | 0.70% | 5.6% |
| 60 | -0.55 | -0.18 | -1.25% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.19 | 0.07 | -0.02 | 0.15 | 0.07 | 0.14 | 0.06 | -0.05 | -0.20 | -0.10 | -0.12 | 0.03 | 0.06 | 0.10 | -0.00 | 0.02 | -0.15 | -0.04 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.78 | 1.20 | 0.53 | -0.27 | -1.91 | 1.06 | 0.52 |
| 2013 | -0.19 | 0.16 | -0.42 | -0.38 | -2.09 | 0.14 | -0.32 |
| 2014 | -0.35 | 0.84 | 0.04 | 0.25 | -2.10 | 0.83 | 0.19 |
| 2015 | 0.08 | -0.56 | -1.12 | -0.62 | -2.30 | -0.91 | -1.37 |
| 2016 | 1.01 | 0.56 | -0.08 | -0.30 | -2.31 | 0.65 | 0.14 |
| 2017 | 0.30 | 2.17 | 1.46 | 1.54 | -0.45 | 1.68 | 1.11 |
| 2018 | -0.87 | 0.11 | -0.54 | 1.00 | -0.72 | 0.24 | -0.32 |
| 2019 | 0.64 | -0.38 | -0.99 | -0.58 | -2.12 | 0.31 | -0.20 |
| 2020 | -1.35 | -0.40 | -0.74 | -1.62 | -2.74 | -0.21 | -0.53 |
| 2021 | -0.21 | -1.66 | -1.96 | 0.07 | -0.71 | -1.99 | -2.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.05

- Top 1% of name-days: 787% of the gross P&L (32% of the absolute contributions); top 10 names: 754%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.19% against -0.14%).
- Against the market: long side -0.59% a year (Sharpe -0.31), short side 0.43% (Sharpe 0.18; positive = its names lagged the market); long share 379%. Raw: long 7.27%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 136% | -0.19% | -0.16 | 0.18 |
| mid | -126% | 0.18% | 0.13 | 0.25 |
| high | 91% | -0.13% | -0.05 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | -0.326% | 233.8% | 439 |
| APHA@2018-11-02 |  | -0.313% | 224.1% | 143 |
| FDX@2004-01-02 | FDX | -0.143% | 102.7% | 2517 |
| MGG@2004-01-02 | MGM | -0.120% | 86.2% | 2517 |
| RCL@2004-01-02 | RCL | 0.114% | -81.4% | 2517 |
| CGC@2018-05-24 | CGC | 0.103% | -74.0% | 652 |
| IPOA@2017-09-29 | SPCE | -0.100% | 71.4% | 545 |
| MRNA@2018-12-07 | MRNA | -0.099% | 70.9% | 525 |
| NVDA@2004-01-02 | NVDA | -0.091% | 65.3% | 2517 |
| AMC@2013-12-18 | AMC | -0.077% | 54.9% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.02104 | 68.6% | -1.4434% | 103.6% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.04689 | 21.1% | -0.9894% | 71.0% |  |
| 2021-01-07 | APPY@2007-08-28 | RIOT | -0.05477 | 17.8% | -0.9772% | 70.1% |  |
| 2021-01-08 | APPY@2007-08-28 | RIOT | -0.04678 | 17.0% | -0.7968% | 57.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00930 | 83.0% | 0.7717% | -55.4% |  |
| 2021-01-05 | APPY@2007-08-28 | RIOT | -0.06102 | 11.7% | -0.7146% | 51.3% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.02486 | -24.3% | 0.6038% | -43.3% |  |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | -0.01199 | 50.2% | -0.6015% | 43.2% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.01213 | -46.5% | 0.5641% | -40.5% |  |
| 2021-01-11 | APPY@2007-08-28 | RIOT | -0.03638 | -14.9% | 0.5404% | -38.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 52% of the gross P&L (53% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.79% against -0.86%).
- Against the market: long side -2.44% a year (Sharpe -0.67), short side 1.65% (Sharpe 0.34; positive = its names lagged the market); long share 310%. Raw: long 5.36%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.02% | 0.01 | 0.22 |
| mid | 49% | -0.43% | -0.14 | 0.26 |
| high | 53% | -0.45% | -0.11 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.728% | -84.3% | 694 |
| KOSS@2004-01-02 | KOSS | -0.382% | 44.3% | 169 |
| APPY@2007-08-28 | RIOT | -0.265% | 30.7% | 439 |
| GPRO@2014-06-26 | GPRO | -0.229% | 26.5% | 1244 |
| KMRT@2004-01-02 | SHLD | -0.213% | 24.7% | 1490 |
| WYNN@2004-01-02 | WYNN | 0.206% | -23.9% | 2516 |
| WDC@2004-01-02 | WDC | -0.205% | 23.8% | 2516 |
| SAVE@2011-05-26 | SAVE | 0.204% | -23.6% | 2411 |
| LNTH@2015-06-25 | LNTH | 0.201% | -23.3% | 1112 |
| IMAX@2004-01-02 | IMAX | 0.197% | -22.8% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.12857 | -46.5% | 5.9785% | -69.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.05491 | 68.6% | -3.7675% | 43.7% |  |
| 2020-05-07 | LYFT@2019-03-29 | LYFT | 0.08934 | 21.7% | 1.9360% | -22.4% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.03715 | 52.1% | -1.9359% | 22.4% |  |
| 2021-08-10 | AXSM@2015-11-19 | AXSM | -0.12661 | -13.1% | 1.6607% | -19.3% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | -0.04807 | -33.4% | 1.6047% | -18.6% |  |
| 2020-06-24 | UBER@2019-05-10 | UBER | -0.18280 | -7.8% | 1.4325% | -16.6% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.03147 | -44.4% | 1.3985% | -16.2% |  |
| 2013-10-08 | TWGP@2004-10-21 | TWGP | -0.02944 | -40.8% | 1.1999% | -13.9% |  |
| 2021-01-05 | APPY@2007-08-28 | RIOT | -0.10229 | 11.7% | -1.1979% | 13.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.16 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **13,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
