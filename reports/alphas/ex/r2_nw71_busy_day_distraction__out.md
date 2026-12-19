# r2_nw71_busy_day_distraction__out

As main, B from the earnings names outside the stock's own sic2 (variant c).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 21% / 56% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.12 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.00 | 0.07 |
| residual Sharpe after momentum and reversal | 0.07 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.09 |
| rank IC x 100 | -0.01 | 0.02 |
| IC t-stat | -0.18 | 0.31 |
| P&L t-stat, gross, unsmoothed | 0.00 | 0.23 |
| Sharpe, gross, best-net half-life | 0.13 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.07** | 0.15 | -0.04 | 0.12 |
| unsmoothed (h0) | 0.00 | 0.24 | 0.03 | -0.42 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | -0.03 | 0.11 | -0.05 | -0.04 | 0.32 | 0.05 | 0.09 | 0.16 | -0.10 | -0.11 | -0.05 | -0.05 | 0.09 | 0.15 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.00 | -6.18% | 5.93% | 47.1% |
| 2 | -0.79 | 0.10 | -3.17% | 3.32% | 26.3% |
| 5 | -0.70 | 0.04 | -2.29% | 2.16% | 17.1% |
| 10 | -0.66 | -0.03 | -1.77% | 1.44% | 11.4% |
| 20 | -0.51 | 0.01 | -1.16% | 0.93% | 7.4% |
| 40 | -0.31 | 0.13 | -0.63% | 0.64% | 5.1% |
| 60 | -0.27 | 0.13 | -0.53% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.03 | 0.01 | 0.06 | 0.03 | 0.05 | 0.02 | 0.02 | -0.03 | 0.02 | 0.01 | 0.04 | 0.01 | 0.03 | 0.03 | 0.02 | 0.03 | 0.11 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.31 | -0.81 | 0.15 | -1.33 | -0.31 | -0.81 |
| 2013 | 0.03 | 1.26 | 0.78 | 0.44 | -1.39 | 1.26 | 0.78 |
| 2014 | -0.29 | -0.95 | -1.42 | -1.11 | -2.89 | -0.95 | -1.42 |
| 2015 | 0.18 | 0.33 | -0.13 | -0.66 | -2.05 | 0.33 | -0.13 |
| 2016 | -0.16 | 0.65 | 0.19 | -0.11 | -1.31 | 0.65 | 0.19 |
| 2017 | -0.04 | 1.08 | 0.67 | 1.02 | -0.24 | 1.08 | 0.67 |
| 2018 | -0.12 | 1.06 | 0.65 | -1.78 | -3.08 | 1.06 | 0.65 |
| 2019 | -0.05 | 0.49 | 0.09 | 0.10 | -0.99 | 0.49 | 0.09 |
| 2020 | 0.17 | -1.15 | -1.46 | 0.42 | -0.43 | -1.15 | -1.46 |
| 2021 | 0.09 | -0.22 | -0.56 | 0.87 | -0.18 | -0.22 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -117% of the gross P&L (21% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.15% against 0.27%).
- Against the market: long side 0.13% a year (Sharpe 0.07), short side 0.14% (Sharpe 0.08; positive = its names lagged the market); long share 49%. Raw: long 7.99%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 233% | 0.62% | 0.56 | 0.27 |
| mid | 4% | 0.01% | 0.01 | 0.32 |
| high | -137% | -0.36% | -0.32 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.124% | -46.9% | 1847 |
| FCEL@2004-01-02 | FCEL | -0.104% | -39.3% | 271 |
| IMMU@2004-01-02 |  | 0.098% | 36.8% | 909 |
| VRX@2004-01-02 | BHC | 0.098% | 36.8% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.095% | 35.9% | 421 |
| MNK@2013-07-01 | MNK | 0.081% | 30.6% | 1257 |
| ARWR@2004-09-03 | ARWR | -0.081% | -30.6% | 1397 |
| DVAX@2004-02-19 | DVAX | 0.078% | 29.4% | 1008 |
| PRTA@2012-12-21 | PRTA | 0.075% | 28.3% | 1893 |
| TLRY@2018-07-19 | TLRY | -0.065% | -24.5% | 582 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00269 | 295.4% | -0.7935% | -29.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00901 | 64.4% | 0.5803% | 21.9% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.04870 | 11.2% | 0.5444% | 20.5% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.02316 | -16.8% | 0.3883% | 14.7% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00567 | -68.0% | 0.3853% | 14.5% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00679 | 51.7% | -0.3511% | -13.3% |  |
| 2017-08-09 | DVAX@2004-02-19 | DVAX | 0.04277 | -7.8% | -0.3325% | -12.6% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01240 | 26.4% | 0.3275% | 12.4% |  |
| 2020-04-06 | MX@2011-03-11 | MX | 0.04818 | 6.8% | 0.3262% | 12.3% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00435 | 72.9% | 0.3170% | 12.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: -32417% of the gross P&L (16% of the absolute contributions); top 10 names: 19195%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.05% against 0.00%).
- Against the market: long side -1.33% a year (Sharpe -0.33), short side 1.34% (Sharpe 0.32; positive = its names lagged the market); long share -20318%. Raw: long 6.54%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26590% | 0.88% | 0.32 | 0.24 |
| mid | 17733% | 0.59% | 0.16 | 0.30 |
| high | -44223% | -1.47% | -0.51 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.559% | 16794.3% | 106 |
| AVII@2004-01-02 | SRPT | -0.251% | -7531.9% | 649 |
| PTIE@2004-01-02 | SAVA | -0.231% | -6955.0% | 57 |
| MNK@2013-07-01 | MNK | 0.205% | 6176.1% | 441 |
| VVUS@2004-01-02 | VVUS | -0.201% | -6046.3% | 233 |
| CLVS@2011-11-16 | CLVS | 0.194% | 5842.7% | 406 |
| RVNC@2014-02-06 | RVNC | -0.193% | -5806.3% | 231 |
| NKTR@2004-01-02 | NKTR | 0.187% | 5633.3% | 406 |
| CCXI@2012-02-08 | CCXI | 0.185% | 5568.6% | 63 |
| RDUS@2014-06-06 | RDUS | 0.184% | 5519.7% | 267 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05381 | 57.0% | 3.0669% | 9230.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02695 | 77.5% | -2.0898% | -6289.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02838 | -61.9% | 1.7584% | 5292.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02972 | 51.7% | -1.5367% | -4625.1% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02521 | 57.0% | -1.4367% | -4323.8% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.02515 | -50.7% | -1.2755% | -3838.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01037 | 121.7% | 1.2617% | 3797.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01397 | 83.4% | 1.1651% | 3506.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.02240 | -51.9% | -1.1617% | -3496.3% |  |
| 2013-10-11 | ARIA@2004-01-02 | ARIA | -0.05113 | -21.3% | 1.0868% | 3271.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.03 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **80,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
