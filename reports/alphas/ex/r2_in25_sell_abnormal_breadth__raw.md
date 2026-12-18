# r2_in25_sell_abnormal_breadth__raw

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); control for the doubt clause: the raw count, -NS, on the same names (those with a baseline); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.10 / 1.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 10% / -35% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.57 |
| residual Sharpe after momentum and reversal | 1.10 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.47 |
| rank IC x 100 | -0.07 | -0.23 |
| IC t-stat | -1.11 | -3.00 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.78 |
| Sharpe, gross, best-net half-life | 0.53 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.50 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **1.10** | -0.20 | 0.01 | 0.49 |
| unsmoothed (h0) | 0.53 | 1.10 | -0.20 | 0.01 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.12 | -0.11 | -0.03 | 0.04 | 0.09 | -0.64 | -0.00 | -0.34 | -0.15 | 0.31 | 0.32 | 0.19 | 0.26 | -0.24 | 0.50 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.53 | -0.14% | 0.57% | 4.5% |
| 2 | -0.15 | 0.39 | -0.19% | 0.45% | 3.6% |
| 5 | -0.17 | 0.32 | -0.23% | 0.41% | 3.3% |
| 10 | -0.23 | 0.23 | -0.32% | 0.38% | 3.0% |
| 20 | -0.32 | 0.09 | -0.46% | 0.35% | 2.8% |
| 40 | -0.37 | -0.00 | -0.57% | 0.31% | 2.5% |
| 60 | -0.39 | -0.04 | -0.60% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.10 | -0.12 | -0.12 | -0.11 | -0.12 | -0.12 | -0.12 | -0.11 | -0.09 | -0.08 | -0.08 | -0.07 | -0.08 | -0.07 | -0.08 | -0.09 | -0.09 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.55 | 0.69 | 1.55 | 0.69 | 1.55 | 0.69 |
| 2013 | -0.03 | 1.27 | 0.27 | 1.27 | 0.27 | 1.27 | 0.27 |
| 2014 | 0.02 | 0.30 | -0.59 | 0.30 | -0.59 | 0.30 | -0.59 |
| 2015 | -0.22 | -0.52 | -1.16 | -0.52 | -1.16 | -0.52 | -1.16 |
| 2016 | -0.05 | 2.31 | 1.56 | 2.31 | 1.56 | 2.31 | 1.56 |
| 2017 | -0.25 | 0.33 | -0.40 | 0.33 | -0.40 | 0.33 | -0.40 |
| 2018 | -0.28 | 0.01 | -0.67 | 0.01 | -0.67 | 0.01 | -0.67 |
| 2019 | 0.34 | 1.84 | 1.21 | 1.84 | 1.21 | 1.84 | 1.21 |
| 2020 | -0.12 | -0.32 | -0.74 | -0.32 | -0.74 | -0.32 | -0.74 |
| 2021 | -0.36 | 0.11 | -0.47 | 0.11 | -0.47 | 0.11 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 31% of the gross P&L (10% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.57% against 0.68%).
- Against the market: long side 0.38% a year (Sharpe 0.58), short side 0.31% (Sharpe 0.27; positive = its names lagged the market); long share 55%. Raw: long 8.24%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 0.64% | 1.06 | 0.31 |
| mid | 14% | 0.09% | 0.13 | 0.32 |
| high | -8% | -0.06% | -0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | -0.051% | -7.6% | 2517 |
| GME@2004-01-02 | GME | -0.051% | -7.5% | 2285 |
| DXCM@2005-04-14 | DXCM | -0.038% | -5.7% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.033% | -4.9% | 2517 |
| CDIS@2004-01-02 | HLX | 0.033% | 4.9% | 1968 |
| ABG@2004-01-02 | ABG | -0.033% | -4.9% | 2517 |
| FIVN@2014-04-04 | FIVN | -0.033% | -4.9% | 1300 |
| RUBI@2014-04-02 | MGNI | -0.031% | -4.6% | 714 |
| OIS@2004-01-02 | OIS | 0.030% | 4.4% | 2075 |
| LPSN@2004-01-02 | LPSN | -0.030% | -4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00134 | 134.8% | -0.1813% | -2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00090 | 199.7% | -0.1790% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00135 | 92.7% | -0.1247% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00117 | 103.9% | -0.1212% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00070 | 168.1% | -0.1176% | -1.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00107 | -87.3% | 0.0936% | 1.4% | yes |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00102 | 85.2% | -0.0870% | -1.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00127 | 67.9% | -0.0863% | -1.3% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00144 | 59.0% | -0.0851% | -1.3% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00141 | 58.7% | -0.0829% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.12 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **51,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
