# r2_fc33_accruals_at_filing__h5

The main held 5 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 23% / 4% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 2.26 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0124 / 4.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.75 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 1.07 |
| residual Sharpe after momentum and reversal | 1.06 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.17 |
| rank IC x 100 | 0.30 | 0.33 |
| IC t-stat | 4.64 | 4.99 |
| P&L t-stat, gross, unsmoothed | 3.75 | 3.35 |
| Sharpe, gross, best-net half-life | 0.58 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.26 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **1.06** | -0.04 | 0.10 | 0.02 |
| unsmoothed (h0) | 1.13 | 1.06 | -0.04 | 0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | -0.11 | 0.00 | -0.01 | -0.09 | -0.14 | -0.01 | -0.18 | -0.03 | 0.11 | 0.11 | 0.06 | 0.07 | -0.13 | 0.07 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 1.13 | -1.15% | 4.27% | 33.9% |
| 2 | -0.24 | 0.90 | -0.58% | 2.59% | 20.5% |
| 5 | -0.41 | 0.83 | -0.62% | 1.70% | 13.5% |
| 10 | -0.32 | 0.81 | -0.45% | 1.36% | 10.8% |
| 20 | -0.03 | 0.59 | -0.04% | 0.64% | 5.1% |
| 40 | 0.11 | 0.58 | 0.16% | 0.48% | 3.8% |
| 60 | 0.09 | 0.52 | 0.14% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.21 | 0.13 | 0.01 | 0.13 | 0.17 | 0.06 | 0.07 | 0.09 | 0.06 | 0.07 | 0.05 | 0.04 | -0.01 | -0.03 | -0.02 | 0.04 | 0.06 | 0.02 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | -0.23 | -2.01 | -0.23 | -2.01 | 0.84 | 0.39 |
| 2013 | 0.39 | 2.18 | -0.68 | 2.18 | -0.68 | 0.89 | 0.23 |
| 2014 | 0.41 | 1.65 | -0.24 | 1.65 | -0.24 | -0.94 | -1.42 |
| 2015 | 0.45 | 1.52 | -0.36 | 1.52 | -0.36 | -0.07 | -0.60 |
| 2016 | 0.55 | 3.24 | 1.45 | 3.24 | 1.45 | 2.89 | 2.33 |
| 2017 | 0.92 | 2.72 | 0.83 | 2.72 | 0.83 | 1.54 | 1.06 |
| 2018 | 0.22 | 0.92 | -0.56 | 0.92 | -0.56 | 2.44 | 1.92 |
| 2019 | -0.06 | -0.60 | -2.26 | -0.60 | -2.26 | 2.47 | 1.94 |
| 2020 | -0.10 | 0.19 | -0.73 | 0.19 | -0.73 | -2.47 | -2.85 |
| 2021 | 0.17 | 1.23 | -0.12 | 1.23 | -0.12 | 0.55 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 22% of the gross P&L (23% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 3.47% against 3.23%).
- Against the market: long side 2.98% a year (Sharpe 1.20), short side 0.26% (Sharpe 0.10; positive = its names lagged the market); long share 92%. Raw: long 3.84%, short -0.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 2.01% | 0.98 | 0.13 |
| mid | 16% | 0.51% | 0.29 | 0.13 |
| high | 22% | 0.71% | 0.46 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.223% | -6.9% | 16 |
| CHUY@2012-07-24 | CHUY | -0.218% | -6.7% | 126 |
| LE@2014-04-07 | LE | -0.177% | -5.5% | 78 |
| NAV@2004-01-02 | NAV | 0.164% | 5.1% | 95 |
| CMTL@2004-01-02 | CMTL | 0.164% | 5.1% | 113 |
| ITEK@2015-02-18 | RCKT | 0.153% | 4.7% | 40 |
| FRAN@2011-07-22 | FRAN | -0.145% | -4.5% | 67 |
| ZIXI@2004-01-02 | ZIXI | 0.142% | 4.4% | 10 |
| CTRN@2005-05-18 | CTRN | 0.135% | 4.2% | 75 |
| TDSC@2004-01-02 | DDD | 0.135% | 4.2% | 159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.04702 | 46.8% | -2.2019% | -6.8% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.04664 | -32.2% | 1.5037% | 4.7% |  |
| 2020-03-19 | AKBA@2014-03-20 | AKBA | 0.04147 | 34.9% | 1.4463% | 4.5% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.05169 | -26.6% | 1.3749% | 4.3% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02122 | 58.4% | -1.2390% | -3.8% |  |
| 2020-03-17 | UNFI@2004-01-02 | UNFI | -0.03253 | 35.5% | -1.1532% | -3.6% |  |
| 2020-03-18 | CHUY@2012-07-24 | CHUY | 0.03609 | -31.1% | -1.1234% | -3.5% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.01497 | 72.0% | -1.0784% | -3.3% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.04942 | 21.4% | -1.0578% | -3.3% |  |
| 2020-03-19 | STML@2013-01-29 | STML | -0.04434 | 22.9% | -1.0142% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | -0.01 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **80,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
