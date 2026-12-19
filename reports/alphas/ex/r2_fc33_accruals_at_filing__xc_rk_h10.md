# r2_fc33_accruals_at_filing__xc_rk_h10

__xc_rk held 10 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 24% / -21% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.81 |
| residual Sharpe after momentum and reversal | 0.75 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.78 |
| rank IC x 100 | 0.12 | 0.09 |
| IC t-stat | 2.51 | 1.74 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.55 |
| Sharpe, gross, best-net half-life | 0.32 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.75** | -0.12 | 0.07 | 0.05 |
| unsmoothed (h0) | 0.72 | 0.75 | -0.12 | 0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.17 | -0.12 | 0.00 | -0.00 | -0.05 | -0.38 | -0.01 | -0.25 | -0.08 | 0.19 | 0.21 | 0.09 | 0.13 | -0.27 | 0.22 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.72 | -2.35% | 4.18% | 33.2% |
| 2 | -0.52 | 0.64 | -1.15% | 2.36% | 18.7% |
| 5 | -0.78 | 0.29 | -1.30% | 1.58% | 12.5% |
| 10 | -0.73 | 0.25 | -1.09% | 1.23% | 9.8% |
| 20 | -0.34 | 0.27 | -0.50% | 0.63% | 5.0% |
| 40 | -0.12 | 0.35 | -0.19% | 0.48% | 3.8% |
| 60 | -0.12 | 0.32 | -0.19% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.05 | -0.01 | 0.03 | 0.06 | 0.06 | 0.03 | 0.04 | 0.02 | 0.04 | -0.01 | 0.00 | 0.05 | 0.01 | 0.04 | 0.00 | 0.01 | 0.04 | 0.06 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.61 | -2.49 | -0.61 | -2.49 | -0.02 | -0.46 |
| 2013 | 0.19 | 2.60 | 0.30 | 2.60 | 0.30 | -0.05 | -0.72 |
| 2014 | 0.12 | 1.77 | -0.21 | 1.77 | -0.21 | -1.05 | -1.55 |
| 2015 | 0.04 | 0.33 | -1.29 | 0.33 | -1.29 | -1.09 | -1.52 |
| 2016 | 0.40 | 1.43 | -0.23 | 1.43 | -0.23 | 2.40 | 1.99 |
| 2017 | 0.18 | 1.38 | -0.38 | 1.38 | -0.38 | 0.87 | 0.44 |
| 2018 | 0.08 | -0.60 | -2.27 | -0.60 | -2.27 | 1.64 | 1.18 |
| 2019 | 0.10 | 0.23 | -1.15 | 0.23 | -1.15 | 2.59 | 2.09 |
| 2020 | 0.17 | 1.37 | 0.31 | 1.37 | 0.31 | -1.14 | -1.47 |
| 2021 | -0.03 | -0.52 | -2.10 | -0.52 | -2.10 | -0.14 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 55% of the gross P&L (24% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.94% against 2.00%).
- Against the market: long side 1.69% a year (Sharpe 0.59), short side 0.31% (Sharpe 0.10; positive = its names lagged the market); long share 85%. Raw: long 6.66%, short -4.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.21% | 0.61 | 0.20 |
| mid | 45% | 0.89% | 0.48 | 0.21 |
| high | -5% | -0.10% | -0.06 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.200% | -10.0% | 297 |
| LCI@2004-01-02 | LCI | -0.191% | -9.5% | 250 |
| LE@2014-04-07 | LE | -0.162% | -8.1% | 246 |
| DOMO@2018-06-29 | DOMO | 0.142% | 7.1% | 44 |
| FLXN@2014-02-12 |  | -0.138% | -6.9% | 200 |
| HIBB@2004-01-02 | HIBB | 0.136% | 6.8% | 321 |
| FRAN@2011-07-22 | FRAN | -0.134% | -6.7% | 197 |
| MYOV@2016-10-27 | MYOV | 0.132% | 6.6% | 80 |
| AGYS@2004-01-02 | AGYS | 0.130% | 6.5% | 69 |
| OSTK@2004-01-02 | OSTK | -0.129% | -6.4% | 280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.02994 | 38.2% | 1.1437% | 5.7% |  |
| 2019-08-30 | LCI@2004-01-02 | LCI | -0.06733 | 16.0% | -1.0767% | -5.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.01259 | 81.1% | 1.0205% | 5.1% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.03718 | 25.3% | -0.9409% | -4.7% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02082 | 38.4% | 0.7990% | 4.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01101 | 71.9% | 0.7917% | 4.0% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | 0.02671 | 28.1% | 0.7517% | 3.8% |  |
| 2020-04-15 | PVH@2004-01-02 | PVH | 0.06361 | -11.7% | -0.7467% | -3.7% |  |
| 2021-04-14 | APPY@2007-08-28 | RIOT | -0.04562 | -15.4% | 0.7005% | 3.5% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02040 | 32.9% | -0.6702% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.02 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **81,545**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
