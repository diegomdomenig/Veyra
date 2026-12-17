# r2_pm1_resid_mom_beta__w189

T-stat of the residual over 9-1 months (t-189..t-22).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.53 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.47 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 13% / 14% |
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 4.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.52% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.98% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.26 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.40 | 0.19 |
| residual Sharpe after momentum and reversal | 0.53 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.26 |
| rank IC x 100 | 0.84 | 0.98 |
| IC t-stat | 4.48 | 4.01 |
| P&L t-stat, gross, unsmoothed | 1.31 | 0.61 |
| Sharpe, gross, best-net half-life | 0.47 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.15 |
| best-net half-life | 60 | 20 |
| style R² | 0.91 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.48 | **0.53** | 0.93 | -0.02 | 0.95 |
| unsmoothed (h0) | 0.40 | 0.15 | 0.91 | -0.01 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.17 | -0.01 | -0.03 | 0.02 | 0.93 | -0.01 | 0.42 | 0.14 | -0.29 | -0.37 | -0.29 | -0.19 | 0.31 | 0.91 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.40 | 0.05% | 1.42% | 11.3% |
| 2 | 0.22 | 0.44 | 0.96% | 0.68% | 5.4% |
| 5 | 0.29 | 0.46 | 1.25% | 0.50% | 3.9% |
| 10 | 0.32 | 0.48 | 1.40% | 0.41% | 3.3% |
| 20 | 0.34 | 0.48 | 1.46% | 0.36% | 2.8% |
| 40 | 0.34 | 0.47 | 1.46% | 0.33% | 2.6% |
| 60 | 0.35 | 0.47 | 1.52% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.84 | 0.85 | 0.87 | 0.88 | 0.87 | 0.88 | 0.89 | 0.88 | 0.87 | 0.88 | 0.88 | 0.86 | 0.86 | 0.86 | 0.87 | 0.87 | 0.86 | 0.86 | 0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.37 | 0.18 | -0.02 | -0.54 | 0.55 | 0.37 |
| 2013 | 0.63 | 0.73 | 0.50 | 0.69 | 0.06 | 0.75 | 0.54 |
| 2014 | 0.53 | -0.01 | -0.24 | 0.28 | -0.35 | 0.30 | 0.09 |
| 2015 | 1.88 | 1.33 | 1.21 | 1.19 | 0.87 | 1.48 | 1.37 |
| 2016 | -0.16 | -1.32 | -1.48 | -1.18 | -1.64 | -1.36 | -1.50 |
| 2017 | 0.69 | 0.81 | 0.64 | 0.60 | 0.12 | 0.87 | 0.71 |
| 2018 | 1.26 | 1.09 | 0.93 | 1.06 | 0.63 | 0.81 | 0.66 |
| 2019 | 0.52 | -0.12 | -0.26 | -0.07 | -0.46 | -0.21 | -0.33 |
| 2020 | 1.38 | 0.52 | 0.42 | 0.41 | 0.17 | 0.62 | 0.52 |
| 2021 | 1.17 | 1.27 | 1.13 | 1.02 | 0.60 | 1.00 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.48

- Top 1% of name-days: -54% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.02% against 2.06%).
- Against the market: long side 1.19% a year (Sharpe 0.50), short side 0.89% (Sharpe 0.43; positive = its names lagged the market); long share 57%. Raw: long 9.02%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.27% | 0.21 | 0.32 |
| mid | 56% | 1.15% | 0.65 | 0.34 |
| high | 31% | 0.64% | 0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.041% | 2.0% | 695 |
| NVDA@2004-01-02 | NVDA | 0.039% | 1.9% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.035% | 1.7% | 989 |
| TCK@2006-06-29 | TECK | 0.035% | 1.7% | 2434 |
| MGNX@2013-10-10 | MGNX | -0.034% | -1.6% | 1742 |
| TGTX@2013-05-30 | TGTX | 0.033% | 1.6% | 1558 |
| CCw@2015-06-19 | CC | 0.033% | 1.6% | 1385 |
| AEGR@2010-10-22 | AEGR | 0.033% | 1.6% | 817 |
| WLT@2004-01-02 | WLT | 0.032% | 1.6% | 670 |
| IMMU@2004-01-02 |  | 0.032% | 1.6% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00203 | 140.1% | 0.2841% | 1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00113 | 199.7% | 0.2258% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2235% | -1.1% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00117 | 188.8% | -0.2215% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00152 | 145.0% | 0.2206% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00190 | -81.2% | -0.1539% | -0.7% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1465% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1384% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00102 | 130.0% | -0.1332% | -0.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00186 | 70.5% | 0.1314% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -86% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.66% against 1.72%).
- Against the market: long side 1.18% a year (Sharpe 0.50), short side 0.55% (Sharpe 0.26; positive = its names lagged the market); long share 68%. Raw: long 9.01%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.14% | 0.11 | 0.32 |
| mid | 57% | 0.98% | 0.56 | 0.34 |
| high | 35% | 0.60% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.036% | 2.1% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.036% | 2.1% | 817 |
| ENPH@2012-03-30 | ENPH | 0.035% | 2.0% | 989 |
| AXSM@2015-11-19 | AXSM | 0.035% | 2.0% | 695 |
| TROX@2012-06-18 | TROX | 0.033% | 1.9% | 1658 |
| CCw@2015-06-19 | CC | 0.031% | 1.8% | 1385 |
| TCK@2006-06-29 | TECK | 0.031% | 1.8% | 2434 |
| SHOP@2015-05-21 | SHOP | 0.030% | 1.8% | 1407 |
| MGNX@2013-10-10 | MGNX | -0.030% | -1.7% | 1742 |
| LL@2007-11-09 | LL | 0.028% | 1.6% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00141 | 188.8% | -0.2659% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00185 | 140.1% | 0.2585% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00106 | 199.7% | 0.2117% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2016% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00135 | 145.0% | 0.1958% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1850% | -1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00150 | 108.3% | 0.1627% | 0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00185 | -81.2% | -0.1505% | -0.9% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1452% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00147 | 95.1% | -0.1400% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.86 | 1.09 |

## Trials

Trials in this window, every evaluation counted: **1,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
