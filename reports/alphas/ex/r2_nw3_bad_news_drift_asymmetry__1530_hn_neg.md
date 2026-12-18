# r2_nw3_bad_news_drift_asymmetry__1530_hn_neg

[1530] within hard-news names: min(z, 0) on every hard-news name (any move), gated: the bad-news movers against the other hard-news names.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 18% / 12% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.19 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 53% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.66 |
| residual Sharpe after momentum and reversal | 0.93 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.65 |
| rank IC x 100 | -0.06 | -0.04 |
| IC t-stat | -1.19 | -0.76 |
| P&L t-stat, gross, unsmoothed | 1.90 | 2.05 |
| Sharpe, gross, best-net half-life | 0.41 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.93** | 0.01 | -0.35 | 0.12 |
| unsmoothed (h0) | 0.60 | 0.93 | 0.01 | -0.35 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.17 | 0.04 | 0.06 | -0.04 | -0.02 | 0.39 | 0.12 | 0.16 | 0.06 | -0.15 | -0.15 | -0.12 | -0.11 | 0.11 | 0.19 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.60 | -2.93% | 4.92% | 39.0% |
| 2 | -0.57 | 0.49 | -1.71% | 2.95% | 23.4% |
| 5 | -0.62 | 0.29 | -1.57% | 2.06% | 16.3% |
| 10 | -0.57 | 0.19 | -1.25% | 1.41% | 11.2% |
| 20 | -0.37 | 0.24 | -0.71% | 0.93% | 7.4% |
| 40 | -0.09 | 0.40 | -0.17% | 0.65% | 5.2% |
| 60 | -0.02 | 0.41 | -0.04% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 | -0.11 | -0.05 | -0.07 | -0.06 | -0.04 | 0.02 | 0.01 | 0.05 | -0.00 | 0.03 | 0.05 | 0.07 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.12 | -1.31 | 0.12 | -1.31 | 0.59 | -0.00 |
| 2013 | 0.05 | 2.78 | 0.86 | 2.78 | 0.86 | 1.07 | 0.53 |
| 2014 | -0.16 | 0.13 | -1.77 | 0.13 | -1.77 | 0.70 | 0.34 |
| 2015 | -0.07 | 0.59 | -1.10 | 0.59 | -1.10 | 0.30 | -0.12 |
| 2016 | -0.31 | -0.34 | -1.73 | -0.34 | -1.73 | -1.21 | -1.68 |
| 2017 | -0.20 | 0.44 | -1.16 | 0.44 | -1.16 | 1.72 | 1.23 |
| 2018 | 0.09 | -0.04 | -1.61 | -0.04 | -1.61 | 0.71 | 0.27 |
| 2019 | 0.13 | 0.41 | -1.03 | 0.41 | -1.03 | 0.18 | -0.33 |
| 2020 | 0.09 | 1.41 | 0.55 | 1.41 | 0.55 | 0.57 | 0.21 |
| 2021 | -0.22 | 0.60 | -0.76 | 0.60 | -0.76 | -0.15 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 17% of the gross P&L (18% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 2.04% against 2.24%).
- Against the market: long side -0.95% a year (Sharpe -0.41), short side 3.20% (Sharpe 0.84; positive = its names lagged the market); long share -42%. Raw: long 6.89%, short -4.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.39% | 0.72 | 0.22 |
| mid | 34% | 0.75% | 0.32 | 0.30 |
| high | 4% | 0.09% | 0.04 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AER@2006-11-21 | AER | 0.147% | 6.6% | 375 |
| BA@2004-01-02 | BA | 0.142% | 6.4% | 2326 |
| TLRY@2018-07-19 | TLRY | -0.142% | -6.3% | 82 |
| CCXI@2012-02-08 | CCXI | 0.135% | 6.0% | 82 |
| ACAD@2004-05-27 | ACAD | -0.120% | -5.4% | 590 |
| IMMU@2004-01-02 |  | -0.118% | -5.3% | 287 |
| EBS@2006-11-15 | EBS | 0.114% | 5.1% | 829 |
| MNK@2013-07-01 | MNK | 0.112% | 5.0% | 759 |
| AVII@2004-01-02 | SRPT | -0.112% | -5.0% | 1111 |
| RETA@2016-05-26 | RETA | 0.112% | 5.0% | 141 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.01834 | -62.8% | 1.1523% | 5.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01853 | -61.9% | 1.1480% | 5.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01057 | 99.8% | -1.0544% | -4.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01334 | 77.5% | -1.0340% | -4.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01179 | 87.0% | -1.0261% | -4.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01608 | 57.0% | -0.9164% | -4.1% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01768 | 51.7% | -0.9142% | -4.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00312 | 281.1% | 0.8772% | 3.9% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01913 | -44.4% | 0.8501% | 3.8% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.01380 | 55.9% | -0.7712% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.05 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **35,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
