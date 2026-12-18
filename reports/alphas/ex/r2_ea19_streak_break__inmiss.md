# r2_ea19_streak_break__inmiss

EA19 among misses only: a miss after K >= 4 beats scores -min(K, 8)/8, other misses 0, ranked among the names with a live miss; held 42 sessions: does a broken streak drift more than a miss without one?.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.20 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.08 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -230% / 29% / -210% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -1.17 |
| IC t-stat (Newey-West, 10 lags) | -3.24 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.20 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.01 | 0.03 |
| residual Sharpe after momentum and reversal | 0.20 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.11 |
| rank IC x 100 | -0.24 | -0.30 |
| IC t-stat | -3.24 | -3.26 |
| P&L t-stat, gross, unsmoothed | -0.03 | 0.10 |
| Sharpe, gross, best-net half-life | 0.17 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.17 | **0.20** | -0.06 | 0.02 | 0.02 |
| unsmoothed (h0) | -0.01 | 0.01 | -0.06 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.11 | 0.11 | -0.04 | 0.01 | 0.03 | -0.09 | -0.04 | -0.05 | -0.07 | 0.07 | 0.05 | -0.06 | 0.01 | -0.09 | 0.04 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.01 | -2.37% | 2.12% | 16.8% |
| 2 | -0.55 | -0.06 | -1.65% | 1.25% | 9.9% |
| 5 | -0.55 | -0.16 | -1.44% | 0.82% | 6.5% |
| 10 | -0.32 | 0.02 | -0.77% | 0.60% | 4.8% |
| 20 | -0.14 | 0.17 | -0.32% | 0.48% | 3.8% |
| 40 | -0.17 | 0.13 | -0.34% | 0.39% | 3.1% |
| 60 | -0.27 | 0.03 | -0.51% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.22 | -0.21 | -0.18 | -0.24 | -0.27 | -0.24 | -0.24 | -0.19 | -0.22 | -0.16 | -0.16 | -0.20 | -0.25 | -0.25 | -0.21 | -0.14 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.50 | -0.03 | -0.26 | -1.30 | -1.82 | -0.03 | -0.26 |
| 2014 | -0.06 | -1.12 | -1.57 | 1.47 | 0.51 | -1.12 | -1.57 |
| 2015 | -0.16 | -0.36 | -0.66 | -0.63 | -1.27 | -0.36 | -0.66 |
| 2016 | -0.05 | 0.80 | 0.46 | 0.49 | -0.21 | 0.80 | 0.46 |
| 2017 | -0.52 | -0.33 | -0.73 | -0.09 | -0.89 | -0.33 | -0.73 |
| 2018 | -0.02 | 1.27 | 0.92 | 1.35 | 0.54 | 1.27 | 0.92 |
| 2019 | -0.04 | 0.59 | 0.17 | 0.36 | -0.51 | 0.59 | 0.17 |
| 2020 | -0.47 | 0.86 | 0.56 | 0.42 | -0.13 | 0.86 | 0.56 |
| 2021 | -0.46 | -0.33 | -0.61 | -1.64 | -2.26 | -0.33 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.17

