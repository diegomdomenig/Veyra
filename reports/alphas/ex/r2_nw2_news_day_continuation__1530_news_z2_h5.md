# r2_nw2_news_day_continuation__1530_news_z2_h5

[1530] any non-LIST article known by 15:30 of t (not earnings), |z1530[t]| >= 2, H = 5.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 17% / 25% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -3.50 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 38.0% |
| cost-model cost a year | 27.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 3.11% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.87 |
| residual Sharpe after momentum and reversal | 1.01 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.90 |
| rank IC x 100 | -0.02 | -0.05 |
| IC t-stat | -0.35 | -0.81 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.91 |
| Sharpe, gross, best-net half-life | 0.72 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.01 |
| best-net half-life | 2 | 0 |
| style R² | 0.18 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **1.01** | 0.01 | -0.64 | 0.05 |
| unsmoothed (h0) | 0.81 | 1.01 | 0.01 | -0.64 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.13 | -0.03 | 0.00 | 0.00 | -0.05 | 0.02 | 0.42 | -0.07 | 0.08 | -0.01 | -0.06 | -0.02 | -0.04 | -0.07 | 0.18 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.81 | -2.16% | 10.47% | 83.1% |
| 2 | -0.06 | 0.72 | -0.39% | 4.78% | 38.0% |
| 5 | -0.20 | 0.44 | -0.93% | 2.70% | 21.4% |
| 10 | -0.32 | 0.22 | -1.13% | 1.64% | 13.0% |
| 20 | -0.42 | 0.01 | -1.22% | 1.01% | 8.0% |
| 40 | -0.49 | -0.12 | -1.25% | 0.69% | 5.5% |
| 60 | -0.51 | -0.17 | -1.25% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.06 | 0.08 | 0.02 | 0.04 | 0.01 | -0.10 | -0.05 | -0.09 | -0.08 | -0.14 | -0.08 | -0.05 | 0.04 | 0.03 | 0.02 | 0.02 | -0.04 | -0.16 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.86 | -0.41 | 0.86 | -0.41 | 0.98 | 0.13 |
| 2013 | 0.14 | 1.51 | -0.08 | 1.51 | -0.08 | 1.76 | 0.53 |
| 2014 | -0.18 | 0.46 | -1.19 | 0.46 | -1.19 | 1.12 | -0.02 |
| 2015 | -0.07 | -0.14 | -1.15 | -0.14 | -1.15 | -0.34 | -1.23 |
| 2016 | -0.31 | -0.70 | -1.72 | -0.70 | -1.72 | -0.05 | -0.89 |
| 2017 | 0.02 | 2.12 | 0.88 | 2.12 | 0.88 | 1.98 | 1.04 |
| 2018 | -0.45 | -1.33 | -2.57 | -1.33 | -2.57 | -0.77 | -1.74 |
| 2019 | 0.11 | 2.67 | 1.65 | 2.67 | 1.65 | 2.37 | 1.61 |
| 2020 | 0.29 | 1.87 | 1.15 | 1.87 | 1.15 | 0.23 | -0.26 |
| 2021 | 0.19 | 0.87 | 0.22 | 0.87 | 0.22 | 0.67 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 72% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 8.32% against 8.55%).
- Against the market: long side 3.27% a year (Sharpe 0.41), short side 5.24% (Sharpe 0.69; positive = its names lagged the market); long share 38%. Raw: long 10.41%, short -1.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 3.25% | 0.56 | 0.23 |
| mid | 43% | 3.64% | 0.58 | 0.32 |
| high | 19% | 1.66% | 0.26 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.649% | 7.6% | 43 |
| AVII@2004-01-02 | SRPT | -0.619% | -7.2% | 226 |
| HRTX@2014-01-23 | HRTX | -0.536% | -6.3% | 103 |
| GME@2004-01-02 | GME | 0.513% | 6.0% | 32 |
| ARCT@2017-11-16 | ARCT | 0.382% | 4.5% | 31 |
| ITCI@2014-01-31 | ITCI | 0.379% | 4.4% | 69 |
| I@2013-04-18 | I | 0.359% | 4.2% | 30 |
| EBIX@2004-01-02 | EBIX | 0.340% | 4.0% | 119 |
| CLVS@2011-11-16 | CLVS | 0.324% | 3.8% | 133 |
| RTRX@2014-01-10 | TVTX | 0.317% | 3.7% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.08394 | 68.1% | 5.7128% | 6.7% |  |
| 2021-05-03 | NABI@2004-01-02 | VXRT | 0.18077 | -25.6% | -4.6284% | -5.4% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.11850 | 35.7% | -4.2260% | -4.9% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.08086 | -49.7% | -4.0172% | -4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02674 | 134.8% | 3.6050% | 4.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04425 | 77.5% | -3.4310% | -4.0% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.04699 | 72.0% | 3.3846% | 4.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.04449 | 67.9% | 3.0193% | 3.5% |  |
| 2021-08-04 | ARCT@2017-11-16 | ARCT | 0.11407 | -23.2% | -2.6417% | -3.1% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | -0.07913 | 32.6% | -2.5802% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.01 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **24,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
