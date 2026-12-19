# r2_in35_no_sell_into_strength__vs_np

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale without a 10b5-1 flag is known in the last 40 sessions, -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 14% / 85% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.06 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / -1.15% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.12 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.14 | 0.11 |
| residual Sharpe after momentum and reversal | 0.20 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.12 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.35 | 0.20 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.38 |
| Sharpe, gross, best-net half-life | 0.13 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.10 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.20** | -0.02 | -0.07 | 0.00 |
| unsmoothed (h0) | 0.14 | 0.20 | -0.02 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.09 | -0.02 | -0.01 | 0.04 | 0.02 | -0.07 | 0.00 | -0.07 | 0.06 | 0.03 | 0.03 | 0.03 | 0.04 | -0.04 | 0.03 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | 0.14 | -4.13% | 4.57% | 36.3% |
| 2 | -0.51 | 0.08 | -2.03% | 2.20% | 17.5% |
| 5 | -0.38 | 0.05 | -1.50% | 1.52% | 12.0% |
| 10 | -0.35 | -0.01 | -1.48% | 1.23% | 9.8% |
| 20 | -0.13 | 0.13 | -0.49% | 0.76% | 6.0% |
| 40 | -0.32 | -0.11 | -1.22% | 0.54% | 4.3% |
| 60 | -0.39 | -0.20 | -1.45% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.04 | -0.02 | -0.07 | -0.02 | -0.02 | -0.00 | 0.03 | 0.02 | 0.03 | 0.00 | -0.01 | -0.00 | 0.02 | -0.01 | 0.02 | -0.06 | -0.04 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.52 | 0.27 | 1.52 | 0.27 | 0.31 | -0.06 |
| 2013 | -0.16 | -0.63 | -1.75 | -0.63 | -1.75 | 0.49 | 0.23 |
| 2014 | 0.06 | -0.31 | -1.84 | -0.31 | -1.84 | 0.93 | 0.54 |
| 2015 | -0.10 | -0.09 | -1.59 | -0.09 | -1.59 | 2.06 | 1.67 |
| 2016 | 0.17 | 1.09 | -0.49 | 1.09 | -0.49 | 0.03 | -0.28 |
| 2017 | 0.20 | 1.14 | -0.24 | 1.14 | -0.24 | -0.94 | -1.23 |
| 2018 | -0.08 | -1.04 | -2.34 | -1.04 | -2.34 | 1.15 | 0.89 |
| 2019 | -0.06 | 0.03 | -1.34 | 0.03 | -1.34 | -0.79 | -1.09 |
| 2020 | 0.03 | 0.16 | -0.38 | 0.16 | -0.38 | -0.36 | -0.52 |
| 2021 | 0.25 | 0.44 | -0.50 | 0.44 | -0.50 | -0.45 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 95% of the gross P&L (14% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.56% against 0.56%).
- Against the market: long side -1.97% a year (Sharpe -0.43), short side 2.57% (Sharpe 0.61; positive = its names lagged the market); long share -332%. Raw: long 1.51%, short -0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.47% | 0.18 | 0.10 |
| mid | -11% | -0.06% | -0.02 | 0.14 |
| high | 28% | 0.16% | 0.06 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAM@2004-01-02 | SAM | 0.402% | 72.1% | 35 |
| TTGT@2007-05-17 | TTGT | -0.399% | -71.5% | 10 |
| ITRI@2004-01-02 | ITRI | 0.262% | 47.0% | 10 |
| A@2004-01-02 | A | -0.254% | -45.5% | 87 |
| FRX@2004-01-02 | FRX | 0.248% | 44.5% | 43 |
| AMCC@2004-01-02 | AMCC | 0.240% | 43.0% | 21 |
| TDSC@2004-01-02 | DDD | -0.229% | -41.1% | 56 |
| SLXP@2004-01-02 | SLXP | 0.213% | 38.1% | 53 |
| ASBC@2004-01-02 | ASB | -0.209% | -37.5% | 8 |
| IPGP@2006-12-13 | IPGP | 0.201% | 36.1% | 76 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | TTGT@2007-05-17 | TTGT | 0.23909 | -16.4% | -3.9180% | -70.3% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.09749 | 17.9% | 1.7488% | 31.4% |  |
| 2021-11-22 | PI@2016-07-21 | PI | -0.28364 | -5.6% | 1.5887% | 28.5% |  |
| 2017-06-09 | RNG@2013-09-27 | RNG | 0.20542 | -7.6% | -1.5554% | -27.9% |  |
| 2013-06-14 | MYGN@2004-01-02 | MYGN | -0.10719 | -13.8% | 1.4801% | 26.6% |  |
| 2020-06-11 | ASBC@2004-01-02 | ASB | 0.15942 | -8.8% | -1.4008% | -25.1% |  |
| 2020-06-11 | CATY@2004-01-02 | CATY | -0.13150 | -10.1% | 1.3284% | 23.8% |  |
| 2021-11-18 | AEHR@2004-01-02 | AEHR | -0.08327 | -15.7% | 1.3036% | 23.4% |  |
| 2014-10-16 | SWN@2004-01-02 | SWN | 0.12370 | -10.4% | -1.2893% | -23.1% |  |
| 2019-09-24 | NEOG@2004-01-02 | NEOG | -0.11174 | -11.5% | 1.2887% | 23.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.04 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **74,531**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
