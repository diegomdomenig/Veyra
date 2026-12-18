# r2_xs51_insider_vs_short__ctr20_bear_flow_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 2, H = 20; flow inputs throughout.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.16 / 1.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 28% / -21% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0035 / -1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.93 |
| residual Sharpe after momentum and reversal | 1.16 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.88 |
| rank IC x 100 | 0.36 | 0.19 |
| IC t-stat | 2.67 | 1.74 |
| P&L t-stat, gross, unsmoothed | 2.75 | 3.01 |
| Sharpe, gross, best-net half-life | 0.64 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.24 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **1.16** | -0.14 | -0.06 | 0.12 |
| unsmoothed (h0) | 0.88 | 1.16 | -0.14 | -0.06 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.05 | 0.01 | 0.00 | -0.01 | 0.06 | -0.43 | 0.05 | -0.21 | -0.10 | 0.17 | 0.15 | -0.03 | 0.09 | -0.12 | 0.24 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.88 | -0.90% | 2.33% | 18.5% |
| 2 | -0.18 | 0.69 | -0.34% | 1.38% | 10.9% |
| 5 | -0.03 | 0.67 | -0.05% | 1.01% | 8.0% |
| 10 | 0.08 | 0.67 | 0.14% | 0.76% | 6.1% |
| 20 | 0.18 | 0.67 | 0.29% | 0.56% | 4.5% |
| 40 | 0.21 | 0.64 | 0.34% | 0.42% | 3.4% |
| 60 | 0.21 | 0.61 | 0.33% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.32 | 0.34 | 0.33 | 0.35 | 0.30 | 0.28 | 0.32 | 0.29 | 0.33 | 0.34 | 0.41 | 0.44 | 0.34 | 0.37 | 0.36 | 0.34 | 0.35 | 0.39 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.02 | -0.44 | 1.02 | -0.44 | 0.94 | 0.55 |
| 2013 | 0.80 | 1.80 | -0.40 | 1.80 | -0.40 | 0.57 | -0.04 |
| 2014 | 0.74 | 1.56 | -0.18 | 1.56 | -0.18 | -0.61 | -1.12 |
| 2015 | 0.99 | -0.05 | -1.36 | -0.05 | -1.36 | 0.17 | -0.21 |
| 2016 | -0.56 | 0.71 | -0.54 | 0.71 | -0.54 | 1.67 | 1.27 |
| 2017 | -0.12 | 1.55 | 0.04 | 1.55 | 0.04 | 1.05 | 0.60 |
| 2018 | -0.12 | 0.01 | -1.46 | 0.01 | -1.46 | -0.22 | -0.72 |
| 2019 | 1.10 | 3.71 | 2.28 | 3.71 | 2.28 | 2.79 | 2.36 |
| 2020 | 0.28 | 1.08 | 0.16 | 1.08 | 0.16 | 0.92 | 0.51 |
| 2021 | 0.10 | -1.39 | -2.63 | -1.39 | -2.63 | -1.01 | -1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 71% of the gross P&L (28% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.60% against 1.68%).
- Against the market: long side 0.54% a year (Sharpe 0.45), short side 1.14% (Sharpe 0.61; positive = its names lagged the market); long share 32%. Raw: long 8.40%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.17% | 0.88 | 0.29 |
| mid | 22% | 0.37% | 0.24 | 0.32 |
| high | 8% | 0.14% | 0.13 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.126% | 7.5% | 1296 |
| AVII@2004-01-02 | SRPT | 0.108% | 6.4% | 2314 |
| FMI@2013-09-25 |  | -0.099% | -5.9% | 857 |
| ENPH@2012-03-30 | ENPH | -0.094% | -5.6% | 980 |
| AMC@2013-12-18 | AMC | -0.093% | -5.6% | 1477 |
| RUBI@2014-04-02 | MGNI | -0.066% | -3.9% | 935 |
| LPSN@2004-01-02 | LPSN | -0.064% | -3.8% | 2503 |
| GME@2004-01-02 | GME | -0.061% | -3.7% | 2271 |
| FLGT@2016-09-29 | FLGT | -0.057% | -3.4% | 433 |
| BAS@2005-12-09 | BAS | -0.055% | -3.3% | 1378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00404 | 199.7% | 0.8064% | 4.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00829 | 67.6% | 0.5606% | 3.3% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00797 | 58.7% | -0.4674% | -2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00410 | 103.9% | -0.4266% | -2.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00597 | 61.9% | -0.3695% | -2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00345 | 95.2% | -0.3281% | -2.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00539 | 54.5% | -0.2935% | -1.8% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | -0.00895 | 31.8% | -0.2849% | -1.7% |  |
| 2019-10-25 | ANIK@2004-01-02 | ANIK | -0.00803 | 35.2% | -0.2826% | -1.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00568 | -48.4% | 0.2751% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.14 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **67,307**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
