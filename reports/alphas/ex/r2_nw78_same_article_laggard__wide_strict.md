# r2_nw78_same_article_laggard__wide_strict

As __wide at the catalogue's thresholds (1.5 / 1.5).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 114% / 50% / 30% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0026 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.85 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.27 |
| residual Sharpe after momentum and reversal | 0.33 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.28 |
| rank IC x 100 | -0.09 | -0.01 |
| IC t-stat | -0.48 | -0.05 |
| P&L t-stat, gross, unsmoothed | 1.25 | 0.87 |
| Sharpe, gross, best-net half-life | 0.15 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.33** | -0.04 | 0.13 | 0.01 |
| unsmoothed (h0) | 0.39 | 0.33 | -0.04 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.04 | -0.08 | 0.14 | -0.02 | -0.05 | 0.02 | 0.05 | -0.10 | -0.02 | 0.03 | -0.03 | -0.04 | 0.01 | 0.04 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.85 | 0.39 | -8.55% | 10.09% | 80.1% |
| 2 | -1.18 | 0.38 | -4.10% | 5.17% | 41.1% |
| 5 | -0.88 | 0.27 | -2.51% | 3.04% | 24.2% |
| 10 | -0.73 | 0.15 | -1.80% | 1.92% | 15.2% |
| 20 | -0.56 | 0.11 | -1.22% | 1.21% | 9.6% |
| 40 | -0.39 | 0.14 | -0.78% | 0.81% | 6.4% |
| 60 | -0.30 | 0.15 | -0.61% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | 0.23 | 0.11 | 0.05 | -0.20 | -0.06 | -0.41 | -0.28 | -0.11 | 0.23 | 0.06 | -0.23 | -0.12 | -0.03 | -0.06 | 0.08 | -0.08 | -0.16 | 0.02 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | 0.38 | -2.22 | 0.38 | -2.22 | 1.29 | 0.66 |
| 2013 | -0.64 | -0.09 | -3.14 | -0.09 | -3.14 | 0.25 | -0.38 |
| 2014 | 0.00 | -0.56 | -3.87 | -0.56 | -3.87 | 0.37 | -0.48 |
| 2015 | -0.53 | -0.11 | -2.43 | -0.11 | -2.43 | 1.12 | 0.57 |
| 2016 | -0.74 | -0.47 | -3.00 | -0.47 | -3.00 | -0.90 | -1.40 |
| 2017 | 0.59 | 0.69 | -1.74 | 0.69 | -1.74 | -0.05 | -0.57 |
| 2018 | -0.13 | 1.62 | -0.41 | 1.62 | -0.41 | 0.28 | -0.22 |
| 2019 | 0.31 | -0.17 | -2.20 | -0.17 | -2.20 | -0.49 | -0.98 |
| 2020 | 0.06 | 0.86 | -0.78 | 0.86 | -0.78 | -0.04 | -0.39 |
| 2021 | 0.61 | 0.98 | -0.91 | 0.98 | -0.91 | 0.38 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 114% of the gross P&L (50% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.77% against 1.80%).
- Against the market: long side 0.74% a year (Sharpe 0.19), short side 1.04% (Sharpe 0.28; positive = its names lagged the market); long share 42%. Raw: long 8.63%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.19% | -0.09 | 0.20 |
| mid | 39% | 0.70% | 0.28 | 0.22 |
| high | 72% | 1.29% | 0.32 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.427% | 23.8% | 2280 |
| BA@2004-01-02 | BA | -0.295% | -16.4% | 2510 |
| AMD@2004-01-02 | AMD | -0.290% | -16.1% | 1526 |
| LYFT@2019-03-29 | LYFT | 0.275% | 15.3% | 441 |
| TSLA@2010-06-29 | TSLA | -0.258% | -14.4% | 2510 |
| MGG@2004-01-02 | MGM | 0.257% | 14.3% | 2510 |
| TCB@2004-01-02 |  | -0.231% | -12.8% | 2383 |
| FL@2004-01-02 | FL | 0.226% | 12.6% | 2510 |
| PCG@2004-01-02 | PCG | 0.217% | 12.1% | 2510 |
| KOSS@2004-01-02 | KOSS | 0.215% | 12.0% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.02420 | 92.6% | -2.2414% | -12.5% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.05920 | 37.3% | -2.2103% | -12.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.02919 | 68.6% | 2.0026% | 11.2% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.06920 | -27.9% | 1.9323% | 10.8% |  |
| 2020-06-22 | LNTH@2015-06-25 | LNTH | 0.32129 | -5.7% | -1.8415% | -10.3% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.05324 | -33.4% | -1.7772% | -9.9% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.04520 | -35.0% | 1.5808% | 8.8% |  |
| 2018-05-09 | DOV@2004-01-02 | DOV | -0.08710 | -18.0% | 1.5656% | 8.7% |  |
| 2017-09-01 | HPEw@2015-10-19 | HPE | -0.07119 | -20.8% | 1.4781% | 8.2% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.02885 | -47.8% | 1.3779% | 7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.24 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **86,725**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
