# r2_an32_pt_rev_own_prev__w10

As main over the last 10 sessions (short hold).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 24% / 37% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.93 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0086 / 3.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.85% / 0.35% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.21 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.01 |
| residual Sharpe after momentum and reversal | 0.53 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.25 |
| rank IC x 100 | 0.22 | 0.25 |
| IC t-stat | 3.93 | 3.78 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.02 |
| Sharpe, gross, best-net half-life | 0.44 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.53** | 0.61 | -0.32 | 0.16 |
| unsmoothed (h0) | 0.50 | 0.53 | 0.61 | -0.32 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.19 | 0.13 | 0.07 | -0.05 | -0.06 | 0.79 | 0.06 | 0.34 | 0.19 | -0.33 | -0.33 | -0.27 | -0.24 | 0.22 | 0.69 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.50 | -1.49% | 5.00% | 39.6% |
| 2 | -0.03 | 0.41 | -0.23% | 2.85% | 22.6% |
| 5 | 0.03 | 0.38 | 0.15% | 1.90% | 15.1% |
| 10 | 0.09 | 0.38 | 0.46% | 1.27% | 10.1% |
| 20 | 0.18 | 0.40 | 0.89% | 0.85% | 6.7% |
| 40 | 0.23 | 0.41 | 1.15% | 0.62% | 4.9% |
| 60 | 0.28 | 0.44 | 1.39% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.17 | 0.22 | 0.20 | 0.22 | 0.17 | 0.13 | 0.16 | 0.16 | 0.19 | 0.11 | 0.12 | 0.10 | 0.10 | 0.10 | 0.09 | 0.12 | 0.15 | 0.14 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.06 | -1.20 | 0.06 | -1.20 | 0.25 | 0.03 |
| 2013 | 0.21 | 1.66 | 0.68 | 1.66 | 0.68 | 1.49 | 1.28 |
| 2014 | 0.03 | 0.78 | -0.03 | 0.78 | -0.03 | 1.62 | 1.40 |
| 2015 | 0.19 | 0.75 | 0.00 | 0.75 | 0.00 | 0.59 | 0.44 |
| 2016 | 0.17 | 0.96 | 0.47 | 0.96 | 0.47 | -0.99 | -1.17 |
| 2017 | 0.13 | 0.11 | -0.27 | 0.11 | -0.27 | 1.12 | 0.93 |
| 2018 | 0.03 | -1.41 | -2.24 | -1.41 | -2.24 | 0.16 | -0.00 |
| 2019 | 0.21 | 0.99 | 0.08 | 0.99 | 0.08 | -0.86 | -1.02 |
| 2020 | 0.35 | 0.61 | -0.02 | 0.61 | -0.02 | 0.65 | 0.54 |
| 2021 | 0.50 | 0.46 | -0.50 | 0.46 | -0.50 | 1.13 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 6% of the gross P&L (24% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.93% against 3.74%).
- Against the market: long side 1.48% a year (Sharpe 0.26), short side 2.29% (Sharpe 0.42; positive = its names lagged the market); long share 39%. Raw: long 8.66%, short -4.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.68% | 0.24 | 0.12 |
| mid | -7% | -0.28% | -0.07 | 0.26 |
| high | 89% | 3.34% | 0.60 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.579% | 15.5% | 450 |
| AERI@2013-10-25 | AERI | -0.452% | -12.1% | 120 |
| ATW@2004-01-02 | ATW | -0.446% | -11.9% | 142 |
| GPRO@2014-06-26 | GPRO | 0.379% | 10.1% | 127 |
| ARIA@2004-01-02 | ARIA | 0.370% | 9.9% | 194 |
| NVDA@2004-01-02 | NVDA | 0.347% | 9.3% | 748 |
| WLL@2004-01-02 | WLL | 0.317% | 8.5% | 306 |
| NLNK@2011-11-11 | NLNK | -0.304% | -8.1% | 30 |
| TSLA@2010-06-29 | TSLA | 0.300% | 8.0% | 1065 |
| TDSC@2004-01-02 | DDD | 0.295% | 7.9% | 303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.11124 | 73.9% | 8.2155% | 22.0% |  |
| 2016-10-27 | GRPN@2011-11-04 | GRPN | 0.16867 | -22.1% | -3.7198% | -10.0% |  |
| 2016-11-30 | ATW@2004-01-02 | ATW | -0.14918 | 21.0% | -3.1286% | -8.4% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.06644 | -37.5% | -2.4945% | -6.7% |  |
| 2016-07-05 | WLL@2004-01-02 | WLL | -0.19527 | -12.6% | 2.4662% | 6.6% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.05124 | 44.9% | 2.3002% | 6.2% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.06819 | -32.2% | -2.1972% | -5.9% |  |
| 2016-08-05 | PTCT@2013-06-20 | PTCT | -0.06723 | 27.6% | -1.8547% | -5.0% |  |
| 2017-03-07 | XLRN@2013-09-19 | XLRN | -0.23121 | -7.9% | 1.8371% | 4.9% |  |
| 2015-09-21 | AERI@2013-10-25 | AERI | 0.14810 | -12.1% | -1.7854% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.29 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **90,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
