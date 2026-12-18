# r2_xs51_insider_vs_short__agree_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; rk(INET) (1 + 2 max(-SHT, 0) 1[IB >= 1]) - 1[IABS >= 2, build > 0] (1 + max(SHT, 0)) (the agreement reading: insider buys where shorts are few); position inputs where at least half the universe has u (2018 on), flow inputs before; z-scored.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 15% / -40% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.58 |
| residual Sharpe after momentum and reversal | 0.95 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.58 |
| rank IC x 100 | 0.02 | -0.08 |
| IC t-stat | 0.35 | -0.93 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.78 |
| Sharpe, gross, best-net half-life | 0.25 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.58 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.95** | -0.27 | 0.05 | 0.53 |
| unsmoothed (h0) | 0.46 | 0.95 | -0.27 | 0.05 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.19 | -0.13 | -0.07 | 0.07 | 0.04 | -0.69 | -0.13 | -0.35 | -0.18 | 0.35 | 0.36 | 0.25 | 0.29 | -0.26 | 0.58 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.46 | -0.55% | 1.09% | 8.6% |
| 2 | -0.23 | 0.33 | -0.40% | 0.73% | 5.8% |
| 5 | -0.17 | 0.29 | -0.31% | 0.59% | 4.6% |
| 10 | -0.15 | 0.25 | -0.28% | 0.49% | 3.9% |
| 20 | -0.16 | 0.19 | -0.30% | 0.41% | 3.3% |
| 40 | -0.17 | 0.14 | -0.33% | 0.35% | 2.8% |
| 60 | -0.19 | 0.10 | -0.37% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.01 | 0.00 | 0.00 | 0.02 | 0.01 | 0.02 | 0.03 | 0.02 | 0.01 | 0.02 | 0.02 | 0.03 | 0.02 | -0.00 | -0.02 | -0.02 | -0.03 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.95 | -0.15 | 0.95 | -0.15 | 0.65 | 0.08 |
| 2013 | 0.30 | 2.21 | 0.72 | 2.21 | 0.72 | 2.14 | 1.42 |
| 2014 | 0.01 | 0.14 | -1.15 | 0.14 | -1.15 | -0.48 | -1.17 |
| 2015 | -0.13 | -0.41 | -1.14 | -0.41 | -1.14 | -0.64 | -1.02 |
| 2016 | 0.14 | 1.71 | 0.91 | 1.71 | 0.91 | 1.79 | 1.38 |
| 2017 | -0.19 | 1.26 | 0.24 | 1.26 | 0.24 | 0.74 | 0.21 |
| 2018 | -0.15 | 0.17 | -0.75 | 0.17 | -0.75 | 0.16 | -0.34 |
| 2019 | 0.64 | 2.18 | 1.46 | 2.18 | 1.46 | 1.64 | 1.26 |
| 2020 | -0.05 | -0.87 | -1.30 | -0.87 | -1.30 | -0.98 | -1.23 |
| 2021 | -0.41 | -0.39 | -1.13 | -0.39 | -1.13 | -0.45 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 115% of the gross P&L (15% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.86% against 0.79%).
- Against the market: long side 0.33% a year (Sharpe 0.34), short side 0.46% (Sharpe 0.39; positive = its names lagged the market); long share 42%. Raw: long 8.20%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 1.02% | 1.18 | 0.32 |
| mid | -13% | -0.10% | -0.12 | 0.32 |
| high | -16% | -0.12% | -0.15 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.078% | -9.9% | 2285 |
| FMI@2013-09-25 |  | -0.052% | -6.5% | 862 |
| RUBI@2014-04-02 | MGNI | -0.051% | -6.5% | 944 |
| RUN@2015-08-05 | RUN | -0.046% | -5.8% | 1300 |
| FLGT@2016-09-29 | FLGT | -0.044% | -5.6% | 442 |
| NVTA@2015-02-12 | NVTA | -0.041% | -5.2% | 819 |
| AMC@2013-12-18 | AMC | -0.039% | -5.0% | 1491 |
| OIS@2004-01-02 | OIS | 0.036% | 4.6% | 2075 |
| CDIS@2004-01-02 | HLX | 0.035% | 4.5% | 1968 |
| NVDA@2004-01-02 | NVDA | -0.033% | -4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00247 | 134.8% | -0.3333% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00248 | 92.7% | -0.2299% | -2.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00225 | 95.2% | -0.2140% | -2.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00273 | 54.5% | -0.1486% | -1.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00265 | -48.4% | 0.1284% | 1.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00249 | 51.1% | -0.1273% | -1.6% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | -0.00298 | -41.8% | 0.1247% | 1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00119 | 103.9% | -0.1234% | -1.6% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00253 | 48.2% | -0.1220% | -1.5% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.00250 | -47.8% | 0.1196% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.03 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **66,649**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
