# r2_ps14_liq_matched_horizon_rev__slowq_z3

-Z_3 to t-1 only in the slowest fifth (slow >= 0.8).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.11 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.91 |
| residual Sharpe after momentum and reversal | 0.74 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.91 |
| rank IC x 100 | 0.05 | 0.10 |
| IC t-stat | 1.04 | 1.49 |
| P&L t-stat, gross, unsmoothed | 2.83 | 2.47 |
| Sharpe, gross, best-net half-life | 0.46 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **0.74** | 0.00 | 0.37 | 0.45 |
| unsmoothed (h0) | 1.08 | 0.74 | 0.00 | 0.37 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.22 | -0.14 | -0.14 | 0.12 | 0.08 | -0.60 | -0.28 | -0.27 | -0.21 | 0.29 | 0.33 | 0.25 | 0.28 | -0.20 | 0.54 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.11 | 1.08 | -8.39% | 10.34% | 82.0% |
| 2 | -2.06 | 0.84 | -4.28% | 5.77% | 45.8% |
| 5 | -1.30 | 0.71 | -2.69% | 3.89% | 30.9% |
| 10 | -0.76 | 0.72 | -1.55% | 2.77% | 22.0% |
| 20 | -0.38 | 0.69 | -0.77% | 1.93% | 15.3% |
| 40 | -0.21 | 0.56 | -0.44% | 1.34% | 10.6% |
| 60 | -0.19 | 0.46 | -0.39% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | -0.05 | -0.04 | -0.05 | -0.02 | -0.10 | -0.04 | 0.01 | 0.01 | 0.04 | 0.02 | -0.03 | 0.04 | 0.04 | 0.06 | 0.01 | -0.01 | -0.06 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 2.04 | -6.19 | 2.04 | -6.19 | 1.45 | 0.52 |
| 2013 | 0.12 | 2.61 | -6.92 | 2.61 | -6.92 | 1.22 | 0.10 |
| 2014 | 0.13 | 0.67 | -6.75 | 0.67 | -6.75 | 2.10 | 1.07 |
| 2015 | 0.10 | 1.67 | -6.36 | 1.67 | -6.36 | -1.51 | -2.24 |
| 2016 | 0.02 | 0.92 | -5.58 | 0.92 | -5.58 | 1.75 | 0.79 |
| 2017 | 0.15 | 1.60 | -6.96 | 1.60 | -6.96 | -0.17 | -1.15 |
| 2018 | 0.03 | -0.27 | -6.68 | -0.27 | -6.68 | -0.03 | -0.76 |
| 2019 | -0.07 | 0.05 | -7.48 | 0.05 | -7.48 | 1.96 | 1.18 |
| 2020 | 0.21 | 2.42 | 0.09 | 2.42 | 0.09 | 0.04 | -0.26 |
| 2021 | -0.28 | -0.54 | -5.61 | -0.54 | -5.61 | 0.01 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.19% against 2.19%).
- Against the market: long side 1.11% a year (Sharpe 0.31), short side 1.10% (Sharpe 0.27; positive = its names lagged the market); long share 50%. Raw: long 8.98%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.30% | 0.99 | 0.43 |
| mid | 18% | 0.40% | 0.39 | 0.26 |
| high | 22% | 0.49% | 0.50 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MORN@2005-05-03 | MORN | -0.070% | -3.2% | 2275 |
| ROLL@2005-08-10 | ROLL | 0.066% | 3.0% | 1613 |
| SYKE@2004-01-02 | SYKE | 0.066% | 3.0% | 1239 |
| FULT@2004-01-02 | FULT | 0.065% | 3.0% | 2251 |
| USM@2004-01-02 | USM | 0.059% | 2.7% | 1099 |
| MRTN@2004-01-02 | MRTN | 0.058% | 2.6% | 1541 |
| HOMB@2006-06-23 | HOMB | 0.057% | 2.6% | 2204 |
| SBCF@2004-01-02 | SBCF | 0.057% | 2.6% | 979 |
| B@2004-01-02 | B | 0.056% | 2.6% | 1571 |
| GBCI@2004-01-02 | GBCI | -0.055% | -2.5% | 2473 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00490 | 65.8% | 0.3224% | 1.5% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00744 | -25.8% | -0.1917% | -0.9% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00500 | 36.0% | -0.1797% | -0.8% |  |
| 2021-04-30 | CRY@2004-01-02 | CRY | -0.00733 | 24.2% | -0.1775% | -0.8% |  |
| 2018-04-26 | AXE@2004-01-02 | AXE | -0.00704 | -23.3% | 0.1639% | 0.7% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00493 | -32.8% | 0.1620% | 0.7% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | -0.00708 | 22.6% | -0.1602% | -0.7% |  |
| 2018-02-21 | QUAD@2010-07-06 | QUAD | -0.00610 | 26.2% | -0.1600% | -0.7% |  |
| 2016-10-04 | ENH@2004-01-02 | ENH | 0.00450 | 35.3% | 0.1585% | 0.7% |  |
| 2017-10-30 | CPLA@2006-11-10 | CPLA | 0.00515 | 30.5% | 0.1568% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.04 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **12,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
