# r2_nw3_bad_news_drift_asymmetry__1530_hn_asym

[1530] within hard-news names: every name with a non-LIST CORP article known by 15:30 of t (not earnings), any move, scores asym(z1530) (z if negative, -0.5 z if positive), gated (long the quiet hard-news names, short the movers).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 17% / -12% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.76% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.60 |
| residual Sharpe after momentum and reversal | 0.76 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.63 |
| rank IC x 100 | 0.02 | 0.06 |
| IC t-stat | 0.39 | 1.09 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.88 |
| Sharpe, gross, best-net half-life | 0.61 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.76** | -0.02 | -0.13 | 0.02 |
| unsmoothed (h0) | 0.63 | 0.76 | -0.02 | -0.13 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.04 | 0.16 | -0.02 | -0.01 | 0.09 | 0.22 | 0.08 | 0.06 | -0.13 | -0.08 | -0.07 | -0.14 | -0.07 | 0.07 | 0.10 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.63 | -3.00% | 4.93% | 39.2% |
| 2 | -0.57 | 0.55 | -1.61% | 2.94% | 23.3% |
| 5 | -0.49 | 0.47 | -1.17% | 2.05% | 16.3% |
| 10 | -0.35 | 0.43 | -0.74% | 1.41% | 11.2% |
| 20 | -0.13 | 0.48 | -0.26% | 0.94% | 7.5% |
| 40 | 0.10 | 0.58 | 0.19% | 0.66% | 5.3% |
| 60 | 0.19 | 0.61 | 0.38% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.03 | -0.02 | -0.01 | -0.02 | -0.03 | -0.04 | -0.01 | -0.03 | 0.01 | -0.02 | 0.01 | 0.02 | 0.03 | -0.01 | 0.01 | 0.03 | 0.04 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.39 | -1.20 | 0.39 | -1.20 | 0.33 | -0.33 |
| 2013 | 0.43 | 3.81 | 1.82 | 3.81 | 1.82 | 1.97 | 1.43 |
| 2014 | 0.31 | 1.35 | -0.26 | 1.35 | -0.26 | 1.24 | 0.97 |
| 2015 | 0.08 | 1.11 | -0.70 | 1.11 | -0.70 | 0.20 | -0.26 |
| 2016 | -0.13 | 0.82 | -0.83 | 0.82 | -0.83 | -0.64 | -1.18 |
| 2017 | -0.03 | -0.35 | -2.05 | -0.35 | -2.05 | 0.35 | -0.15 |
| 2018 | 0.08 | -0.31 | -1.93 | -0.31 | -1.93 | -0.13 | -0.57 |
| 2019 | -0.19 | -0.87 | -2.27 | -0.87 | -2.27 | -0.03 | -0.52 |
| 2020 | 0.05 | 1.37 | 0.34 | 1.37 | 0.34 | 2.16 | 1.80 |
| 2021 | -0.35 | -0.25 | -1.59 | -0.25 | -1.59 | -0.13 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 0% of the gross P&L (17% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.01% against 2.18%).
- Against the market: long side -0.57% a year (Sharpe -0.23), short side 2.74% (Sharpe 0.78; positive = its names lagged the market); long share -26%. Raw: long 7.29%, short -5.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.07% | 0.57 | 0.22 |
| mid | 33% | 0.72% | 0.31 | 0.31 |
| high | 18% | 0.39% | 0.19 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.146% | -6.7% | 82 |
| IMMU@2004-01-02 |  | -0.144% | -6.6% | 287 |
| CCXI@2012-02-08 | CCXI | 0.138% | 6.3% | 82 |
| ICPT@2012-10-11 | ICPT | 0.134% | 6.2% | 563 |
| ATRA@2014-10-16 | ATRA | -0.126% | -5.8% | 347 |
| ACAD@2004-05-27 | ACAD | -0.122% | -5.6% | 590 |
| AER@2006-11-21 | AER | 0.118% | 5.4% | 375 |
| RETA@2016-05-26 | RETA | -0.118% | -5.4% | 141 |
| SABR@2014-04-17 | SABR | 0.114% | 5.2% | 522 |
| APA@2004-01-02 | APA | -0.110% | -5.0% | 558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00702 | 281.1% | 1.9739% | 9.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01634 | -61.9% | 1.0124% | 4.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.01587 | -62.8% | 0.9973% | 4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00736 | 130.4% | 0.9597% | 4.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00884 | 99.8% | -0.8826% | -4.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00994 | 87.0% | -0.8645% | -4.0% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01624 | 51.7% | -0.8396% | -3.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00410 | 193.5% | 0.7935% | 3.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01011 | 77.5% | -0.7837% | -3.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01355 | 57.0% | -0.7719% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.01 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **35,478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
