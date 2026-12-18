# r2_xs110_hf_pressure_in_funding_stress__eq

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) with P and C both z-scored, so the crowding term is not swamped.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.22 / 1.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 16% / 9% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 3.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 0.90 |
| residual Sharpe after momentum and reversal | 1.22 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.95 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 3.07 | 2.83 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.71 |
| Sharpe, gross, best-net half-life | 0.37 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.22** | 0.01 | -0.12 | 0.04 |
| unsmoothed (h0) | 1.04 | 1.22 | 0.01 | -0.12 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | 0.05 | 0.05 | -0.06 | 0.01 | 0.28 | 0.13 | 0.13 | 0.06 | -0.15 | -0.17 | -0.18 | -0.17 | 0.09 | 0.12 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 1.04 | -1.99% | 4.00% | 31.7% |
| 2 | -0.33 | 0.65 | -0.71% | 1.85% | 14.7% |
| 5 | -0.28 | 0.46 | -0.60% | 1.32% | 10.5% |
| 10 | -0.23 | 0.39 | -0.48% | 1.03% | 8.2% |
| 20 | -0.17 | 0.35 | -0.34% | 0.80% | 6.4% |
| 40 | -0.10 | 0.34 | -0.20% | 0.63% | 5.0% |
| 60 | -0.04 | 0.37 | -0.07% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.17 | 0.14 | 0.15 | 0.10 | 0.10 | 0.09 | 0.08 | 0.07 | 0.05 | 0.07 | 0.08 | 0.07 | 0.07 | 0.02 | 0.01 | 0.03 | 0.05 | 0.06 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.98 | -1.17 | 1.98 | -1.17 | 0.33 | -0.29 |
| 2013 | -0.26 | -1.59 | -5.32 | -1.59 | -5.32 | -0.09 | -0.72 |
| 2014 | 0.36 | 1.11 | -1.30 | 1.11 | -1.30 | 0.68 | 0.11 |
| 2015 | 0.31 | 0.70 | -1.01 | 0.70 | -1.01 | 0.95 | 0.58 |
| 2016 | 0.31 | 0.73 | -0.92 | 0.73 | -0.92 | -0.11 | -0.54 |
| 2017 | 0.05 | 0.67 | -1.81 | 0.67 | -1.81 | 0.18 | -0.27 |
| 2018 | 0.59 | 1.47 | -0.95 | 1.47 | -0.95 | 0.98 | 0.57 |
| 2019 | 0.24 | 0.54 | -1.55 | 0.54 | -1.55 | -1.32 | -1.78 |
| 2020 | 0.35 | 1.81 | 0.54 | 1.81 | 0.54 | 1.30 | 1.02 |
| 2021 | 0.06 | 2.10 | 0.38 | 2.10 | 0.38 | 0.07 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 63% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.30% against 2.25%).
- Against the market: long side 1.49% a year (Sharpe 0.94), short side 0.77% (Sharpe 0.42; positive = its names lagged the market); long share 66%. Raw: long 9.37%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.61% | 0.48 | 0.37 |
| mid | 38% | 0.86% | 0.71 | 0.33 |
| high | 35% | 0.79% | 0.83 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.067% | 3.0% | 2517 |
| OMER@2009-10-08 | OMER | -0.066% | -2.9% | 1734 |
| AXSM@2015-11-19 | AXSM | 0.057% | 2.5% | 685 |
| DXPE@2004-01-02 | DXPE | 0.055% | 2.4% | 2161 |
| THC@2004-01-02 | THC | -0.053% | -2.4% | 2472 |
| SNTA@2007-02-06 | MDGL | 0.052% | 2.3% | 1309 |
| ZGNX@2010-11-23 | ZGNX | 0.051% | 2.2% | 1565 |
| PBYI@2012-10-19 | PBYI | -0.049% | -2.2% | 1941 |
| AXK@2004-01-02 | AXDX | 0.049% | 2.2% | 1292 |
| RUN@2015-08-05 | RUN | 0.047% | 2.1% | 1294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00184 | 295.4% | -0.5447% | -2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00211 | 172.2% | 0.3632% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00232 | 151.2% | 0.3511% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00204 | 170.8% | -0.3480% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00123 | 193.5% | -0.2387% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00191 | 121.7% | -0.2323% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00192 | 120.1% | -0.2300% | -1.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00218 | 101.1% | -0.2208% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00201 | 106.0% | 0.2129% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00196 | 108.0% | -0.2119% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.27 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **71,871**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
