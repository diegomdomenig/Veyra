# r2_xs51_insider_vs_short__ctr_bear_flow_k1_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 1, H = 40; flow inputs throughout.

Family XS, catalogue idea XS51; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 21% / 28% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0029 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 0.79% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.84 |
| residual Sharpe after momentum and reversal | 0.96 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.72 |
| rank IC x 100 | 0.12 | -0.15 |
| IC t-stat | 0.37 | -0.71 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.19 |
| Sharpe, gross, best-net half-life | 0.39 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.02 |
| best-net half-life | 60 | 0 |
| style R² | 0.29 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.96** | -0.16 | -0.02 | 0.19 |
| unsmoothed (h0) | 0.75 | 0.96 | -0.16 | -0.02 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | -0.02 | 0.08 | 0.01 | 0.15 | -0.48 | -0.08 | -0.12 | -0.14 | 0.11 | 0.07 | -0.08 | 0.04 | -0.16 | 0.29 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.75 | -0.67% | 1.82% | 14.4% |
| 2 | -0.28 | 0.48 | -0.52% | 1.13% | 9.0% |
| 5 | -0.24 | 0.40 | -0.42% | 0.88% | 7.0% |
| 10 | -0.19 | 0.36 | -0.33% | 0.70% | 5.6% |
| 20 | -0.12 | 0.35 | -0.20% | 0.56% | 4.4% |
| 40 | -0.07 | 0.35 | -0.12% | 0.45% | 3.6% |
| 60 | -0.01 | 0.39 | -0.01% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.15 | 0.21 | 0.03 | -0.03 | -0.09 | -0.10 | -0.00 | 0.03 | 0.08 | 0.21 | 0.25 | 0.27 | 0.37 | 0.30 | 0.26 | 0.31 | 0.48 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.19 | 1.25 | 0.28 | 1.25 | 0.28 | 0.90 | 0.51 |
| 2023 | 0.05 | 0.06 | -1.29 | 0.06 | -1.29 | -0.19 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 95% of the gross P&L (21% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.15% against 1.40%).
- Against the market: long side 0.15% a year (Sharpe 0.13), short side 1.27% (Sharpe 0.72; positive = its names lagged the market); long share 10%. Raw: long 1.05%, short 0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 1.42% | 1.13 | 0.30 |
| mid | 22% | 0.31% | 0.25 | 0.33 |
| high | -23% | -0.32% | -0.32 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UPST@2020-12-16 | UPST | -0.281% | -20.0% | 501 |
| TUP@2004-01-02 | TUP | 0.244% | 17.4% | 231 |
| ESTC@2018-10-05 | ESTC | 0.220% | 15.7% | 501 |
| KRTX@2019-06-28 | KRTX | 0.207% | 14.8% | 480 |
| HSAC@2019-06-21 | IMVT | -0.205% | -14.6% | 249 |
| OM@2020-09-15 | OM | 0.198% | 14.1% | 147 |
| KOD@2018-10-04 | KOD | -0.190% | -13.5% | 40 |
| TDSC@2004-01-02 | DDD | 0.188% | 13.4% | 458 |
| FLGT@2016-09-29 | FLGT | 0.176% | 12.6% | 501 |
| LYFT@2019-03-29 | LYFT | -0.169% | -12.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00330 | 97.0% | -0.3206% | -11.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00409 | -74.6% | 0.3052% | 10.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00363 | -80.4% | -0.2918% | -10.5% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00374 | 71.8% | 0.2685% | 9.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00237 | -83.1% | 0.1970% | 7.1% | yes |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00306 | -60.9% | 0.1864% | 6.7% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00340 | 54.0% | -0.1836% | -6.6% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00322 | 50.6% | -0.1631% | -5.8% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00327 | -49.9% | 0.1631% | 5.8% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00365 | -44.3% | 0.1618% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.14 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **4,838**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
