# r2_xs51_insider_vs_short__buy_lo

Doubt test: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; 1 for names with IB >= 1 and SHT <= 0 (insider buys in the less shorted half), 0 elsewhere; position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1102% / 23% / 87% |
| rank IC (1 session ahead), mean | -0.0072 |
| IC information ratio, annualised | -1.43 |
| IC t-stat (Newey-West, 10 lags) | -4.55 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.51 |
| residual Sharpe after momentum and reversal | 0.25 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.64 |
| rank IC x 100 | -0.72 | -0.14 |
| IC t-stat | -4.55 | -1.19 |
| P&L t-stat, gross, unsmoothed | 0.50 | 1.61 |
| Sharpe, gross, best-net half-life | 0.09 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | 0.16 |
| best-net half-life | 60 | 40 |
| style R² | 0.40 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.25** | -0.12 | 0.03 | 0.13 |
| unsmoothed (h0) | 0.16 | 0.25 | -0.12 | 0.03 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.08 | -0.23 | -0.15 | 0.18 | -0.33 | -0.37 | -0.07 | -0.27 | -0.06 | 0.34 | 0.30 | 0.27 | 0.25 | -0.27 | 0.40 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.16 | -0.82% | 0.83% | 6.6% |
| 2 | -0.47 | 0.05 | -0.75% | 0.58% | 4.6% |
| 5 | -0.40 | 0.05 | -0.65% | 0.49% | 3.9% |
| 10 | -0.34 | 0.08 | -0.55% | 0.42% | 3.4% |
| 20 | -0.28 | 0.10 | -0.45% | 0.36% | 2.9% |
| 40 | -0.25 | 0.10 | -0.39% | 0.31% | 2.4% |
| 60 | -0.25 | 0.09 | -0.39% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.72 | -0.71 | -0.72 | -0.72 | -0.70 | -0.68 | -0.68 | -0.71 | -0.68 | -0.67 | -0.65 | -0.66 | -0.69 | -0.70 | -0.72 | -0.70 | -0.68 | -0.71 | -0.73 | -0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.17 | 1.57 | 0.62 | 1.57 | 0.62 | 0.33 | -0.17 |
| 2013 | -0.34 | 0.80 | -0.22 | 0.80 | -0.22 | 1.30 | 0.79 |
| 2014 | -1.07 | -0.55 | -1.53 | -0.55 | -1.53 | -0.67 | -1.17 |
| 2015 | -1.37 | 1.11 | 0.30 | 1.11 | 0.30 | 1.15 | 0.70 |
| 2016 | -0.51 | 0.38 | -0.26 | 0.38 | -0.26 | 1.08 | 0.68 |
| 2017 | 0.03 | 1.59 | 0.76 | 1.59 | 0.76 | 1.23 | 0.80 |
| 2018 | -0.24 | 0.35 | -0.34 | 0.35 | -0.34 | -0.04 | -0.46 |
| 2019 | -0.15 | 1.07 | 0.44 | 1.07 | 0.44 | 0.72 | 0.40 |
| 2020 | -0.60 | -2.30 | -2.71 | -2.30 | -2.71 | -1.66 | -1.88 |
| 2021 | -1.78 | -0.04 | -0.60 | -0.04 | -0.60 | 0.12 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: 1102% of the gross P&L (23% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.40% against 0.26%).
- Against the market: long side 0.77% a year (Sharpe 0.33), short side -0.52% (Sharpe -0.36; positive = its names lagged the market); long share 318%. Raw: long 8.65%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 518% | 1.34% | 0.82 | 0.33 |
| mid | -285% | -0.74% | -0.64 | 0.28 |
| high | -133% | -0.34% | -0.41 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.064% | -24.5% | 2434 |
| TSO@2004-01-02 |  | 0.061% | 23.6% | 1721 |
| CDE@2004-01-02 | CDE | 0.061% | 23.4% | 1968 |
| FIX@2004-01-02 | FIX | 0.061% | 23.4% | 2517 |
| AVD@2004-01-02 | AVD | 0.059% | 22.7% | 2119 |
| FCBP@2004-01-02 | PACW | -0.056% | -21.7% | 2517 |
| PAH@2014-01-23 | ESI | 0.053% | 20.4% | 1742 |
| THR@2011-05-05 | THR | 0.050% | 19.2% | 2053 |
| TCS@2013-11-01 | TCS | -0.049% | -19.1% | 293 |
| TTS@2012-08-22 | TTS | 0.049% | 19.0% | 1424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.00578 | -50.9% | -0.2944% | -11.4% |  |
| 2018-02-02 | PI@2016-07-21 | PI | 0.00552 | -46.8% | -0.2584% | -10.0% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | 0.00606 | -40.3% | -0.2443% | -9.4% |  |
| 2017-12-05 | RVNC@2014-02-06 | RVNC | 0.00608 | 33.7% | 0.2045% | 7.9% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.00528 | -37.1% | -0.1962% | -7.6% |  |
| 2017-02-03 | ESPR@2013-06-26 | ESPR | 0.00650 | 29.2% | 0.1901% | 7.3% |  |
| 2016-01-08 | TCS@2013-11-01 | TCS | 0.00459 | -41.2% | -0.1894% | -7.3% |  |
| 2015-02-06 | XLS@2011-11-01 | XLS | 0.00514 | 36.3% | 0.1865% | 7.2% |  |
| 2018-02-08 | INFN@2007-06-07 | INFN | 0.00559 | 29.9% | 0.1670% | 6.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00292 | 55.7% | 0.1628% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.62 | -0.66 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **66,299**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
