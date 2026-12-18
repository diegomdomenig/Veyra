# r2_sh3_svr_band_decomposition__base

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; the base band -(E168 ⟂ K).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.28 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.52 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.62 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.57 |
| residual Sharpe after momentum and reversal | 0.28 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.62 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 0.64 | 1.37 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.70 |
| Sharpe, gross, best-net half-life | 0.54 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.33 |
| best-net half-life | 10 | 10 |
| style R² | 0.26 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.54 | **0.28** | 0.10 | 0.10 | 0.12 |
| unsmoothed (h0) | 0.49 | 0.30 | 0.09 | 0.06 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.03 | -0.08 | -0.00 | 0.08 | -0.13 | 0.26 | -0.32 | 0.24 | 0.05 | -0.14 | 0.01 | 0.06 | 0.01 | 0.08 | 0.26 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.49 | 0.13% | 0.43% | 3.4% |
| 2 | 0.18 | 0.52 | 0.30% | 0.31% | 2.5% |
| 5 | 0.22 | 0.54 | 0.37% | 0.28% | 2.2% |
| 10 | 0.23 | 0.54 | 0.39% | 0.26% | 2.1% |
| 20 | 0.23 | 0.54 | 0.38% | 0.25% | 2.0% |
| 40 | 0.20 | 0.50 | 0.32% | 0.24% | 1.9% |
| 60 | 0.16 | 0.47 | 0.26% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.79 | 1.31 | 1.72 | 1.07 | 1.79 | 1.31 |
| 2013 | -0.08 | 0.20 | -0.31 | 0.18 | -0.53 | 0.20 | -0.31 |
| 2014 | 0.10 | 1.81 | 1.40 | 1.84 | 1.28 | 1.81 | 1.40 |
| 2015 | 0.13 | 1.61 | 1.19 | 1.48 | 0.94 | 1.61 | 1.19 |
| 2016 | 0.27 | 0.63 | 0.31 | 0.73 | 0.33 | 0.63 | 0.31 |
| 2017 | 0.13 | 1.46 | 1.07 | 1.61 | 1.12 | 1.46 | 1.07 |
| 2018 | -0.56 | -0.49 | -0.81 | -0.55 | -0.96 | -0.49 | -0.81 |
| 2019 | 0.26 | 2.16 | 1.77 | 2.26 | 1.76 | 2.16 | 1.77 |
| 2020 | -0.37 | -1.19 | -1.40 | -1.65 | -1.94 | -1.19 | -1.40 |
| 2021 | 0.44 | 0.69 | 0.46 | 0.63 | 0.32 | 0.69 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.54

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.84% against 0.90%).
- Against the market: long side 0.50% a year (Sharpe 0.57), short side 0.41% (Sharpe 0.46; positive = its names lagged the market); long share 55%. Raw: long 8.36%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 135% | 1.21% | 0.78 | 0.34 |
| mid | -47% | -0.42% | -0.32 | 0.34 |
| high | 12% | 0.11% | 0.16 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.040% | 4.5% | 1910 |
| TWP@2004-01-02 | TREX | -0.038% | -4.2% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.036% | 4.0% | 2517 |
| WAL@2005-06-30 | WAL | 0.035% | 3.9% | 2517 |
| CD@2004-01-02 | CAR | -0.035% | -3.9% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.034% | 3.8% | 2013 |
| EXAS@2004-01-02 | EXAS | -0.034% | -3.8% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.032% | 3.6% | 2517 |
| AMD@2004-01-02 | AMD | -0.032% | -3.5% | 1531 |
| W@2014-10-02 | W | -0.030% | -3.4% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00075 | 281.1% | 0.2120% | 2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1906% | 2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1584% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00112 | 112.2% | -0.1259% | -1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00103 | 110.5% | -0.1135% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00099 | 112.4% | -0.1114% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00087 | 121.7% | -0.1060% | -1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00093 | 106.0% | 0.0984% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00081 | 120.1% | -0.0968% | -1.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00115 | 84.2% | 0.0965% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -24% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.77% against 0.80%).
- Against the market: long side 0.44% a year (Sharpe 0.51), short side 0.36% (Sharpe 0.41; positive = its names lagged the market); long share 55%. Raw: long 8.33%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 1.15% | 0.74 | 0.34 |
| mid | -56% | -0.45% | -0.33 | 0.35 |
| high | 13% | 0.10% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.039% | 4.9% | 1910 |
| TWP@2004-01-02 | TREX | -0.038% | -4.7% | 2517 |
| CD@2004-01-02 | CAR | -0.036% | -4.5% | 2517 |
| WAL@2005-06-30 | WAL | 0.035% | 4.4% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.035% | 4.4% | 2498 |
| ICPT@2012-10-11 | ICPT | 0.033% | 4.2% | 2012 |
| AMD@2004-01-02 | AMD | -0.033% | -4.1% | 1531 |
| EXAS@2004-01-02 | EXAS | -0.032% | -4.0% | 2516 |
| NXPI@2010-08-06 | NXPI | 0.032% | 4.0% | 2517 |
| W@2014-10-02 | W | -0.030% | -3.8% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00072 | 281.1% | 0.2029% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1928% | 2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1507% | 1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1282% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00103 | 112.4% | -0.1157% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00095 | 121.7% | -0.1153% | -1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00103 | 110.5% | -0.1138% | -1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00087 | 120.1% | -0.1039% | -1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00096 | 106.0% | 0.1016% | 1.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00115 | 84.2% | 0.0967% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.06 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **24,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
