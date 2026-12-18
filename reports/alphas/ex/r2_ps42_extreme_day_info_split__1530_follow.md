# r2_ps42_extreme_day_info_split__1530_follow

__1530, high-info events only (info > 0.5: follow).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 16% / -16% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / -0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.59 |
| residual Sharpe after momentum and reversal | 0.37 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.66 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 0.87 | 1.74 |
| P&L t-stat, gross, unsmoothed | 0.99 | 1.81 |
| Sharpe, gross, best-net half-life | 0.26 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.37** | 0.13 | -0.20 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.37 | 0.13 | -0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.07 | 0.04 | 0.01 | -0.09 | 0.60 | 0.03 | 0.18 | 0.24 | -0.24 | -0.23 | -0.17 | -0.19 | 0.14 | 0.44 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.32 | -6.24% | 8.74% | 69.4% |
| 2 | -0.65 | 0.10 | -3.85% | 4.23% | 33.6% |
| 5 | -0.87 | -0.24 | -3.44% | 2.26% | 17.9% |
| 10 | -0.65 | -0.13 | -1.96% | 1.33% | 10.6% |
| 20 | -0.46 | -0.01 | -1.07% | 0.80% | 6.3% |
| 40 | -0.18 | 0.19 | -0.38% | 0.55% | 4.3% |
| 60 | -0.08 | 0.26 | -0.16% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.01 | 0.04 | 0.04 | 0.09 | 0.12 | 0.11 | 0.04 | 0.06 | 0.06 | 0.06 | 0.02 | 0.08 | 0.10 | 0.01 | -0.07 | -0.08 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -0.66 | -2.01 | -0.66 | -2.01 | -0.19 | -0.55 |
| 2013 | 0.40 | 3.09 | 1.66 | 3.09 | 1.66 | 0.26 | -0.19 |
| 2014 | 0.07 | 2.17 | 0.80 | 2.17 | 0.80 | 0.23 | -0.18 |
| 2015 | 0.04 | 0.09 | -1.11 | 0.09 | -1.11 | 0.45 | 0.11 |
| 2016 | 0.02 | 0.52 | -0.67 | 0.52 | -0.67 | -0.77 | -1.14 |
| 2017 | 0.33 | 0.69 | -0.38 | 0.69 | -0.38 | 1.50 | 1.15 |
| 2018 | -0.27 | -1.87 | -2.99 | -1.87 | -2.99 | 0.72 | 0.39 |
| 2019 | 0.08 | 0.19 | -0.93 | 0.19 | -0.93 | -0.53 | -0.86 |
| 2020 | 0.13 | 0.85 | 0.09 | 0.85 | 0.09 | -0.75 | -1.04 |
| 2021 | 0.09 | -0.74 | -1.35 | -0.74 | -1.35 | 1.58 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 14% of the gross P&L (16% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 3.14% against 2.70%).
- Against the market: long side 1.68% a year (Sharpe 0.27), short side 1.02% (Sharpe 0.15; positive = its names lagged the market); long share 62%. Raw: long 5.78%, short -3.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.38% | 0.28 | 0.25 |
| mid | -32% | -0.86% | -0.15 | 0.29 |
| high | 81% | 2.17% | 0.50 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.507% | 18.8% | 39 |
| ESPR@2013-06-26 | ESPR | -0.396% | -14.6% | 79 |
| FIZ@2004-01-02 | FIZZ | -0.347% | -12.8% | 42 |
| JVA@2005-05-03 | JVA | 0.295% | 10.9% | 21 |
| BLUE@2013-06-19 | BLUE | 0.291% | 10.8% | 58 |
| MRTX@2013-07-15 | MRTX | 0.270% | 10.0% | 49 |
| FOLD@2007-05-31 | FOLD | -0.267% | -9.9% | 31 |
| DSW@2005-06-29 | DBI | -0.260% | -9.6% | 112 |
| SGH@2017-05-24 | SGH | -0.259% | -9.6% | 34 |
| SSYS@2004-01-02 | SSYS | -0.258% | -9.6% | 128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-21 | NVAX@2004-01-02 | NVAX | 0.10815 | 32.9% | 3.5555% | 13.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.05113 | 67.9% | 3.4703% | 12.9% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.10948 | -28.7% | -3.1470% | -11.7% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.07311 | 40.2% | -2.9372% | -10.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.03892 | 74.1% | -2.8859% | -10.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.04202 | -60.0% | -2.5214% | -9.3% |  |
| 2021-01-28 | GME@2004-01-02 | GME | 0.05453 | -44.3% | -2.4152% | -9.0% |  |
| 2017-07-13 | ALDR@2014-05-08 | ALDR | -0.13101 | 18.0% | -2.3614% | -8.8% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.03238 | 72.4% | 2.3440% | 8.7% |  |
| 2021-09-14 | MWK@2019-06-12 | ATER | 0.05534 | -39.0% | -2.1607% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.01 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **37,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
