# r2_ps6_rev_ex_jump__1530_top

__1530 within the more liquid half (63-session dollar volume).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.77 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 14% / 3% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 17.9% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 1.62% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.57 |
| residual Sharpe after momentum and reversal | 0.77 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.76 |
| rank IC x 100 | 0.30 | 0.37 |
| IC t-stat | 2.99 | 2.86 |
| P&L t-stat, gross, unsmoothed | 2.46 | 1.80 |
| Sharpe, gross, best-net half-life | 0.86 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.51 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **0.77** | -0.01 | 0.80 | 0.77 |
| unsmoothed (h0) | 0.86 | 0.37 | 0.02 | 0.72 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.03 | -0.10 | 0.08 | 0.23 | -0.23 | -0.61 | -0.08 | -0.24 | 0.14 | 0.23 | 0.18 | 0.16 | -0.04 | 0.51 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 0.86 | -5.01% | 7.63% | 60.6% |
| 2 | -0.28 | 1.05 | -0.94% | 4.25% | 33.7% |
| 5 | 0.05 | 1.00 | 0.16% | 3.02% | 24.0% |
| 10 | 0.14 | 0.86 | 0.47% | 2.25% | 17.9% |
| 20 | 0.06 | 0.59 | 0.21% | 1.65% | 13.1% |
| 40 | -0.07 | 0.32 | -0.26% | 1.20% | 9.5% |
| 60 | -0.16 | 0.16 | -0.62% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.17 | 0.17 | 0.14 | 0.14 | 0.13 | 0.03 | 0.05 | 0.02 | 0.05 | 0.07 | -0.01 | -0.01 | -0.04 | -0.06 | -0.05 | -0.04 | -0.07 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.47 | -1.03 | 1.41 | -3.43 | 1.79 | 0.64 |
| 2013 | 0.55 | 3.30 | 0.41 | 3.04 | -2.36 | 2.26 | 0.87 |
| 2014 | 0.42 | 0.29 | -1.73 | 0.41 | -3.57 | -0.61 | -1.57 |
| 2015 | 0.58 | 0.95 | -0.81 | 1.76 | -1.56 | 0.02 | -0.82 |
| 2016 | 0.04 | 0.31 | -1.51 | 0.30 | -2.67 | 1.13 | 0.09 |
| 2017 | 0.65 | 2.96 | 0.56 | 2.49 | -1.72 | 2.60 | 1.27 |
| 2018 | 0.07 | 0.85 | -1.14 | 0.59 | -2.97 | 0.55 | -0.49 |
| 2019 | -0.12 | 1.13 | -0.70 | -0.33 | -3.69 | 2.61 | 1.54 |
| 2020 | 0.50 | 1.50 | 0.88 | 1.63 | 0.54 | 0.57 | 0.23 |
| 2021 | 0.12 | 0.54 | -0.43 | -0.25 | -1.98 | 0.90 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 43% of the gross P&L (14% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.64% against 3.56%).
- Against the market: long side 1.68% a year (Sharpe 0.68), short side 1.88% (Sharpe 0.79; positive = its names lagged the market); long share 47%. Raw: long 9.56%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.11 | 0.00 |
| mid | 36% | 1.29% | 0.95 | 0.34 |
| high | 64% | 2.26% | 0.91 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.059% | -1.6% | 586 |
| UAUA@2006-02-02 | UAL | 0.057% | 1.6% | 2517 |
| WFR@2004-01-02 | SUNE | 0.055% | 1.5% | 669 |
| CLF@2004-01-02 | CLF | -0.048% | -1.3% | 2219 |
| TRIP@2011-12-21 | TRIP | 0.047% | 1.3% | 2265 |
| SCTY@2012-12-13 |  | -0.047% | -1.3% | 755 |
| I@2013-04-18 | I | 0.044% | 1.2% | 419 |
| NBL@2004-01-02 |  | 0.043% | 1.2% | 2224 |
| AMC@2013-12-18 | AMC | -0.043% | -1.2% | 1007 |
| MOH@2004-01-02 | MOH | 0.041% | 1.2% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00298 | 99.8% | -0.2976% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00096 | 295.4% | 0.2837% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00202 | 140.1% | 0.2826% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00288 | 95.2% | -0.2741% | -0.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00261 | 69.2% | -0.1809% | -0.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00185 | 97.6% | 0.1805% | 0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00195 | 85.8% | -0.1672% | -0.5% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | 0.00342 | -48.5% | -0.1658% | -0.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00248 | 65.5% | -0.1624% | -0.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00249 | 63.2% | 0.1572% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.95% against 2.87%).
- Against the market: long side 1.24% a year (Sharpe 0.51), short side 1.63% (Sharpe 0.68; positive = its names lagged the market); long share 43%. Raw: long 9.13%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 35% | 1.00% | 0.73 | 0.34 |
| high | 65% | 1.86% | 0.78 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.060% | -2.1% | 559 |
| MVIS@2004-01-02 | MVIS | -0.058% | -2.0% | 220 |
| WFR@2004-01-02 | SUNE | 0.057% | 2.0% | 669 |
| IMMU@2004-01-02 |  | -0.054% | -1.9% | 730 |
| UAUA@2006-02-02 | UAL | 0.053% | 1.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.051% | -1.8% | 518 |
| TRIP@2011-12-21 | TRIP | 0.050% | 1.8% | 2265 |
| SCTY@2012-12-13 |  | -0.047% | -1.6% | 748 |
| SBNY@2004-03-23 | SBNY | 0.047% | 1.6% | 2356 |
| SIG@2004-11-16 | SIG | 0.046% | 1.6% | 2376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00137 | 295.4% | 0.4061% | 1.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00336 | 99.8% | -0.3354% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00326 | 95.2% | -0.3105% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00155 | 140.1% | 0.2170% | 0.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00283 | 68.6% | -0.1943% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00195 | 98.0% | -0.1912% | -0.7% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00339 | 52.4% | -0.1776% | -0.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00355 | -49.7% | -0.1765% | -0.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00247 | 69.2% | -0.1709% | -0.6% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00329 | 50.9% | 0.1676% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.20 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **8,584**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
