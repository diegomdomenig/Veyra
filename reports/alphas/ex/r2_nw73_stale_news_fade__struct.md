# r2_nw73_stale_news_fade__struct

Structural staleness, no overlap: -z[k] x the share of the day's articles with an earlier article of the same ticker list and channel group in the 5 sessions before, or an update / correction word in the title (variant c).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 22% / 57% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.18% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.66 |
| residual Sharpe after momentum and reversal | 0.42 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.52 |
| rank IC x 100 | -0.00 | 0.09 |
| IC t-stat | -0.02 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.03 | 2.22 |
| Sharpe, gross, best-net half-life | 0.30 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.42** | -0.05 | 0.45 | 0.10 |
| unsmoothed (h0) | 0.63 | 0.42 | -0.05 | 0.45 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.24 | -0.04 | -0.11 | 0.07 | 0.05 | -0.39 | -0.16 | -0.18 | -0.18 | 0.23 | 0.26 | 0.19 | 0.20 | -0.17 | 0.28 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 0.63 | -6.76% | 9.92% | 78.7% |
| 2 | -0.82 | 0.52 | -3.12% | 4.84% | 38.4% |
| 5 | -0.54 | 0.49 | -1.62% | 2.84% | 22.5% |
| 10 | -0.31 | 0.51 | -0.77% | 1.79% | 14.2% |
| 20 | -0.20 | 0.44 | -0.43% | 1.15% | 9.1% |
| 40 | -0.17 | 0.32 | -0.36% | 0.80% | 6.3% |
| 60 | -0.14 | 0.30 | -0.30% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.08 | -0.03 | 0.06 | -0.01 | -0.02 | 0.02 | 0.01 | -0.01 | 0.01 | 0.04 | -0.10 | 0.04 | 0.08 | 0.08 | 0.02 | -0.06 | -0.04 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.87 | -1.39 | 0.87 | -1.39 | -0.87 | -1.37 |
| 2013 | -0.20 | 0.50 | -2.55 | 0.50 | -2.55 | 0.80 | 0.18 |
| 2014 | -0.13 | -0.23 | -2.98 | -0.23 | -2.98 | 0.57 | -0.01 |
| 2015 | -0.11 | -0.10 | -2.45 | -0.10 | -2.45 | -0.14 | -0.61 |
| 2016 | 0.31 | 0.42 | -1.30 | 0.42 | -1.30 | 2.51 | 2.00 |
| 2017 | -0.06 | 0.56 | -1.46 | 0.56 | -1.46 | -0.41 | -0.82 |
| 2018 | 0.10 | 0.66 | -1.55 | 0.66 | -1.55 | 0.28 | -0.19 |
| 2019 | 0.03 | 0.58 | -1.57 | 0.58 | -1.57 | -0.25 | -0.75 |
| 2020 | 0.16 | 1.85 | 0.78 | 1.85 | 0.78 | -0.00 | -0.30 |
| 2021 | 0.06 | 0.18 | -1.53 | 0.18 | -1.53 | 1.10 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 65% of the gross P&L (22% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 2.33% against 3.41%).
- Against the market: long side 1.88% a year (Sharpe 0.41), short side 1.53% (Sharpe 0.37; positive = its names lagged the market); long share 55%. Raw: long 9.74%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.30% | 0.13 | 0.14 |
| mid | 47% | 1.59% | 0.46 | 0.25 |
| high | 45% | 1.52% | 0.41 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | 0.554% | 16.3% | 111 |
| AVII@2004-01-02 | SRPT | 0.409% | 12.0% | 624 |
| FB@2012-05-18 | FB | 0.273% | 8.0% | 1603 |
| VRX@2004-01-02 | BHC | 0.255% | 7.5% | 972 |
| VVUS@2004-01-02 | VVUS | 0.242% | 7.1% | 198 |
| DVAX@2004-02-19 | DVAX | -0.234% | -6.9% | 149 |
| GBT@2015-08-12 | GBT | 0.222% | 6.5% | 277 |
| NLNK@2011-11-11 | NLNK | 0.205% | 6.0% | 195 |
| F@2004-01-02 | F | 0.183% | 5.4% | 1533 |
| BLNK@2018-02-14 | BLNK | -0.174% | -5.1% | 122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.03281 | 171.6% | 5.6293% | 16.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03364 | 73.9% | 2.4843% | 7.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02685 | 77.5% | 2.0820% | 6.1% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02370 | 63.2% | 1.4985% | 4.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.02392 | -61.9% | -1.4818% | -4.4% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.02779 | 53.0% | 1.4726% | 4.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.02261 | -60.0% | 1.3567% | 4.0% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.03188 | 39.2% | 1.2509% | 3.7% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | 0.05508 | 21.2% | 1.1683% | 3.4% |  |
| 2020-11-06 | GBT@2015-08-12 | GBT | -0.03138 | -36.7% | 1.1503% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.04 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **83,421**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
