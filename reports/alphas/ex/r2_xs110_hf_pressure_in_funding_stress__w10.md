# r2_xs110_hf_pressure_in_funding_stress__w10

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) with OW46's catalogue form as P (w = 10).

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.33 / 1.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 16% / 12% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.53 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.99 |
| residual Sharpe after momentum and reversal | 1.33 | 1.37 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.05 |
| rank IC x 100 | 0.24 | 0.30 |
| IC t-stat | 3.07 | 3.31 |
| P&L t-stat, gross, unsmoothed | 3.18 | 3.06 |
| Sharpe, gross, best-net half-life | 0.53 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.33** | -0.01 | -0.14 | 0.06 |
| unsmoothed (h0) | 1.10 | 1.33 | -0.01 | -0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | 0.07 | 0.05 | -0.05 | 0.02 | 0.33 | 0.11 | 0.16 | 0.08 | -0.17 | -0.19 | -0.21 | -0.20 | 0.13 | 0.16 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 1.10 | -3.41% | 5.62% | 44.6% |
| 2 | -0.63 | 0.75 | -1.38% | 2.76% | 21.9% |
| 5 | -0.47 | 0.57 | -1.00% | 1.97% | 15.7% |
| 10 | -0.33 | 0.49 | -0.69% | 1.50% | 11.9% |
| 20 | -0.15 | 0.50 | -0.32% | 1.12% | 8.9% |
| 40 | 0.00 | 0.53 | 0.01% | 0.85% | 6.8% |
| 60 | 0.07 | 0.53 | 0.14% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.14 | 0.12 | 0.12 | 0.09 | 0.07 | 0.04 | 0.01 | 0.06 | 0.07 | 0.15 | 0.13 | 0.14 | 0.15 | 0.06 | 0.06 | 0.06 | 0.08 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.81 | -2.48 | 1.81 | -2.48 | -0.01 | -0.76 |
| 2013 | -0.18 | -2.06 | -7.23 | -2.06 | -7.23 | -0.93 | -1.71 |
| 2014 | 0.32 | 2.27 | -0.89 | 2.27 | -0.89 | 1.81 | 1.21 |
| 2015 | 0.76 | 2.10 | -0.25 | 2.10 | -0.25 | 1.30 | 0.93 |
| 2016 | 0.23 | 1.52 | -0.57 | 1.52 | -0.57 | 0.03 | -0.47 |
| 2017 | -0.04 | 0.84 | -2.19 | 0.84 | -2.19 | 0.09 | -0.46 |
| 2018 | 0.38 | 0.86 | -2.27 | 0.86 | -2.27 | 0.95 | 0.45 |
| 2019 | 0.67 | 1.65 | -1.03 | 1.65 | -1.03 | -0.73 | -1.27 |
| 2020 | 0.32 | 0.42 | -1.44 | 0.42 | -1.44 | 1.32 | 1.02 |
| 2021 | -0.06 | 1.09 | -1.19 | 1.09 | -1.19 | 0.30 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 42% of the gross P&L (16% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.55% against 2.46%).
- Against the market: long side 1.49% a year (Sharpe 0.92), short side 0.97% (Sharpe 0.52; positive = its names lagged the market); long share 61%. Raw: long 9.37%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.84% | 0.64 | 0.37 |
| mid | 34% | 0.83% | 0.66 | 0.33 |
| high | 32% | 0.79% | 0.82 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.074% | 3.0% | 1570 |
| PBYI@2012-10-19 | PBYI | -0.070% | -2.9% | 1946 |
| AXSM@2015-11-19 | AXSM | 0.059% | 2.4% | 690 |
| XON@2013-08-08 |  | 0.053% | 2.1% | 1342 |
| AXK@2004-01-02 | AXDX | 0.050% | 2.0% | 1297 |
| NVRO@2014-11-06 | NVRO | 0.050% | 2.0% | 1547 |
| TRGP@2010-12-07 | TRGP | 0.046% | 1.9% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.043% | -1.7% | 1906 |
| OCGN@2019-09-30 | OCGN | 0.042% | 1.7% | 208 |
| EGHT@2004-01-02 | EGHT | 0.042% | 1.7% | 2302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00182 | 295.4% | -0.5368% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00231 | 172.2% | 0.3975% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00252 | 151.2% | 0.3806% | 1.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00216 | 120.1% | -0.2594% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00215 | 114.4% | -0.2464% | -1.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00275 | 88.3% | -0.2426% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00207 | 112.2% | -0.2326% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00182 | 121.7% | -0.2214% | -0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00211 | 103.9% | 0.2193% | 0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00201 | 106.0% | 0.2127% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.29 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **72,907**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
