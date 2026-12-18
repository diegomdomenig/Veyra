# r2_xs51_insider_vs_short__ctr_bear_flow_w2_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 2, k = 2, H = 40; flow inputs throughout.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 27% / -24% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.91 |
| residual Sharpe after momentum and reversal | 1.15 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.87 |
| rank IC x 100 | 0.36 | 0.10 |
| IC t-stat | 2.91 | 1.01 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.92 |
| Sharpe, gross, best-net half-life | 0.70 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.36 |
| best-net half-life | 40 | 20 |
| style R² | 0.21 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **1.15** | -0.13 | -0.05 | 0.11 |
| unsmoothed (h0) | 0.88 | 1.15 | -0.13 | -0.05 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.05 | 0.04 | -0.01 | -0.01 | 0.08 | -0.39 | 0.04 | -0.18 | -0.10 | 0.14 | 0.12 | -0.06 | 0.06 | -0.10 | 0.21 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.88 | -0.62% | 2.03% | 16.1% |
| 2 | -0.04 | 0.75 | -0.08% | 1.20% | 9.5% |
| 5 | 0.09 | 0.74 | 0.17% | 0.90% | 7.1% |
| 10 | 0.19 | 0.74 | 0.33% | 0.70% | 5.5% |
| 20 | 0.27 | 0.74 | 0.45% | 0.53% | 4.2% |
| 40 | 0.29 | 0.70 | 0.47% | 0.41% | 3.2% |
| 60 | 0.28 | 0.67 | 0.44% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.35 | 0.35 | 0.32 | 0.36 | 0.30 | 0.29 | 0.31 | 0.30 | 0.32 | 0.34 | 0.38 | 0.41 | 0.34 | 0.36 | 0.35 | 0.33 | 0.37 | 0.40 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.15 | -0.17 | 1.15 | -0.17 | 0.85 | 0.46 |
| 2013 | 0.77 | 1.66 | -0.35 | 1.66 | -0.35 | 0.49 | -0.08 |
| 2014 | 0.80 | 1.30 | -0.26 | 1.30 | -0.26 | -0.64 | -1.13 |
| 2015 | 0.77 | 0.11 | -1.04 | 0.11 | -1.04 | 0.11 | -0.24 |
| 2016 | -0.28 | 0.69 | -0.44 | 0.69 | -0.44 | 1.80 | 1.41 |
| 2017 | 0.11 | 1.99 | 0.64 | 1.99 | 0.64 | 1.09 | 0.66 |
| 2018 | 0.01 | -0.12 | -1.45 | -0.12 | -1.45 | -0.07 | -0.56 |
| 2019 | 0.89 | 3.71 | 2.50 | 3.71 | 2.50 | 2.92 | 2.54 |
| 2020 | 0.19 | 1.17 | 0.34 | 1.17 | 0.34 | 1.18 | 0.77 |
| 2021 | 0.10 | -1.85 | -2.94 | -1.85 | -2.94 | -1.05 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 95% of the gross P&L (27% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.62% against 1.65%).
- Against the market: long side 0.47% a year (Sharpe 0.40), short side 1.18% (Sharpe 0.67; positive = its names lagged the market); long share 29%. Raw: long 8.34%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.20% | 0.88 | 0.30 |
| mid | 16% | 0.27% | 0.18 | 0.32 |
| high | 11% | 0.18% | 0.18 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.098% | -5.9% | 1491 |
| AXK@2004-01-02 | AXDX | 0.097% | 5.8% | 1302 |
| FMI@2013-09-25 |  | -0.095% | -5.7% | 862 |
| AVII@2004-01-02 | SRPT | 0.090% | 5.5% | 2328 |
| ENPH@2012-03-30 | ENPH | -0.081% | -4.9% | 989 |
| REXX@2007-07-25 | REXX | -0.073% | -4.4% | 839 |
| FLGT@2016-09-29 | FLGT | -0.063% | -3.8% | 442 |
| GME@2004-01-02 | GME | -0.061% | -3.7% | 2285 |
| RUBI@2014-04-02 | MGNI | -0.060% | -3.6% | 944 |
| LPSN@2004-01-02 | LPSN | -0.056% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00392 | 199.7% | 0.7835% | 4.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00445 | 103.9% | -0.4625% | -2.8% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00730 | 58.7% | -0.4281% | -2.6% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00587 | 67.6% | 0.3969% | 2.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00367 | 95.2% | -0.3493% | -2.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00540 | 61.9% | -0.3341% | -2.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00522 | 54.5% | -0.2842% | -1.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00586 | -48.4% | 0.2839% | 1.7% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00636 | -44.1% | -0.2805% | -1.7% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.00756 | -35.6% | 0.2693% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.17 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **67,377**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
