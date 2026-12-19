# r2_an34_pt_against_price__h10

As main, DECAY over 10 sessions (short hold).

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -111% / 14% / 45% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 6.9% |
| cost-model cost a year | 8.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.73% / 1.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.24.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.18 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.12 | 0.06 |
| residual Sharpe after momentum and reversal | 0.13 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.35 |
| rank IC x 100 | 0.01 | 0.09 |
| IC t-stat | 0.07 | 0.80 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.20 |
| Sharpe, gross, best-net half-life | 0.06 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.07 |
| best-net half-life | 2 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.13** | 0.12 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.12 | 0.13 | 0.12 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.08 | 0.03 | 0.00 | 0.04 | 0.15 | 0.04 | 0.08 | 0.00 | -0.07 | -0.07 | -0.04 | -0.06 | 0.05 | 0.03 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.12 | -0.77% | 1.37% | 10.9% |
| 2 | -0.13 | 0.06 | -0.63% | 0.87% | 6.9% |
| 5 | -0.21 | -0.06 | -0.93% | 0.61% | 4.9% |
| 10 | -0.28 | -0.15 | -1.14% | 0.46% | 3.6% |
| 20 | -0.19 | -0.08 | -0.66% | 0.30% | 2.4% |
| 40 | -0.19 | -0.08 | -0.61% | 0.25% | 2.0% |
| 60 | -0.16 | -0.05 | -0.51% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | -0.06 | -0.00 | 0.01 | 0.07 | 0.00 | 0.02 | -0.10 | -0.06 | 0.02 | 0.00 | 0.01 | 0.08 | 0.03 | 0.05 | 0.04 | 0.04 | 0.08 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | -0.53 | -0.62 | -0.53 | -0.62 | -0.11 | -0.21 |
| 2013 | 0.38 | 1.05 | 0.57 | 1.05 | 0.57 | 1.42 | 1.15 |
| 2014 | -0.18 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | -0.22 | -0.65 | -0.94 | -0.65 | -0.94 | -0.09 | -0.27 |
| 2020 | 0.14 | 0.92 | 0.39 | 0.92 | 0.39 | 0.01 | -0.38 |
| 2021 | -0.27 | -0.52 | -0.94 | -0.52 | -0.94 | -0.43 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -111% of the gross P&L (14% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 1.20% against 0.63%).
- Against the market: long side -0.95% a year (Sharpe -0.20), short side 1.61% (Sharpe 0.44; positive = its names lagged the market); long share -145%. Raw: long 1.47%, short -0.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.22% | 0.09 | 0.02 |
| mid | 101% | 0.64% | 0.14 | 0.05 |
| high | -35% | -0.22% | -0.07 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.766% | 120.7% | 27 |
| TWOU@2014-03-28 | TWOU | -0.709% | -111.7% | 8 |
| NTNX@2016-09-30 | NTNX | 0.646% | 101.8% | 53 |
| ALLK@2018-07-19 | ALLK | -0.395% | -62.3% | 9 |
| TWLO@2016-06-23 | TWLO | 0.323% | 51.0% | 16 |
| KRYS@2017-09-20 | KRYS | -0.298% | -47.0% | 10 |
| EPZM@2013-05-31 | EPZM | -0.281% | -44.3% | 10 |
| BHVN@2017-05-04 | BHVN | -0.272% | -42.9% | 16 |
| LTD@2004-01-02 | LB | 0.258% | 40.6% | 28 |
| WIFI@2011-05-04 | WIFI | 0.245% | 38.6% | 7 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.07248 | -89.9% | -6.5138% | -102.8% | yes |
| 2020-03-16 | BHVN@2017-05-04 | BHVN | 0.19753 | -22.7% | -4.4760% | -70.7% |  |
| 2020-03-19 | GPI@2004-01-02 | GPI | -0.12189 | 33.5% | -4.0830% | -64.5% |  |
| 2020-03-16 | TWOU@2014-03-28 | TWOU | 0.16060 | -20.7% | -3.3268% | -52.5% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | 0.07683 | -43.0% | -3.3047% | -52.2% |  |
| 2020-03-13 | TLRY@2018-07-19 | TLRY | -0.08752 | -32.4% | 2.8315% | 44.7% |  |
| 2020-03-16 | TLRY@2018-07-19 | TLRY | -0.10873 | -24.2% | 2.6337% | 41.6% |  |
| 2021-12-23 | ALLK@2018-07-19 | ALLK | 0.09366 | 22.2% | 2.0812% | 32.9% |  |
| 2020-11-23 | BE@2018-07-25 | BE | -0.11039 | 18.3% | -2.0163% | -31.8% |  |
| 2021-12-01 | KRYS@2017-09-20 | KRYS | 0.14114 | -13.5% | -1.9046% | -30.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.04 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **91,919**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
