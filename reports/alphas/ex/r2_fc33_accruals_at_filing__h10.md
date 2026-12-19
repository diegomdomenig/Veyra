# r2_fc33_accruals_at_filing__h10

The main held 10 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.33 / 1.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.34 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 24% / -3% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 6.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0098 / 5.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.34 | 1.32 |
| residual Sharpe after momentum and reversal | 1.33 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.31 |
| rank IC x 100 | 0.30 | 0.29 |
| IC t-stat | 6.00 | 5.62 |
| P&L t-stat, gross, unsmoothed | 4.18 | 4.02 |
| Sharpe, gross, best-net half-life | 0.62 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.34 | **1.33** | -0.06 | 0.05 | 0.01 |
| unsmoothed (h0) | 1.34 | 1.33 | -0.06 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.12 | 0.01 | -0.02 | -0.09 | -0.14 | -0.01 | -0.18 | -0.03 | 0.11 | 0.12 | 0.07 | 0.09 | -0.13 | 0.08 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 1.34 | -0.59% | 4.18% | 33.2% |
| 2 | -0.21 | 0.95 | -0.46% | 2.36% | 18.8% |
| 5 | -0.47 | 0.65 | -0.76% | 1.58% | 12.5% |
| 10 | -0.49 | 0.53 | -0.71% | 1.23% | 9.8% |
| 20 | -0.10 | 0.55 | -0.14% | 0.64% | 5.1% |
| 40 | 0.14 | 0.66 | 0.20% | 0.49% | 3.9% |
| 60 | 0.15 | 0.62 | 0.23% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.23 | 0.10 | 0.10 | 0.11 | 0.13 | 0.14 | 0.11 | 0.08 | 0.05 | 0.02 | 0.05 | 0.08 | 0.06 | 0.07 | 0.09 | 0.05 | 0.04 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.11 | -1.92 | -0.11 | -1.92 | 1.05 | 0.60 |
| 2013 | 0.39 | 2.75 | 0.34 | 2.75 | 0.34 | 0.97 | 0.29 |
| 2014 | 0.23 | 2.20 | 0.33 | 2.20 | 0.33 | -0.65 | -1.12 |
| 2015 | 0.32 | 1.38 | -0.25 | 1.38 | -0.25 | -0.27 | -0.78 |
| 2016 | 0.58 | 3.20 | 1.48 | 3.20 | 1.48 | 2.70 | 2.18 |
| 2017 | 0.65 | 2.36 | 0.63 | 2.36 | 0.63 | 1.09 | 0.62 |
| 2018 | 0.24 | 0.34 | -1.35 | 0.34 | -1.35 | 2.34 | 1.84 |
| 2019 | 0.23 | -0.02 | -1.36 | -0.02 | -1.36 | 2.23 | 1.70 |
| 2020 | 0.19 | 1.48 | 0.45 | 1.48 | 0.45 | -2.06 | -2.43 |
| 2021 | 0.07 | 0.47 | -1.11 | 0.47 | -1.11 | 0.74 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.34

- Top 1% of name-days: 58% of the gross P&L (24% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.69% against 3.76%).
- Against the market: long side 2.70% a year (Sharpe 0.91), short side 1.03% (Sharpe 0.35; positive = its names lagged the market); long share 72%. Raw: long 7.68%, short -3.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 2.27% | 1.11 | 0.20 |
| mid | 22% | 0.84% | 0.45 | 0.21 |
| high | 17% | 0.65% | 0.37 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.199% | -5.3% | 298 |
| FRAN@2011-07-22 | FRAN | -0.197% | -5.2% | 197 |
| LE@2014-04-07 | LE | -0.185% | -4.9% | 246 |
| FLXN@2014-02-12 |  | -0.174% | -4.6% | 200 |
| MYOV@2016-10-27 | MYOV | 0.171% | 4.6% | 80 |
| GIII@2004-01-02 | GIII | 0.162% | 4.3% | 325 |
| LCI@2004-01-02 | LCI | -0.159% | -4.2% | 250 |
| DOMO@2018-06-29 | DOMO | 0.159% | 4.2% | 44 |
| HIBB@2004-01-02 | HIBB | 0.150% | 4.0% | 321 |
| AGYS@2004-01-02 | AGYS | 0.141% | 3.8% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.04277 | 38.2% | 1.6340% | 4.4% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.04355 | 25.3% | -1.1020% | -2.9% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02726 | 38.4% | 1.0462% | 2.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01351 | 71.9% | 0.9721% | 2.6% |  |
| 2019-08-30 | LCI@2004-01-02 | LCI | -0.05901 | 16.0% | -0.9436% | -2.5% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.03279 | 27.9% | 0.9145% | 2.4% |  |
| 2021-04-14 | APPY@2007-08-28 | RIOT | -0.04866 | -15.4% | 0.7473% | 2.0% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01231 | 58.4% | -0.7186% | -1.9% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.02318 | 30.9% | -0.7167% | -1.9% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.04221 | 16.9% | 0.7146% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.15 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **80,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
