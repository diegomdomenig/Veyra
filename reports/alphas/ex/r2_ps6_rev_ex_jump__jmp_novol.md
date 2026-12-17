# r2_ps6_rev_ex_jump__jmp_novol

Jump term alone without the volume condition (|z| > 3 on any volume), neutral elsewhere.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 18% / 26% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.00% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.26 |
| residual Sharpe after momentum and reversal | 0.73 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.20 |
| rank IC x 100 | -0.01 | -0.04 |
| IC t-stat | -0.16 | -0.46 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.75 |
| Sharpe, gross, best-net half-life | 0.04 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.73** | 0.07 | -0.83 | 0.23 |
| unsmoothed (h0) | 0.30 | 0.73 | 0.07 | -0.83 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.31 | 0.04 | 0.11 | -0.01 | -0.20 | 0.46 | 0.35 | 0.09 | 0.22 | -0.20 | -0.27 | -0.24 | -0.11 | 0.08 | 0.49 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.30 | -6.86% | 8.59% | 68.1% |
| 2 | -0.84 | 0.19 | -3.77% | 4.38% | 34.8% |
| 5 | -0.81 | 0.01 | -2.75% | 2.52% | 20.0% |
| 10 | -0.78 | -0.14 | -2.16% | 1.54% | 12.2% |
| 20 | -0.65 | -0.16 | -1.60% | 0.96% | 7.6% |
| 40 | -0.40 | -0.02 | -0.96% | 0.66% | 5.2% |
| 60 | -0.30 | 0.04 | -0.72% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.00 | 0.01 | -0.01 | -0.04 | -0.03 | -0.04 | -0.07 | -0.02 | 0.04 | 0.05 | 0.05 | 0.08 | 0.05 | -0.03 | -0.10 | -0.10 | -0.17 | -0.14 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -1.75 | -3.76 | -1.75 | -3.76 | -0.53 | -1.02 |
| 2013 | 0.12 | 2.63 | 0.08 | 2.63 | 0.08 | 1.99 | 1.44 |
| 2014 | 0.24 | 2.16 | 0.50 | 2.16 | 0.50 | 0.79 | 0.36 |
| 2015 | 0.17 | 1.39 | -0.26 | 1.39 | -0.26 | 0.88 | 0.51 |
| 2016 | 0.12 | 0.60 | -0.68 | 0.60 | -0.68 | -1.60 | -2.08 |
| 2017 | -0.04 | 0.19 | -1.31 | 0.19 | -1.31 | 0.67 | 0.25 |
| 2018 | -0.26 | -1.24 | -3.07 | -1.24 | -3.07 | 0.75 | 0.34 |
| 2019 | 0.24 | 0.18 | -1.37 | 0.18 | -1.37 | -0.31 | -0.70 |
| 2020 | -0.29 | 0.35 | -0.44 | 0.35 | -0.44 | -1.02 | -1.21 |
| 2021 | -0.00 | -0.58 | -1.69 | -0.58 | -1.69 | 0.64 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 130% of the gross P&L (18% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.55% against 1.97%).
- Against the market: long side 0.35% a year (Sharpe 0.07), short side 1.63% (Sharpe 0.34; positive = its names lagged the market); long share 18%. Raw: long 8.32%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.29% | 0.07 | 0.34 |
| mid | 9% | 0.18% | 0.04 | 0.34 |
| high | 76% | 1.51% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.498% | 25.2% | 60 |
| PRVB@2018-07-24 | PRVB | -0.362% | -18.3% | 32 |
| CLDR@2017-04-28 | CLDR | 0.309% | 15.7% | 78 |
| CRON@2018-02-27 | CRON | -0.285% | -14.4% | 50 |
| CCXI@2012-02-08 | CCXI | -0.279% | -14.1% | 31 |
| CVT@2013-08-09 | CVT | 0.230% | 11.7% | 19 |
| ATRA@2014-10-16 | ATRA | -0.226% | -11.5% | 97 |
| GME@2004-01-02 | GME | 0.220% | 11.1% | 147 |
| TRIP@2011-12-21 | TRIP | 0.202% | 10.3% | 200 |
| BLDP@2004-01-02 | BLDP | 0.198% | 10.0% | 36 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-11 | CRON@2018-02-27 | CRON | 0.19207 | -15.4% | -2.9608% | -15.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04161 | 57.0% | 2.3715% | 12.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.03527 | 65.4% | 2.3065% | 11.7% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.07968 | -28.7% | -2.2905% | -11.6% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.05801 | -38.4% | -2.2272% | -11.3% |  |
| 2020-05-26 | ATRA@2014-10-16 | ATRA | 0.09391 | -23.6% | -2.2131% | -11.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02826 | 73.9% | 2.0874% | 10.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01944 | 99.8% | -1.9394% | -9.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.02236 | 85.3% | 1.9075% | 9.7% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.02891 | -63.6% | 1.8381% | 9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.00 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **2,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
