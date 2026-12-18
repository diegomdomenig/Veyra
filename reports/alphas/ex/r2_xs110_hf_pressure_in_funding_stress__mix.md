# r2_xs110_hf_pressure_in_funding_stress__mix

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; z(P) + max(S, 0) z(P_neg): stress tilts the book to losing HF holders (w = 21).

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 16% / 1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.74 |
| residual Sharpe after momentum and reversal | 1.05 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.78 |
| rank IC x 100 | 0.22 | 0.25 |
| IC t-stat | 2.96 | 2.67 |
| P&L t-stat, gross, unsmoothed | 2.61 | 2.31 |
| Sharpe, gross, best-net half-life | 0.37 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **1.05** | 0.02 | -0.11 | 0.04 |
| unsmoothed (h0) | 0.89 | 1.05 | 0.02 | -0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | 0.04 | 0.04 | -0.04 | 0.01 | 0.31 | 0.08 | 0.16 | 0.08 | -0.17 | -0.19 | -0.18 | -0.19 | 0.11 | 0.14 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.89 | -2.41% | 4.04% | 32.1% |
| 2 | -0.44 | 0.56 | -0.93% | 1.86% | 14.8% |
| 5 | -0.34 | 0.42 | -0.70% | 1.33% | 10.5% |
| 10 | -0.25 | 0.37 | -0.52% | 1.04% | 8.2% |
| 20 | -0.17 | 0.35 | -0.34% | 0.81% | 6.4% |
| 40 | -0.09 | 0.35 | -0.18% | 0.64% | 5.1% |
| 60 | -0.03 | 0.37 | -0.06% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.15 | 0.13 | 0.15 | 0.09 | 0.11 | 0.11 | 0.09 | 0.09 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.03 | 0.03 | 0.04 | 0.06 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.90 | -1.26 | 1.90 | -1.26 | 0.40 | -0.22 |
| 2013 | -0.25 | -1.58 | -5.35 | -1.58 | -5.35 | 0.00 | -0.62 |
| 2014 | 0.36 | 1.02 | -1.40 | 1.02 | -1.40 | 1.12 | 0.57 |
| 2015 | 0.33 | 0.80 | -0.95 | 0.80 | -0.95 | 1.00 | 0.63 |
| 2016 | 0.32 | 0.62 | -1.03 | 0.62 | -1.03 | -0.31 | -0.75 |
| 2017 | 0.07 | 0.63 | -1.89 | 0.63 | -1.89 | 0.17 | -0.28 |
| 2018 | 0.55 | 0.99 | -1.56 | 0.99 | -1.56 | 0.94 | 0.53 |
| 2019 | 0.25 | 0.62 | -1.46 | 0.62 | -1.46 | -1.23 | -1.69 |
| 2020 | 0.20 | 1.20 | -0.22 | 1.20 | -0.22 | 1.02 | 0.75 |
| 2021 | 0.06 | 2.02 | 0.32 | 2.02 | 0.32 | 0.10 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 54% of the gross P&L (16% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.94% against 1.89%).
- Against the market: long side 1.34% a year (Sharpe 0.86), short side 0.55% (Sharpe 0.30; positive = its names lagged the market); long share 71%. Raw: long 9.22%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.53% | 0.43 | 0.37 |
| mid | 37% | 0.69% | 0.57 | 0.33 |
| high | 35% | 0.67% | 0.73 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.068% | 3.6% | 2517 |
| OMER@2009-10-08 | OMER | -0.064% | -3.4% | 1732 |
| AXSM@2015-11-19 | AXSM | 0.054% | 2.9% | 685 |
| THC@2004-01-02 | THC | -0.054% | -2.8% | 2472 |
| DXPE@2004-01-02 | DXPE | 0.052% | 2.8% | 2161 |
| ZGNX@2010-11-23 | ZGNX | 0.050% | 2.7% | 1564 |
| ITMN@2004-01-02 |  | -0.049% | -2.6% | 690 |
| AXK@2004-01-02 | AXDX | 0.049% | 2.6% | 1292 |
| LCI@2004-01-02 | LCI | -0.048% | -2.5% | 1629 |
| PBYI@2012-10-19 | PBYI | -0.047% | -2.5% | 1941 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00183 | 295.4% | -0.5407% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00247 | 170.8% | -0.4219% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00211 | 172.2% | 0.3632% | 1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00232 | 151.2% | 0.3511% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00123 | 193.5% | -0.2387% | -1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00192 | 121.7% | -0.2342% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00192 | 120.1% | -0.2300% | -1.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00219 | 101.1% | -0.2210% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00198 | 108.0% | -0.2139% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00201 | 106.0% | 0.2129% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.25 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **72,851**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
