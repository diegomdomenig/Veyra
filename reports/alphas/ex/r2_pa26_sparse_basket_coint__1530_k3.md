# r2_pa26_sparse_basket_coint__1530_k3

PA26 with at most 3 names and the spread at 15:30 of t.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.34 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.12 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.53% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.24 | 1.09 |
| residual Sharpe after momentum and reversal | 1.15 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.17 |
| rank IC x 100 | 0.11 | 0.05 |
| IC t-stat | 1.00 | 0.48 |
| P&L t-stat, gross, unsmoothed | 3.12 | 2.95 |
| Sharpe, gross, best-net half-life | 0.75 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.46 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.24 | **1.15** | -0.11 | 0.28 | 0.40 |
| unsmoothed (h0) | 1.24 | 1.15 | -0.11 | 0.28 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.27 | -0.02 | -0.11 | 0.08 | 0.17 | -0.50 | -0.28 | -0.12 | -0.37 | 0.20 | 0.23 | 0.14 | 0.14 | -0.09 | 0.46 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 1.24 | -1.74% | 3.76% | 29.9% |
| 2 | -0.19 | 1.00 | -0.34% | 1.92% | 15.3% |
| 5 | -0.07 | 0.87 | -0.12% | 1.39% | 11.0% |
| 10 | 0.00 | 0.75 | 0.00% | 1.05% | 8.3% |
| 20 | -0.00 | 0.54 | -0.00% | 0.74% | 5.9% |
| 40 | -0.20 | 0.19 | -0.41% | 0.55% | 4.4% |
| 60 | -0.26 | 0.08 | -0.55% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.05 | -0.06 | -0.06 | -0.12 | -0.08 | -0.08 | -0.10 | -0.14 | -0.13 | -0.12 | -0.10 | -0.15 | -0.15 | -0.17 | -0.18 | -0.17 | -0.17 | -0.20 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.93 | 0.39 | 2.93 | 0.39 | 2.49 | 1.75 |
| 2013 | 0.00 | 0.14 | -3.86 | 0.14 | -3.86 | -0.21 | -1.33 |
| 2014 | 0.13 | 1.21 | -1.89 | 1.21 | -1.89 | 0.51 | -0.54 |
| 2015 | -0.26 | -0.30 | -3.48 | -0.30 | -3.48 | -0.86 | -1.81 |
| 2016 | 0.47 | 1.95 | -0.70 | 1.95 | -0.70 | 1.29 | 0.44 |
| 2017 | 0.10 | 0.65 | -2.65 | 0.65 | -2.65 | 0.18 | -0.90 |
| 2018 | -0.16 | 0.31 | -2.90 | 0.31 | -2.90 | -0.39 | -1.33 |
| 2019 | 0.14 | 0.06 | -2.46 | 0.06 | -2.46 | 0.39 | -0.43 |
| 2020 | 0.21 | 2.32 | 1.14 | 2.32 | 1.14 | 1.54 | 1.12 |
| 2021 | -0.04 | 1.88 | 0.13 | 1.88 | 0.13 | 1.23 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.24

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 2.40% against 2.28%).
- Against the market: long side 1.38% a year (Sharpe 1.26), short side 0.90% (Sharpe 0.75; positive = its names lagged the market); long share 61%. Raw: long 9.26%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.83% | 0.86 | 0.30 |
| mid | 23% | 0.52% | 0.52 | 0.34 |
| high | 41% | 0.93% | 1.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | -0.060% | -2.7% | 994 |
| TPNL@2018-08-10 | PAYS | -0.056% | -2.4% | 303 |
| OSTK@2004-01-02 | OSTK | -0.041% | -1.8% | 1144 |
| AMC@2013-12-18 | AMC | -0.041% | -1.8% | 903 |
| SSRI@2004-01-02 | SSRM | -0.038% | -1.7% | 1577 |
| PETQ@2017-07-21 | PETQ | 0.038% | 1.7% | 631 |
| ACLS@2004-01-02 | ACLS | 0.036% | 1.6% | 756 |
| BLDR@2005-06-22 | BLDR | 0.035% | 1.5% | 1288 |
| NOW@2012-06-29 | NOW | 0.034% | 1.5% | 2039 |
| GIII@2004-01-02 | GIII | 0.034% | 1.5% | 2089 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.01251 | 22.2% | -0.2779% | -1.2% |  |
| 2020-04-06 | MYGN@2004-01-02 | MYGN | -0.01054 | 25.2% | -0.2651% | -1.2% |  |
| 2020-03-24 | TGTX@2013-05-30 | TGTX | -0.00984 | 26.2% | -0.2575% | -1.1% |  |
| 2020-03-19 | NTRA@2015-07-02 | NTRA | 0.00612 | 40.0% | 0.2445% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2288% | -1.0% |  |
| 2020-03-24 | WHR@2004-01-02 | WHR | 0.00752 | 29.6% | 0.2224% | 1.0% |  |
| 2020-03-24 | PRU@2004-01-02 | PRU | -0.01014 | 21.0% | -0.2133% | -0.9% |  |
| 2020-04-06 | MGLN@2004-01-06 | MGLN | -0.01226 | 17.1% | -0.2095% | -0.9% |  |
| 2020-04-06 | COHU@2004-01-02 | COHU | -0.01033 | 19.8% | -0.2049% | -0.9% |  |
| 2020-04-06 | CUB@2004-01-02 | CUB | 0.01209 | 16.7% | 0.2023% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.04 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **60,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
