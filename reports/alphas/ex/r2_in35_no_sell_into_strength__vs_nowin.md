# r2_in35_no_sell_into_strength__vs_nowin

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) [dropped] the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 18% / -5% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.33 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -2.08% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.53% / -0.31% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | 0.08 |
| residual Sharpe after momentum and reversal | 0.13 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.07 |
| rank IC x 100 | -0.07 | -0.07 |
| IC t-stat | -1.35 | -1.29 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.26 |
| Sharpe, gross, best-net half-life | -0.30 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.42 |
| best-net half-life | 20 | 60 |
| style R² | 0.07 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.13** | -0.09 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.07 | 0.13 | -0.09 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.05 | -0.11 | -0.01 | 0.01 | -0.03 | -0.19 | -0.00 | -0.16 | 0.05 | 0.11 | 0.08 | 0.13 | 0.09 | -0.09 | 0.07 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.07 | -7.71% | 7.91% | 62.8% |
| 2 | -0.77 | -0.10 | -3.98% | 3.24% | 25.7% |
| 5 | -0.69 | -0.20 | -3.09% | 1.93% | 15.3% |
| 10 | -0.70 | -0.30 | -2.72% | 1.30% | 10.4% |
| 20 | -0.64 | -0.30 | -2.08% | 0.87% | 6.9% |
| 40 | -0.72 | -0.37 | -1.69% | 0.58% | 4.6% |
| 60 | -0.70 | -0.36 | -1.50% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.11 | -0.14 | -0.10 | -0.13 | -0.06 | -0.10 | -0.11 | -0.11 | -0.09 | -0.15 | -0.13 | -0.20 | -0.16 | -0.18 | -0.18 | -0.15 | -0.16 | -0.09 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.69 | -0.69 | 0.69 | -0.69 | 0.10 | -0.26 |
| 2013 | -0.09 | -0.52 | -2.25 | -0.52 | -2.25 | -1.62 | -1.99 |
| 2014 | 0.03 | 0.01 | -2.05 | 0.01 | -2.05 | 0.43 | -0.05 |
| 2015 | -0.26 | 0.12 | -1.88 | 0.12 | -1.88 | 0.43 | -0.02 |
| 2016 | 0.10 | -0.32 | -2.17 | -0.32 | -2.17 | 0.58 | 0.10 |
| 2017 | -0.13 | -1.17 | -2.71 | -1.17 | -2.71 | -0.55 | -0.93 |
| 2018 | 0.09 | 1.24 | -0.55 | 1.24 | -0.55 | 0.14 | -0.26 |
| 2019 | -0.17 | -0.37 | -1.97 | -0.37 | -1.97 | -0.56 | -0.98 |
| 2020 | 0.04 | 0.43 | -0.45 | 0.43 | -0.45 | -0.65 | -0.89 |
| 2021 | -0.22 | 0.47 | -0.40 | 0.47 | -0.40 | -0.40 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 17% of the gross P&L (18% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.34% against 0.43%).
- Against the market: long side -0.49% a year (Sharpe -0.08), short side 0.90% (Sharpe 0.18; positive = its names lagged the market); long share -117%. Raw: long 7.10%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 621% | 2.67% | 0.82 | 0.20 |
| mid | -388% | -1.67% | -0.43 | 0.29 |
| high | -133% | -0.57% | -0.15 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BHVN@2017-05-04 | BHVN | 0.657% | 152.7% | 67 |
| CARA@2014-01-31 | CARA | 0.469% | 108.9% | 33 |
| MW@2004-01-02 | TLRD | -0.423% | -98.3% | 123 |
| RUBI@2014-04-02 | MGNI | 0.373% | 86.6% | 5 |
| UCTT@2004-03-25 | UCTT | -0.317% | -73.7% | 68 |
| TRIP@2011-12-21 | TRIP | -0.305% | -71.0% | 33 |
| AAPL@2004-01-02 | AAPL | -0.251% | -58.4% | 325 |
| SPWRA@2008-09-30 | SPWR | -0.219% | -50.9% | 67 |
| CXO@2007-08-03 | CXO | -0.218% | -50.8% | 210 |
| TTGT@2007-05-17 | TTGT | 0.216% | 50.1% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.10409 | -32.2% | -3.3538% | -78.0% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.06701 | -45.4% | 3.0451% | 70.9% |  |
| 2020-02-07 | COLL@2015-05-07 | COLL | 0.11157 | 25.4% | 2.8304% | 65.9% |  |
| 2021-03-25 | TRIP@2011-12-21 | TRIP | 0.25007 | 11.1% | 2.7780% | 64.6% |  |
| 2021-02-18 | SPWRA@2008-09-30 | SPWR | 0.16304 | -16.7% | -2.7217% | -63.3% |  |
| 2021-03-22 | TRIP@2011-12-21 | TRIP | 0.25358 | -10.5% | -2.6673% | -62.1% |  |
| 2021-07-07 | BHVN@2017-05-04 | BHVN | 0.18101 | 13.6% | 2.4537% | 57.1% |  |
| 2021-03-24 | RUBI@2014-04-02 | MGNI | -0.14565 | -14.8% | 2.1545% | 50.1% |  |
| 2021-03-23 | TRIP@2011-12-21 | TRIP | 0.25043 | -8.0% | -2.0014% | -46.6% |  |
| 2021-03-26 | UCTT@2004-03-25 | UCTT | 0.19112 | 9.6% | 1.8354% | 42.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.20 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **74,419**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
