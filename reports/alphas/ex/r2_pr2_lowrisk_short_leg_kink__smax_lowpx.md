# r2_pr2_lowrisk_short_leg_kink__smax_lowpx

SMAX hinge among names priced below the universe median.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.95 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.10 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 16% / -7% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 9.5% |
| cost-model cost a year | 4.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 1.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.92 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.89 | 0.83 |
| residual Sharpe after momentum and reversal | 0.95 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.96 |
| rank IC x 100 | -0.11 | -0.15 |
| IC t-stat | -0.87 | -1.07 |
| P&L t-stat, gross, unsmoothed | 2.37 | 2.18 |
| Sharpe, gross, best-net half-life | 1.00 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.32 |
| best-net half-life | 10 | 10 |
| style R² | 0.23 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.07 | **0.95** | -0.09 | 0.20 | 0.13 |
| unsmoothed (h0) | 0.89 | 0.58 | -0.03 | 0.38 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.17 | 0.00 | -0.06 | 0.02 | 0.17 | -0.21 | -0.21 | 0.04 | -0.35 | 0.11 | 0.15 | 0.07 | 0.08 | 0.00 | 0.23 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.89 | -1.79% | 3.90% | 30.9% |
| 2 | 0.08 | 1.04 | 0.21% | 2.11% | 16.8% |
| 5 | 0.30 | 1.07 | 0.70% | 1.52% | 12.1% |
| 10 | 0.37 | 1.00 | 0.83% | 1.19% | 9.5% |
| 20 | 0.27 | 0.78 | 0.62% | 0.94% | 7.4% |
| 40 | 0.06 | 0.47 | 0.15% | 0.75% | 5.9% |
| 60 | -0.06 | 0.30 | -0.16% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.12 | -0.13 | -0.12 | -0.19 | -0.19 | -0.23 | -0.23 | -0.24 | -0.26 | -0.25 | -0.32 | -0.33 | -0.29 | -0.33 | -0.37 | -0.36 | -0.31 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.10 | 1.10 | 2.33 | -0.03 | 2.09 | 1.29 |
| 2013 | 0.12 | 0.05 | -0.99 | -1.29 | -3.68 | 0.15 | -0.71 |
| 2014 | -0.13 | 1.05 | 0.00 | 0.48 | -1.93 | 0.74 | -0.10 |
| 2015 | -0.37 | -0.91 | -1.84 | -0.11 | -2.25 | -0.70 | -1.42 |
| 2016 | 0.21 | 1.62 | 0.78 | 0.94 | -0.96 | 1.30 | 0.62 |
| 2017 | -0.06 | -0.05 | -0.84 | -0.70 | -2.52 | 0.09 | -0.57 |
| 2018 | -0.45 | 0.29 | -0.54 | 0.44 | -1.50 | 0.31 | -0.36 |
| 2019 | -0.15 | 1.27 | 0.48 | 1.98 | 0.02 | 0.91 | 0.26 |
| 2020 | 0.02 | 2.89 | 2.41 | 2.57 | 1.76 | 2.82 | 2.38 |
| 2021 | -0.56 | 1.00 | 0.33 | 0.35 | -1.13 | 1.19 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.07

- Top 1% of name-days: -32% of the gross P&L (16% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.47% against 2.47%).
- Against the market: long side 1.00% a year (Sharpe 0.45), short side 1.50% (Sharpe 0.59; positive = its names lagged the market); long share 40%. Raw: long 8.85%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.03% | 0.67 | 0.48 |
| mid | 36% | 0.89% | 0.68 | 0.33 |
| high | 22% | 0.55% | 0.49 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.079% | -3.2% | 2179 |
| TDSC@2004-01-02 | DDD | -0.072% | -2.9% | 2434 |
| RUBI@2014-04-02 | MGNI | -0.070% | -2.8% | 898 |
| ZGNX@2010-11-23 | ZGNX | -0.067% | -2.7% | 1528 |
| GME@2004-01-02 | GME | -0.066% | -2.7% | 2285 |
| SRNE@2013-10-25 | SRNE | 0.065% | 2.6% | 839 |
| ASPS@2009-08-10 | ASPS | 0.064% | 2.6% | 1475 |
| ARRY@2004-01-02 |  | -0.060% | -2.4% | 983 |
| STRP@2013-08-01 |  | 0.058% | 2.4% | 519 |
| ECYT@2011-02-04 |  | 0.057% | 2.3% | 939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00310 | 193.5% | -0.6007% | -2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00338 | 172.2% | -0.5825% | -2.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00394 | 74.1% | -0.2922% | -1.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00457 | -62.9% | 0.2876% | 1.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00325 | 84.4% | -0.2745% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00313 | 87.7% | -0.2742% | -1.1% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00385 | -68.8% | 0.2651% | 1.1% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00365 | 72.4% | 0.2641% | 1.1% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00462 | 56.9% | -0.2631% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00191 | 134.8% | -0.2578% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: -85% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.52% against 2.36%).
- Against the market: long side 0.68% a year (Sharpe 0.30), short side 1.71% (Sharpe 0.57; positive = its names lagged the market); long share 28%. Raw: long 8.52%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.84% | 0.51 | 0.48 |
| mid | 45% | 1.06% | 0.74 | 0.33 |
| high | 20% | 0.46% | 0.40 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.079% | -3.3% | 1340 |
| TDSC@2004-01-02 | DDD | -0.079% | -3.3% | 1866 |
| THC@2004-01-02 | THC | 0.078% | 3.3% | 1621 |
| CARA@2014-01-31 | CARA | 0.078% | 3.3% | 1336 |
| OSTK@2004-01-02 | OSTK | -0.073% | -3.1% | 1751 |
| PBYI@2012-10-19 | PBYI | 0.073% | 3.1% | 1002 |
| GME@2004-01-02 | GME | -0.069% | -2.9% | 1664 |
| PCR@2004-01-02 | TPC | 0.066% | 2.8% | 2517 |
| ARRY@2004-01-02 | ARRY | -0.064% | -2.7% | 957 |
| AEL@2004-01-02 | AEL | 0.062% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00357 | 172.2% | -0.6151% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00302 | 193.5% | -0.5835% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00217 | 230.9% | -0.5002% | -2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00308 | 112.4% | -0.3459% | -1.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00579 | 55.7% | -0.3223% | -1.4% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.00578 | -54.4% | 0.3143% | 1.3% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00407 | 72.4% | 0.2945% | 1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00335 | 87.7% | -0.2939% | -1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00300 | 98.0% | -0.2939% | -1.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00446 | 64.4% | -0.2868% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.05 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **8,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
