# r2_fc10_cash_vs_accrual_growth__ttm_fcf

TTM version with free cash flow: the four-quarter change of (2 x (cfo_ttm - capex_ttm) - net_income_ttm) over assets[4]; held 60 sessions.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.77 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.83 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 11% / 38% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 2.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 1.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.69 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.69 | 0.39 |
| residual Sharpe after momentum and reversal | 0.77 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.71 |
| rank IC x 100 | 0.36 | 0.32 |
| IC t-stat | 2.09 | 1.70 |
| P&L t-stat, gross, unsmoothed | 0.94 | 0.54 |
| Sharpe, gross, best-net half-life | 0.82 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.28 |
| best-net half-life | 5 | 40 |
| style R² | 0.20 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.77** | 0.11 | 0.03 | 0.11 |
| unsmoothed (h0) | 0.69 | 0.64 | 0.12 | 0.03 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.11 | 0.16 | -0.00 | -0.09 | 0.28 | -0.01 | 0.02 | -0.01 | -0.24 | -0.21 | 0.08 | -0.13 | 0.16 | 0.20 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.69 | -0.09% | 1.02% | 8.1% |
| 2 | 0.26 | 0.82 | 0.45% | 0.71% | 5.6% |
| 5 | 0.34 | 0.82 | 0.59% | 0.57% | 4.6% |
| 10 | 0.30 | 0.69 | 0.52% | 0.40% | 3.2% |
| 20 | 0.25 | 0.61 | 0.42% | 0.37% | 3.0% |
| 40 | 0.26 | 0.60 | 0.45% | 0.36% | 2.9% |
| 60 | 0.20 | 0.53 | 0.35% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.28 | 0.29 | 0.30 | 0.28 | 0.31 | 0.33 | 0.34 | 0.34 | 0.33 | 0.30 | 0.30 | 0.30 | 0.35 | 0.34 | 0.31 | 0.28 | 0.26 | 0.28 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.13 | 0.41 | -0.05 | -0.07 | -0.79 | 0.41 | -0.05 |
| 2023 | 0.59 | 1.30 | 0.81 | 1.54 | 0.78 | 1.30 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 15% of the gross P&L (11% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.38% against 1.42%).
- Against the market: long side 0.19% a year (Sharpe 0.11), short side 1.23% (Sharpe 0.69; positive = its names lagged the market); long share 14%. Raw: long 1.10%, short 0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.38% | 0.39 | 0.34 |
| mid | 22% | 0.31% | 0.35 | 0.33 |
| high | 51% | 0.73% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.352% | 24.8% | 465 |
| APPY@2007-08-28 | RIOT | 0.154% | 10.8% | 331 |
| RETA@2016-05-26 |  | 0.140% | 9.9% | 430 |
| CUTR@2004-03-31 | CUTR | 0.130% | 9.2% | 421 |
| DMYI@2021-01-04 | IONQ | -0.122% | -8.6% | 263 |
| RYTM@2017-10-05 | RYTM | 0.118% | 8.3% | 333 |
| IMGN@2004-01-02 | IMGN | -0.117% | -8.2% | 206 |
| FHC@2007-07-09 | VERU | -0.113% | -7.9% | 177 |
| VTYX@2021-10-21 | VTYX | 0.108% | 7.6% | 122 |
| RXDX@2021-03-12 |  | -0.107% | -7.6% | 183 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00164 | 198.9% | 0.3261% | 11.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00100 | 165.7% | -0.1664% | -5.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00147 | 109.2% | 0.1606% | 5.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00095 | 135.8% | -0.1288% | -4.6% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00126 | -80.6% | 0.1014% | 3.6% | yes |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00100 | 97.0% | 0.0966% | 3.4% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00167 | 56.0% | 0.0938% | 3.3% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00162 | -56.9% | -0.0924% | -3.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00109 | -83.1% | 0.0905% | 3.2% | yes |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00109 | 82.8% | -0.0899% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -5% of the gross P&L (11% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.09% against 1.18%).
- Against the market: long side 0.68% a year (Sharpe 0.37), short side 0.51% (Sharpe 0.28; positive = its names lagged the market); long share 57%. Raw: long 1.58%, short -0.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.41% | 0.43 | 0.34 |
| mid | 34% | 0.40% | 0.43 | 0.33 |
| high | 31% | 0.37% | 0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.330% | 28.0% | 431 |
| APPY@2007-08-28 | RIOT | 0.158% | 13.4% | 315 |
| RETA@2016-05-26 |  | 0.149% | 12.7% | 403 |
| CLSK@2020-01-24 | CLSK | -0.140% | -11.9% | 67 |
| CUTR@2004-03-31 | CUTR | 0.122% | 10.3% | 392 |
| CCXI@2012-02-08 |  | 0.119% | 10.1% | 193 |
| DMYI@2021-01-04 | IONQ | -0.118% | -10.0% | 247 |
| MYOV@2016-10-27 |  | -0.115% | -9.8% | 292 |
| ITEK@2015-02-18 | RCKT | -0.107% | -9.0% | 453 |
| PTON@2019-09-26 | PTON | 0.105% | 8.9% | 431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00161 | 198.9% | 0.3199% | 13.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00205 | 109.2% | 0.2237% | 9.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00101 | 165.7% | -0.1681% | -7.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00098 | 135.8% | -0.1335% | -5.7% |  |
| 2023-02-09 | FHC@2007-07-09 | VERU | 0.00569 | -22.6% | -0.1287% | -5.5% |  |
| 2022-10-31 | TSP@2021-04-15 | TSP | -0.00221 | -45.6% | 0.1007% | 4.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00101 | 97.0% | 0.0981% | 4.2% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00175 | 56.0% | 0.0980% | 4.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00140 | 68.4% | -0.0960% | -4.1% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | -0.00239 | 40.1% | -0.0957% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.52 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **3,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
