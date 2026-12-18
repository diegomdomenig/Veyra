# r2_sh3_svr_band_decomposition__lp10

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; cumulative low-pass -(E10 ⟂ K): mid + slow + base together (SH1's level on the same kernel).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.67 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.97 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.97 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.91 | 0.97 |
| residual Sharpe after momentum and reversal | 0.67 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 1.06 |
| rank IC x 100 | 0.09 | 0.14 |
| IC t-stat | 1.21 | 1.76 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.90 |
| Sharpe, gross, best-net half-life | 0.89 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.64 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.91 | **0.67** | 0.09 | 0.12 | 0.12 |
| unsmoothed (h0) | 0.91 | 0.72 | 0.08 | 0.08 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.09 | -0.00 | 0.08 | -0.11 | 0.22 | -0.35 | 0.16 | 0.10 | -0.15 | 0.01 | 0.05 | 0.02 | 0.09 | 0.25 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.91 | -0.15% | 1.39% | 11.0% |
| 2 | 0.26 | 0.89 | 0.43% | 0.79% | 6.3% |
| 5 | 0.41 | 0.91 | 0.68% | 0.59% | 4.7% |
| 10 | 0.49 | 0.91 | 0.83% | 0.47% | 3.7% |
| 20 | 0.55 | 0.91 | 0.94% | 0.37% | 3.0% |
| 40 | 0.56 | 0.89 | 0.98% | 0.31% | 2.5% |
| 60 | 0.55 | 0.86 | 0.95% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.08 | 0.09 | 0.10 | 0.12 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 2.47 | 1.89 | 2.49 | 0.80 | 2.51 | 2.00 |
| 2013 | 0.14 | 0.34 | -0.33 | 0.92 | -1.09 | 0.16 | -0.41 |
| 2014 | 0.62 | 2.72 | 2.20 | 3.65 | 2.16 | 2.38 | 1.93 |
| 2015 | 0.15 | 1.20 | 0.65 | 1.43 | 0.03 | 1.30 | 0.82 |
| 2016 | 0.23 | 1.43 | 1.02 | 1.35 | 0.23 | 1.38 | 1.02 |
| 2017 | 0.11 | 2.08 | 1.60 | 2.42 | 1.12 | 2.10 | 1.68 |
| 2018 | -0.53 | 0.04 | -0.38 | -0.13 | -1.18 | -0.03 | -0.40 |
| 2019 | 0.08 | 1.91 | 1.45 | 1.30 | 0.10 | 2.08 | 1.65 |
| 2020 | -0.26 | -0.74 | -0.95 | -0.93 | -1.45 | -0.82 | -1.02 |
| 2021 | 0.27 | 1.55 | 1.26 | 1.13 | 0.32 | 1.58 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.91

- Top 1% of name-days: 3% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.62% against 1.57%).
- Against the market: long side 0.94% a year (Sharpe 1.05), short side 0.65% (Sharpe 0.71; positive = its names lagged the market); long share 59%. Raw: long 8.79%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.02% | 0.77 | 0.34 |
| mid | 8% | 0.12% | 0.10 | 0.34 |
| high | 27% | 0.43% | 0.58 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.044% | -2.8% | 2517 |
| AMD@2004-01-02 | AMD | -0.035% | -2.3% | 1531 |
| W@2014-10-02 | W | -0.034% | -2.2% | 1573 |
| CLR@2007-05-15 | CLR | -0.032% | -2.1% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.030% | 1.9% | 2517 |
| WAL@2005-06-30 | WAL | 0.030% | 1.9% | 2517 |
| TWP@2004-01-02 | TREX | -0.029% | -1.9% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.029% | -1.9% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.027% | 1.7% | 1741 |
| EXAS@2004-01-02 | EXAS | -0.027% | -1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 230.9% | 0.2405% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1551% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1399% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00115 | 121.7% | -0.1398% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00122 | 110.5% | -0.1352% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1194% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1138% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00057 | 199.7% | 0.1134% | 0.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00101 | 106.0% | 0.1067% | 0.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00090 | 108.3% | -0.0970% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.91

- Top 1% of name-days: -14% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.64% against 1.49%).
- Against the market: long side 0.98% a year (Sharpe 1.14), short side 0.51% (Sharpe 0.58; positive = its names lagged the market); long share 66%. Raw: long 8.86%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.71% | 0.59 | 0.34 |
| mid | 17% | 0.25% | 0.23 | 0.34 |
| high | 35% | 0.52% | 0.73 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.049% | -3.3% | 2517 |
| AMD@2004-01-02 | AMD | -0.034% | -2.3% | 1531 |
| CLR@2007-05-15 | CLR | -0.034% | -2.3% | 2517 |
| HEES@2006-01-31 | HEES | 0.034% | 2.3% | 2411 |
| TWP@2004-01-02 | TREX | -0.028% | -1.9% | 2517 |
| W@2014-10-02 | W | -0.027% | -1.8% | 1573 |
| SGMS@2004-01-02 | SGMS | -0.027% | -1.8% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.026% | 1.8% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | -1.8% | 1573 |
| EXAS@2004-01-02 | EXAS | -0.025% | -1.7% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1876% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1597% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00056 | 281.1% | -0.1582% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1365% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00059 | 230.9% | 0.1360% | 0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1228% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00101 | 120.1% | -0.1216% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00107 | 110.5% | -0.1184% | -0.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00108 | 92.4% | -0.1001% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00065 | 145.0% | -0.0944% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.13 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **24,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
