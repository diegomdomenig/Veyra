# r2_fs29_cover_vs_bs_gap__dec_vs0

-X among filers in the 42-session hold with X < -0.3% or |X| < 0.03% only: falling counts against unchanged counts (names outside at 0).

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 16% / 2% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.45 |
| residual Sharpe after momentum and reversal | 0.66 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.51 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.83 | 0.78 |
| P&L t-stat, gross, unsmoothed | 1.86 | 1.53 |
| Sharpe, gross, best-net half-life | 0.49 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.16 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.66** | -0.11 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.58 | 0.66 | -0.11 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.16 | 0.06 | -0.04 | -0.03 | -0.28 | 0.02 | -0.22 | 0.03 | 0.22 | 0.23 | 0.23 | 0.19 | -0.21 | 0.16 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.58 | -0.82% | 2.12% | 16.8% |
| 2 | -0.21 | 0.45 | -0.50% | 1.30% | 10.3% |
| 5 | -0.03 | 0.52 | -0.06% | 0.87% | 6.9% |
| 10 | 0.04 | 0.49 | 0.07% | 0.61% | 4.9% |
| 20 | -0.01 | 0.38 | -0.02% | 0.47% | 3.7% |
| 40 | -0.15 | 0.20 | -0.27% | 0.38% | 3.0% |
| 60 | -0.21 | 0.11 | -0.39% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.00 | -0.00 | 0.01 | 0.00 | 0.00 | 0.03 | 0.03 | 0.01 | -0.01 | -0.01 | 0.01 | 0.01 | -0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.12 | 0.35 | 1.12 | 0.35 | 0.60 | 0.17 |
| 2013 | 0.20 | 1.14 | 0.22 | 1.14 | 0.22 | 1.04 | 0.46 |
| 2014 | 0.07 | -0.67 | -1.80 | -0.67 | -1.80 | 0.34 | -0.17 |
| 2015 | 0.05 | 1.44 | 0.69 | 1.44 | 0.69 | 0.71 | 0.31 |
| 2016 | 0.04 | 0.45 | -0.50 | 0.45 | -0.50 | 1.04 | 0.58 |
| 2017 | 0.11 | 0.49 | -0.55 | 0.49 | -0.55 | -0.38 | -0.95 |
| 2018 | 0.26 | 0.06 | -0.87 | 0.06 | -0.87 | 0.82 | 0.35 |
| 2019 | -0.19 | -1.31 | -2.23 | -1.31 | -2.23 | -0.56 | -0.97 |
| 2020 | -0.13 | 1.24 | 0.45 | 1.24 | 0.45 | -0.35 | -0.75 |
| 2021 | 0.01 | 0.99 | 0.19 | 0.99 | 0.19 | 1.73 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 63% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.64% against 1.55%).
- Against the market: long side 1.60% a year (Sharpe 0.69), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 104%. Raw: long 9.47%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.25% | -0.14 | 0.34 |
| mid | 55% | 0.85% | 0.48 | 0.33 |
| high | 61% | 0.94% | 0.61 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAKE@2004-01-02 | LAKE | 0.172% | 11.1% | 179 |
| AAPL@2004-01-02 | AAPL | -0.152% | -9.8% | 630 |
| CAMP@2004-01-02 | CAMP | -0.149% | -9.6% | 504 |
| OVTI@2004-01-02 | OVTI | 0.145% | 9.4% | 239 |
| HPQ@2004-01-02 | HPQ | 0.139% | 9.0% | 414 |
| CCXI@2012-02-08 | CCXI | -0.132% | -8.6% | 84 |
| EXPR@2010-05-13 | EXPR | 0.124% | 8.0% | 905 |
| HELE@2004-01-02 | HELE | -0.119% | -7.7% | 798 |
| HQY@2014-07-31 | HQY | -0.117% | -7.6% | 308 |
| FFIV@2004-01-02 | FFIV | 0.115% | 7.4% | 1092 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01365 | 96.0% | -1.3096% | -8.5% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.01281 | 57.2% | 0.7329% | 4.7% |  |
| 2015-07-14 | VNCE@2013-11-22 | VNCE | -0.03912 | -18.7% | 0.7327% | 4.7% |  |
| 2018-02-01 | GES@2004-01-02 | GES | 0.04032 | -17.7% | -0.7155% | -4.6% |  |
| 2015-10-12 | ZFGN@2014-06-19 | ZFGN | -0.01978 | -35.6% | 0.7043% | 4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00348 | 199.7% | 0.6951% | 4.5% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.01334 | 47.5% | -0.6340% | -4.1% |  |
| 2012-02-01 | OVTI@2004-01-02 | OVTI | 0.06076 | 10.2% | 0.6208% | 4.0% |  |
| 2012-02-03 | OCZ@2010-04-23 | OCZ | -0.04415 | 14.0% | -0.6192% | -4.0% |  |
| 2015-10-13 | ZFGN@2014-06-19 | ZFGN | -0.01956 | -28.9% | 0.5652% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.00 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **11,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
