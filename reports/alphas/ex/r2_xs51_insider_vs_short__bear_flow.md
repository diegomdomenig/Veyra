# r2_xs51_insider_vs_short__bear_flow

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; the agree-bearish term only, -1[IABS >= 2, build > 0] (1 + max(SHT, 0)); flow inputs throughout (PSI, M_21(a)).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -167% / 34% / -41% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0041 / -1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / 1.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.60 |
| residual Sharpe after momentum and reversal | 0.78 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.59 |
| rank IC x 100 | 0.33 | 0.30 |
| IC t-stat | 2.12 | 2.39 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.95 |
| Sharpe, gross, best-net half-life | 0.38 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.31 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.78** | -0.25 | 0.01 | 0.22 |
| unsmoothed (h0) | 0.52 | 0.78 | -0.25 | 0.01 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.11 | -0.09 | -0.01 | 0.02 | 0.02 | -0.52 | -0.02 | -0.25 | -0.14 | 0.23 | 0.25 | 0.13 | 0.18 | -0.19 | 0.31 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.52 | -1.48% | 2.48% | 19.7% |
| 2 | -0.24 | 0.44 | -0.56% | 1.33% | 10.6% |
| 5 | -0.10 | 0.43 | -0.23% | 0.94% | 7.4% |
| 10 | -0.07 | 0.38 | -0.14% | 0.70% | 5.5% |
| 20 | -0.09 | 0.28 | -0.19% | 0.51% | 4.1% |
| 40 | -0.15 | 0.19 | -0.29% | 0.39% | 3.1% |
| 60 | -0.19 | 0.14 | -0.34% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.29 | 0.36 | 0.33 | 0.35 | 0.28 | 0.27 | 0.34 | 0.31 | 0.30 | 0.32 | 0.36 | 0.35 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.27 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.62 | -0.81 | 0.62 | -0.81 | 0.78 | 0.22 |
| 2013 | 0.95 | 1.64 | -0.36 | 1.64 | -0.36 | 1.48 | 0.68 |
| 2014 | 0.81 | 1.47 | -0.12 | 1.47 | -0.12 | 0.21 | -0.38 |
| 2015 | 0.69 | -0.12 | -1.22 | -0.12 | -1.22 | -0.53 | -0.92 |
| 2016 | -0.16 | 0.70 | -0.45 | 0.70 | -0.45 | 1.24 | 0.82 |
| 2017 | -0.20 | 1.48 | 0.19 | 1.48 | 0.19 | 1.03 | 0.49 |
| 2018 | 0.03 | -1.02 | -2.24 | -1.02 | -2.24 | -0.81 | -1.32 |
| 2019 | 0.89 | 3.80 | 2.64 | 3.80 | 2.64 | 2.71 | 2.26 |
| 2020 | 0.64 | -0.04 | -0.78 | -0.04 | -0.78 | -0.23 | -0.52 |
| 2021 | -0.46 | -1.66 | -2.61 | -1.66 | -2.61 | -0.97 | -1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -167% of the gross P&L (34% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.23% against 1.24%).
- Against the market: long side -0.24% a year (Sharpe -0.17), short side 1.50% (Sharpe 0.51; positive = its names lagged the market); long share -19%. Raw: long 7.62%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.92% | 0.69 | 0.30 |
| mid | 14% | 0.18% | 0.11 | 0.33 |
| high | 12% | 0.14% | 0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.149% | -12.0% | 989 |
| FMI@2013-09-25 |  | -0.123% | -9.9% | 862 |
| AMC@2013-12-18 | AMC | -0.117% | -9.4% | 1491 |
| NVTA@2015-02-12 | NVTA | -0.109% | -8.8% | 819 |
| WING@2015-06-12 | WING | -0.105% | -8.4% | 1407 |
| MUR@2004-01-02 | MUR | 0.099% | 7.9% | 2517 |
| GME@2004-01-02 | GME | -0.089% | -7.1% | 2285 |
| RUBI@2014-04-02 | MGNI | -0.085% | -6.8% | 944 |
| VRA@2010-10-21 | VRA | 0.085% | 6.8% | 2075 |
| NTNX@2016-09-30 | NTNX | 0.078% | 6.3% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00994 | 58.7% | -0.5829% | -4.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00535 | 103.9% | -0.5564% | -4.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00805 | 61.9% | -0.4980% | -4.0% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.01331 | 36.4% | -0.4850% | -3.9% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | -0.01097 | -42.5% | 0.4664% | 3.8% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.01308 | -33.8% | 0.4414% | 3.6% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.01139 | 38.0% | -0.4326% | -3.5% |  |
| 2020-03-16 | RDUS@2014-06-06 | RDUS | -0.01176 | -34.6% | 0.4064% | 3.3% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.01251 | 31.6% | -0.3948% | -3.2% |  |
| 2019-03-01 | NTNX@2016-09-30 | NTNX | -0.01189 | -32.7% | 0.3889% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.21 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **66,817**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
