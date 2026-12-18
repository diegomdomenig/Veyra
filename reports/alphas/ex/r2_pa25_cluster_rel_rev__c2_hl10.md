# r2_pa25_cluster_rel_rev__c2_hl10

PA25 (a) with clusters cut to n / 2 and the half-life capped at 10.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.45 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.45 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 1.07 |
| residual Sharpe after momentum and reversal | 1.03 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.12 |
| rank IC x 100 | 0.18 | 0.18 |
| IC t-stat | 2.12 | 1.97 |
| P&L t-stat, gross, unsmoothed | 3.45 | 3.13 |
| Sharpe, gross, best-net half-life | 0.56 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **1.03** | -0.03 | 0.28 | 0.40 |
| unsmoothed (h0) | 1.26 | 1.03 | -0.03 | 0.28 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.19 | -0.01 | -0.10 | 0.04 | 0.17 | -0.54 | -0.15 | -0.17 | -0.27 | 0.21 | 0.22 | 0.15 | 0.14 | -0.12 | 0.40 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.45 | 1.26 | -4.13% | 6.01% | 47.7% |
| 2 | -0.53 | 1.24 | -0.91% | 2.76% | 21.9% |
| 5 | -0.21 | 1.23 | -0.31% | 1.91% | 15.1% |
| 10 | -0.31 | 0.87 | -0.44% | 1.40% | 11.1% |
| 20 | -0.06 | 0.78 | -0.09% | 0.95% | 7.5% |
| 40 | -0.03 | 0.56 | -0.04% | 0.64% | 5.1% |
| 60 | -0.13 | 0.38 | -0.20% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.12 | 0.08 | 0.05 | 0.08 | 0.06 | 0.01 | 0.03 | 0.06 | 0.07 | 0.02 | 0.07 | 0.03 | 0.01 | 0.03 | -0.03 | -0.04 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 3.15 | -2.41 | 3.15 | -2.41 | 2.57 | 1.89 |
| 2013 | 0.34 | 1.87 | -4.26 | 1.87 | -4.26 | -0.51 | -1.24 |
| 2014 | -0.10 | -0.33 | -5.17 | -0.33 | -5.17 | -0.56 | -1.23 |
| 2015 | 0.36 | 0.99 | -3.79 | 0.99 | -3.79 | -1.51 | -2.12 |
| 2016 | 0.47 | 1.14 | -3.10 | 1.14 | -3.10 | 1.34 | 0.68 |
| 2017 | 0.56 | 3.85 | -1.33 | 3.85 | -1.33 | 0.19 | -0.47 |
| 2018 | -0.09 | 0.85 | -3.73 | 0.85 | -3.73 | 0.34 | -0.31 |
| 2019 | -0.30 | -0.28 | -4.38 | -0.28 | -4.38 | 1.42 | 0.76 |
| 2020 | 0.13 | 2.12 | 0.24 | 2.12 | 0.24 | 1.22 | 0.84 |
| 2021 | 0.02 | 0.44 | -2.86 | 0.44 | -2.86 | 0.66 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.17% against 2.13%).
- Against the market: long side 0.96% a year (Sharpe 0.80), short side 1.18% (Sharpe 0.96; positive = its names lagged the market); long share 45%. Raw: long 8.83%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.35% | 0.38 | 0.30 |
| mid | 46% | 0.98% | 0.99 | 0.33 |
| high | 37% | 0.79% | 0.96 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WYNw@2006-07-19 | TNL | 0.054% | 2.5% | 1326 |
| BE@2018-07-25 | BE | 0.045% | 2.1% | 294 |
| URI@2004-01-02 | URI | 0.043% | 2.0% | 1594 |
| IMMU@2004-01-02 | IMMU | 0.039% | 1.8% | 333 |
| PII@2004-01-02 | PII | -0.038% | -1.8% | 1346 |
| ANGI@2011-11-17 | ANGI | -0.037% | -1.8% | 798 |
| UAUA@2006-02-02 | UAL | 0.037% | 1.7% | 1480 |
| WLL@2004-01-02 | WLL | -0.036% | -1.7% | 1155 |
| GLT@2004-01-02 | GLT | 0.036% | 1.7% | 1302 |
| KIND@2004-01-02 | KND | -0.036% | -1.7% | 626 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00254 | 98.0% | 0.2492% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00163 | 130.4% | 0.2120% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00119 | 170.8% | 0.2029% | 1.0% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00270 | 67.1% | -0.1812% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00126 | 130.0% | 0.1639% | 0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00300 | -52.9% | 0.1587% | 0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00128 | 114.4% | 0.1460% | 0.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00222 | 64.9% | 0.1442% | 0.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00193 | 74.3% | -0.1438% | -0.7% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00233 | -60.0% | -0.1396% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.31 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **50,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
