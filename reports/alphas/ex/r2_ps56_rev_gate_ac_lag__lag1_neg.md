# r2_ps56_rev_gate_ac_lag__lag1_neg

Doubt test, the old K19 form: z(t-1) * min(clip(rho_1)/0.3, 0) (fade only), 126 sessions.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.47 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.83 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 140% / 16% / -5% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 45% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.27 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -2.00 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 18.4% |
| cost-model cost a year | 7.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.29% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.58 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.48 | 0.17 |
| residual Sharpe after momentum and reversal | 0.47 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.63 |
| rank IC x 100 | 0.01 | -0.00 |
| IC t-stat | 0.16 | -0.01 |
| P&L t-stat, gross, unsmoothed | 1.39 | 0.54 |
| Sharpe, gross, best-net half-life | 0.34 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.75 | **0.47** | -0.18 | 0.55 | 0.64 |
| unsmoothed (h0) | 0.48 | 0.05 | 0.01 | 0.28 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.27 | -0.03 | -0.08 | 0.05 | 0.14 | -0.65 | -0.32 | -0.30 | -0.28 | 0.29 | 0.35 | 0.24 | 0.24 | -0.19 | 0.63 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.63 | 0.48 | -14.46% | 15.12% | 120.0% |
| 2 | -3.53 | 0.71 | -9.14% | 10.72% | 85.1% |
| 5 | -2.07 | 0.72 | -5.69% | 7.42% | 58.9% |
| 10 | -1.27 | 0.75 | -3.54% | 5.38% | 42.7% |
| 20 | -0.77 | 0.65 | -2.22% | 3.85% | 30.5% |
| 40 | -0.52 | 0.46 | -1.60% | 2.77% | 22.0% |
| 60 | -0.46 | 0.34 | -1.48% | 2.32% | 18.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.04 | 0.05 | -0.19 | -0.17 | 0.06 | -0.03 | -0.00 | -0.13 | -0.05 | 0.02 | 0.04 | 0.10 | -0.02 | -0.06 | 0.02 | 0.07 | -0.03 | -0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.87 | -0.70 | 4.02 | -9.15 | 1.01 | 0.28 |
| 2013 | 0.09 | 1.35 | -2.56 | 1.21 | -13.35 | 0.87 | -0.56 |
| 2014 | -0.20 | -0.05 | -2.72 | -1.10 | -12.87 | 0.47 | -0.88 |
| 2015 | 0.32 | -0.20 | -2.49 | 0.84 | -8.46 | -1.08 | -1.83 |
| 2016 | -0.40 | -0.03 | -2.52 | -0.47 | -9.53 | 1.43 | 0.32 |
| 2017 | 0.18 | 1.10 | -2.23 | 0.76 | -10.32 | 0.40 | -0.73 |
| 2018 | 0.11 | 1.05 | -1.89 | 1.33 | -9.30 | -0.20 | -1.13 |
| 2019 | -0.46 | 1.01 | -1.62 | -1.43 | -11.25 | 0.86 | -0.04 |
| 2020 | -0.09 | 1.52 | 0.52 | 0.99 | -3.25 | 0.56 | 0.09 |
| 2021 | -0.05 | 0.26 | -1.38 | -0.13 | -6.29 | -0.25 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.75

- Top 1% of name-days: 140% of the gross P&L (16% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.22% against 2.10%).
- Against the market: long side 1.28% a year (Sharpe 0.84), short side 0.83% (Sharpe 0.54; positive = its names lagged the market); long share 61%. Raw: long 9.13%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.44% | 0.36 | 0.35 |
| mid | 32% | 0.67% | 0.55 | 0.33 |
| high | 47% | 0.99% | 0.84 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.136% | -6.5% | 2328 |
| AIMT@2015-08-06 |  | 0.039% | 1.9% | 945 |
| PJC@2004-01-02 | PIPR | -0.035% | -1.7% | 2517 |
| CLF@2004-01-02 | CLF | -0.033% | -1.6% | 2223 |
| MGNX@2013-10-10 | MGNX | 0.033% | 1.6% | 1742 |
| SNTA@2007-02-06 | MDGL | 0.032% | 1.5% | 1319 |
| STRP@2013-08-01 |  | -0.031% | -1.5% | 565 |
| VRTX@2004-01-02 | VRTX | 0.031% | 1.5% | 2517 |
| BZH@2004-01-02 | BZH | 0.030% | 1.4% | 2307 |
| PPC@2009-12-29 | PPC | -0.030% | -1.4% | 2493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00624 | 199.7% | -1.2461% | -5.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00245 | 171.6% | 0.4206% | 2.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00985 | -41.2% | 0.4059% | 1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00233 | 130.4% | 0.3037% | 1.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00332 | 85.8% | -0.2848% | -1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00256 | 96.0% | -0.2452% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00147 | 151.2% | -0.2230% | -1.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00259 | 81.1% | -0.2099% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00136 | 146.0% | 0.1980% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1832% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.91% against 0.91%).
- Against the market: long side 0.48% a year (Sharpe 0.48), short side 0.43% (Sharpe 0.39; positive = its names lagged the market); long share 53%. Raw: long 8.36%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.20% | 0.21 | 0.34 |
| mid | 54% | 0.49% | 0.52 | 0.33 |
| high | 24% | 0.22% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -5.0% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.036% | -3.9% | 2180 |
| ZAGG@2009-11-10 | ZAGG | 0.036% | 3.9% | 1087 |
| ISIS@2004-01-02 | IONS | -0.031% | -3.4% | 2515 |
| HOLI@2008-08-01 | HOLI | 0.028% | 3.1% | 2390 |
| STMP@2004-01-02 |  | -0.026% | -2.8% | 2458 |
| PPC@2009-12-29 | PPC | -0.025% | -2.8% | 2493 |
| CMTL@2004-01-02 | CMTL | 0.025% | 2.7% | 2517 |
| PCRX@2011-02-03 | PCRX | -0.025% | -2.7% | 2346 |
| KRO@2004-01-02 | KRO | -0.024% | -2.7% | 1990 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00119 | 171.6% | 0.2050% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1776% | -2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1743% | -1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 130.4% | 0.1591% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1568% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1550% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00123 | 103.9% | -0.1280% | -1.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00118 | 106.0% | -0.1254% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00099 | 121.7% | 0.1209% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00083 | 130.0% | -0.1085% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.07 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **65,935**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
