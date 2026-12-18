# r2_fc22_profit_crossing__fcf_z

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events; winsorised z-score instead of rank.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.16 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 36% / 6% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0101 / 5.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.57 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.82 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 2.37% |
| daily turnover | 5.6% |
| cost-model cost a year | 3.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.63% / 0.70% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.92 |
| residual Sharpe after momentum and reversal | 1.09 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.91 |
| rank IC x 100 | 0.20 | -0.04 |
| IC t-stat | 1.53 | -0.39 |
| P&L t-stat, gross, unsmoothed | 3.57 | 2.83 |
| Sharpe, gross, best-net half-life | 1.14 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 | 0.64 |
| best-net half-life | 0 | 0 |
| style R² | 0.15 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.09** | 0.19 | -0.01 | 0.09 |
| unsmoothed (h0) | 1.14 | 1.09 | 0.19 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.19 | 0.02 | -0.03 | -0.02 | -0.09 | 0.26 | -0.02 | -0.01 | 0.14 | -0.10 | -0.10 | 0.04 | -0.08 | 0.15 | 0.15 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.82 | 1.14 | 2.37% | 0.70% | 5.6% |
| 2 | 0.62 | 0.90 | 1.79% | 0.56% | 4.5% |
| 5 | 0.51 | 0.77 | 1.47% | 0.51% | 4.0% |
| 10 | 0.43 | 0.68 | 1.23% | 0.47% | 3.7% |
| 20 | 0.34 | 0.58 | 0.93% | 0.43% | 3.4% |
| 40 | 0.16 | 0.41 | 0.43% | 0.40% | 3.1% |
| 60 | 0.02 | 0.27 | 0.05% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.19 | 0.23 | 0.22 | 0.23 | 0.19 | 0.19 | 0.17 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.12 | 0.10 | 0.13 | 0.11 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.98 | 1.55 | 1.98 | 1.55 | 1.98 | 1.55 |
| 2013 | -0.30 | 1.40 | 0.95 | 1.40 | 0.95 | 1.40 | 0.95 |
| 2014 | -0.26 | 1.14 | 0.72 | 1.14 | 0.72 | 1.14 | 0.72 |
| 2015 | 0.39 | 1.95 | 1.59 | 1.95 | 1.59 | 1.95 | 1.59 |
| 2016 | 0.56 | 1.34 | 0.98 | 1.34 | 0.98 | 1.34 | 0.98 |
| 2017 | 0.21 | 3.45 | 3.09 | 3.45 | 3.09 | 3.45 | 3.09 |
| 2018 | -0.07 | 2.10 | 1.75 | 2.10 | 1.75 | 2.10 | 1.75 |
| 2019 | -0.12 | 0.77 | 0.41 | 0.77 | 0.41 | 0.77 | 0.41 |
| 2020 | 0.81 | -0.53 | -0.73 | -0.53 | -0.73 | -0.53 | -0.73 |
| 2021 | 0.85 | 0.62 | 0.30 | 0.62 | 0.30 | 0.62 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 43% of the gross P&L (36% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 3.18% against 3.32%).
- Against the market: long side 2.63% a year (Sharpe 1.11), short side 0.70% (Sharpe 0.29; positive = its names lagged the market); long share 79%. Raw: long 10.49%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.68% | 0.86 | 0.40 |
| mid | 34% | 1.14% | 0.64 | 0.33 |
| high | 15% | 0.50% | 0.31 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.173% | 5.2% | 692 |
| RUBI@2014-04-02 | MGNI | -0.151% | -4.5% | 944 |
| MWK@2019-06-12 | ATER | -0.147% | -4.4% | 169 |
| ADNT@2016-10-31 | ADNT | -0.123% | -3.7% | 1048 |
| DXCM@2005-04-14 | DXCM | 0.120% | 3.6% | 2517 |
| CDE@2004-01-02 | CDE | 0.112% | 3.4% | 1968 |
| BLI@2004-01-02 | BIG | 0.109% | 3.3% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.102% | 3.1% | 985 |
| ADPT@2014-06-25 | ADPT | 0.102% | 3.1% | 442 |
| CBI@2004-01-02 |  | -0.096% | -2.9% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00878 | -68.0% | 0.5972% | 1.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00665 | 81.1% | -0.5388% | -1.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00603 | -87.3% | 0.5262% | 1.6% | yes |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00861 | -59.5% | 0.5125% | 1.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00854 | 55.4% | 0.4728% | 1.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00676 | 68.7% | 0.4640% | 1.4% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00710 | 65.2% | 0.4625% | 1.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00708 | 64.9% | 0.4594% | 1.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00727 | 60.8% | 0.4422% | 1.3% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00638 | 66.0% | 0.4213% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.03 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **68,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
