# r2_nw73_stale_news_fade__spread_large

Post-hoc: as __spread, large half only.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.58 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.69 |
| residual Sharpe after momentum and reversal | 0.81 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.66 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.91 | 0.93 |
| P&L t-stat, gross, unsmoothed | 2.21 | 2.25 |
| Sharpe, gross, best-net half-life | 0.44 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.81** | 0.01 | -0.22 | 0.03 |
| unsmoothed (h0) | 0.66 | 0.81 | 0.01 | -0.22 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.09 | -0.01 | 0.07 | -0.02 | -0.06 | 0.18 | 0.11 | 0.07 | 0.15 | -0.06 | -0.09 | -0.13 | -0.06 | 0.03 | 0.08 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.66 | -7.38% | 10.21% | 81.0% |
| 2 | -0.97 | 0.50 | -3.31% | 4.77% | 37.9% |
| 5 | -0.93 | 0.24 | -2.43% | 2.80% | 22.2% |
| 10 | -0.78 | 0.16 | -1.67% | 1.77% | 14.0% |
| 20 | -0.50 | 0.24 | -0.93% | 1.12% | 8.9% |
| 40 | -0.22 | 0.36 | -0.39% | 0.77% | 6.1% |
| 60 | -0.08 | 0.44 | -0.15% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.00 | -0.01 | -0.01 | -0.03 | -0.09 | -0.06 | -0.03 | -0.02 | -0.01 | -0.03 | -0.02 | -0.03 | 0.00 | -0.03 | -0.04 | -0.01 | 0.02 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.60 | -0.80 | 1.60 | -0.80 | 0.46 | -0.19 |
| 2013 | 0.03 | -0.36 | -3.25 | -0.36 | -3.25 | -0.82 | -1.49 |
| 2014 | -0.14 | 1.24 | -1.62 | 1.24 | -1.62 | 0.49 | -0.23 |
| 2015 | 0.17 | 0.64 | -2.04 | 0.64 | -2.04 | 1.12 | 0.59 |
| 2016 | 0.04 | 0.40 | -1.82 | 0.40 | -1.82 | 0.23 | -0.44 |
| 2017 | -0.05 | -0.09 | -2.86 | -0.09 | -2.86 | 1.14 | 0.55 |
| 2018 | 0.09 | 1.99 | -0.22 | 1.99 | -0.22 | 2.77 | 2.26 |
| 2019 | -0.06 | -0.16 | -2.17 | -0.16 | -2.17 | -1.30 | -1.82 |
| 2020 | 0.16 | 0.40 | -1.42 | 0.40 | -1.42 | 0.09 | -0.36 |
| 2021 | 0.06 | 0.96 | -0.72 | 0.96 | -0.72 | 0.31 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 62% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 3.04% against 3.08%).
- Against the market: long side 0.73% a year (Sharpe 0.17), short side 2.38% (Sharpe 0.56; positive = its names lagged the market); long share 23%. Raw: long 8.50%, short -5.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.01 | 0.02 |
| mid | 44% | 1.37% | 0.59 | 0.18 |
| high | 55% | 1.70% | 0.40 | 0.79 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| F@2004-01-02 | F | -0.370% | -12.0% | 963 |
| ALNY@2004-05-28 | ALNY | 0.367% | 11.9% | 282 |
| ENDP@2004-01-02 | ENDP | -0.324% | -10.5% | 226 |
| FB@2012-05-18 | FB | -0.234% | -7.6% | 1155 |
| NXPI@2010-08-06 | NXPI | 0.231% | 7.5% | 360 |
| REGN@2004-01-02 | REGN | 0.227% | 7.4% | 503 |
| PLUG@2004-01-02 | PLUG | 0.224% | 7.3% | 71 |
| GOOGL@2014-04-03 | GOOGL | -0.196% | -6.4% | 976 |
| ALLK@2018-07-19 | ALLK | -0.191% | -6.2% | 20 |
| AMD@2004-01-02 | AMD | 0.187% | 6.1% | 502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | APHA@2018-11-02 | APHA | 0.05398 | -35.8% | -1.9335% | -6.3% |  |
| 2019-08-19 | PCG@2004-01-02 | PCG | 0.06085 | -25.3% | -1.5384% | -5.0% |  |
| 2018-01-02 | TACX@2004-01-27 | HMNY | 0.10149 | 14.6% | 1.4797% | 4.8% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.03450 | -40.1% | 1.3840% | 4.5% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.02532 | 48.9% | -1.2376% | -4.0% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.02628 | 44.0% | 1.1556% | 3.8% |  |
| 2017-05-03 | AKAM@2004-01-02 | AKAM | -0.07426 | -15.5% | 1.1525% | 3.7% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | 0.02882 | -39.4% | -1.1351% | -3.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.01647 | 67.9% | 1.1178% | 3.6% |  |
| 2021-02-16 | APHA@2018-11-02 | APHA | 0.03953 | 28.3% | 1.1177% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.12 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **84,317**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
