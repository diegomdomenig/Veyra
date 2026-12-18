# r2_xs51_insider_vs_short__z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; score rk(INET) (1 + 2 max(SHT, 0) 1[IB >= 1]) - 1[IABS >= 2, build > 0] (1 + max(SHT, 0)); position inputs where at least half the universe has u (2018 on), flow inputs before; z-scored (the multiplier sizes the bet).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 127% / 16% / -28% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.29% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.53 |
| residual Sharpe after momentum and reversal | 0.97 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.53 |
| rank IC x 100 | 0.10 | -0.05 |
| IC t-stat | 1.60 | -0.59 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.60 |
| Sharpe, gross, best-net half-life | 0.26 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.59 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.97** | -0.28 | 0.04 | 0.52 |
| unsmoothed (h0) | 0.47 | 0.97 | -0.28 | 0.04 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.20 | -0.11 | -0.06 | 0.04 | 0.10 | -0.69 | -0.12 | -0.34 | -0.18 | 0.34 | 0.35 | 0.25 | 0.30 | -0.24 | 0.59 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.47 | -0.50% | 1.09% | 8.7% |
| 2 | -0.20 | 0.34 | -0.36% | 0.73% | 5.8% |
| 5 | -0.15 | 0.30 | -0.27% | 0.59% | 4.7% |
| 10 | -0.13 | 0.26 | -0.24% | 0.50% | 4.0% |
| 20 | -0.14 | 0.20 | -0.27% | 0.42% | 3.3% |
| 40 | -0.16 | 0.14 | -0.33% | 0.35% | 2.8% |
| 60 | -0.19 | 0.09 | -0.39% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.08 | 0.08 | 0.10 | 0.09 | 0.10 | 0.10 | 0.10 | 0.08 | 0.09 | 0.09 | 0.10 | 0.09 | 0.08 | 0.07 | 0.06 | 0.06 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.65 | -0.36 | 0.65 | -0.36 | 0.36 | -0.16 |
| 2013 | 0.32 | 2.10 | 0.70 | 2.10 | 0.70 | 2.02 | 1.33 |
| 2014 | 0.05 | -0.05 | -1.23 | -0.05 | -1.23 | -0.64 | -1.27 |
| 2015 | 0.01 | -0.59 | -1.23 | -0.59 | -1.23 | -0.84 | -1.18 |
| 2016 | 0.19 | 1.67 | 0.93 | 1.67 | 0.93 | 1.81 | 1.42 |
| 2017 | -0.17 | 1.07 | 0.17 | 1.07 | 0.17 | 0.66 | 0.19 |
| 2018 | -0.14 | 0.08 | -0.77 | 0.08 | -0.77 | -0.02 | -0.48 |
| 2019 | 0.70 | 2.28 | 1.61 | 2.28 | 1.61 | 1.79 | 1.43 |
| 2020 | 0.03 | -0.51 | -0.95 | -0.51 | -0.95 | -0.67 | -0.93 |
| 2021 | -0.15 | -0.41 | -1.13 | -0.41 | -1.13 | -0.46 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 127% of the gross P&L (16% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.93% against 0.85%).
- Against the market: long side 0.37% a year (Sharpe 0.31), short side 0.49% (Sharpe 0.42; positive = its names lagged the market); long share 43%. Raw: long 8.23%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.73% | 0.91 | 0.31 |
| mid | 13% | 0.11% | 0.12 | 0.33 |
| high | 0% | 0.00% | 0.00 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.084% | -9.9% | 2285 |
| FMI@2013-09-25 |  | -0.053% | -6.2% | 862 |
| RUBI@2014-04-02 | MGNI | -0.050% | -6.0% | 944 |
| FLGT@2016-09-29 | FLGT | -0.047% | -5.5% | 442 |
| RUN@2015-08-05 | RUN | -0.044% | -5.2% | 1300 |
| OSTK@2004-01-02 | OSTK | 0.043% | 5.1% | 2181 |
| AMC@2013-12-18 | AMC | -0.041% | -4.9% | 1491 |
| NVTA@2015-02-12 | NVTA | -0.041% | -4.9% | 819 |
| CDIS@2004-01-02 | HLX | 0.040% | 4.7% | 1968 |
| OIS@2004-01-02 | OIS | 0.039% | 4.7% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00264 | 134.8% | -0.3554% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00265 | 92.7% | -0.2452% | -2.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00221 | 95.2% | -0.2106% | -2.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00185 | 95.1% | 0.1762% | 2.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00274 | 54.5% | -0.1490% | -1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00167 | 87.7% | 0.1462% | 1.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00168 | 81.4% | 0.1367% | 1.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00266 | 51.1% | -0.1357% | -1.6% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00269 | 48.2% | -0.1297% | -1.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00263 | -48.4% | 0.1272% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.04 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **66,593**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
