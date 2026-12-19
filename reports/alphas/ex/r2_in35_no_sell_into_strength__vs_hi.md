# r2_in35_no_sell_into_strength__vs_hi

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is; (ii) replaced by: the log total return index at t - 1 within 3% of its high over the 252 sessions before t.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 570% / 22% / 288% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -1.10 |
| IC t-stat (Newey-West, 10 lags) | -3.27 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.02 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / -0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.44.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | 0.28 |
| residual Sharpe after momentum and reversal | 0.06 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.28 |
| rank IC x 100 | -0.18 | -0.14 |
| IC t-stat | -3.27 | -2.03 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.86 |
| Sharpe, gross, best-net half-life | -0.31 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.60 |
| best-net half-life | 60 | 5 |
| style R² | 0.11 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.06** | -0.03 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.07 | 0.06 | -0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.08 | -0.07 | -0.09 | 0.08 | 0.07 | -0.23 | -0.02 | -0.17 | 0.02 | 0.13 | 0.11 | 0.13 | 0.11 | -0.07 | 0.11 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 0.07 | -7.75% | 7.79% | 61.8% |
| 2 | -1.02 | -0.00 | -3.43% | 3.19% | 25.3% |
| 5 | -0.94 | -0.20 | -2.62% | 1.81% | 14.4% |
| 10 | -0.96 | -0.38 | -2.39% | 1.20% | 9.5% |
| 20 | -0.99 | -0.53 | -2.20% | 0.78% | 6.2% |
| 40 | -0.76 | -0.33 | -1.34% | 0.52% | 4.1% |
| 60 | -0.73 | -0.31 | -1.18% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.11 | -0.17 | -0.18 | -0.18 | -0.13 | -0.18 | -0.20 | -0.21 | -0.17 | -0.17 | -0.16 | -0.14 | -0.12 | -0.20 | -0.14 | -0.13 | -0.09 | -0.17 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.99 | -1.50 | 0.99 | -1.50 | -0.18 | -0.69 |
| 2013 | -0.37 | 0.42 | -2.09 | 0.42 | -2.09 | 0.28 | -0.30 |
| 2014 | -0.14 | 0.87 | -1.98 | 0.87 | -1.98 | 1.29 | 0.78 |
| 2015 | -0.40 | 1.99 | -0.60 | 1.99 | -0.60 | -1.22 | -1.63 |
| 2016 | -0.14 | 0.28 | -1.45 | 0.28 | -1.45 | 0.43 | -0.02 |
| 2017 | -0.03 | -0.11 | -2.13 | -0.11 | -2.13 | -0.93 | -1.44 |
| 2018 | -0.30 | -1.20 | -3.21 | -1.20 | -3.21 | -0.33 | -0.70 |
| 2019 | -0.05 | 0.25 | -1.95 | 0.25 | -1.95 | -1.17 | -1.54 |
| 2020 | -0.12 | -1.84 | -3.35 | -1.84 | -3.35 | -0.14 | -0.44 |
| 2021 | -0.06 | -0.01 | -1.85 | -0.01 | -1.85 | -0.71 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 570% of the gross P&L (22% of the absolute contributions); top 10 names: 288%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.26% against 0.26%).
- Against the market: long side 0.31% a year (Sharpe 0.06), short side -0.09% (Sharpe -0.02; positive = its names lagged the market); long share 139%. Raw: long 4.53%, short -4.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -322% | -0.83% | -0.37 | 0.17 |
| mid | 339% | 0.87% | 0.32 | 0.25 |
| high | 83% | 0.21% | 0.08 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.273% | 106.4% | 9 |
| NDSN@2004-01-02 | NDSN | -0.242% | -94.3% | 314 |
| SUP@2004-01-02 | SUP | 0.231% | 90.0% | 84 |
| LOGM@2009-07-01 | LOGM | -0.230% | -89.4% | 138 |
| AFG@2004-01-02 | AFG | -0.222% | -86.5% | 636 |
| ADS@2004-01-02 | ADS | 0.204% | 79.6% | 286 |
| BIO@2004-01-02 | BIO | 0.199% | 77.3% | 189 |
| INCY@2004-01-02 | INCY | 0.178% | 69.1% | 104 |
| POOL@2004-01-02 | POOL | 0.174% | 67.9% | 500 |
| ENV@2010-07-29 | ENV | 0.173% | 67.4% | 162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-19 | SUP@2004-01-02 | SUP | 0.18334 | 12.8% | 2.3407% | 91.2% |  |
| 2020-09-11 | MMSI@2004-01-02 | MMSI | 0.17095 | -10.6% | -1.8145% | -70.7% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | 0.05172 | 33.5% | 1.7317% | 67.5% |  |
| 2016-11-10 | CAG@2004-01-02 | CAG | 0.05406 | -28.3% | -1.5301% | -59.6% |  |
| 2020-06-11 | FN@2010-06-25 | FN | 0.16851 | -8.8% | -1.4849% | -57.9% |  |
| 2018-07-27 | EBIX@2004-01-02 | EBIX | 0.41167 | -3.6% | -1.4615% | -57.0% |  |
| 2018-10-01 | SERV@2014-06-26 | SERV | 0.04092 | -34.3% | -1.4039% | -54.7% |  |
| 2021-05-12 | SIVB@2004-01-02 | SIVB | 0.21604 | -6.3% | -1.3553% | -52.8% |  |
| 2018-07-30 | EBIX@2004-01-02 | EBIX | 0.40822 | -3.3% | -1.3524% | -52.7% |  |
| 2020-05-26 | ROK@2004-01-02 | ROK | -0.18422 | 6.8% | -1.2492% | -48.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.17 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **74,587**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
