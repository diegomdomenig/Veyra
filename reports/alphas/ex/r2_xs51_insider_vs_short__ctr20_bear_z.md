# r2_xs51_insider_vs_short__ctr20_bear_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 2, H = 20 (IN1's shorter decay); position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 29% / -25% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0041 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.79 |
| residual Sharpe after momentum and reversal | 1.02 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.77 |
| rank IC x 100 | 0.40 | 0.21 |
| IC t-stat | 2.89 | 1.96 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.42 |
| Sharpe, gross, best-net half-life | 0.71 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.36 |
| best-net half-life | 60 | 40 |
| style R² | 0.21 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **1.02** | -0.13 | -0.06 | 0.11 |
| unsmoothed (h0) | 0.76 | 1.02 | -0.13 | -0.06 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.07 | 0.02 | 0.01 | -0.02 | 0.06 | -0.39 | 0.04 | -0.22 | -0.09 | 0.15 | 0.15 | -0.05 | 0.09 | -0.12 | 0.21 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.76 | -1.08% | 2.30% | 18.2% |
| 2 | -0.26 | 0.64 | -0.49% | 1.43% | 11.4% |
| 5 | -0.08 | 0.65 | -0.15% | 1.05% | 8.4% |
| 10 | 0.06 | 0.68 | 0.11% | 0.79% | 6.2% |
| 20 | 0.22 | 0.73 | 0.35% | 0.57% | 4.5% |
| 40 | 0.29 | 0.73 | 0.45% | 0.43% | 3.4% |
| 60 | 0.30 | 0.71 | 0.46% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.36 | 0.43 | 0.42 | 0.42 | 0.38 | 0.37 | 0.42 | 0.41 | 0.44 | 0.43 | 0.47 | 0.48 | 0.39 | 0.36 | 0.39 | 0.34 | 0.35 | 0.35 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.02 | -0.44 | 1.02 | -0.44 | 0.76 | 0.41 |
| 2013 | 0.80 | 1.80 | -0.40 | 1.80 | -0.40 | 0.31 | -0.23 |
| 2014 | 0.74 | 1.56 | -0.18 | 1.56 | -0.18 | -0.68 | -1.16 |
| 2015 | 0.99 | -0.05 | -1.36 | -0.05 | -1.36 | 0.05 | -0.31 |
| 2016 | -0.56 | 0.71 | -0.54 | 0.71 | -0.54 | 1.68 | 1.30 |
| 2017 | -0.12 | 1.55 | 0.04 | 1.55 | 0.04 | 0.88 | 0.45 |
| 2018 | -0.09 | 0.03 | -1.43 | 0.03 | -1.43 | 0.17 | -0.30 |
| 2019 | 0.86 | 2.39 | 0.99 | 2.39 | 0.99 | 3.11 | 2.68 |
| 2020 | 0.44 | 0.93 | 0.08 | 0.93 | 0.08 | 1.37 | 0.95 |
| 2021 | 0.58 | -1.14 | -2.28 | -1.14 | -2.28 | -0.79 | -1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 46% of the gross P&L (29% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.44% against 1.47%).
- Against the market: long side 0.70% a year (Sharpe 0.58), short side 0.79% (Sharpe 0.40; positive = its names lagged the market); long share 47%. Raw: long 8.57%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.25% | 0.94 | 0.30 |
| mid | 9% | 0.13% | 0.09 | 0.32 |
| high | 6% | 0.09% | 0.08 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.132% | 9.0% | 1296 |
| RUBI@2014-04-02 | MGNI | -0.125% | -8.5% | 935 |
| GME@2004-01-02 | GME | -0.125% | -8.5% | 2271 |
| AVII@2004-01-02 | SRPT | 0.107% | 7.3% | 2314 |
| RUN@2015-08-05 | RUN | -0.103% | -7.0% | 1286 |
| FMI@2013-09-25 |  | -0.090% | -6.1% | 857 |
| Z@2011-07-20 | Z | -0.088% | -6.0% | 2377 |
| EBS@2006-11-15 | EBS | -0.076% | -5.2% | 2503 |
| SGMS@2004-01-02 | SGMS | 0.068% | 4.6% | 2503 |
| AMC@2013-12-18 | AMC | -0.065% | -4.4% | 1477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00404 | 199.7% | 0.8064% | 5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00545 | 134.8% | -0.7344% | -5.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00829 | 67.6% | 0.5606% | 3.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00547 | 92.7% | -0.5075% | -3.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00336 | 95.2% | -0.3204% | -2.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00539 | 54.5% | -0.2935% | -2.0% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00608 | 48.2% | -0.2927% | -2.0% |  |
| 2020-08-04 | IRTC@2016-10-20 | IRTC | -0.00889 | 32.6% | -0.2902% | -2.0% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | -0.00895 | 31.8% | -0.2849% | -1.9% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00551 | 51.1% | -0.2814% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.21 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **67,097**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
