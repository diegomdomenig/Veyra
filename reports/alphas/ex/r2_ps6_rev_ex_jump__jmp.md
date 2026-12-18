# r2_ps6_rev_ex_jump__jmp

Jump term alone: + sum of z over jump days of the last 5, neutral for names without a jump (does the heavy-volume jump drift or revert?).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 18% / -16% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.17% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.30 |
| residual Sharpe after momentum and reversal | 0.49 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.31 |
| rank IC x 100 | -0.02 | 0.00 |
| IC t-stat | -0.36 | 0.08 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.90 |
| Sharpe, gross, best-net half-life | 0.23 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.49** | 0.14 | -0.71 | 0.11 |
| unsmoothed (h0) | 0.23 | 0.49 | 0.14 | -0.71 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.25 | 0.08 | 0.04 | -0.00 | -0.11 | 0.58 | 0.12 | 0.15 | 0.26 | -0.24 | -0.28 | -0.19 | -0.23 | 0.10 | 0.46 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.23 | -7.18% | 8.86% | 70.3% |
| 2 | -0.88 | 0.03 | -4.57% | 4.48% | 35.5% |
| 5 | -0.85 | -0.06 | -3.01% | 2.53% | 20.1% |
| 10 | -0.82 | -0.15 | -2.18% | 1.52% | 12.1% |
| 20 | -0.63 | -0.10 | -1.41% | 0.93% | 7.4% |
| 40 | -0.31 | 0.11 | -0.66% | 0.63% | 5.0% |
| 60 | -0.14 | 0.23 | -0.30% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | 0.02 | -0.01 | -0.01 | -0.01 | 0.02 | -0.03 | 0.02 | 0.05 | 0.05 | 0.04 | 0.08 | 0.04 | -0.04 | -0.06 | -0.09 | -0.11 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | -1.20 | -2.79 | -1.20 | -2.79 | -0.38 | -0.82 |
| 2013 | 0.21 | 3.02 | 1.00 | 3.02 | 1.00 | 1.02 | 0.52 |
| 2014 | -0.01 | 1.10 | -0.35 | 1.10 | -0.35 | 0.76 | 0.37 |
| 2015 | 0.26 | 1.84 | 0.33 | 1.84 | 0.33 | 0.92 | 0.56 |
| 2016 | -0.03 | -0.15 | -1.39 | -0.15 | -1.39 | -1.19 | -1.60 |
| 2017 | 0.02 | 0.20 | -1.37 | 0.20 | -1.37 | 0.60 | 0.21 |
| 2018 | -0.26 | -0.95 | -2.53 | -0.95 | -2.53 | 1.22 | 0.84 |
| 2019 | 0.07 | -0.21 | -1.52 | -0.21 | -1.52 | -0.41 | -0.78 |
| 2020 | -0.04 | 0.84 | 0.26 | 0.84 | 0.26 | -0.83 | -1.13 |
| 2021 | 0.01 | -1.04 | -1.91 | -1.04 | -1.91 | 0.85 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 137% of the gross P&L (18% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 2.23% against 1.92%).
- Against the market: long side 0.75% a year (Sharpe 0.12), short side 1.27% (Sharpe 0.20; positive = its names lagged the market); long share 37%. Raw: long 8.62%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.59% | 0.12 | 0.33 |
| mid | 29% | 0.55% | 0.09 | 0.35 |
| high | 41% | 0.78% | 0.22 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | -0.918% | -47.8% | 67 |
| RETA@2016-05-26 | RETA | 0.720% | 37.5% | 54 |
| CCXI@2012-02-08 | CCXI | -0.337% | -17.6% | 18 |
| CRON@2018-02-27 | CRON | -0.323% | -16.8% | 44 |
| WVE@2015-11-11 | WVE | 0.323% | 16.8% | 54 |
| KRYS@2017-09-20 | KRYS | -0.309% | -16.1% | 14 |
| TRIP@2011-12-21 | TRIP | 0.293% | 15.2% | 149 |
| PRVB@2018-07-24 | PRVB | -0.284% | -14.8% | 40 |
| AVN@2004-01-02 | AVNR | 0.276% | 14.4% | 15 |
| TDSC@2004-01-02 | DDD | 0.253% | 13.1% | 198 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.10389 | 99.8% | -10.3673% | -54.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.02989 | 121.7% | -3.6357% | -18.9% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | 0.21316 | -15.4% | -3.2859% | -17.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05558 | 57.0% | 3.1676% | 16.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.02845 | 96.0% | -2.7299% | -14.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.03100 | 85.3% | 2.6450% | 13.8% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.09047 | -28.7% | -2.6006% | -13.6% |  |
| 2021-12-03 | ESPR@2013-06-26 | ESPR | -0.05397 | -41.5% | 2.2381% | 11.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.03303 | 65.4% | 2.1603% | 11.3% |  |
| 2020-05-26 | ATRA@2014-10-16 | ATRA | 0.09060 | -23.6% | -2.1351% | -11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.04 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **9,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
