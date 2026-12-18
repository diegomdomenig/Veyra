# r2_nw2_news_day_continuation__h10

As main, H = 10 (variant e).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.44 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 44% / 20% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.22% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.20 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.20 |
| residual Sharpe after momentum and reversal | 0.44 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.22 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.42 | 0.87 |
| P&L t-stat, gross, unsmoothed | 0.51 | 0.62 |
| Sharpe, gross, best-net half-life | 0.12 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.20 | **0.44** | 0.05 | -0.33 | 0.10 |
| unsmoothed (h0) | 0.16 | 0.43 | 0.04 | -0.44 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.20 | -0.02 | 0.09 | -0.05 | -0.04 | 0.37 | 0.05 | 0.13 | 0.16 | -0.16 | -0.14 | -0.07 | -0.06 | 0.11 | 0.18 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.16 | -5.32% | 5.87% | 46.6% |
| 2 | -0.70 | 0.20 | -2.77% | 3.30% | 26.2% |
| 5 | -0.67 | 0.09 | -2.13% | 2.16% | 17.1% |
| 10 | -0.67 | -0.02 | -1.76% | 1.44% | 11.5% |
| 20 | -0.54 | -0.01 | -1.23% | 0.95% | 7.5% |
| 40 | -0.33 | 0.11 | -0.69% | 0.66% | 5.3% |
| 60 | -0.28 | 0.12 | -0.58% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.01 | 0.06 | 0.05 | 0.06 | 0.03 | 0.03 | -0.02 | 0.01 | -0.03 | 0.03 | -0.03 | -0.00 | 0.02 | 0.02 | 0.02 | 0.11 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -0.39 | -1.60 | -0.45 | -1.90 | 0.49 | 0.01 |
| 2013 | -0.01 | -0.31 | -1.55 | -0.12 | -1.95 | 0.39 | -0.11 |
| 2014 | -0.30 | -1.20 | -2.50 | -0.84 | -2.68 | -0.85 | -1.28 |
| 2015 | 0.19 | 0.06 | -1.01 | -0.48 | -1.90 | -0.06 | -0.52 |
| 2016 | -0.07 | 0.01 | -0.89 | -0.32 | -1.55 | -0.64 | -1.09 |
| 2017 | -0.02 | 0.95 | 0.01 | 1.65 | 0.37 | 2.16 | 1.73 |
| 2018 | 0.01 | -0.57 | -1.42 | -1.05 | -2.32 | 1.02 | 0.61 |
| 2019 | 0.05 | 0.31 | -0.51 | 0.28 | -0.90 | -0.06 | -0.45 |
| 2020 | 0.19 | 1.18 | 0.59 | 1.04 | 0.22 | -0.76 | -1.07 |
| 2021 | 0.16 | 0.70 | -0.10 | 0.77 | -0.29 | 0.12 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.20

- Top 1% of name-days: 92% of the gross P&L (44% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.76% against 0.78%).
- Against the market: long side -1.10% a year (Sharpe -0.34), short side 1.89% (Sharpe 0.54; positive = its names lagged the market); long share -141%. Raw: long 6.77%, short -5.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 156% | 1.22% | 0.55 | 0.24 |
| mid | 65% | 0.51% | 0.19 | 0.32 |
| high | -121% | -0.95% | -0.44 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.315% | 40.3% | 822 |
| PTIE@2004-01-02 | SAVA | -0.156% | -19.9% | 133 |
| MNK@2013-07-01 | MNK | 0.148% | 18.9% | 1257 |
| TLRY@2018-07-19 | TLRY | -0.134% | -17.1% | 503 |
| HAQ.U@2005-07-29 | ALT | -0.130% | -16.6% | 255 |
| FSLR@2006-11-17 | FSLR | -0.130% | -16.6% | 2402 |
| AER@2006-11-21 | AER | 0.127% | 16.2% | 1992 |
| AGIO@2013-07-24 | AGIO | -0.123% | -15.8% | 1859 |
| TSLA@2010-06-29 | TSLA | 0.121% | 15.4% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.115% | 14.8% | 2309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02101 | 57.0% | 1.1972% | 15.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01297 | 87.0% | -1.1285% | -14.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00860 | 121.7% | 1.0465% | 13.4% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02110 | 45.5% | 0.9608% | 12.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01847 | 51.7% | -0.9551% | -12.2% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.03368 | 27.5% | 0.9271% | 11.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00866 | 103.9% | 0.8997% | 11.5% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.02220 | -39.7% | -0.8805% | -11.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01414 | -61.9% | 0.8758% | 11.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00945 | 83.9% | -0.7926% | -10.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 1% of the gross P&L (16% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.92% against 0.80%).
- Against the market: long side -1.24% a year (Sharpe -0.32), short side 2.05% (Sharpe 0.50; positive = its names lagged the market); long share -154%. Raw: long 6.63%, short -5.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 160% | 1.29% | 0.46 | 0.24 |
| mid | 112% | 0.90% | 0.26 | 0.31 |
| high | -173% | -1.39% | -0.52 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.486% | 60.6% | 106 |
| AVII@2004-01-02 | SRPT | -0.224% | -28.0% | 649 |
| MNK@2013-07-01 | MNK | 0.220% | 27.5% | 441 |
| PTIE@2004-01-02 | SAVA | -0.211% | -26.2% | 57 |
| TSLA@2010-06-29 | TSLA | 0.187% | 23.4% | 1417 |
| LJPC@2004-01-02 | LJPC | -0.173% | -21.5% | 89 |
| VVUS@2004-01-02 | VVUS | -0.165% | -20.6% | 233 |
| SLDB@2018-01-26 | SLDB | -0.163% | -20.3% | 20 |
| RVNC@2014-02-06 | RVNC | -0.160% | -20.0% | 231 |
| NKTR@2004-01-02 | NKTR | 0.159% | 19.8% | 406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04267 | 57.0% | 2.4320% | 30.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02235 | 77.5% | -1.7332% | -21.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02776 | -61.9% | 1.7195% | 21.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02286 | 57.0% | -1.3024% | -16.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01014 | 121.7% | 1.2332% | 15.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01578 | 73.9% | -1.1655% | -14.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01328 | 87.0% | -1.1557% | -14.4% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.02236 | -50.7% | -1.1340% | -14.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01337 | 83.4% | 1.1149% | 13.9% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.03974 | 27.5% | 1.0938% | 13.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.00 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **23,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
