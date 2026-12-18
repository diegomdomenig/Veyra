# r2_pm1_resid_mom_beta__w189

T-stat of the residual over 9-1 months (t-189..t-22).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.54 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.46 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 13% / 14% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.43 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 4.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.52% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.26 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.41 | 0.19 |
| residual Sharpe after momentum and reversal | 0.54 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.26 |
| rank IC x 100 | 0.83 | 0.96 |
| IC t-stat | 4.43 | 3.96 |
| P&L t-stat, gross, unsmoothed | 1.34 | 0.62 |
| Sharpe, gross, best-net half-life | 0.48 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.15 |
| best-net half-life | 60 | 20 |
| style R² | 0.90 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.48 | **0.54** | 0.92 | -0.02 | 0.94 |
| unsmoothed (h0) | 0.41 | 0.20 | 0.91 | -0.01 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.18 | 0.00 | -0.03 | -0.00 | 0.92 | -0.02 | 0.41 | 0.15 | -0.36 | -0.39 | -0.28 | -0.31 | 0.29 | 0.90 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.41 | 0.07% | 1.42% | 11.3% |
| 2 | 0.23 | 0.44 | 0.98% | 0.68% | 5.4% |
| 5 | 0.29 | 0.47 | 1.26% | 0.50% | 3.9% |
| 10 | 0.33 | 0.48 | 1.40% | 0.41% | 3.3% |
| 20 | 0.34 | 0.48 | 1.46% | 0.36% | 2.8% |
| 40 | 0.33 | 0.47 | 1.45% | 0.33% | 2.6% |
| 60 | 0.35 | 0.48 | 1.52% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.82 | 0.83 | 0.85 | 0.86 | 0.85 | 0.86 | 0.87 | 0.86 | 0.85 | 0.86 | 0.86 | 0.85 | 0.85 | 0.84 | 0.85 | 0.85 | 0.84 | 0.84 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 0.25 | 0.04 | 0.01 | -0.51 | 0.56 | 0.39 |
| 2013 | 0.64 | 0.66 | 0.42 | 0.62 | -0.01 | 0.73 | 0.52 |
| 2014 | 0.46 | -0.09 | -0.35 | 0.23 | -0.41 | 0.25 | 0.04 |
| 2015 | 1.91 | 1.32 | 1.19 | 1.25 | 0.93 | 1.51 | 1.41 |
| 2016 | -0.12 | -1.25 | -1.43 | -1.15 | -1.61 | -1.35 | -1.49 |
| 2017 | 0.70 | 0.77 | 0.59 | 0.61 | 0.13 | 0.94 | 0.78 |
| 2018 | 1.25 | 1.16 | 0.99 | 1.06 | 0.63 | 0.79 | 0.64 |
| 2019 | 0.48 | -0.10 | -0.25 | -0.11 | -0.51 | -0.24 | -0.36 |
| 2020 | 1.34 | 0.48 | 0.38 | 0.38 | 0.14 | 0.57 | 0.47 |
| 2021 | 1.15 | 1.44 | 1.28 | 1.16 | 0.73 | 1.10 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.48

- Top 1% of name-days: -55% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.97% against 2.06%).
- Against the market: long side 1.24% a year (Sharpe 0.53), short side 0.82% (Sharpe 0.40; positive = its names lagged the market); long share 60%. Raw: long 9.10%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.35% | 0.27 | 0.32 |
| mid | 54% | 1.10% | 0.63 | 0.34 |
| high | 30% | 0.61% | 0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.038% | 1.9% | 695 |
| PCYC@2004-01-02 |  | 0.038% | 1.8% | 857 |
| NVDA@2004-01-02 | NVDA | 0.037% | 1.8% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.035% | 1.7% | 989 |
| MGNX@2013-10-10 | MGNX | -0.035% | -1.7% | 1742 |
| AEGR@2010-10-22 | AEGR | 0.034% | 1.6% | 817 |
| TCK@2006-06-29 | TECK | 0.034% | 1.6% | 2434 |
| IMMU@2004-01-02 |  | 0.033% | 1.6% | 926 |
| CCw@2015-06-19 | CC | 0.032% | 1.6% | 1385 |
| LL@2007-11-09 | LL | 0.032% | 1.6% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00189 | 140.1% | 0.2649% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00105 | 199.7% | 0.2088% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00143 | 145.0% | 0.2073% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2073% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1729% | -0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00186 | -81.2% | -0.1510% | -0.7% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00106 | 130.0% | -0.1378% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00144 | 95.1% | -0.1372% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00138 | 97.6% | -0.1350% | -0.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00124 | 108.3% | 0.1340% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -79% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.65% against 1.75%).
- Against the market: long side 1.20% a year (Sharpe 0.52), short side 0.56% (Sharpe 0.27; positive = its names lagged the market); long share 68%. Raw: long 9.06%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.23% | 0.17 | 0.32 |
| mid | 55% | 0.95% | 0.54 | 0.34 |
| high | 33% | 0.57% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.038% | 2.2% | 857 |
| NVDA@2004-01-02 | NVDA | 0.036% | 2.0% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.036% | 2.0% | 817 |
| ENPH@2012-03-30 | ENPH | 0.035% | 2.0% | 989 |
| AXSM@2015-11-19 | AXSM | 0.035% | 2.0% | 695 |
| TROX@2012-06-18 | TROX | 0.033% | 1.9% | 1658 |
| CCw@2015-06-19 | CC | 0.031% | 1.8% | 1385 |
| MGNX@2013-10-10 | MGNX | -0.031% | -1.7% | 1742 |
| SHOP@2015-05-21 | SHOP | 0.029% | 1.7% | 1407 |
| TCK@2006-06-29 | TECK | 0.029% | 1.6% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00179 | 140.1% | 0.2514% | 1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00105 | 199.7% | 0.2089% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2009% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00136 | 145.0% | 0.1974% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1880% | -1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00151 | 108.3% | 0.1638% | 0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00186 | -81.2% | -0.1508% | -0.9% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1452% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00149 | 95.1% | -0.1420% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00106 | 130.0% | -0.1380% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.84 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **8,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
