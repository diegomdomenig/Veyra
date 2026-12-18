# r2_xs51_insider_vs_short__bear_flow_a42

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; flow agree-bearish leg -1[IABS >= k, M_w(a) > 0] (1 + max(rk(PSI), 0)) on every name; k = 2, w = 42.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -164% / 34% / -62% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0045 / -1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / 1.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.63 |
| residual Sharpe after momentum and reversal | 0.84 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.61 |
| rank IC x 100 | 0.30 | 0.28 |
| IC t-stat | 2.00 | 2.17 |
| P&L t-stat, gross, unsmoothed | 1.74 | 2.09 |
| Sharpe, gross, best-net half-life | 0.39 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.12 |
| best-net half-life | 5 | 5 |
| style R² | 0.26 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.84** | -0.26 | -0.03 | 0.24 |
| unsmoothed (h0) | 0.52 | 0.84 | -0.26 | -0.03 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | -0.08 | 0.00 | 0.02 | -0.01 | -0.47 | 0.02 | -0.22 | -0.13 | 0.21 | 0.23 | 0.11 | 0.18 | -0.19 | 0.26 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.52 | -1.08% | 2.10% | 16.6% |
| 2 | -0.12 | 0.48 | -0.29% | 1.17% | 9.3% |
| 5 | -0.09 | 0.39 | -0.20% | 0.85% | 6.7% |
| 10 | -0.16 | 0.25 | -0.35% | 0.65% | 5.2% |
| 20 | -0.25 | 0.11 | -0.51% | 0.49% | 3.9% |
| 40 | -0.31 | 0.02 | -0.59% | 0.38% | 3.0% |
| 60 | -0.34 | -0.02 | -0.62% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.29 | 0.33 | 0.32 | 0.26 | 0.22 | 0.19 | 0.20 | 0.23 | 0.23 | 0.27 | 0.37 | 0.36 | 0.32 | 0.27 | 0.24 | 0.21 | 0.28 | 0.27 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 1.54 | 0.29 | 1.54 | 0.29 | 0.98 | 0.37 |
| 2013 | 0.75 | 1.42 | -0.34 | 1.42 | -0.34 | 1.19 | 0.32 |
| 2014 | 0.61 | 1.09 | -0.31 | 1.09 | -0.31 | 0.09 | -0.58 |
| 2015 | 0.71 | -0.42 | -1.40 | -0.42 | -1.40 | -0.69 | -1.15 |
| 2016 | -0.34 | 1.44 | 0.45 | 1.44 | 0.45 | 1.64 | 1.18 |
| 2017 | 0.04 | 1.09 | 0.06 | 1.09 | 0.06 | 0.84 | 0.29 |
| 2018 | -0.17 | -0.18 | -1.21 | -0.18 | -1.21 | -0.41 | -0.95 |
| 2019 | 0.89 | 2.42 | 1.46 | 2.42 | 1.46 | 2.30 | 1.84 |
| 2020 | 0.29 | -0.37 | -0.96 | -0.37 | -0.96 | -0.29 | -0.61 |
| 2021 | -0.34 | -1.07 | -1.93 | -1.07 | -1.93 | -0.73 | -1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -164% of the gross P&L (34% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.23% against 1.27%).
- Against the market: long side -0.21% a year (Sharpe -0.15), short side 1.49% (Sharpe 0.50; positive = its names lagged the market); long share -17%. Raw: long 7.65%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.99% | 0.71 | 0.30 |
| mid | 27% | 0.35% | 0.21 | 0.33 |
| high | -5% | -0.07% | -0.05 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.143% | -11.3% | 989 |
| NVTA@2015-02-12 | NVTA | -0.141% | -11.1% | 819 |
| PBYI@2012-10-19 | PBYI | -0.137% | -10.8% | 1951 |
| RUN@2015-08-05 | RUN | -0.124% | -9.8% | 1300 |
| MODN@2013-03-20 | MODN | -0.124% | -9.8% | 588 |
| WING@2015-06-12 | WING | -0.106% | -8.3% | 1407 |
| FIVN@2014-04-04 | FIVN | -0.100% | -7.9% | 1300 |
| MUR@2004-01-02 | MUR | 0.096% | 7.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.093% | -7.3% | 1491 |
| NTNX@2016-09-30 | NTNX | 0.088% | 6.9% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.01012 | 58.7% | -0.5934% | -4.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00936 | 61.9% | -0.5792% | -4.6% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.01569 | 36.4% | -0.5719% | -4.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00516 | 103.9% | -0.5362% | -4.2% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | -0.01246 | -42.5% | 0.5297% | 4.2% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.01184 | 40.0% | -0.4734% | -3.7% |  |
| 2020-03-19 | NVTA@2015-02-12 | NVTA | -0.01575 | 28.1% | -0.4433% | -3.5% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.01146 | 38.0% | -0.4354% | -3.4% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.01290 | -33.8% | 0.4354% | 3.4% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | -0.01232 | 31.8% | -0.3924% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.15 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **67,657**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
