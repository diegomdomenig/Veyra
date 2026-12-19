# r2_fc35_inventory_surprise_10q__builds_z

__builds with a winsorised z-score (sizes the bet by the build).

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 17% / -6% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 45% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.62 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.58 | 0.62 |
| residual Sharpe after momentum and reversal | 0.51 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.59 |
| rank IC x 100 | 0.13 | 0.11 |
| IC t-stat | 2.35 | 1.85 |
| P&L t-stat, gross, unsmoothed | 1.90 | 2.03 |
| Sharpe, gross, best-net half-life | 0.42 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.51** | 0.06 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.58 | 0.51 | 0.06 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | 0.02 | -0.01 | 0.00 | -0.03 | 0.15 | -0.08 | -0.01 | 0.11 | -0.07 | -0.05 | -0.02 | 0.01 | 0.15 | 0.07 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.58 | -0.98% | 2.12% | 16.8% |
| 2 | -0.34 | 0.39 | -0.75% | 1.37% | 10.9% |
| 5 | -0.16 | 0.45 | -0.32% | 0.98% | 7.8% |
| 10 | -0.00 | 0.48 | -0.00% | 0.65% | 5.2% |
| 20 | 0.04 | 0.42 | 0.08% | 0.46% | 3.7% |
| 40 | -0.01 | 0.32 | -0.01% | 0.37% | 2.9% |
| 60 | -0.03 | 0.28 | -0.06% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.10 | 0.09 | 0.10 | 0.10 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.08 | 0.10 | 0.09 | 0.08 | 0.08 | 0.06 | 0.08 | 0.09 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.48 | 0.68 | 1.48 | 0.68 | 0.97 | 0.66 |
| 2013 | 0.14 | -0.40 | -1.47 | -0.40 | -1.47 | 0.47 | -0.01 |
| 2014 | 0.40 | 1.86 | 0.73 | 1.86 | 0.73 | 1.81 | 1.40 |
| 2015 | -0.30 | -1.28 | -2.42 | -1.28 | -2.42 | 0.10 | -0.32 |
| 2016 | 0.34 | 1.84 | 0.66 | 1.84 | 0.66 | 1.06 | 0.61 |
| 2017 | 0.25 | 0.29 | -0.98 | 0.29 | -0.98 | -1.27 | -1.76 |
| 2018 | 0.09 | 1.22 | 0.13 | 1.22 | 0.13 | 0.78 | 0.40 |
| 2019 | -0.24 | -0.73 | -1.70 | -0.73 | -1.70 | 0.12 | -0.27 |
| 2020 | 0.08 | 0.17 | -0.54 | 0.17 | -0.54 | -0.37 | -0.66 |
| 2021 | 0.53 | 1.65 | 0.61 | 1.65 | 0.61 | 0.63 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -115% of the gross P&L (17% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.43% against 1.38%).
- Against the market: long side 0.61% a year (Sharpe 0.26), short side 0.77% (Sharpe 0.28; positive = its names lagged the market); long share 44%. Raw: long 8.13%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.99% | 0.68 | 0.30 |
| mid | 14% | 0.19% | 0.13 | 0.29 |
| high | 15% | 0.21% | 0.13 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | -0.172% | -12.5% | 1453 |
| KSS@2004-01-02 | KSS | -0.169% | -12.2% | 1174 |
| FSLR@2006-11-17 | FSLR | 0.142% | 10.2% | 1277 |
| CONN@2004-01-02 | CONN | 0.142% | 10.2% | 960 |
| MU@2004-01-02 | MU | -0.131% | -9.5% | 1318 |
| BBBY@2004-01-02 | BBBY | -0.116% | -8.4% | 1333 |
| JCP@2004-01-02 | JCP | 0.114% | 8.2% | 815 |
| A@2004-01-02 | A | -0.112% | -8.1% | 1542 |
| PLUG@2004-01-02 | PLUG | 0.109% | 7.9% | 163 |
| TMSTw@2014-06-19 | TMST | 0.106% | 7.6% | 494 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-16 | UNFI@2004-01-02 | UNFI | -0.02339 | 28.3% | -0.6617% | -4.8% |  |
| 2013-01-24 | BBBY@2004-01-02 | BBBY | -0.15130 | 4.4% | -0.6612% | -4.8% |  |
| 2021-01-19 | COHR@2004-01-02 | COHR | -0.01880 | 29.7% | -0.5576% | -4.0% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01790 | 30.3% | 0.5419% | 3.9% |  |
| 2013-02-01 | GME@2004-01-02 | GME | 0.08421 | 6.4% | 0.5408% | 3.9% |  |
| 2012-07-27 | MDT@2004-01-02 | MDT | -0.13634 | 3.9% | -0.5336% | -3.9% |  |
| 2012-07-05 | KSS@2004-01-02 | KSS | -0.08428 | 6.3% | -0.5275% | -3.8% |  |
| 2018-10-24 | CE@2005-01-21 | CE | -0.06798 | -6.7% | 0.4571% | 3.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00648 | 68.6% | -0.4445% | -3.2% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.01747 | 25.1% | 0.4392% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.10 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **85,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