- Top 1% of name-days: -230% of the gross P&L (29% of the absolute contributions); top 10 names: -210%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.18% against 0.38%).
- Against the market: long side 0.23% a year (Sharpe 0.13), short side 0.14% (Sharpe 0.06; positive = its names lagged the market); long share 62%. Raw: long 6.49%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.03% | -0.02 | 0.27 |
| mid | 39% | 0.15% | 0.08 | 0.30 |
| high | 68% | 0.26% | 0.21 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRNT@2004-01-02 | VRNT | -0.191% | -50.7% | 2161 |
| OSUR@2004-01-02 | OSUR | -0.113% | -30.1% | 1174 |
| KLIC@2004-01-02 | KLIC | -0.092% | -24.5% | 2051 |
| PLCE@2004-01-02 | PLCE | -0.081% | -21.5% | 913 |
| STZ@2004-01-02 | STZ | -0.081% | -21.5% | 2141 |
| LPI@2011-12-15 | LPI | -0.078% | -20.7% | 1192 |
| TCB@2004-01-02 |  | -0.078% | -20.6% | 2034 |
| CVI@2007-10-23 | CVI | -0.076% | -20.3% | 1981 |
| AVM@2004-01-02 |  | 0.072% | 19.2% | 1717 |
| PTCT@2013-06-20 | PTCT | -0.071% | -18.9% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-06 | VRNT@2004-01-02 | VRNT | -0.34345 | 3.6% | -1.2533% | -33.2% |  |
| 2013-06-27 | VRNT@2004-01-02 | VRNT | -0.39006 | 3.1% | -1.1903% | -31.6% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | -0.37429 | -3.2% | 1.1814% | 31.3% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | -0.37553 | 2.7% | -1.0182% | -27.0% |  |
| 2013-07-02 | VRNT@2004-01-02 | VRNT | -0.33182 | -2.2% | 0.7399% | 19.6% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | -0.37083 | -1.8% | 0.6556% | 17.4% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00974 | 65.4% | -0.6372% | -16.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01476 | 42.6% | -0.6288% | -16.7% |  |
| 2013-06-13 | VRNT@2004-01-02 | VRNT | -0.37105 | 1.6% | -0.5786% | -15.3% |  |
| 2013-06-14 | VRNT@2004-01-02 | VRNT | -0.37366 | -1.5% | 0.5737% | 15.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 4030% of the gross P&L (21% of the absolute contributions); top 10 names: 2032%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.05% against -0.04%).
- Against the market: long side 0.25% a year (Sharpe 0.09), short side -0.28% (Sharpe -0.08; positive = its names lagged the market); long share -994%. Raw: long 6.51%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 606% | -0.22% | -0.09 | 0.27 |
| mid | -755% | 0.27% | 0.11 | 0.29 |
| high | 249% | -0.09% | -0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRNT@2004-01-02 | VRNT | -0.205% | 572.6% | 336 |
| TRUP@2014-07-18 | TRUP | -0.203% | 567.4% | 305 |
| JWN@2004-01-02 | JWN | 0.173% | -484.1% | 463 |
| KLIC@2004-01-02 | KLIC | -0.162% | 452.5% | 378 |
| PBYI@2012-10-19 | PBYI | -0.159% | 444.2% | 210 |
| OZRK@2004-01-02 | OZK | -0.157% | 438.0% | 168 |
| CVT@2013-08-09 | CVT | -0.154% | 430.8% | 42 |
| ADTN@2004-01-02 | ADTN | 0.153% | -427.3% | 126 |
| AER@2006-11-21 | AER | -0.149% | 416.4% | 208 |
| SHLM@2004-01-02 | SHLM | 0.135% | -379.0% | 255 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-07-20 | SHLM@2004-01-02 | SHLM | -0.11693 | -16.7% | 1.9551% | -547.5% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.03820 | 42.6% | -1.6274% | 455.7% |  |
| 2020-10-16 | PLCE@2004-01-02 | PLCE | -0.18237 | -8.5% | 1.5532% | -435.0% |  |
| 2018-10-24 | PPBI@2004-01-02 | PPBI | -0.13375 | -10.8% | 1.4451% | -404.7% |  |
| 2020-10-22 | JWN@2004-01-02 | JWN | 0.15833 | 9.0% | 1.4243% | -398.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02152 | 65.4% | -1.4074% | 394.1% |  |
| 2013-06-06 | VRNT@2004-01-02 | VRNT | -0.37387 | 3.6% | -1.3643% | 382.1% |  |
| 2018-01-18 | ADTN@2004-01-02 | ADTN | -0.11291 | -11.5% | 1.3028% | -364.8% |  |
| 2020-10-22 | PLCE@2004-01-02 | PLCE | -0.15833 | 7.7% | -1.2132% | 339.7% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | -0.38018 | -3.2% | 1.2000% | -336.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.11 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **49,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
