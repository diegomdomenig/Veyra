# r2_nw19_news_day_momentum__nmom

Variant b: z(NMOM) alone, within size half (the news-day half of the doubt test).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.32 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.02 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 642% / 17% / 516% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.05% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | -0.08 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.02 | -0.13 |
| residual Sharpe after momentum and reversal | -0.32 | -0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.13 |
| rank IC x 100 | 0.06 | -0.10 |
| IC t-stat | 0.60 | -0.86 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.42 |
| Sharpe, gross, best-net half-life | 0.04 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.22 |
| best-net half-life | 5 | 10 |
| style R² | 0.60 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.04 | **-0.32** | 0.52 | -0.00 | 0.51 |
| unsmoothed (h0) | -0.02 | -0.40 | 0.52 | -0.02 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.16 | 0.28 | -0.00 | -0.06 | 0.18 | 0.71 | -0.00 | 0.29 | 0.02 | -0.27 | -0.32 | -0.31 | -0.29 | 0.25 | 0.60 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.02 | -1.25% | 0.92% | 7.3% |
| 2 | -0.24 | 0.02 | -0.78% | 0.60% | 4.8% |
| 5 | -0.19 | 0.04 | -0.61% | 0.50% | 4.0% |
| 10 | -0.19 | 0.02 | -0.61% | 0.44% | 3.5% |
| 20 | -0.26 | -0.06 | -0.83% | 0.40% | 3.1% |
| 40 | -0.28 | -0.08 | -0.86% | 0.37% | 2.9% |
| 60 | -0.30 | -0.10 | -0.92% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.07 | 0.06 | 0.07 | 0.06 | 0.07 | 0.06 | 0.06 | 0.04 | 0.04 | 0.05 | 0.03 | 0.02 | 0.02 | 0.03 | 0.03 | 0.02 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.16 | -0.42 | -0.30 | -0.69 | -0.16 | -0.42 |
| 2013 | 0.04 | 0.75 | 0.42 | 0.65 | 0.13 | 0.75 | 0.42 |
| 2014 | 0.27 | 0.74 | 0.45 | 0.78 | 0.33 | 0.74 | 0.45 |
| 2015 | 0.49 | -0.40 | -0.61 | -0.42 | -0.74 | -0.40 | -0.61 |
| 2016 | -0.87 | -2.41 | -2.69 | -2.71 | -3.13 | -2.41 | -2.69 |
| 2017 | 0.26 | 0.24 | -0.04 | 0.21 | -0.22 | 0.24 | -0.04 |
| 2018 | 0.00 | 0.22 | -0.03 | 0.16 | -0.22 | 0.22 | -0.03 |
| 2019 | -0.03 | -0.01 | -0.26 | -0.13 | -0.52 | -0.01 | -0.26 |
| 2020 | 0.47 | 1.03 | 0.87 | 1.03 | 0.80 | 1.03 | 0.87 |
| 2021 | 0.00 | -0.08 | -0.28 | -0.14 | -0.48 | -0.08 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.04

- Top 1% of name-days: 642% of the gross P&L (17% of the absolute contributions); top 10 names: 516%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.07% against 0.14%).
- Against the market: long side 0.18% a year (Sharpe 0.05), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 80%. Raw: long 7.96%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -337% | -0.46% | -0.40 | 0.15 |
| mid | 79% | 0.11% | 0.07 | 0.31 |
| high | 358% | 0.49% | 0.21 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.163% | -120.2% | 1821 |
| AXSM@2015-11-19 | AXSM | 0.111% | 81.8% | 695 |
| NVAX@2004-01-02 | NVAX | 0.108% | 79.8% | 985 |
| MNK@2013-07-01 | MNK | 0.104% | 76.8% | 1302 |
| MU@2004-01-02 | MU | 0.099% | 72.7% | 2517 |
| MRNA@2018-12-07 | MRNA | 0.096% | 70.9% | 525 |
| AMD@2004-01-02 | AMD | 0.093% | 68.5% | 1532 |
| TNDM@2013-11-14 | TNDM | 0.086% | 63.7% | 780 |
| NFLX@2004-01-02 | NFLX | 0.085% | 62.4% | 2517 |
| AMC@2013-12-18 | AMC | 0.082% | 60.1% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00296 | 295.4% | -0.8743% | -64.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00328 | 199.7% | 0.6544% | 48.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00437 | 145.0% | 0.6330% | 46.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00303 | 193.5% | -0.5863% | -43.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00521 | 87.3% | 0.4547% | 33.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00337 | 130.0% | -0.4383% | -32.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00442 | 98.0% | 0.4333% | 32.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00384 | 109.7% | -0.4215% | -31.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00201 | 170.8% | -0.3440% | -25.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00367 | 92.8% | -0.3401% | -25.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -764% of the gross P&L (17% of the absolute contributions); top 10 names: -953%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.12% against -0.08%).
- Against the market: long side 0.11% a year (Sharpe 0.03), short side -0.08% (Sharpe -0.03; positive = its names lagged the market); long share 377%. Raw: long 7.88%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 623% | -0.47% | -0.42 | 0.15 |
| mid | 49% | -0.04% | -0.03 | 0.31 |
| high | -572% | 0.43% | 0.18 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.158% | 208.5% | 1821 |
| NVAX@2004-01-02 | NVAX | 0.112% | -146.8% | 985 |
| AXSM@2015-11-19 | AXSM | 0.110% | -145.0% | 695 |
| MNK@2013-07-01 | MNK | 0.102% | -134.6% | 1302 |
| MU@2004-01-02 | MU | 0.099% | -130.8% | 2517 |
| AMD@2004-01-02 | AMD | 0.096% | -126.9% | 1532 |
| MRNA@2018-12-07 | MRNA | 0.095% | -124.8% | 525 |
| AMC@2013-12-18 | AMC | 0.092% | -120.9% | 1491 |
| TNDM@2013-11-14 | TNDM | 0.090% | -119.0% | 770 |
| NFLX@2004-01-02 | NFLX | 0.086% | -112.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00303 | 295.4% | -0.8958% | 118.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00325 | 199.7% | 0.6490% | -85.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00436 | 145.0% | 0.6326% | -83.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00300 | 193.5% | -0.5798% | 76.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00520 | 87.3% | 0.4542% | -59.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00445 | 98.0% | 0.4357% | -57.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00379 | 109.7% | -0.4162% | 54.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00298 | 130.0% | -0.3870% | 51.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00375 | 92.8% | -0.3480% | 45.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00203 | 170.8% | -0.3459% | 45.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.02 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **70,303**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
