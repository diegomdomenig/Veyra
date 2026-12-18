# r2_xs51_insider_vs_short__bear_flow_mag_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; -1[IABS >= 2] max(M_21(a), 0) (the build's size; flow inputs), z-scored.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -151% / 36% / -47% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.33% / 1.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.67 |
| residual Sharpe after momentum and reversal | 0.85 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.68 |
| rank IC x 100 | 0.29 | 0.25 |
| IC t-stat | 1.77 | 1.93 |
| P&L t-stat, gross, unsmoothed | 1.93 | 2.17 |
| Sharpe, gross, best-net half-life | 0.55 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.18 |
| best-net half-life | 5 | 10 |
| style R² | 0.25 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.85** | -0.25 | 0.00 | 0.20 |
| unsmoothed (h0) | 0.59 | 0.85 | -0.25 | 0.00 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.09 | -0.07 | -0.01 | 0.02 | 0.00 | -0.46 | -0.03 | -0.22 | -0.13 | 0.21 | 0.22 | 0.11 | 0.15 | -0.17 | 0.25 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.59 | -1.14% | 2.40% | 19.1% |
| 2 | -0.08 | 0.57 | -0.20% | 1.35% | 10.7% |
| 5 | 0.03 | 0.55 | 0.08% | 0.96% | 7.6% |
| 10 | 0.03 | 0.46 | 0.06% | 0.72% | 5.7% |
| 20 | -0.04 | 0.34 | -0.07% | 0.52% | 4.1% |
| 40 | -0.11 | 0.22 | -0.22% | 0.39% | 3.1% |
| 60 | -0.16 | 0.17 | -0.29% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.32 | 0.38 | 0.32 | 0.35 | 0.33 | 0.30 | 0.31 | 0.36 | 0.35 | 0.37 | 0.40 | 0.35 | 0.28 | 0.32 | 0.26 | 0.27 | 0.29 | 0.26 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.98 | -0.38 | 0.98 | -0.38 | 1.06 | 0.43 |
| 2013 | 1.02 | 2.17 | 0.44 | 2.17 | 0.44 | 2.25 | 1.34 |
| 2014 | 0.84 | 1.75 | 0.38 | 1.75 | 0.38 | 1.04 | 0.39 |
| 2015 | 0.71 | 0.14 | -0.87 | 0.14 | -0.87 | -0.48 | -0.96 |
| 2016 | -0.27 | 0.71 | -0.29 | 0.71 | -0.29 | 1.13 | 0.63 |
| 2017 | -0.25 | 1.63 | 0.45 | 1.63 | 0.45 | 1.42 | 0.81 |
| 2018 | -0.20 | -0.74 | -1.85 | -0.74 | -1.85 | -0.97 | -1.55 |
| 2019 | 0.83 | 3.40 | 2.38 | 3.40 | 2.38 | 3.36 | 2.85 |
| 2020 | 0.70 | -0.30 | -1.01 | -0.30 | -1.01 | -0.27 | -0.62 |
| 2021 | -0.62 | -1.83 | -2.71 | -1.83 | -2.71 | -1.31 | -1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -151% of the gross P&L (36% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.52% against 1.51%).
- Against the market: long side -0.34% a year (Sharpe -0.24), short side 1.87% (Sharpe 0.61; positive = its names lagged the market); long share -22%. Raw: long 7.52%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.89% | 0.63 | 0.30 |
| mid | 15% | 0.23% | 0.14 | 0.33 |
| high | 26% | 0.40% | 0.28 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.140% | -9.3% | 1491 |
| ENPH@2012-03-30 | ENPH | -0.139% | -9.2% | 989 |
| WING@2015-06-12 | WING | -0.128% | -8.4% | 1407 |
| NVTA@2015-02-12 | NVTA | -0.111% | -7.4% | 819 |
| GME@2004-01-02 | GME | -0.107% | -7.1% | 2285 |
| Z@2011-07-20 | Z | -0.101% | -6.7% | 2391 |
| NTNX@2016-09-30 | NTNX | 0.101% | 6.7% | 1070 |
| VRA@2010-10-21 | VRA | 0.093% | 6.1% | 2075 |
| NHTC@2015-02-17 | NHTC | -0.087% | -5.7% | 566 |
| TRUP@2014-07-18 | TRUP | -0.086% | -5.7% | 946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00640 | 103.9% | -0.6653% | -4.4% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.01786 | 36.4% | -0.6509% | -4.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00959 | 61.9% | -0.5931% | -3.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00594 | 95.2% | -0.5655% | -3.7% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00931 | 58.7% | -0.5457% | -3.6% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.01418 | 38.0% | -0.5389% | -3.6% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.01524 | -33.8% | 0.5144% | 3.4% |  |
| 2019-03-01 | NTNX@2016-09-30 | NTNX | -0.01538 | -32.7% | 0.5034% | 3.3% |  |
| 2012-08-27 | KNXA@2005-06-24 | KNXA | -0.01200 | 41.4% | -0.4966% | -3.3% |  |
| 2020-03-24 | JELD@2017-01-27 | JELD | -0.01764 | 28.0% | -0.4946% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.14 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **67,727**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
