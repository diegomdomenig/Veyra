# r2_ps31_ats_signed_move__1530_follow

__1530_reg, large-trade side only: sum 2^-j z max(g, 0).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2414% / 14% / -865% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.14 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 23% |
| event IC (scored names only), mean / t-stat | -0.0026 / -2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.71% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.29% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.02 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.25 | 0.02 |
| residual Sharpe after momentum and reversal | -0.08 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.04 |
| rank IC x 100 | -0.23 | -0.28 |
| IC t-stat | -2.14 | -2.16 |
| P&L t-stat, gross, unsmoothed | -0.74 | 0.07 |
| Sharpe, gross, best-net half-life | -0.02 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **-0.08** | 0.54 | -0.29 | 0.73 |
| unsmoothed (h0) | -0.25 | 0.27 | -0.01 | -0.37 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.28 | 0.12 | 0.07 | -0.07 | -0.09 | 0.71 | 0.31 | 0.27 | 0.30 | -0.33 | -0.36 | -0.29 | -0.27 | 0.21 | 0.72 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.35 | -0.25 | -10.23% | 9.41% | 74.7% |
| 2 | -2.92 | -0.56 | -7.66% | 5.93% | 47.1% |
| 5 | -2.25 | -0.61 | -6.05% | 4.16% | 33.0% |
| 10 | -1.81 | -0.58 | -4.87% | 3.06% | 24.3% |
| 20 | -1.31 | -0.41 | -3.61% | 2.22% | 17.7% |
| 40 | -0.79 | -0.15 | -2.34% | 1.64% | 13.0% |
| 60 | -0.55 | -0.02 | -1.71% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.06 | -0.07 | -0.00 | 0.10 | 0.04 | 0.02 | 0.03 | 0.08 | 0.08 | -0.03 | -0.09 | -0.05 | 0.02 | 0.01 | 0.00 | -0.02 | 0.04 | 0.04 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -1.87 | -2.63 | -0.62 | -8.66 | -1.87 | -2.63 |
| 2013 | -0.04 | 0.68 | -0.17 | 0.29 | -8.47 | 0.68 | -0.17 |
| 2014 | -0.27 | 0.05 | -0.85 | 0.52 | -6.70 | 0.05 | -0.85 |
| 2015 | -0.33 | 1.10 | 0.60 | 0.06 | -6.28 | 1.10 | 0.60 |
| 2016 | -0.51 | -1.15 | -1.91 | -1.57 | -6.81 | -1.15 | -1.91 |
| 2017 | -0.33 | 0.33 | -0.35 | -0.38 | -7.12 | 0.33 | -0.35 |
| 2018 | -0.09 | 0.96 | 0.36 | -0.14 | -6.50 | 0.96 | 0.36 |
| 2019 | -0.06 | -0.62 | -1.20 | 0.78 | -4.71 | -0.62 | -1.20 |
| 2020 | -0.61 | -0.39 | -0.67 | -1.25 | -3.14 | -0.39 | -0.67 |
| 2021 | 0.11 | 0.63 | 0.12 | 0.81 | -2.14 | 0.63 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: 2414% of the gross P&L (14% of the absolute contributions); top 10 names: -865%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.18% against -0.05%).
- Against the market: long side 0.23% a year (Sharpe 0.12), short side -0.29% (Sharpe -0.21; positive = its names lagged the market); long share -379%. Raw: long 8.09%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 242% | -0.13% | -0.13 | 0.33 |
| mid | 73% | -0.04% | -0.03 | 0.34 |
| high | -215% | 0.12% | 0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.117% | -214.0% | 2249 |
| ENPH@2012-03-30 | ENPH | 0.086% | -157.1% | 875 |
| TSLA@2010-06-29 | TSLA | 0.057% | -104.6% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.052% | -96.3% | 1371 |
| KNDI@2008-03-18 | KNDI | 0.042% | -76.9% | 913 |
| AEGR@2010-10-22 | AEGR | 0.041% | -75.3% | 781 |
| SQ@2015-11-19 | SQ | 0.040% | -74.2% | 1243 |
| HRTX@2014-01-23 | HRTX | -0.040% | 73.8% | 1580 |
| NVDA@2004-01-02 | NVDA | 0.040% | -72.7% | 2517 |
| FB@2012-05-18 | FB | 0.037% | -67.9% | 2126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00382 | 134.8% | 0.5149% | -94.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00360 | 92.7% | 0.3341% | -61.4% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.00741 | 42.9% | 0.3180% | -58.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00412 | 67.9% | 0.2796% | -51.4% |  |
| 2013-04-25 | ANGI@2011-11-17 | ANGI | -0.00856 | 28.9% | -0.2474% | 45.5% |  |
| 2013-12-27 | KNDI@2008-03-18 | KNDI | 0.00876 | 25.9% | 0.2273% | -41.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00369 | -60.0% | -0.2212% | 40.7% |  |
| 2014-01-09 | SGMO@2004-01-02 | SGMO | -0.00573 | 38.3% | -0.2196% | 40.4% |  |
| 2019-08-06 | GSKY@2018-05-24 | GSKY | -0.00609 | -34.4% | 0.2095% | -38.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00220 | 95.2% | 0.2090% | -38.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -107% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.75% against -0.58%).
- Against the market: long side -0.69% a year (Sharpe -0.37), short side 0.11% (Sharpe 0.09; positive = its names lagged the market); long share 119%. Raw: long 7.20%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | -0.55% | -0.58 | 0.33 |
| mid | 28% | -0.16% | -0.15 | 0.34 |
| high | -23% | 0.14% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.065% | -11.3% | 2213 |
| SGMO@2004-01-02 | SGMO | -0.029% | 5.1% | 1731 |
| Z@2011-07-20 | Z | 0.029% | -5.0% | 2355 |
| RARE@2014-01-31 | RARE | -0.026% | 4.5% | 1706 |
| MBI@2004-01-02 | MBI | 0.025% | -4.4% | 2517 |
| CROX@2006-02-08 | CROX | -0.025% | 4.4% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.025% | -4.4% | 2149 |
| HNI@2004-01-02 | HNI | -0.025% | 4.4% | 2517 |
| STRP@2013-08-01 |  | 0.024% | -4.2% | 528 |
| RVNC@2014-02-06 | RVNC | -0.023% | 4.0% | 1474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1914% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1779% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00105 | 151.2% | 0.1589% | -2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1518% | 2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00106 | 134.8% | 0.1426% | -2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00140 | 95.2% | 0.1338% | -2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00099 | 112.4% | 0.1116% | -1.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00108 | 99.8% | -0.1082% | 1.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00185 | 55.7% | 0.1029% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00069 | 145.0% | -0.1003% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.15 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **28,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
