# r2_fq83_knn_peer_value_gap__pz

The main gap divided by the dispersion (scaled MAD, floored at 0.1) of the peers' multiples: cheapness in units of how tightly the peers are priced.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 12% / -113% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0039 / -2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -0.74% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.25 |
| residual Sharpe after momentum and reversal | 0.56 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.22 |
| rank IC x 100 | -0.39 | -0.56 |
| IC t-stat | -2.33 | -2.71 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.76 |
| Sharpe, gross, best-net half-life | 0.21 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.69 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.56** | -0.47 | 0.08 | 0.50 |
| unsmoothed (h0) | 0.21 | 0.56 | -0.47 | 0.08 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.11 | -0.31 | -0.05 | 0.07 | -0.01 | -0.68 | -0.09 | -0.49 | -0.05 | 0.39 | 0.44 | 0.46 | 0.41 | -0.31 | 0.69 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.21 | -0.35% | 0.73% | 5.8% |
| 2 | -0.12 | 0.11 | -0.36% | 0.43% | 3.4% |
| 5 | -0.17 | 0.03 | -0.51% | 0.35% | 2.8% |
| 10 | -0.21 | -0.02 | -0.64% | 0.32% | 2.5% |
| 20 | -0.23 | -0.04 | -0.68% | 0.30% | 2.4% |
| 40 | -0.25 | -0.07 | -0.73% | 0.28% | 2.3% |
| 60 | -0.26 | -0.08 | -0.77% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.41 | -0.43 | -0.44 | -0.45 | -0.46 | -0.46 | -0.47 | -0.48 | -0.47 | -0.48 | -0.49 | -0.50 | -0.51 | -0.51 | -0.52 | -0.53 | -0.54 | -0.55 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.92 | 0.44 | 0.92 | 0.44 | 0.92 | 0.44 |
| 2013 | 0.38 | 1.17 | 0.61 | 1.17 | 0.61 | 1.17 | 0.61 |
| 2014 | 0.29 | 0.63 | 0.15 | 0.63 | 0.15 | 0.63 | 0.15 |
| 2015 | -1.16 | -0.62 | -0.99 | -0.62 | -0.99 | -0.62 | -0.99 |
| 2016 | 0.71 | 2.29 | 1.90 | 2.29 | 1.90 | 2.29 | 1.90 |
| 2017 | -0.77 | -1.04 | -1.46 | -1.04 | -1.46 | -1.04 | -1.46 |
| 2018 | -1.18 | -1.14 | -1.49 | -1.14 | -1.49 | -1.14 | -1.49 |
| 2019 | -1.19 | -0.32 | -0.61 | -0.32 | -0.61 | -0.32 | -0.61 |
| 2020 | -1.27 | -0.62 | -0.84 | -0.62 | -0.84 | -0.62 | -0.84 |
| 2021 | 0.21 | 1.78 | 1.53 | 1.78 | 1.53 | 1.78 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: 131% of the gross P&L (12% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.62% against 0.64%).
- Against the market: long side 1.38% a year (Sharpe 0.89), short side -0.74% (Sharpe -0.32; positive = its names lagged the market); long share 216%. Raw: long 9.26%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 164% | 1.04% | 0.94 | 0.32 |
| mid | -21% | -0.13% | -0.08 | 0.33 |
| high | -44% | -0.28% | -0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.123% | -19.4% | 544 |
| TSLA@2010-06-29 | TSLA | -0.077% | -12.0% | 2477 |
| CVNA@2017-04-28 | CVNA | -0.071% | -11.2% | 883 |
| MPWR@2004-11-19 | MPWR | -0.067% | -10.5% | 2455 |
| EXAS@2004-01-02 | EXAS | -0.067% | -10.5% | 1868 |
| POOL@2004-01-02 | POOL | -0.067% | -10.5% | 2517 |
| IMMU@2004-01-02 | IMMU | -0.063% | -9.9% | 640 |
| AAON@2004-01-02 | AAON | -0.062% | -9.8% | 2455 |
| DXCM@2005-04-14 | DXCM | -0.062% | -9.7% | 2476 |
| UBNT@2011-10-14 | UI | -0.061% | -9.6% | 2287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00323 | 151.2% | -0.4881% | -7.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00251 | 99.8% | -0.2506% | -3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00123 | 172.2% | -0.2114% | -3.3% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00240 | -73.9% | 0.1776% | 2.8% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | -0.00296 | -56.4% | 0.1671% | 2.6% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00430 | 38.4% | -0.1652% | -2.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00180 | 87.7% | 0.1581% | 2.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00170 | 92.5% | 0.1576% | 2.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00182 | 85.3% | 0.1551% | 2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1550% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.48 | -0.58 |

## Trials

Trials in this window, every evaluation counted: **80,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
