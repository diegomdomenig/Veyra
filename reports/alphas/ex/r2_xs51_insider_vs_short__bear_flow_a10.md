# r2_xs51_insider_vs_short__bear_flow_a10

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; flow agree-bearish leg -1[IABS >= k, M_w(a) > 0] (1 + max(rk(PSI), 0)) on every name; k = 2, w = 10.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.92 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 31% / -14% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / 1.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.53 | 0.67 |
| residual Sharpe after momentum and reversal | 0.92 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.70 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 1.65 | 2.15 |
| P&L t-stat, gross, unsmoothed | 1.71 | 2.10 |
| Sharpe, gross, best-net half-life | 0.51 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.21 |
| best-net half-life | 10 | 10 |
| style R² | 0.34 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.61 | **0.92** | -0.26 | 0.02 | 0.27 |
| unsmoothed (h0) | 0.53 | 0.80 | -0.26 | 0.01 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.11 | -0.09 | -0.01 | 0.03 | 0.02 | -0.54 | -0.04 | -0.27 | -0.14 | 0.25 | 0.26 | 0.13 | 0.18 | -0.20 | 0.34 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.53 | -2.08% | 3.09% | 24.5% |
| 2 | -0.19 | 0.61 | -0.44% | 1.60% | 12.7% |
| 5 | 0.01 | 0.61 | 0.02% | 1.07% | 8.5% |
| 10 | 0.04 | 0.51 | 0.07% | 0.75% | 6.0% |
| 20 | 0.00 | 0.40 | 0.00% | 0.53% | 4.2% |
| 40 | -0.07 | 0.28 | -0.13% | 0.40% | 3.1% |
| 60 | -0.11 | 0.23 | -0.19% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.31 | 0.27 | 0.35 | 0.39 | 0.41 | 0.30 | 0.30 | 0.34 | 0.37 | 0.41 | 0.44 | 0.44 | 0.41 | 0.39 | 0.40 | 0.39 | 0.39 | 0.31 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.62 | -0.47 | 0.14 | -1.70 | 0.62 | -0.03 |
| 2013 | 0.77 | 2.10 | 0.69 | 2.32 | -0.05 | 1.88 | 1.04 |
| 2014 | 0.59 | 1.43 | 0.34 | 1.73 | -0.18 | 0.73 | 0.12 |
| 2015 | 0.30 | -0.16 | -0.96 | 0.32 | -1.03 | -0.35 | -0.78 |
| 2016 | -0.64 | 1.19 | 0.45 | 1.07 | -0.24 | 1.18 | 0.74 |
| 2017 | -0.13 | 1.72 | 0.80 | 1.32 | -0.21 | 1.27 | 0.71 |
| 2018 | 0.03 | -0.47 | -1.40 | -0.57 | -2.14 | -0.59 | -1.15 |
| 2019 | 0.95 | 3.25 | 2.45 | 2.48 | 1.08 | 3.06 | 2.59 |
| 2020 | 0.76 | -0.39 | -0.89 | -0.56 | -1.43 | -0.12 | -0.43 |
| 2021 | -0.52 | -1.27 | -2.02 | -1.15 | -2.44 | -1.21 | -1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.61

- Top 1% of name-days: -126% of the gross P&L (31% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.40% against 1.42%).
- Against the market: long side -0.19% a year (Sharpe -0.14), short side 1.63% (Sharpe 0.57; positive = its names lagged the market); long share -13%. Raw: long 7.67%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.88% | 0.70 | 0.30 |
| mid | 23% | 0.33% | 0.22 | 0.33 |
| high | 15% | 0.21% | 0.17 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.111% | -7.8% | 989 |
| VNDA@2006-04-12 | VNDA | 0.095% | 6.7% | 2098 |
| NTNX@2016-09-30 | NTNX | 0.094% | 6.6% | 1070 |
| RUN@2015-08-05 | RUN | -0.092% | -6.5% | 1300 |
| AMC@2013-12-18 | AMC | -0.092% | -6.5% | 1491 |
| FLGT@2016-09-29 | FLGT | -0.090% | -6.3% | 442 |
| Z@2011-07-20 | Z | -0.086% | -6.1% | 2391 |
| GME@2004-01-02 | GME | -0.079% | -5.6% | 2285 |
| VRA@2010-10-21 | VRA | 0.078% | 5.5% | 2075 |
| ADXS@2013-10-17 | ADXS | 0.078% | 5.5% | 653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00541 | 103.9% | -0.5628% | -4.0% |  |
| 2019-03-01 | NTNX@2016-09-30 | NTNX | -0.01495 | -32.7% | 0.4893% | 3.5% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.01260 | 38.0% | -0.4787% | -3.4% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | -0.01346 | 31.8% | -0.4285% | -3.0% |  |
| 2012-08-27 | KNXA@2005-06-24 | KNXA | -0.00960 | 41.4% | -0.3970% | -2.8% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00663 | 58.7% | -0.3891% | -2.7% |  |
| 2020-03-16 | RDUS@2014-06-06 | RDUS | -0.01093 | -34.6% | 0.3778% | 2.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00593 | 61.9% | -0.3671% | -2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00381 | 95.2% | -0.3628% | -2.6% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.00999 | -35.6% | 0.3558% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -170% of the gross P&L (34% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.23% against 1.26%).
- Against the market: long side -0.16% a year (Sharpe -0.12), short side 1.44% (Sharpe 0.49; positive = its names lagged the market); long share -13%. Raw: long 7.70%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.73% | 0.54 | 0.30 |
| mid | 22% | 0.28% | 0.17 | 0.33 |
| high | 20% | 0.25% | 0.19 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | -0.127% | -10.1% | 2391 |
| ENPH@2012-03-30 | ENPH | -0.105% | -8.3% | 989 |
| FLGT@2016-09-29 | FLGT | -0.100% | -7.9% | 442 |
| AMC@2013-12-18 | AMC | -0.097% | -7.7% | 1491 |
| VNDA@2006-04-12 | VNDA | 0.095% | 7.5% | 2098 |
| RH@2012-11-02 | RH | 0.091% | 7.2% | 2055 |
| CDIS@2004-01-02 | HLX | 0.087% | 6.9% | 1968 |
| LPSN@2004-01-02 | LPSN | -0.084% | -6.7% | 2517 |
| NHTC@2015-02-17 | NHTC | -0.084% | -6.7% | 566 |
| TREE@2008-08-21 | TREE | 0.082% | 6.5% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00573 | 103.9% | -0.5957% | -4.7% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00895 | 58.7% | -0.5251% | -4.2% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | -0.01410 | 31.8% | -0.4490% | -3.6% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.01112 | 38.0% | -0.4223% | -3.4% |  |
| 2019-03-01 | NTNX@2016-09-30 | NTNX | -0.01288 | -32.7% | 0.4215% | 3.3% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.01310 | 31.6% | -0.4135% | -3.3% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.01130 | 36.4% | -0.4118% | -3.3% |  |
| 2012-08-27 | KNXA@2005-06-24 | KNXA | -0.00951 | 41.4% | -0.3933% | -3.1% |  |
| 2020-03-16 | RDUS@2014-06-06 | RDUS | -0.01128 | -34.6% | 0.3897% | 3.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00688 | 54.5% | -0.3746% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.11 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **67,601**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
