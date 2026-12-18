# r2_lc11_passenger_rev__1530_thr1

[1530] with mover threshold |z_j| > 1.

Family LC, catalogue idea LC11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.76** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.72 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.66 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 38% / 36% |
| rank IC (1 session ahead), mean | 0.0104 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0324 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.67 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.25 | -0.85 |
| residual Sharpe after momentum and reversal | 0.72 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.57 |
| rank IC x 100 | 1.04 | -0.02 |
| IC t-stat | 1.65 | -0.03 |
| P&L t-stat, gross, unsmoothed | -0.39 | -1.38 |
| Sharpe, gross, best-net half-life | 0.26 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.76 | **0.72** | 0.05 | 0.11 | 0.03 |
| unsmoothed (h0) | -0.25 | -0.27 | 0.06 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.11 | 0.03 | 0.10 | -0.13 | 0.07 | 0.04 | -0.14 | 0.10 | -0.05 | -0.05 | -0.00 | 0.00 | 0.00 | 0.03 | 0.07 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.73 | -0.25 | -23.50% | 21.69% | 172.1% |
| 2 | -1.63 | 0.61 | -5.77% | 7.69% | 61.0% |
| 5 | -0.76 | 0.76 | -2.08% | 3.92% | 31.1% |
| 10 | -0.60 | 0.52 | -1.37% | 2.32% | 18.4% |
| 20 | -0.56 | 0.26 | -1.15% | 1.43% | 11.4% |
| 40 | -0.68 | -0.03 | -1.29% | 0.98% | 7.8% |
| 60 | -0.83 | -0.25 | -1.56% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.04 | -0.17 | -0.87 | 0.69 | 0.21 | -0.57 | 1.29 | -0.00 | -0.09 | -0.67 | -0.53 | -0.04 | 1.47 | -0.06 | -1.25 | -0.58 | 0.02 | 0.56 | 0.71 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.69 | 0.07 | -1.43 | -1.12 | -4.76 | -0.14 | -0.92 |
| 2023 | 1.40 | 1.49 | -0.05 | 0.56 | -2.79 | 0.77 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.76

- Top 1% of name-days: 69% of the gross P&L (38% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.78% against 2.09%).
- Against the market: long side 1.94% a year (Sharpe 0.79), short side 0.18% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 2.86%, short -0.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.25% | 0.20 | 0.19 |
| mid | 30% | 0.62% | 0.36 | 0.26 |
| high | 58% | 1.22% | 0.47 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LYFT@2019-03-29 | LYFT | 0.471% | 22.5% | 501 |
| APPY@2007-08-28 | RIOT | -0.407% | -19.5% | 421 |
| LCID@2021-07-26 | LCID | -0.367% | -17.6% | 316 |
| BBIO@2019-06-27 | BBIO | 0.356% | 17.0% | 501 |
| FD@2004-01-02 | M | 0.352% | 16.9% | 501 |
| SHOP@2015-05-21 | SHOP | 0.337% | 16.1% | 501 |
| SMG@2004-01-02 | SMG | -0.320% | -15.3% | 501 |
| BBBY@2004-01-02 | BBBY | 0.310% | 14.8% | 190 |
| UPST@2020-12-16 | UPST | 0.303% | 14.5% | 501 |
| MARA@2014-07-28 | MARA | -0.283% | -13.6% | 481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00796 | 75.9% | 0.6035% | 14.5% |  |
| 2022-08-02 | LCID@2021-07-26 | LCID | -0.07881 | 6.5% | -0.5104% | -12.3% |  |
| 2022-05-09 | APPY@2007-08-28 | RIOT | 0.02538 | -19.2% | -0.4868% | -11.7% |  |
| 2023-05-04 | VIA.B@2004-01-02 | PARA | -0.01599 | -28.4% | 0.4534% | 10.9% |  |
| 2023-05-05 | RDFN@2017-07-28 | RDFN | -0.01299 | 33.2% | -0.4312% | -10.4% |  |
| 2023-08-02 | SMG@2004-01-02 | SMG | 0.02033 | -19.0% | -0.3865% | -9.3% |  |
| 2023-05-11 | FCBP@2004-01-02 | PACW | 0.01577 | -22.7% | -0.3579% | -8.6% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00524 | 66.5% | 0.3481% | 8.4% |  |
| 2023-04-28 | SNAP@2017-03-02 | SNAP | -0.02034 | -17.0% | 0.3468% | 8.4% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00462 | -67.2% | 0.3104% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -6% of the gross P&L (53% of the absolute contributions); top 10 names: 273%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -1.34% against -1.57%).
- Against the market: long side 1.93% a year (Sharpe 0.38), short side -3.49% (Sharpe -0.62; positive = its names lagged the market); long share -125%. Raw: long 2.11%, short -3.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -81% | 1.27% | 0.50 | 0.23 |
| mid | -178% | 2.79% | 0.69 | 0.26 |
| high | 360% | -5.63% | -0.95 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | -1.611% | 102.9% | 418 |
| RDFN@2017-07-28 | RDFN | -1.060% | 67.7% | 417 |
| RIVN@2021-11-10 | RIVN | -1.032% | 65.9% | 291 |
| SFIX@2017-11-17 | SFIX | 1.029% | -65.7% | 185 |
| AMC@2013-12-18 | AMC | -0.847% | 54.1% | 414 |
| CHPT@2021-03-01 | CHPT | 0.841% | -53.7% | 397 |
| FCBP@2004-01-02 |  | -0.797% | 50.9% | 498 |
| UBER@2019-05-10 | UBER | -0.788% | 50.3% | 498 |
| LCID@2021-07-26 | LCID | -0.779% | 49.8% | 315 |
| MSTR@2004-01-02 | MSTR | 0.765% | -48.8% | 498 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | RDFN@2017-07-28 | RDFN | -0.06601 | 33.2% | -2.1910% | 70.4% |  |
| 2023-08-29 | RIVN@2021-11-10 | RIVN | -0.24328 | 8.7% | -2.1093% | 67.8% |  |
| 2022-01-12 | SFIX@2017-11-17 | SFIX | -0.34723 | -6.0% | 2.0798% | -66.8% |  |
| 2023-12-27 | MSTR@2004-01-02 | MSTR | 0.18455 | 11.1% | 2.0420% | -65.6% |  |
| 2023-12-29 | APPY@2007-08-28 | RIOT | 0.16599 | -12.1% | -2.0088% | 64.5% |  |
| 2023-05-11 | FCBP@2004-01-02 | PACW | 0.05671 | -22.7% | -1.2871% | 41.4% |  |
| 2023-08-15 | DFSw@2007-06-14 | DFS | 0.12513 | -9.4% | -1.1812% | 38.0% |  |
| 2023-09-07 | PI@2016-07-21 | PI | -0.15106 | -6.6% | 1.0028% | -32.2% |  |
| 2023-04-28 | SNAP@2017-03-02 | SNAP | -0.05764 | -17.0% | 0.9827% | -31.6% |  |
| 2022-06-28 | CVNA@2017-04-28 | CVNA | 0.05227 | -18.5% | -0.9648% | 31.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.61 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
