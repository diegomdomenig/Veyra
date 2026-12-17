# r2_pr2_lowrisk_short_leg_kink__smax_xlin

SMAX hinge after removing the linear SMAX percentile: convexity only.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 14% / 27% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.09 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.14% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.38.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | 0.21 |
| residual Sharpe after momentum and reversal | 0.24 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.49 |
| rank IC x 100 | 0.13 | 0.30 |
| IC t-stat | 2.09 | 4.48 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.65 |
| Sharpe, gross, best-net half-life | 0.26 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.24** | 0.08 | -0.04 | 0.06 |
| unsmoothed (h0) | 0.04 | 0.27 | -0.01 | -0.10 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.26 | 0.19 | -0.00 | -0.05 | -0.01 | 0.29 | 0.05 | 0.12 | -0.17 | -0.13 | -0.09 | -0.20 | -0.05 | 0.11 | 0.27 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.33 | 0.04 | -4.47% | 4.28% | 34.0% |
| 2 | -1.72 | 0.14 | -2.38% | 2.32% | 18.4% |
| 5 | -1.19 | 0.13 | -1.72% | 1.65% | 13.1% |
| 10 | -0.91 | 0.10 | -1.35% | 1.25% | 9.9% |
| 20 | -0.64 | 0.14 | -0.98% | 0.94% | 7.5% |
| 40 | -0.41 | 0.21 | -0.64% | 0.72% | 5.8% |
| 60 | -0.30 | 0.26 | -0.48% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.09 | 0.10 | 0.10 | 0.09 | 0.07 | 0.05 | 0.11 | 0.11 | 0.12 | 0.10 | 0.09 | 0.09 | 0.11 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -1.28 | -2.01 | 0.48 | -3.88 | -1.28 | -2.01 |
| 2013 | -0.06 | 1.38 | 0.63 | 0.19 | -4.69 | 1.38 | 0.63 |
| 2014 | -0.13 | 0.14 | -0.47 | -0.55 | -5.03 | 0.14 | -0.47 |
| 2015 | 0.10 | -1.05 | -1.64 | -1.12 | -5.16 | -1.05 | -1.64 |
| 2016 | -0.10 | 0.25 | -0.40 | -0.77 | -4.43 | 0.25 | -0.40 |
| 2017 | 0.10 | 1.06 | 0.37 | 0.03 | -4.23 | 1.06 | 0.37 |
| 2018 | 0.54 | -0.38 | -0.90 | 0.91 | -2.90 | -0.38 | -0.90 |
| 2019 | 0.33 | 1.10 | 0.45 | 1.19 | -2.55 | 1.10 | 0.45 |
| 2020 | 0.27 | 0.43 | 0.04 | -0.07 | -1.99 | 0.43 | 0.04 |
| 2021 | 0.15 | 0.90 | 0.45 | 0.25 | -2.90 | 0.90 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -47% of the gross P&L (14% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.32% against 0.41%).
- Against the market: long side 0.50% a year (Sharpe 0.44), short side -0.14% (Sharpe -0.16; positive = its names lagged the market); long share 139%. Raw: long 8.35%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.08% | 0.08 | 0.33 |
| mid | 53% | 0.22% | 0.24 | 0.34 |
| high | 28% | 0.11% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.062% | 15.2% | 985 |
| IDIX@2004-07-22 |  | 0.049% | 12.0% | 314 |
| MRNA@2018-12-07 | MRNA | 0.036% | 8.8% | 479 |
| DVAX@2004-02-19 | DVAX | -0.036% | -8.7% | 1009 |
| ROKU@2017-09-28 | ROKU | -0.035% | -8.7% | 773 |
| APPN@2017-05-25 | APPN | 0.034% | 8.4% | 815 |
| ARCT@2017-11-16 | ARCT | 0.032% | 7.9% | 311 |
| AR@2013-10-10 | AR | -0.032% | -7.8% | 1421 |
| CCw@2015-06-19 | CC | 0.031% | 7.7% | 1339 |
| ARNA@2004-01-02 | ARNA | -0.031% | -7.7% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00216 | 229.0% | 0.4940% | 12.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00157 | 230.9% | 0.3632% | 8.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00152 | 145.0% | 0.2198% | 5.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00268 | 64.4% | -0.1722% | -4.2% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00362 | 45.9% | 0.1663% | 4.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00202 | 78.6% | -0.1588% | -3.9% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | 0.00343 | -45.4% | -0.1557% | -3.8% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00233 | 62.5% | 0.1459% | 3.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00223 | -62.9% | 0.1405% | 3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00111 | 124.5% | -0.1385% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 511% of the gross P&L (12% of the absolute contributions); top 10 names: 93%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.05% against 0.06%).
- Against the market: long side 0.14% a year (Sharpe 0.12), short side -0.11% (Sharpe -0.14; positive = its names lagged the market); long share 564%. Raw: long 7.99%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 495% | 0.29% | 0.34 | 0.33 |
| mid | -112% | -0.07% | -0.09 | 0.33 |
| high | -283% | -0.17% | -0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HA@2004-01-02 | HA | -0.032% | -54.1% | 2370 |
| IDIX@2004-07-22 |  | 0.031% | 52.4% | 309 |
| ARCT@2017-11-16 | ARCT | 0.029% | 48.5% | 311 |
| MRNA@2018-12-07 | MRNA | 0.027% | 45.2% | 479 |
| GME@2004-01-02 | GME | -0.026% | -44.9% | 2285 |
| KPTI@2013-11-06 | KPTI | 0.026% | 44.7% | 1651 |
| TTMI@2004-01-02 | TTMI | 0.026% | 44.3% | 2517 |
| EXPE@2005-08-09 | EXPE | -0.026% | -44.2% | 2470 |
| CARA@2014-01-31 | CARA | 0.026% | 43.4% | 1336 |
| CENX@2004-01-02 | CENX | -0.025% | -42.2% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00112 | 230.9% | 0.2578% | 43.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00105 | 229.0% | 0.2402% | 40.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1777% | -30.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1199% | -20.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00123 | 96.0% | 0.1184% | 20.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00132 | 85.3% | -0.1124% | -19.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00101 | 108.0% | 0.1096% | 18.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00090 | 120.1% | 0.1086% | 18.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00094 | 112.4% | -0.1061% | -18.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00061 | 171.6% | -0.1053% | -17.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.18 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **2,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
