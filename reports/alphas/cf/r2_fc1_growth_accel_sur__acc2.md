# r2_fc1_growth_accel_sur__acc2

Two-quarter revenue acceleration G4(rev) - G4(rev)[2], unscaled; held 60 sessions from the release (a sustained change, less base noise).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.73 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 7.9% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.83% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 1.06 |
| residual Sharpe after momentum and reversal | 1.23 | 1.32 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 1.06 |
| rank IC x 100 | 0.48 | 0.66 |
| IC t-stat | 2.27 | 2.55 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.54 |
| Sharpe, gross, best-net half-life | 1.19 | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.58 |
| best-net half-life | 0 | 0 |
| style R² | 0.29 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **1.23** | 0.10 | -0.08 | 0.11 |
| unsmoothed (h0) | 1.19 | 1.23 | 0.10 | -0.08 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.17 | 0.07 | -0.01 | 0.11 | -0.17 | 0.28 | 0.18 | -0.17 | 0.17 | -0.03 | -0.04 | -0.28 | -0.02 | -0.08 | 0.29 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 1.19 | 0.92% | 0.99% | 7.9% |
| 2 | 0.15 | 0.64 | 0.29% | 0.66% | 5.3% |
| 5 | -0.00 | 0.40 | -0.00% | 0.54% | 4.3% |
| 10 | 0.05 | 0.40 | 0.10% | 0.44% | 3.5% |
| 20 | 0.01 | 0.33 | 0.02% | 0.41% | 3.2% |
| 40 | -0.10 | 0.20 | -0.21% | 0.39% | 3.1% |
| 60 | -0.20 | 0.08 | -0.45% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.43 | 0.41 | 0.40 | 0.36 | 0.39 | 0.37 | 0.32 | 0.28 | 0.31 | 0.34 | 0.35 | 0.37 | 0.37 | 0.37 | 0.37 | 0.38 | 0.36 | 0.39 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.07 | 3.60 | 2.91 | 3.60 | 2.91 | 3.60 | 2.91 |
| 2023 | -0.13 | -1.45 | -2.15 | -1.45 | -2.15 | -1.45 | -2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.10% against 2.16%).
- Against the market: long side 1.30% a year (Sharpe 0.94), short side 0.83% (Sharpe 0.57; positive = its names lagged the market); long share 61%. Raw: long 2.21%, short -0.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.19% | -0.21 | 0.33 |
| mid | 31% | 0.66% | 0.61 | 0.34 |
| high | 78% | 1.69% | 1.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.204% | 9.5% | 401 |
| MARA@2014-07-28 | MARA | 0.160% | 7.4% | 421 |
| KYMR@2020-08-21 | KYMR | -0.157% | -7.3% | 290 |
| RXDX@2021-03-12 |  | -0.136% | -6.3% | 170 |
| YMAB@2018-09-21 | YMAB | -0.124% | -5.7% | 59 |
| ARQT@2020-01-31 | ARQT | -0.111% | -5.1% | 119 |
| NVAX@2004-01-02 | NVAX | 0.110% | 5.1% | 454 |
| AEHR@2004-01-02 | AEHR | -0.106% | -4.9% | 441 |
| BBIO@2019-06-27 | BBIO | 0.102% | 4.7% | 388 |
| TPIC@2016-07-22 | TPIC | -0.102% | -4.7% | 402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00165 | 198.9% | 0.3281% | 7.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00068 | 268.1% | 0.1815% | 4.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00108 | 165.7% | -0.1782% | -4.2% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00212 | -59.6% | -0.1264% | -2.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00082 | 135.8% | -0.1112% | -2.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00131 | 82.8% | 0.1083% | 2.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00122 | 87.5% | -0.1067% | -2.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00128 | -83.1% | -0.1064% | -2.5% | yes |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00136 | 75.9% | 0.1035% | 2.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00123 | 82.5% | -0.1013% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.49 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
