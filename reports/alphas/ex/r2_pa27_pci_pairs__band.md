# r2_pa27_pci_pairs__band

PA27 on partially cointegrated pairs only: 0.5 <= R2_MR < 0.95 (a material random-walk part).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / -0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.05 |
| residual Sharpe after momentum and reversal | 1.13 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 1.02 |
| rank IC x 100 | -0.02 | -0.05 |
| IC t-stat | -0.18 | -0.35 |
| P&L t-stat, gross, unsmoothed | 2.92 | 2.95 |
| Sharpe, gross, best-net half-life | 0.38 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.13** | -0.18 | 0.32 | 0.48 |
| unsmoothed (h0) | 1.11 | 1.13 | -0.18 | 0.32 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.20 | -0.15 | -0.05 | 0.06 | 0.07 | -0.76 | -0.06 | -0.33 | -0.25 | 0.31 | 0.33 | 0.26 | 0.26 | -0.28 | 0.68 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 1.11 | -2.16% | 4.28% | 34.0% |
| 2 | -0.10 | 0.99 | -0.22% | 2.06% | 16.4% |
| 5 | 0.06 | 0.87 | 0.13% | 1.49% | 11.8% |
| 10 | 0.06 | 0.69 | 0.14% | 1.18% | 9.4% |
| 20 | 0.00 | 0.45 | 0.00% | 0.86% | 6.8% |
| 40 | 0.07 | 0.39 | 0.18% | 0.63% | 5.0% |
| 60 | 0.10 | 0.38 | 0.28% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.05 | -0.07 | -0.07 | -0.08 | -0.07 | -0.07 | -0.07 | -0.14 | -0.10 | -0.07 | -0.07 | -0.07 | -0.12 | -0.13 | -0.15 | -0.18 | -0.14 | -0.21 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.98 | 0.50 | 2.98 | 0.50 | 1.17 | 0.88 |
| 2013 | -0.03 | 1.40 | -2.74 | 1.40 | -2.74 | 0.59 | 0.09 |
| 2014 | -0.30 | -0.96 | -4.51 | -0.96 | -4.51 | -0.25 | -0.79 |
| 2015 | -0.64 | -0.85 | -3.61 | -0.85 | -3.61 | -0.52 | -0.90 |
| 2016 | 0.26 | 2.43 | -0.58 | 2.43 | -0.58 | 1.50 | 1.10 |
| 2017 | 0.35 | 1.76 | -1.22 | 1.76 | -1.22 | 0.31 | -0.13 |
| 2018 | -0.67 | -0.70 | -3.86 | -0.70 | -3.86 | 0.24 | -0.22 |
| 2019 | 0.16 | 1.04 | -1.40 | 1.04 | -1.40 | 1.27 | 0.94 |
| 2020 | 0.29 | 2.28 | 1.19 | 2.28 | 1.19 | 0.33 | 0.18 |
| 2021 | -0.04 | 0.85 | -1.05 | 0.85 | -1.05 | -0.26 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.30% against 2.38%).
- Against the market: long side 1.59% a year (Sharpe 0.92), short side 0.79% (Sharpe 0.47; positive = its names lagged the market); long share 67%. Raw: long 9.48%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.97% | 1.00 | 0.28 |
| mid | 22% | 0.53% | 0.49 | 0.33 |
| high | 37% | 0.88% | 0.81 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MUR@2004-01-02 | MUR | 0.058% | 2.5% | 2181 |
| URI@2004-01-02 | URI | 0.051% | 2.2% | 2057 |
| INSM@2004-01-02 | INSM | 0.048% | 2.0% | 1135 |
| TGI@2004-01-02 | TGI | 0.044% | 1.9% | 963 |
| RRC@2004-01-02 | RRC | -0.044% | -1.8% | 1916 |
| RIG@2004-01-02 | RIG | 0.043% | 1.8% | 1821 |
| PLCE@2004-01-02 | PLCE | -0.042% | -1.8% | 1013 |
| APA@2004-01-02 | APA | 0.039% | 1.7% | 2366 |
| X@2004-01-02 | X | -0.039% | -1.6% | 1739 |
| AEL@2004-01-02 | AEL | 0.037% | 1.5% | 2057 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00291 | 119.6% | 0.3480% | 1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00286 | -82.8% | 0.2368% | 1.0% | yes |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00261 | 72.0% | 0.1880% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00159 | 112.2% | 0.1784% | 0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00213 | 83.0% | 0.1771% | 0.7% |  |
| 2020-03-26 | TGI@2004-01-02 | TGI | 0.00513 | 31.7% | 0.1626% | 0.7% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.00455 | -35.0% | 0.1590% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1554% | 0.7% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | 0.00341 | -44.4% | -0.1515% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1448% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.07 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **68,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
