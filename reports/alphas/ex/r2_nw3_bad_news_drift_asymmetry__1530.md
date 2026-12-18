# r2_nw3_bad_news_drift_asymmetry__1530

[1530] Main entered on the news day: a non-LIST CORP article known by 15:30 of t (not earnings), |z1530[t]| >= 1; row t scores asym(z1530[t]) (z if negative, -0.5 z if positive), rows t+1 .. t+9 asym(z[t]); gated.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -4.89 |
| annual return, net of 5 bps | -2.11% |
| daily turnover | 41.5% |
| cost-model cost a year | 32.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 3.30% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.70 |
| residual Sharpe after momentum and reversal | 0.69 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.74 |
| rank IC x 100 | 0.04 | 0.08 |
| IC t-stat | 0.79 | 1.79 |
| P&L t-stat, gross, unsmoothed | 1.78 | 2.15 |
| Sharpe, gross, best-net half-life | 0.58 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.69** | 0.06 | -0.24 | 0.03 |
| unsmoothed (h0) | 0.58 | 0.69 | 0.06 | -0.24 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | 0.05 | -0.01 | -0.03 | 0.04 | 0.06 | 0.19 | -0.03 | -0.05 | -0.03 | -0.04 | -0.04 | -0.04 | 0.03 | 0.06 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.58 | -2.11% | 5.23% | 41.5% |
| 2 | -0.49 | 0.24 | -2.21% | 3.04% | 24.2% |
| 5 | -0.72 | -0.08 | -2.62% | 2.07% | 16.4% |
| 10 | -0.82 | -0.27 | -2.46% | 1.39% | 11.1% |
| 20 | -0.76 | -0.30 | -1.90% | 0.90% | 7.2% |
| 40 | -0.56 | -0.17 | -1.24% | 0.62% | 4.9% |
| 60 | -0.46 | -0.10 | -0.99% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.00 | 0.04 | 0.01 | -0.03 | -0.06 | -0.10 | -0.07 | -0.06 | -0.06 | -0.05 | -0.01 | -0.08 | -0.07 | -0.07 | -0.06 | -0.05 | -0.02 | -0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.08 | -1.10 | -0.08 | -1.10 | -0.08 | -1.10 |
| 2013 | 0.23 | 2.51 | 1.27 | 2.51 | 1.27 | 2.51 | 1.27 |
| 2014 | -0.15 | -0.87 | -2.18 | -0.87 | -2.18 | -0.87 | -2.18 |
| 2015 | 0.24 | 0.82 | -0.38 | 0.82 | -0.38 | 0.82 | -0.38 |
| 2016 | -0.02 | -0.05 | -1.08 | -0.05 | -1.08 | -0.05 | -1.08 |
| 2017 | 0.14 | 0.78 | -0.23 | 0.78 | -0.23 | 0.78 | -0.23 |
| 2018 | -0.11 | -1.12 | -2.13 | -1.12 | -2.13 | -1.12 | -2.13 |
| 2019 | -0.03 | 0.57 | -0.35 | 0.57 | -0.35 | 0.57 | -0.35 |
| 2020 | 0.16 | 1.58 | 0.97 | 1.58 | 0.97 | 1.58 | 0.97 |
| 2021 | -0.02 | 1.04 | 0.26 | 1.04 | 0.26 | 1.04 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 21% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 3.21% against 3.37%).
- Against the market: long side 0.07% a year (Sharpe 0.02), short side 3.30% (Sharpe 0.63; positive = its names lagged the market); long share 2%. Raw: long 7.92%, short -4.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 2.62% | 0.80 | 0.23 |
| mid | 28% | 0.93% | 0.25 | 0.30 |
| high | -5% | -0.18% | -0.05 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCXI@2012-02-08 | CCXI | 0.293% | 8.7% | 33 |
| NVAX@2004-01-02 | NVAX | 0.247% | 7.3% | 256 |
| ALNY@2004-05-28 | ALNY | -0.218% | -6.4% | 575 |
| ARQL@2004-01-02 | ARQL | 0.218% | 6.4% | 29 |
| TCDA@2018-06-28 | TCDA | -0.210% | -6.2% | 50 |
| BIIB@2004-01-02 | BIIB | 0.209% | 6.2% | 667 |
| MMR@2004-01-02 |  | -0.206% | -6.1% | 64 |
| SLDB@2018-01-26 | SLDB | -0.204% | -6.0% | 10 |
| DRNA@2014-01-30 | DRNA | 0.202% | 6.0% | 139 |
| FSLR@2006-11-17 | FSLR | -0.191% | -5.7% | 241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.04112 | -61.9% | 2.5472% | 7.6% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.03758 | 62.5% | 2.3498% | 7.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.02568 | 87.0% | -2.2343% | -6.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.01932 | 103.9% | 2.0073% | 6.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.05446 | 35.7% | -1.9422% | -5.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.03492 | 51.7% | -1.8058% | -5.4% |  |
| 2020-10-30 | TCDA@2018-06-28 | TCDA | -0.05411 | 28.8% | -1.5602% | -4.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01674 | 83.4% | 1.3963% | 4.1% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.04450 | 31.3% | -1.3942% | -4.1% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.04882 | 28.3% | -1.3827% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.07 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **33,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
