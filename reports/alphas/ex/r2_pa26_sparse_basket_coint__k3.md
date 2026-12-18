# r2_pa26_sparse_basket_coint__k3

PA26 with at most 3 names in the basket.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 12% / 0% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.31 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.03 | 0.87 |
| residual Sharpe after momentum and reversal | 0.92 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.94 |
| rank IC x 100 | -0.02 | -0.07 |
| IC t-stat | -0.16 | -0.66 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.51 |
| Sharpe, gross, best-net half-life | 0.48 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.05 |
| best-net half-life | 20 | 10 |
| style R² | 0.55 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.03 | **0.92** | -0.11 | 0.24 | 0.36 |
| unsmoothed (h0) | 1.03 | 0.92 | -0.11 | 0.24 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.22 | -0.07 | -0.05 | 0.06 | 0.13 | -0.64 | -0.09 | -0.19 | -0.35 | 0.25 | 0.26 | 0.18 | 0.17 | -0.15 | 0.55 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 1.03 | -2.24% | 3.75% | 29.8% |
| 2 | -0.42 | 0.82 | -0.73% | 1.92% | 15.2% |
| 5 | -0.18 | 0.78 | -0.30% | 1.37% | 10.9% |
| 10 | -0.08 | 0.66 | -0.14% | 1.03% | 8.2% |
| 20 | -0.05 | 0.48 | -0.09% | 0.74% | 5.9% |
| 40 | -0.22 | 0.17 | -0.45% | 0.55% | 4.4% |
| 60 | -0.28 | 0.06 | -0.60% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.05 | -0.05 | -0.10 | -0.09 | -0.08 | -0.09 | -0.13 | -0.14 | -0.12 | -0.11 | -0.13 | -0.12 | -0.16 | -0.15 | -0.14 | -0.16 | -0.18 | -0.17 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 3.15 | 0.61 | 3.15 | 0.61 | 2.25 | 1.73 |
| 2013 | -0.13 | -0.16 | -4.32 | -0.16 | -4.32 | 0.17 | -0.60 |
| 2014 | -0.06 | 0.52 | -2.71 | 0.52 | -2.71 | 1.06 | 0.30 |
| 2015 | -0.39 | -0.66 | -3.89 | -0.66 | -3.89 | -1.17 | -1.82 |
| 2016 | 0.27 | 1.53 | -1.17 | 1.53 | -1.17 | 1.04 | 0.43 |
| 2017 | -0.12 | -0.11 | -3.36 | -0.11 | -3.36 | -0.20 | -0.92 |
| 2018 | -0.26 | 0.05 | -3.30 | 0.05 | -3.30 | -0.96 | -1.57 |
| 2019 | 0.03 | 0.27 | -2.49 | 0.27 | -2.49 | 0.43 | -0.14 |
| 2020 | -0.10 | 1.72 | 0.41 | 1.72 | 0.41 | 0.93 | 0.60 |
| 2021 | 0.06 | 2.43 | 0.56 | 2.43 | 0.56 | 0.64 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.03

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.87% against 1.77%).
- Against the market: long side 1.00% a year (Sharpe 0.92), short side 0.77% (Sharpe 0.74; positive = its names lagged the market); long share 56%. Raw: long 8.88%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.48% | 0.52 | 0.32 |
| mid | 21% | 0.37% | 0.41 | 0.33 |
| high | 52% | 0.91% | 1.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.062% | 3.5% | 2100 |
| TGTX@2013-05-30 | TGTX | -0.049% | -2.8% | 1017 |
| OSTK@2004-01-02 | OSTK | -0.038% | -2.2% | 1217 |
| AMC@2013-12-18 | AMC | -0.036% | -2.0% | 937 |
| PETQ@2017-07-21 | PETQ | 0.036% | 2.0% | 636 |
| SSRI@2004-01-02 | SSRM | -0.036% | -2.0% | 1619 |
| TPNL@2018-08-10 | PAYS | -0.036% | -2.0% | 305 |
| ATRO@2004-01-02 | ATRO | 0.035% | 2.0% | 1395 |
| INSM@2004-01-02 | INSM | 0.035% | 2.0% | 1605 |
| BLDR@2005-06-22 | BLDR | 0.032% | 1.8% | 1303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.01317 | 22.2% | -0.2926% | -1.7% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | -0.00875 | 32.3% | -0.2828% | -1.6% |  |
| 2020-04-06 | MYGN@2004-01-02 | MYGN | -0.01058 | 25.2% | -0.2663% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00165 | 121.7% | 0.2005% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1984% | -1.1% |  |
| 2020-04-06 | MGLN@2004-01-06 | MGLN | -0.01129 | 17.1% | -0.1929% | -1.1% |  |
| 2020-03-27 | CLVS@2011-11-16 | CLVS | 0.00595 | 32.0% | 0.1906% | 1.1% |  |
| 2020-03-24 | CTMX@2015-10-08 | CTMX | -0.00567 | 32.5% | -0.1841% | -1.0% |  |
| 2020-03-24 | WHR@2004-01-02 | WHR | 0.00603 | 29.6% | 0.1782% | 1.0% |  |
| 2020-03-24 | PRU@2004-01-02 | PRU | -0.00846 | 21.0% | -0.1780% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.09 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **58,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
