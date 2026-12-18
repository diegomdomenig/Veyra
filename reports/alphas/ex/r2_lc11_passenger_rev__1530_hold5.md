# r2_lc11_passenger_rev__1530_hold5

[1530] held 5 sessions with weights 1, .6, .4, .3, .2.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.04 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.04 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -155% / 38% / -147% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0071 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 8.2% |
| cost-model cost a year | 2.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.55% / 0.80% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.18 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.05 | -0.10 |
| residual Sharpe after momentum and reversal | -0.04 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.11 |
| rank IC x 100 | 0.14 | 0.01 |
| IC t-stat | 0.72 | 0.05 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.31 |
| Sharpe, gross, best-net half-life | 0.10 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.29 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.11 | **-0.04** | -0.00 | 0.15 | 0.04 |
| unsmoothed (h0) | -0.05 | -0.15 | 0.04 | 0.18 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | 0.01 | 0.01 | -0.05 | 0.04 | -0.06 | -0.15 | 0.01 | -0.06 | 0.01 | 0.06 | 0.08 | 0.08 | -0.00 | 0.04 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | -0.05 | -7.65% | 7.13% | 56.6% |
| 2 | -0.92 | 0.04 | -4.08% | 4.03% | 32.0% |
| 5 | -0.72 | 0.07 | -2.55% | 2.54% | 20.1% |
| 10 | -0.52 | 0.11 | -1.57% | 1.64% | 13.0% |
| 20 | -0.40 | 0.10 | -1.03% | 1.04% | 8.2% |
| 40 | -0.41 | 0.01 | -0.93% | 0.70% | 5.5% |
| 60 | -0.46 | -0.08 | -1.01% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.07 | -0.27 | -0.04 | -0.11 | 0.08 | 0.19 | 0.23 | 0.07 | 0.16 | -0.06 | -0.07 | 0.07 | 0.13 | 0.19 | 0.14 | 0.03 | 0.08 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 1.26 | 0.39 | 0.12 | -1.71 | 0.96 | 0.28 |
| 2013 | 0.26 | 0.79 | -0.01 | 0.23 | -1.41 | 0.74 | 0.14 |
| 2014 | 0.47 | 0.57 | -0.42 | -0.77 | -2.92 | 0.64 | -0.12 |
| 2015 | -0.04 | -0.89 | -1.55 | -0.61 | -2.13 | -0.88 | -1.41 |
| 2016 | 0.12 | 1.43 | 0.57 | -0.69 | -2.43 | 1.51 | 0.86 |
| 2017 | 0.50 | 1.30 | 0.45 | 0.55 | -0.97 | 1.59 | 0.93 |
| 2018 | -0.25 | 0.40 | -0.36 | 1.21 | -0.29 | 0.67 | 0.06 |
| 2019 | 1.02 | -1.27 | -1.98 | -0.98 | -2.43 | -1.01 | -1.59 |
| 2020 | 0.15 | -0.28 | -0.68 | -0.67 | -1.63 | -0.17 | -0.53 |
| 2021 | -0.58 | -0.48 | -0.87 | 0.60 | -0.17 | -1.03 | -1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.11

- Top 1% of name-days: -155% of the gross P&L (38% of the absolute contributions); top 10 names: -147%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.11% against 0.32%).
- Against the market: long side -0.85% a year (Sharpe -0.37), short side 1.15% (Sharpe 0.43; positive = its names lagged the market); long share -286%. Raw: long 7.01%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.12% | -0.09 | 0.18 |
| mid | 151% | 0.48% | 0.29 | 0.24 |
| high | -14% | -0.04% | -0.02 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.388% | -123.0% | 143 |
| AXSM@2015-11-19 | AXSM | 0.197% | 62.3% | 695 |
| FDX@2004-01-02 | FDX | -0.137% | -43.3% | 2517 |
| KMRT@2004-01-02 | SHLD | -0.118% | -37.4% | 1490 |
| IPOA@2017-09-29 | SPCE | -0.115% | -36.4% | 545 |
| VRX@2004-01-02 | BHC | -0.114% | -36.1% | 2517 |
| GEB@2004-01-02 | INO | -0.112% | -35.3% | 1305 |
| WORK@2019-06-20 |  | 0.108% | 34.1% | 273 |
| RAD@2004-01-02 | RAD | 0.107% | 33.9% | 1488 |
| GM@2010-11-18 | GM | 0.107% | 33.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.03560 | -46.5% | 1.6555% | 52.5% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.04860 | 21.1% | -1.0255% | -32.5% |  |
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.03697 | 23.1% | 0.8557% | 27.1% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.02765 | 30.3% | 0.8386% | 26.6% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.06510 | 11.9% | -0.7726% | -24.5% |  |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | -0.01415 | 50.2% | -0.7096% | -22.5% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00944 | 72.7% | -0.6863% | -21.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00814 | 83.0% | 0.6752% | 21.4% |  |
| 2020-11-10 | TLRY@2018-07-19 | TLRY | 0.03786 | -17.5% | -0.6635% | -21.0% |  |
| 2020-05-29 | CGC@2018-05-24 | CGC | -0.03272 | -20.0% | 0.6552% | 20.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 284% of the gross P&L (54% of the absolute contributions); top 10 names: 244%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.80% against -0.27%).
- Against the market: long side -1.82% a year (Sharpe -0.44), short side 1.57% (Sharpe 0.31; positive = its names lagged the market); long share 731%. Raw: long 6.03%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -238% | 0.64% | 0.18 | 0.21 |
| mid | -286% | 0.76% | 0.25 | 0.25 |
| high | 623% | -1.67% | -0.39 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.640% | -239.5% | 694 |
| WYNN@2004-01-02 | WYNN | -0.328% | 122.8% | 2516 |
| ESPR@2013-06-26 | ESPR | 0.291% | -108.8% | 1761 |
| GOOGL@2014-04-03 | GOOGL | -0.277% | 103.5% | 1533 |
| GPRO@2014-06-26 | GPRO | -0.259% | 97.0% | 1244 |
| BEAM@2020-02-06 | BEAM | -0.247% | 92.5% | 232 |
| KMRT@2004-01-02 | SHLD | -0.243% | 91.0% | 1490 |
| VRX@2004-01-02 | BHC | -0.240% | 89.8% | 2516 |
| TWGP@2004-10-21 | TWGP | 0.226% | -84.5% | 462 |
| NVDA@2004-01-02 | NVDA | -0.215% | 80.3% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.14641 | -46.5% | 6.8082% | -255.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.04264 | 74.1% | 3.1616% | -118.5% |  |
| 2020-06-22 | LNTH@2015-06-25 | LNTH | -0.32129 | -5.7% | 1.8415% | -69.0% |  |
| 2021-04-21 | CRON@2018-02-27 | CRON | 0.37255 | 4.8% | 1.7879% | -67.0% |  |
| 2021-07-22 | OSUR@2004-01-02 | OSUR | -0.25018 | 6.9% | -1.7361% | 65.0% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.03581 | -48.0% | -1.7192% | 64.4% |  |
| 2019-05-09 | RYAM@2014-06-30 | RYAM | 0.05019 | -33.7% | -1.6909% | 63.4% |  |
| 2021-04-21 | BEAM@2020-02-06 | BEAM | -0.37542 | 4.4% | -1.6642% | 62.4% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.04088 | -35.8% | 1.4643% | -54.9% |  |
| 2013-10-08 | TWGP@2004-10-21 | TWGP | -0.03361 | -40.8% | 1.3699% | -51.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.13 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **13,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
