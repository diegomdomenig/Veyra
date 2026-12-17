# r2_pm1_resid_mom_beta__on

T-stat of the overnight-leg residual over 12-1 months.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.36 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -274% / 12% / 142% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.26 |
| residual Sharpe after momentum and reversal | -0.36 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.25 |
| rank IC x 100 | 0.32 | 0.32 |
| IC t-stat | 3.02 | 2.40 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.80 |
| Sharpe, gross, best-net half-life | 0.09 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | 0.03 |
| best-net half-life | 2 | 2 |
| style R² | 0.67 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **-0.36** | 0.40 | 0.04 | 0.58 |
| unsmoothed (h0) | 0.11 | -0.36 | 0.40 | 0.04 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.07 | 0.32 | -0.05 | 0.01 | 0.23 | 0.76 | -0.09 | 0.40 | 0.00 | -0.21 | -0.31 | -0.33 | -0.21 | 0.35 | 0.67 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.11 | -0.74% | 0.75% | 6.0% |
| 2 | -0.20 | 0.09 | -0.47% | 0.45% | 3.5% |
| 5 | -0.20 | 0.06 | -0.47% | 0.36% | 2.9% |
| 10 | -0.22 | 0.02 | -0.52% | 0.32% | 2.6% |
| 20 | -0.26 | -0.02 | -0.59% | 0.29% | 2.3% |
| 40 | -0.28 | -0.05 | -0.64% | 0.28% | 2.2% |
| 60 | -0.29 | -0.06 | -0.65% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.30 | 0.30 | 0.29 | 0.29 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 | 0.24 | 0.23 | 0.22 | 0.22 | 0.21 | 0.21 | 0.20 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.91 | -1.52 | -0.91 | -1.52 | -0.93 | -1.36 |
| 2013 | 0.21 | -0.17 | -0.80 | -0.17 | -0.80 | -0.25 | -0.69 |
| 2014 | 0.34 | 0.13 | -0.40 | 0.13 | -0.40 | 0.05 | -0.33 |
| 2015 | 1.28 | 1.13 | 0.84 | 1.13 | 0.84 | 1.15 | 0.95 |
| 2016 | -0.18 | -2.26 | -2.65 | -2.26 | -2.65 | -2.27 | -2.54 |
| 2017 | 0.64 | 0.07 | -0.45 | 0.07 | -0.45 | 0.01 | -0.35 |
| 2018 | -0.27 | -0.97 | -1.50 | -0.97 | -1.50 | -1.14 | -1.51 |
| 2019 | -0.14 | -0.71 | -1.20 | -0.71 | -1.20 | -0.67 | -1.01 |
| 2020 | 0.68 | 1.35 | 1.01 | 1.35 | 1.01 | 1.45 | 1.20 |
| 2021 | 0.69 | 1.57 | 1.18 | 1.57 | 1.18 | 1.56 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -274% of the gross P&L (12% of the absolute contributions); top 10 names: 142%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.27% against 0.26%).
- Against the market: long side 0.16% a year (Sharpe 0.13), short side 0.11% (Sharpe 0.10; positive = its names lagged the market); long share 59%. Raw: long 7.99%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -239% | -0.62% | -0.64 | 0.35 |
| mid | 117% | 0.30% | 0.27 | 0.33 |
| high | 222% | 0.57% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.044% | 17.0% | 1590 |
| PENN@2004-01-02 | PENN | 0.041% | 16.1% | 2517 |
| TDSC@2004-01-02 | DDD | 0.041% | 15.8% | 2434 |
| RUBI@2014-04-02 | MGNI | 0.037% | 14.5% | 819 |
| NVDA@2004-01-02 | NVDA | 0.036% | 14.0% | 2517 |
| MRNA@2018-12-07 | MRNA | 0.036% | 13.8% | 525 |
| LCC@2005-09-27 | AAL | 0.034% | 13.0% | 2516 |
| MU@2004-01-02 | MU | 0.033% | 13.0% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.032% | 12.5% | 985 |
| TSLA@2010-06-29 | TSLA | 0.032% | 12.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00142 | 171.6% | 0.2443% | 9.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00151 | 146.0% | 0.2207% | 8.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1823% | -7.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00073 | 199.7% | 0.1450% | 5.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00110 | 130.0% | -0.1431% | -5.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00158 | 87.3% | 0.1382% | 5.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00168 | -81.2% | -0.1363% | -5.3% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00117 | 108.0% | 0.1266% | 4.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00130 | 91.1% | 0.1188% | 4.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00105 | 112.4% | -0.1178% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.37 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **1,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
