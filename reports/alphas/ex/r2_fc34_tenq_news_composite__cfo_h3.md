# r2_fc34_tenq_news_composite__cfo_h3

__cfo (the cash-flow component alone) at DECAY 3; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.97** |
| Sharpe, gross, unsmoothed | 1.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.98 / 1.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.02 / 2.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 15% / 4% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 4.88 |
| IC t-stat (Newey-West, 10 lags) | 6.30 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0251 / 6.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.97 | 1.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.97 | 1.87 |
| residual Sharpe after momentum and reversal | 1.98 | 1.88 |
| Sharpe, gross, returns clipped at ±30% | 2.02 | 1.91 |
| rank IC x 100 | 0.65 | 0.60 |
| IC t-stat | 6.30 | 5.62 |
| P&L t-stat, gross, unsmoothed | 5.03 | 4.99 |
| Sharpe, gross, best-net half-life | 0.67 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.97 | **1.98** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.97 | 1.98 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.01 | -0.00 | 0.01 | -0.08 | 0.27 | 0.07 | 0.07 | 0.05 | -0.10 | -0.13 | -0.04 | -0.11 | 0.17 | 0.11 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 1.97 | -0.29% | 3.44% | 27.3% |
| 2 | 0.03 | 1.52 | 0.04% | 1.96% | 15.6% |
| 5 | -0.33 | 0.98 | -0.44% | 1.66% | 13.2% |
| 10 | -0.46 | 0.80 | -0.62% | 1.56% | 12.4% |
| 20 | -0.35 | 0.67 | -0.51% | 1.25% | 9.9% |
| 40 | 0.17 | 0.60 | 0.26% | 0.44% | 3.5% |
| 60 | 0.27 | 0.67 | 0.44% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.32 | 0.21 | 0.27 | 0.20 | 0.06 | 0.02 | -0.02 | 0.16 | 0.23 | 0.13 | 0.06 | 0.05 | 0.11 | 0.14 | 0.08 | 0.04 | 0.07 | 0.04 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 1.62 | -0.54 | 1.62 | -0.54 | 1.34 | 0.91 |
| 2013 | 0.55 | 2.38 | -0.10 | 2.38 | -0.10 | 1.25 | 0.71 |
| 2014 | 0.12 | 1.36 | -1.12 | 1.36 | -1.12 | 0.52 | 0.05 |
| 2015 | 0.95 | 3.31 | 1.21 | 3.31 | 1.21 | 2.03 | 1.61 |
| 2016 | 0.88 | 2.18 | -0.02 | 2.18 | -0.02 | -0.29 | -0.73 |
| 2017 | 1.78 | 4.89 | 2.89 | 4.89 | 2.89 | 1.00 | 0.64 |
| 2018 | 1.25 | 3.06 | 1.11 | 3.06 | 1.11 | 2.71 | 2.29 |
| 2019 | 0.09 | -0.54 | -2.71 | -0.54 | -2.71 | -0.66 | -1.06 |
| 2020 | 0.36 | 0.48 | -1.29 | 0.48 | -1.29 | -1.81 | -2.17 |
| 2021 | 0.13 | 1.46 | -0.73 | 1.46 | -0.73 | 1.74 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.97

- Top 1% of name-days: 17% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 2.02 (return a year 3.24% against 3.21%).
- Against the market: long side 1.89% a year (Sharpe 1.40), short side 1.33% (Sharpe 0.93; positive = its names lagged the market); long share 59%. Raw: long 2.73%, short 0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.62% | 1.49 | 0.07 |
| mid | 17% | 0.56% | 0.60 | 0.08 |
| high | 32% | 1.04% | 0.98 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAL@2004-01-02 | HAL | 0.121% | 3.8% | 91 |
| CLB@2004-01-02 | CLB | -0.088% | -2.7% | 87 |
| HRIw@2016-06-20 | HRI | -0.078% | -2.4% | 49 |
| CREE@2004-01-02 | WOLF | -0.077% | -2.4% | 45 |
| ANR@2005-02-15 | ANR | 0.070% | 2.2% | 25 |
| PTEN@2004-01-02 | PTEN | 0.067% | 2.1% | 88 |
| BRKS@2004-01-02 | BRKS | 0.064% | 2.0% | 74 |
| ENTA@2013-03-21 | ENTA | 0.061% | 1.9% | 60 |
| VNDA@2006-04-12 | VNDA | -0.061% | -1.9% | 98 |
| OLG@2004-01-02 | BRS | 0.060% | 1.9% | 46 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-29 | HAL@2004-01-02 | HAL | 0.05919 | 15.8% | 0.9326% | 2.9% |  |
| 2020-04-29 | HRIw@2016-06-20 | HRI | -0.04329 | 18.9% | -0.8164% | -2.5% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02175 | 25.9% | -0.5627% | -1.8% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.03864 | -14.2% | 0.5475% | 1.7% |  |
| 2020-04-28 | CLB@2004-01-02 | CLB | -0.05302 | 9.2% | -0.4854% | -1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00502 | 95.9% | -0.4813% | -1.5% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.05635 | -8.3% | 0.4701% | 1.5% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | 0.02514 | 17.5% | 0.4392% | 1.4% |  |
| 2015-03-19 | GEB@2004-01-02 | INO | -0.03410 | 12.8% | -0.4354% | -1.4% |  |
| 2014-02-14 | VSAT@2004-01-02 | VSAT | 0.05289 | 8.1% | 0.4304% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.09 | 0.39 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **83,463**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
