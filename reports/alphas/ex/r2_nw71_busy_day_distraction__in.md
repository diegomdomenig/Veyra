# r2_nw71_busy_day_distraction__in

As main, B from the earnings names inside the stock's own sic2 (variant c).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.33 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.13 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 44% / -105% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.14 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.01 | 0.08 |
| residual Sharpe after momentum and reversal | 0.33 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.12 |
| rank IC x 100 | 0.04 | 0.02 |
| IC t-stat | 1.00 | 0.52 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.25 |
| Sharpe, gross, best-net half-life | -0.03 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.13 | **0.33** | 0.05 | -0.29 | 0.07 |
| unsmoothed (h0) | 0.01 | 0.25 | 0.04 | -0.41 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.04 | 0.11 | -0.05 | -0.03 | 0.32 | 0.03 | 0.09 | 0.15 | -0.10 | -0.09 | -0.03 | -0.03 | 0.08 | 0.14 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.01 | -6.15% | 5.93% | 47.1% |
| 2 | -0.75 | 0.13 | -3.04% | 3.31% | 26.3% |
| 5 | -0.68 | 0.06 | -2.22% | 2.16% | 17.1% |
| 10 | -0.69 | -0.06 | -1.86% | 1.44% | 11.4% |
| 20 | -0.60 | -0.08 | -1.37% | 0.93% | 7.4% |
| 40 | -0.45 | -0.03 | -0.95% | 0.64% | 5.1% |
| 60 | -0.43 | -0.03 | -0.86% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.03 | 0.00 | 0.01 | 0.03 | 0.04 | 0.03 | -0.01 | -0.04 | -0.02 | -0.02 | 0.01 | -0.00 | 0.01 | 0.02 | 0.06 | 0.04 | 0.12 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.67 | -1.79 | -0.60 | -1.97 | -0.49 | -0.99 |
| 2013 | 0.10 | -0.12 | -1.28 | 0.13 | -1.69 | 0.63 | 0.16 |
| 2014 | -0.27 | -1.01 | -2.28 | -0.65 | -2.42 | -0.87 | -1.34 |
| 2015 | 0.11 | -0.16 | -1.21 | -0.67 | -2.05 | 0.29 | -0.18 |
| 2016 | 0.04 | 0.41 | -0.49 | -0.23 | -1.46 | 0.28 | -0.17 |
| 2017 | -0.03 | 0.97 | 0.00 | 1.47 | 0.17 | 1.99 | 1.58 |
| 2018 | 0.06 | -0.80 | -1.63 | -1.38 | -2.63 | 0.82 | 0.43 |
| 2019 | 0.09 | 0.05 | -0.83 | -0.15 | -1.38 | -0.33 | -0.72 |
| 2020 | 0.32 | 1.28 | 0.69 | 0.97 | 0.15 | -1.51 | -1.80 |
| 2021 | -0.00 | 0.28 | -0.46 | 0.37 | -0.66 | -0.17 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.13

- Top 1% of name-days: 108% of the gross P&L (44% of the absolute contributions); top 10 names: -105%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.48% against 0.53%).
- Against the market: long side -1.20% a year (Sharpe -0.36), short side 1.72% (Sharpe 0.48; positive = its names lagged the market); long share -230%. Raw: long 6.68%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 277% | 1.46% | 0.63 | 0.24 |
| mid | 71% | 0.37% | 0.13 | 0.31 |
| high | -248% | -1.31% | -0.58 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.244% | 46.1% | 822 |
| TLRY@2018-07-19 | TLRY | -0.200% | -37.9% | 503 |
| PTIE@2004-01-02 | SAVA | -0.183% | -34.6% | 133 |
| FSLR@2006-11-17 | FSLR | -0.160% | -30.4% | 2403 |
| MNK@2013-07-01 | MNK | 0.158% | 29.9% | 1257 |
| AGIO@2013-07-24 | AGIO | -0.150% | -28.4% | 1859 |
| TSRO@2012-06-28 |  | -0.140% | -26.4% | 1284 |
| ITCI@2014-01-31 | ITCI | -0.135% | -25.6% | 1584 |
| NKTR@2004-01-02 | NKTR | 0.128% | 24.2% | 2517 |
| SLDB@2018-01-26 | SLDB | -0.118% | -22.4% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01359 | 121.7% | 1.6533% | 31.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01461 | 87.0% | -1.2709% | -24.1% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02485 | 45.5% | 1.1319% | 21.5% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02524 | -40.7% | 1.0263% | 19.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.02178 | -44.4% | 0.9681% | 18.4% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.03499 | 27.5% | 0.9632% | 18.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01596 | 57.0% | 0.9098% | 17.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01370 | -61.9% | 0.8490% | 16.1% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | 0.02367 | 35.4% | 0.8381% | 15.9% |  |
| 2016-04-04 | VA@2014-11-14 | VA | 0.01939 | 41.7% | 0.8080% | 15.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -1612% of the gross P&L (17% of the absolute contributions); top 10 names: -938%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.17% against 0.03%).
- Against the market: long side -1.67% a year (Sharpe -0.42), short side 1.71% (Sharpe 0.40; positive = its names lagged the market); long share -4660%. Raw: long 6.20%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3666% | 1.24% | 0.44 | 0.23 |
| mid | 2657% | 0.90% | 0.26 | 0.30 |
| high | -6223% | -2.11% | -0.76 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.368% | 1083.7% | 106 |
| PTIE@2004-01-02 | SAVA | -0.247% | -726.7% | 57 |
| MNK@2013-07-01 | MNK | 0.243% | 714.8% | 441 |
| AVII@2004-01-02 | SRPT | -0.240% | -706.9% | 649 |
| VVUS@2004-01-02 | VVUS | -0.229% | -674.7% | 233 |
| TLRY@2018-07-19 | TLRY | -0.214% | -630.1% | 50 |
| RDUS@2014-06-06 | RDUS | 0.185% | 544.7% | 267 |
| SLDB@2018-01-26 | SLDB | -0.183% | -540.4% | 20 |
| RVNC@2014-02-06 | RVNC | -0.180% | -529.7% | 231 |
| NKTR@2004-01-02 | NKTR | 0.179% | 527.1% | 406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02912 | 77.5% | -2.2579% | -666.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01687 | 121.7% | 2.0523% | 605.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03160 | 57.0% | 1.8010% | 531.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02606 | -61.9% | 1.6143% | 476.4% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02417 | 57.0% | -1.3769% | -406.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01458 | 87.0% | -1.2687% | -374.4% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.02131 | 55.9% | -1.1908% | -351.4% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02556 | 45.5% | 1.1641% | 343.6% |  |
| 2017-05-24 | PBYI@2012-10-19 | PBYI | 0.03841 | 29.7% | 1.1395% | 336.3% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.04037 | 27.5% | 1.1112% | 328.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.03 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **80,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
