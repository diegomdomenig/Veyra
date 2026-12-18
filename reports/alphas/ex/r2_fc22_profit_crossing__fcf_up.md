# r2_fc22_profit_crossing__fcf_up

Up-crossings only: cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 120 sessions; down-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 265% / 30% / 17% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0069 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 1.26% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.30% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.70 |
| residual Sharpe after momentum and reversal | 0.82 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.69 |
| rank IC x 100 | 0.44 | -0.16 |
| IC t-stat | 2.56 | -1.60 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.32 |
| Sharpe, gross, best-net half-life | 0.89 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.42 |
| best-net half-life | 0 | 0 |
| style R² | 0.09 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.82** | 0.12 | 0.01 | 0.06 |
| unsmoothed (h0) | 0.89 | 0.82 | 0.12 | 0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | 0.07 | -0.04 | 0.02 | -0.05 | 0.21 | -0.06 | 0.05 | 0.05 | -0.13 | -0.10 | -0.03 | -0.09 | 0.15 | 0.09 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.53 | 0.89 | 1.26% | 0.60% | 4.8% |
| 2 | 0.42 | 0.73 | 0.99% | 0.48% | 3.8% |
| 5 | 0.41 | 0.70 | 0.95% | 0.43% | 3.4% |
| 10 | 0.40 | 0.68 | 0.91% | 0.40% | 3.1% |
| 20 | 0.35 | 0.64 | 0.77% | 0.37% | 2.9% |
| 40 | 0.22 | 0.51 | 0.43% | 0.34% | 2.7% |
| 60 | 0.10 | 0.40 | 0.20% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.41 | 0.42 | 0.42 | 0.41 | 0.41 | 0.41 | 0.39 | 0.40 | 0.39 | 0.39 | 0.40 | 0.39 | 0.39 | 0.39 | 0.38 | 0.39 | 0.39 | 0.36 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.83 | 1.44 | 1.83 | 1.44 | 1.83 | 1.44 |
| 2013 | 0.23 | 0.59 | 0.09 | 0.59 | 0.09 | 0.59 | 0.09 |
| 2014 | 0.42 | 1.60 | 1.20 | 1.60 | 1.20 | 1.60 | 1.20 |
| 2015 | 0.89 | 1.96 | 1.49 | 1.96 | 1.49 | 1.96 | 1.49 |
| 2016 | 0.21 | 0.62 | 0.21 | 0.62 | 0.21 | 0.62 | 0.21 |
| 2017 | 0.50 | 2.01 | 1.61 | 2.01 | 1.61 | 2.01 | 1.61 |
| 2018 | -0.00 | 1.61 | 1.22 | 1.61 | 1.22 | 1.61 | 1.22 |
| 2019 | 0.36 | 1.17 | 0.76 | 1.17 | 0.76 | 1.17 | 0.76 |
| 2020 | 0.39 | -0.28 | -0.54 | -0.28 | -0.54 | -0.28 | -0.54 |
| 2021 | 1.03 | -0.27 | -0.57 | -0.27 | -0.57 | -0.27 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 265% of the gross P&L (30% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.13% against 2.11%).
- Against the market: long side 2.30% a year (Sharpe 0.88), short side -0.18% (Sharpe -0.12; positive = its names lagged the market); long share 109%. Raw: long 10.16%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.32% | 0.85 | 0.40 |
| mid | 32% | 0.67% | 0.44 | 0.34 |
| high | 6% | 0.12% | 0.09 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.130% | -6.2% | 943 |
| CDE@2004-01-02 | CDE | 0.118% | 5.6% | 1968 |
| REGI@2012-01-19 | REGI | 0.108% | 5.1% | 2098 |
| AMLN@2004-01-02 |  | 0.107% | 5.1% | 170 |
| MDCA@2004-01-02 | MDCA | 0.100% | 4.8% | 692 |
| MWK@2019-06-12 | ATER | -0.100% | -4.7% | 169 |
| GME@2004-01-02 | GME | -0.088% | -4.2% | 2285 |
| DXCM@2005-04-14 | DXCM | 0.081% | 3.9% | 2517 |
| BLI@2004-01-02 | BIG | 0.081% | 3.8% | 2517 |
| SSP@2004-01-02 | SSP | 0.079% | 3.7% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00604 | 124.5% | 0.7525% | 3.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00938 | 55.4% | 0.5194% | 2.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00646 | 78.7% | 0.5084% | 2.4% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00876 | 54.5% | 0.4769% | 2.3% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00864 | 51.7% | 0.4464% | 2.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00650 | 64.9% | 0.4216% | 2.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00639 | 65.2% | 0.4162% | 2.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00646 | 60.8% | 0.3931% | 1.9% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00585 | 66.0% | 0.3862% | 1.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00606 | 62.9% | 0.3815% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.20 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **68,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
