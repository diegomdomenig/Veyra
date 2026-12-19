# r2_fc31_cfo_resid_10q__ctrl_c

Control on the main's book: c = SUR(cfo_q / A1) itself, not residualised, DECAY 20 from the 10-Q.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.16 / 1.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.22 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 22% / 16% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.61 |
| IC t-stat (Newey-West, 10 lags) | 6.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 5.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.18 | 0.90 |
| residual Sharpe after momentum and reversal | 1.16 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 0.94 |
| rank IC x 100 | 0.39 | 0.39 |
| IC t-stat | 6.82 | 6.77 |
| P&L t-stat, gross, unsmoothed | 3.57 | 2.73 |
| Sharpe, gross, best-net half-life | 0.50 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.18 | **1.16** | 0.12 | -0.02 | 0.04 |
| unsmoothed (h0) | 1.18 | 1.16 | 0.12 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.02 | 0.00 | -0.02 | -0.10 | 0.49 | 0.01 | 0.15 | 0.09 | -0.17 | -0.20 | -0.03 | -0.12 | 0.28 | 0.32 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 1.18 | -0.62% | 3.40% | 27.0% |
| 2 | -0.61 | 0.47 | -1.32% | 2.08% | 16.5% |
| 5 | -0.57 | 0.37 | -0.95% | 1.32% | 10.5% |
| 10 | -0.29 | 0.49 | -0.41% | 0.84% | 6.7% |
| 20 | -0.14 | 0.45 | -0.20% | 0.58% | 4.6% |
| 40 | 0.02 | 0.51 | 0.04% | 0.47% | 3.7% |
| 60 | 0.06 | 0.50 | 0.09% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.26 | 0.24 | 0.21 | 0.24 | 0.20 | 0.21 | 0.22 | 0.20 | 0.21 | 0.18 | 0.15 | 0.14 | 0.16 | 0.16 | 0.16 | 0.18 | 0.17 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.60 | 0.98 | 2.60 | 0.98 | 2.19 | 1.74 |
| 2013 | 0.36 | 0.11 | -1.78 | 0.11 | -1.78 | 0.22 | -0.44 |
| 2014 | 0.42 | 0.72 | -0.96 | 0.72 | -0.96 | 0.76 | 0.20 |
| 2015 | 0.60 | 2.28 | 0.58 | 2.28 | 0.58 | 2.21 | 1.72 |
| 2016 | 0.45 | 1.45 | 0.10 | 1.45 | 0.10 | -0.72 | -1.19 |
| 2017 | 0.59 | 3.02 | 1.45 | 3.02 | 1.45 | 0.06 | -0.38 |
| 2018 | 0.34 | 0.91 | -0.68 | 0.91 | -0.68 | 2.30 | 1.81 |
| 2019 | 0.22 | 0.33 | -1.22 | 0.33 | -1.22 | -1.18 | -1.68 |
| 2020 | -0.05 | 0.57 | -0.34 | 0.57 | -0.34 | -1.39 | -1.69 |
| 2021 | 0.57 | 0.90 | -0.54 | 0.90 | -0.54 | 1.96 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.18

- Top 1% of name-days: 25% of the gross P&L (22% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 3.07% against 3.03%).
- Against the market: long side 0.80% a year (Sharpe 0.31), short side 2.19% (Sharpe 0.87; positive = its names lagged the market); long share 27%. Raw: long 7.89%, short -4.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.50% | 0.89 | 0.28 |
| mid | -8% | -0.23% | -0.15 | 0.30 |
| high | 58% | 1.76% | 1.08 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.144% | -4.8% | 740 |
| PETS@2004-01-23 | PETS | -0.143% | -4.7% | 677 |
| RAD@2004-01-02 | RAD | 0.142% | 4.7% | 376 |
| HPQ@2004-01-02 | HPQ | 0.136% | 4.5% | 780 |
| RH@2012-11-02 | RH | 0.133% | 4.4% | 552 |
| SFIX@2017-11-17 | SFIX | 0.133% | 4.4% | 171 |
| ADBE@2004-01-02 | ADBE | 0.117% | 3.9% | 741 |
| EXPR@2010-05-13 | EXPR | -0.114% | -3.8% | 463 |
| NTNX@2016-09-30 | NTNX | 0.112% | 3.7% | 255 |
| JCP@2004-01-02 | JCP | 0.111% | 3.7% | 408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.04330 | -26.4% | -1.1419% | -3.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01320 | 81.1% | -1.0701% | -3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00411 | 151.2% | 0.6221% | 2.1% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.02197 | 27.9% | 0.6125% | 2.0% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01550 | 38.4% | 0.5947% | 2.0% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04735 | 12.2% | 0.5797% | 1.9% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.03015 | 18.8% | 0.5681% | 1.9% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01997 | 27.8% | -0.5548% | -1.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02125 | 24.8% | 0.5273% | 1.7% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.01776 | 28.6% | -0.5082% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.29 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **73,677**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
