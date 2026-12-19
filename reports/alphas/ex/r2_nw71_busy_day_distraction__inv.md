# r2_nw71_busy_day_distraction__inv

Contrast: the inverted weight z[k] (1 - B[k]).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.39 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.18 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 44% / 28% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.12 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.12 |
| residual Sharpe after momentum and reversal | 0.39 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.14 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 1.33 | 1.14 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.36 |
| Sharpe, gross, best-net half-life | 0.11 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.16 | **0.39** | 0.04 | -0.31 | 0.09 |
| unsmoothed (h0) | 0.10 | 0.35 | 0.02 | -0.42 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.20 | -0.01 | 0.08 | -0.03 | -0.03 | 0.36 | 0.03 | 0.15 | 0.15 | -0.17 | -0.15 | -0.09 | -0.07 | 0.12 | 0.18 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.10 | -5.71% | 5.99% | 47.5% |
| 2 | -0.73 | 0.16 | -2.96% | 3.35% | 26.6% |
| 5 | -0.72 | 0.04 | -2.31% | 2.18% | 17.3% |
| 10 | -0.70 | -0.06 | -1.87% | 1.45% | 11.5% |
| 20 | -0.56 | -0.04 | -1.29% | 0.95% | 7.5% |
| 40 | -0.34 | 0.09 | -0.73% | 0.66% | 5.3% |
| 60 | -0.29 | 0.11 | -0.60% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.02 | -0.01 | 0.05 | 0.09 | 0.06 | 0.02 | -0.01 | -0.03 | -0.00 | -0.00 | 0.03 | -0.03 | -0.05 | 0.01 | 0.05 | 0.05 | 0.13 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -0.40 | -1.60 | -0.52 | -1.95 | 0.86 | 0.39 |
| 2013 | -0.08 | -0.01 | -1.20 | 0.35 | -1.36 | 0.27 | -0.21 |
| 2014 | -0.12 | -1.14 | -2.39 | -1.17 | -2.95 | -0.22 | -0.62 |
| 2015 | 0.26 | 0.10 | -0.97 | -0.84 | -2.38 | 0.21 | -0.25 |
| 2016 | -0.02 | -0.88 | -1.78 | -1.17 | -2.42 | -1.96 | -2.40 |
| 2017 | -0.11 | 0.85 | -0.15 | 1.21 | -0.03 | 2.10 | 1.68 |
| 2018 | 0.06 | -0.35 | -1.22 | -0.40 | -1.67 | 0.87 | 0.46 |
| 2019 | 0.10 | 0.32 | -0.52 | 0.09 | -1.13 | -0.05 | -0.45 |
| 2020 | 0.24 | 1.33 | 0.74 | 1.36 | 0.53 | -0.48 | -0.77 |
| 2021 | 0.10 | 0.62 | -0.15 | 0.77 | -0.25 | -0.01 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.16

- Top 1% of name-days: 67% of the gross P&L (44% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.68% against 0.64%).
- Against the market: long side -1.13% a year (Sharpe -0.34), short side 1.77% (Sharpe 0.51; positive = its names lagged the market); long share -178%. Raw: long 6.74%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | 0.79% | 0.35 | 0.24 |
| mid | 54% | 0.35% | 0.13 | 0.31 |
| high | -77% | -0.49% | -0.22 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.320% | 49.9% | 822 |
| TSLA@2010-06-29 | TSLA | 0.189% | 29.5% | 2517 |
| CODX@2017-07-12 | CODX | -0.170% | -26.5% | 438 |
| OMER@2009-10-08 | OMER | -0.169% | -26.3% | 1742 |
| MNK@2013-07-01 | MNK | 0.161% | 25.1% | 1257 |
| HAQ.U@2005-07-29 | ALT | -0.141% | -22.1% | 255 |
| ADXS@2013-10-17 | ADXS | -0.130% | -20.3% | 653 |
| PTCT@2013-06-20 | PTCT | 0.119% | 18.5% | 1819 |
| AGIO@2013-07-24 | AGIO | -0.117% | -18.2% | 1859 |
| ZYNE@2015-08-05 | ZYNE | 0.116% | 18.1% | 495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01428 | 87.0% | -1.2423% | -19.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01961 | 57.0% | 1.1175% | 17.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00894 | 121.7% | 1.0873% | 17.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01636 | -61.9% | 1.0135% | 15.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00859 | 103.9% | 0.8920% | 13.9% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.01871 | 45.5% | 0.8520% | 13.3% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.02066 | -39.7% | -0.8195% | -12.8% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.02164 | 37.5% | -0.8126% | -12.7% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | -0.01762 | 45.1% | -0.7940% | -12.4% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.02877 | 27.5% | 0.7920% | 12.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -150% of the gross P&L (17% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.73% against 0.53%).
- Against the market: long side -1.39% a year (Sharpe -0.35), short side 1.91% (Sharpe 0.46; positive = its names lagged the market); long share -264%. Raw: long 6.49%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 177% | 0.93% | 0.33 | 0.24 |
| mid | 74% | 0.39% | 0.12 | 0.31 |
| high | -151% | -0.80% | -0.29 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.483% | 91.8% | 106 |
| TSLA@2010-06-29 | TSLA | 0.320% | 60.8% | 1417 |
| MNK@2013-07-01 | MNK | 0.254% | 48.3% | 441 |
| AVII@2004-01-02 | SRPT | -0.205% | -39.0% | 649 |
| BIIB@2004-01-02 | BIIB | -0.190% | -36.2% | 765 |
| VVUS@2004-01-02 | VVUS | -0.173% | -32.9% | 233 |
| OMER@2009-10-08 | OMER | -0.171% | -32.5% | 380 |
| LJPC@2004-01-02 | LJPC | -0.166% | -31.5% | 89 |
| CCXI@2012-02-08 | CCXI | 0.165% | 31.3% | 63 |
| TKMR@2010-11-15 | TKMR | -0.164% | -31.1% | 75 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03825 | 57.0% | 2.1803% | 41.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03165 | -61.9% | 1.9608% | 37.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02072 | 77.5% | -1.6065% | -30.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01591 | 87.0% | -1.3843% | -26.3% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.02782 | 45.9% | -1.2773% | -24.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01712 | 73.9% | -1.2641% | -24.0% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.03305 | 37.5% | -1.2408% | -23.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00993 | 121.7% | 1.2075% | 23.0% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.02724 | 44.0% | -1.1981% | -22.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01358 | 83.4% | 1.1328% | 21.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.06 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **81,195**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
