# r2_nw1_nonews_reversal__d3

Three-day (catalogue variant c): minus the sum of z over t-3 .. t-1 where all three sessions were NONEWS and no non-LIST article is known by 15:30 of t.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.21 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.23 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 15.4% |
| cost-model cost a year | 5.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 1.08% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.20 | 1.00 |
| residual Sharpe after momentum and reversal | 0.94 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.01 |
| rank IC x 100 | 0.17 | 0.29 |
| IC t-stat | 1.46 | 1.94 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.92 |
| Sharpe, gross, best-net half-life | 0.84 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.20 | **0.94** | 0.02 | 0.75 | 0.64 |
| unsmoothed (h0) | 1.20 | 0.94 | 0.02 | 0.75 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.04 | -0.10 | 0.05 | 0.23 | -0.34 | -0.54 | -0.11 | -0.27 | 0.19 | 0.29 | 0.20 | 0.20 | -0.05 | 0.53 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.23 | 1.20 | -7.82% | 11.77% | 93.4% |
| 2 | -0.84 | 1.09 | -2.70% | 5.94% | 47.1% |
| 5 | -0.30 | 1.03 | -0.93% | 3.81% | 30.2% |
| 10 | 0.02 | 1.00 | 0.05% | 2.70% | 21.4% |
| 20 | 0.13 | 0.84 | 0.38% | 1.94% | 15.4% |
| 40 | 0.07 | 0.60 | 0.23% | 1.45% | 11.5% |
| 60 | 0.01 | 0.46 | 0.02% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.06 | -0.04 | -0.12 | -0.02 | 0.08 | -0.10 | -0.12 | -0.11 | 0.07 | 0.19 | 0.13 | 0.02 | -0.04 | -0.03 | 0.05 | 0.03 | 0.04 | -0.17 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 4.20 | -2.07 | 4.20 | -2.07 | 2.45 | 1.40 |
| 2013 | 0.37 | 3.30 | -4.62 | 3.30 | -4.62 | 0.87 | -0.37 |
| 2014 | 0.04 | 0.41 | -4.44 | 0.41 | -4.44 | 0.06 | -0.69 |
| 2015 | 0.45 | 1.74 | -2.64 | 1.74 | -2.64 | -0.54 | -1.18 |
| 2016 | -0.33 | -0.20 | -4.65 | -0.20 | -4.65 | 0.89 | -0.01 |
| 2017 | 0.26 | 0.72 | -4.96 | 0.72 | -4.96 | 1.50 | 0.54 |
| 2018 | 0.17 | 1.00 | -4.30 | 1.00 | -4.30 | 0.11 | -0.81 |
| 2019 | -0.46 | -0.80 | -5.66 | -0.80 | -5.66 | 1.86 | 0.93 |
| 2020 | 0.59 | 2.43 | 0.83 | 2.43 | 0.83 | 0.99 | 0.59 |
| 2021 | -0.06 | 0.70 | -2.20 | 0.70 | -2.20 | 1.42 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.20

- Top 1% of name-days: 52% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 4.17% against 4.20%).
- Against the market: long side 2.39% a year (Sharpe 1.26), short side 1.81% (Sharpe 0.83; positive = its names lagged the market); long share 57%. Raw: long 10.27%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.20% | 0.72 | 0.41 |
| mid | 40% | 1.66% | 0.98 | 0.36 |
| high | 32% | 1.33% | 1.23 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.062% | 1.5% | 1137 |
| ECPG@2004-01-02 | ECPG | 0.061% | 1.4% | 2153 |
| ATKR@2016-06-10 | ATKR | -0.048% | -1.1% | 897 |
| CWEI@2004-01-02 |  | -0.041% | -1.0% | 1081 |
| SSYS@2004-01-02 | SSYS | -0.041% | -1.0% | 1260 |
| AVA@2004-01-02 | AVA | 0.040% | 1.0% | 1885 |
| XONE@2013-02-07 | XONE | -0.038% | -0.9% | 775 |
| PFSI@2013-05-09 | PFSI | -0.037% | -0.9% | 382 |
| MOG.A@2004-01-02 | MOG.A | -0.035% | -0.8% | 2326 |
| IPHI@2010-11-11 |  | 0.035% | 0.8% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.01184 | -40.8% | -0.4832% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00147 | 295.4% | 0.4345% | 1.0% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | -0.00838 | -38.7% | 0.3245% | 0.8% |  |
| 2020-03-18 | MTRX@2004-01-02 | MTRX | -0.00807 | -38.7% | 0.3122% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00325 | 95.1% | -0.3090% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00151 | 193.5% | 0.2922% | 0.7% |  |
| 2020-03-18 | VSTO@2015-02-10 | VSTO | -0.01152 | -22.8% | 0.2625% | 0.6% |  |
| 2020-03-18 | PFSI@2013-05-09 | PFSI | 0.00838 | -28.5% | -0.2391% | -0.6% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00449 | 52.8% | -0.2370% | -0.6% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.00668 | -35.2% | 0.2348% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.20 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **15,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
