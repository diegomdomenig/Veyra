# r2_fc31_cfo_resid_10q__crowd120_h5

__h5 where at least 120 universe names' 10-Qs became usable on the name's own first session (above the median day).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.51** |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.49 / 1.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.59 / 1.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 14% / 10% |
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 5.34 |
| IC t-stat (Newey-West, 10 lags) | 5.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0196 / 6.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.07 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -2.74 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 8.6% |
| cost-model cost a year | 4.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 17% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.18.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.51 | 1.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.51 | 1.44 |
| residual Sharpe after momentum and reversal | 1.49 | 1.43 |
| Sharpe, gross, returns clipped at ±30% | 1.59 | 1.48 |
| rank IC x 100 | 0.77 | 0.73 |
| IC t-stat | 5.53 | 5.23 |
| P&L t-stat, gross, unsmoothed | 4.07 | 3.97 |
| Sharpe, gross, best-net half-life | 1.32 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.15 |
| best-net half-life | 2 | 60 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.51 | **1.49** | 0.02 | -0.00 | 0.01 |
| unsmoothed (h0) | 1.51 | 1.49 | 0.02 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | 0.05 | 0.01 | -0.03 | 0.01 | 0.15 | -0.02 | 0.02 | 0.04 | -0.07 | -0.06 | -0.02 | -0.03 | 0.10 | 0.04 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 1.51 | -0.03% | 1.61% | 12.8% |
| 2 | 0.17 | 1.32 | 0.17% | 1.09% | 8.6% |
| 5 | 0.02 | 1.02 | 0.02% | 1.01% | 8.1% |
| 10 | 0.06 | 0.95 | 0.08% | 1.02% | 8.1% |
| 20 | -0.10 | 0.64 | -0.15% | 0.91% | 7.2% |
| 40 | 0.11 | 0.49 | 0.19% | 0.39% | 3.1% |
| 60 | 0.13 | 0.48 | 0.22% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.56 | 0.37 | 0.37 | 0.43 | 0.30 | 0.32 | 0.21 | 0.11 | 0.28 | 0.20 | 0.10 | 0.16 | 0.11 | 0.15 | 0.09 | 0.07 | 0.17 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 1.35 | -0.52 | 1.35 | -0.52 | 1.18 | 0.00 |
| 2013 | 0.80 | 1.74 | -0.37 | 1.74 | -0.37 | 1.52 | -0.22 |
| 2014 | 0.93 | 3.23 | 1.54 | 3.23 | 1.54 | 3.52 | 2.35 |
| 2015 | 0.69 | 1.25 | -0.37 | 1.25 | -0.37 | 1.86 | 0.80 |
| 2016 | 0.88 | 2.84 | 1.33 | 2.84 | 1.33 | 2.31 | 1.05 |
| 2017 | 2.04 | 3.18 | 1.73 | 3.18 | 1.73 | 2.17 | 1.04 |
| 2018 | 0.73 | 0.00 | -1.49 | 0.00 | -1.49 | -0.37 | -1.54 |
| 2019 | 1.06 | 2.58 | 1.04 | 2.58 | 1.04 | 3.23 | 1.71 |
| 2020 | 0.14 | -0.06 | -1.14 | -0.06 | -1.14 | -0.38 | -1.24 |
| 2021 | -0.27 | 0.53 | -0.80 | 0.53 | -0.80 | 0.29 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.51

- Top 1% of name-days: 17% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.59 (return a year 1.66% against 1.62%).
- Against the market: long side 0.99% a year (Sharpe 1.18), short side 0.63% (Sharpe 0.70; positive = its names lagged the market); long share 61%. Raw: long 2.04%, short -0.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.95% | 1.27 | 0.06 |
| mid | 28% | 0.45% | 0.68 | 0.06 |
| high | 14% | 0.23% | 0.39 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANR@2005-02-15 | ANR | 0.065% | 4.0% | 44 |
| GEVA@2011-11-04 | GEVA | -0.052% | -3.2% | 35 |
| NKTR@2004-01-02 | NKTR | 0.041% | 2.5% | 175 |
| WPXw@2011-12-12 | WPX | -0.038% | -2.4% | 117 |
| CAP@2007-05-16 | CAI | 0.037% | 2.3% | 50 |
| CACC@2004-01-02 | CACC | 0.036% | 2.2% | 30 |
| MSTR@2004-01-02 | MSTR | 0.035% | 2.2% | 60 |
| MGNX@2013-10-10 | MGNX | 0.034% | 2.1% | 110 |
| DNR@2004-01-02 | DNR | -0.034% | -2.1% | 69 |
| BZH@2004-01-02 | BZH | 0.033% | 2.1% | 70 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00463 | 112.2% | -0.5189% | -3.2% |  |
| 2019-08-19 | PCG@2004-01-02 | PCG | -0.01802 | -25.3% | 0.4555% | 2.8% |  |
| 2020-05-07 | CAP@2007-05-16 | CAI | 0.01899 | 20.7% | 0.3932% | 2.4% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00753 | -50.5% | 0.3801% | 2.3% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00423 | 72.0% | -0.3043% | -1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00305 | 95.9% | -0.2928% | -1.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00365 | -75.5% | 0.2754% | 1.7% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.00585 | -45.8% | -0.2683% | -1.7% |  |
| 2020-03-10 | GKOS@2015-06-25 | GKOS | -0.01619 | 15.8% | -0.2564% | -1.6% |  |
| 2015-11-17 | WFR@2004-01-02 | SUNE | 0.00744 | -33.8% | -0.2512% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.10 | 0.90 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **75,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
