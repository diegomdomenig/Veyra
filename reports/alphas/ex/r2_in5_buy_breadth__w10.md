# r2_in5_buy_breadth__w10

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; score NB / sqrt(ROSTER + 1) where NB >= 2; W = 10 sessions (variant a).

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.11 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1096% / 41% / -14% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.82% / -0.16% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.11 | 0.12 |
| residual Sharpe after momentum and reversal | -0.11 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.15 |
| rank IC x 100 | -0.00 | -0.01 |
| IC t-stat | -0.01 | -0.07 |
| P&L t-stat, gross, unsmoothed | -0.34 | 0.36 |
| Sharpe, gross, best-net half-life | -0.40 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.29 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.11 | **-0.11** | -0.08 | 0.05 | 0.05 |
| unsmoothed (h0) | -0.11 | -0.11 | -0.08 | 0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.18 | -0.18 | -0.08 | 0.05 | -0.01 | -0.49 | -0.11 | -0.33 | -0.03 | 0.32 | 0.39 | 0.34 | 0.42 | -0.19 | 0.44 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | -0.11 | -2.08% | 1.75% | 13.9% |
| 2 | -1.11 | -0.43 | -2.23% | 1.24% | 9.8% |
| 5 | -1.08 | -0.52 | -2.26% | 1.04% | 8.2% |
| 10 | -0.95 | -0.44 | -2.16% | 0.96% | 7.6% |
| 20 | -0.72 | -0.39 | -1.78% | 0.57% | 4.6% |
| 40 | -0.66 | -0.40 | -1.58% | 0.38% | 3.0% |
| 60 | -0.68 | -0.43 | -1.60% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.06 | -0.08 | -0.15 | -0.22 | -0.37 | -0.30 | -0.22 | -0.05 | 0.03 | 0.13 | 0.54 | 0.52 | 0.49 | 0.46 | 0.08 | 0.18 | 0.28 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.76 | 1.48 | 0.44 | 1.48 | 0.44 | 0.71 | 0.36 |
| 2013 | -0.72 | 0.16 | -0.79 | 0.16 | -0.79 | 0.35 | -0.00 |
| 2014 | 0.27 | 0.10 | -0.88 | 0.10 | -0.88 | -1.01 | -1.31 |
| 2015 | -0.25 | -1.83 | -2.82 | -1.83 | -2.82 | -2.17 | -2.39 |
| 2016 | -0.45 | 0.68 | -0.21 | 0.68 | -0.21 | 1.09 | 0.82 |
| 2017 | 0.73 | -0.93 | -1.89 | -0.93 | -1.89 | -1.04 | -1.35 |
| 2018 | -0.36 | 0.97 | -0.14 | 0.97 | -0.14 | -0.89 | -1.19 |
| 2019 | 0.41 | -0.97 | -2.05 | -0.97 | -2.05 | 0.89 | 0.63 |
| 2020 | 0.16 | -0.49 | -1.29 | -0.49 | -1.29 | -0.72 | -0.92 |
| 2021 | 0.82 | 0.98 | 0.17 | 0.98 | 0.17 | -0.29 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.11

- Top 1% of name-days: -1096% of the gross P&L (41% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.08% against -0.22%).
- Against the market: long side 0.22% a year (Sharpe 0.08), short side -0.44% (Sharpe -0.25; positive = its names lagged the market); long share -97%. Raw: long 3.91%, short -4.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -218% | 0.48% | 0.36 | 0.16 |
| mid | 23% | -0.05% | -0.04 | 0.15 |
| high | 295% | -0.65% | -0.62 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OPK@2007-06-13 | OPK | 0.114% | -51.5% | 613 |
| VVI@2004-01-02 | VVI | -0.105% | 47.8% | 1099 |
| MTDR@2012-02-02 | MTDR | 0.103% | -46.6% | 919 |
| PCRX@2011-02-03 | PCRX | -0.089% | 40.3% | 1034 |
| ZINC@2007-08-10 | ZINC | -0.084% | 38.1% | 382 |
| ASPS@2009-08-10 | ASPS | 0.082% | -37.4% | 1015 |
| CD@2004-01-02 | CAR | 0.080% | -36.2% | 1099 |
| OSTK@2004-01-02 | OSTK | 0.072% | -32.9% | 959 |
| UCO@2004-01-02 | AROC | -0.072% | 32.8% | 907 |
| RICE@2014-01-24 |  | -0.070% | 31.9% | 358 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | MTDR@2012-02-02 | MTDR | 0.02282 | 28.4% | 0.6479% | -29.4% |  |
| 2017-09-25 | PLSE@2016-05-18 | PLSE | 0.01601 | 24.4% | 0.3912% | -17.8% |  |
| 2015-09-28 | WFR@2004-01-02 | SUNE | 0.02087 | -18.0% | -0.3757% | 17.1% |  |
| 2017-09-11 | HRTG@2014-05-23 | HRTG | 0.01614 | 21.6% | 0.3479% | -15.8% |  |
| 2018-09-14 | OPK@2007-06-13 | OPK | 0.02329 | -14.9% | -0.3473% | 15.8% |  |
| 2020-11-09 | FNB@2004-01-02 | FNB | 0.02199 | 15.7% | 0.3460% | -15.7% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.01540 | -22.2% | -0.3422% | 15.6% |  |
| 2020-11-09 | FDEF@2004-01-02 | PFC | 0.02214 | 15.3% | 0.3379% | -15.4% |  |
| 2014-08-28 | ZONA@2004-01-02 | RPRX | 0.01807 | 18.5% | 0.3344% | -15.2% |  |
| 2013-09-13 | BTH@2004-01-02 | BTH | 0.01815 | 17.6% | 0.3201% | -14.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **31,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
