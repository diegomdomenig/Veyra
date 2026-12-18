# r2_nw1_nonews_reversal__1530_d4_nl

As __1530_d4, but LIST articles allowed on every day (only non-LIST articles count as news).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.20 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 14% / -5% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 3.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.42 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.40% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.81 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.14 | 0.81 |
| residual Sharpe after momentum and reversal | 0.81 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.85 |
| rank IC x 100 | 0.46 | 0.57 |
| IC t-stat | 3.31 | 3.33 |
| P&L t-stat, gross, unsmoothed | 3.07 | 2.47 |
| Sharpe, gross, best-net half-life | 0.81 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **0.81** | 0.04 | 0.84 | 0.58 |
| unsmoothed (h0) | 1.14 | 0.81 | 0.04 | 0.84 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.03 | -0.10 | 0.07 | 0.23 | -0.35 | -0.61 | -0.10 | -0.30 | 0.18 | 0.29 | 0.21 | 0.20 | -0.04 | 0.61 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 1.14 | -5.88% | 10.32% | 81.9% |
| 2 | -0.32 | 1.07 | -1.26% | 5.19% | 41.2% |
| 5 | 0.04 | 1.01 | 0.14% | 3.37% | 26.8% |
| 10 | 0.24 | 0.97 | 0.86% | 2.40% | 19.1% |
| 20 | 0.26 | 0.81 | 0.96% | 1.73% | 13.7% |
| 40 | 0.14 | 0.54 | 0.51% | 1.29% | 10.2% |
| 60 | 0.03 | 0.38 | 0.10% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.10 | -0.01 | -0.00 | -0.07 | 0.04 | -0.07 | -0.12 | -0.11 | -0.02 | 0.16 | 0.11 | 0.07 | 0.03 | 0.01 | -0.01 | 0.04 | 0.01 | -0.12 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 3.42 | -1.69 | 3.42 | -1.69 | 2.57 | 1.70 |
| 2013 | 0.60 | 2.76 | -3.32 | 2.76 | -3.32 | 1.10 | 0.07 |
| 2014 | 0.28 | 0.20 | -3.56 | 0.20 | -3.56 | -0.25 | -0.87 |
| 2015 | 0.93 | 2.05 | -1.54 | 2.05 | -1.54 | -0.48 | -1.02 |
| 2016 | 0.29 | 1.13 | -2.08 | 1.13 | -2.08 | 1.07 | 0.34 |
| 2017 | 0.84 | 1.52 | -3.21 | 1.52 | -3.21 | 1.16 | 0.33 |
| 2018 | 0.28 | 1.69 | -2.67 | 1.69 | -2.67 | 0.14 | -0.62 |
| 2019 | -0.32 | -1.17 | -4.88 | -1.17 | -4.88 | 2.07 | 1.32 |
| 2020 | 0.91 | 1.87 | 0.73 | 1.87 | 0.73 | 0.95 | 0.68 |
| 2021 | 0.11 | 0.56 | -1.46 | 0.56 | -1.46 | 1.31 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 29% of the gross P&L (14% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 4.80% against 4.70%).
- Against the market: long side 2.09% a year (Sharpe 0.92), short side 2.60% (Sharpe 1.20; positive = its names lagged the market); long share 45%. Raw: long 9.98%, short -5.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 2.35% | 1.24 | 0.38 |
| mid | 30% | 1.40% | 0.79 | 0.36 |
| high | 20% | 0.94% | 0.74 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.047% | 1.0% | 1329 |
| OSG@2004-01-02 | OSG | -0.046% | -1.0% | 167 |
| CRC@2014-12-01 | CRC | 0.044% | 0.9% | 775 |
| CWEI@2004-01-02 |  | -0.040% | -0.9% | 1099 |
| OMER@2009-10-08 | OMER | -0.039% | -0.8% | 1227 |
| MGNX@2013-10-10 | MGNX | -0.039% | -0.8% | 1300 |
| SBGI@2004-01-02 | SBGI | -0.035% | -0.8% | 1653 |
| WTW@2004-01-02 | WW | -0.035% | -0.8% | 1671 |
| ZONA@2004-01-02 | RPRX | -0.034% | -0.7% | 514 |
| MVIS@2004-01-02 | MVIS | -0.034% | -0.7% | 143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00164 | 295.4% | 0.4832% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00194 | 230.9% | -0.4482% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00203 | 130.0% | -0.2634% | -0.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00268 | 85.3% | -0.2286% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00219 | 95.1% | -0.2080% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00107 | 193.5% | 0.2070% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00143 | 145.0% | 0.2068% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00169 | 121.7% | 0.2062% | 0.4% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00278 | 72.4% | -0.2013% | -0.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00321 | -57.8% | 0.1853% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.33 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **16,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
