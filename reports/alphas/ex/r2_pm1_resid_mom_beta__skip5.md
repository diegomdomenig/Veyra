# r2_pm1_resid_mom_beta__skip5

T-stat of the residual over t-252..t-6: one-week skip.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.03 |
| residual Sharpe after momentum and reversal | 0.09 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.12 |
| rank IC x 100 | 0.86 | 0.99 |
| IC t-stat | 4.17 | 3.71 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.09 |
| Sharpe, gross, best-net half-life | 0.38 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.91 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.09** | 0.94 | -0.01 | 0.91 |
| unsmoothed (h0) | 0.25 | -0.16 | 0.99 | -0.12 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.17 | 0.01 | -0.03 | 0.01 | 0.92 | 0.00 | 0.47 | 0.13 | -0.31 | -0.40 | -0.31 | -0.20 | 0.34 | 0.91 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.25 | -0.26% | 1.20% | 9.5% |
| 2 | 0.07 | 0.25 | 0.33% | 0.58% | 4.6% |
| 5 | 0.12 | 0.27 | 0.56% | 0.44% | 3.5% |
| 10 | 0.16 | 0.29 | 0.73% | 0.37% | 2.9% |
| 20 | 0.19 | 0.32 | 0.87% | 0.33% | 2.6% |
| 40 | 0.23 | 0.35 | 1.01% | 0.30% | 2.4% |
| 60 | 0.26 | 0.38 | 1.15% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | 0.85 | 0.84 | 0.85 | 0.85 | 0.85 | 0.86 | 0.87 | 0.86 | 0.84 | 0.84 | 0.86 | 0.85 | 0.85 | 0.85 | 0.88 | 0.87 | 0.88 | 0.88 | 0.86 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 0.41 | 0.24 | 0.09 | -0.34 | 0.41 | 0.24 |
| 2013 | 0.61 | 0.84 | 0.65 | 0.84 | 0.35 | 0.84 | 0.65 |
| 2014 | 0.60 | 0.49 | 0.29 | 0.61 | 0.13 | 0.49 | 0.29 |
| 2015 | 2.32 | 1.48 | 1.38 | 1.43 | 1.18 | 1.48 | 1.38 |
| 2016 | -0.27 | -1.47 | -1.60 | -1.56 | -1.94 | -1.47 | -1.60 |
| 2017 | 1.02 | 0.67 | 0.51 | 0.71 | 0.31 | 0.67 | 0.51 |
| 2018 | 1.29 | 0.62 | 0.47 | 0.95 | 0.61 | 0.62 | 0.47 |
| 2019 | -0.03 | -0.41 | -0.52 | -0.77 | -1.08 | -0.41 | -0.52 |
| 2020 | 1.23 | 0.59 | 0.50 | -0.00 | -0.18 | 0.59 | 0.50 |
| 2021 | 1.16 | 0.76 | 0.64 | 0.69 | 0.34 | 0.76 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: -76% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.73% against 1.70%).
- Against the market: long side 0.97% a year (Sharpe 0.39), short side 0.74% (Sharpe 0.34; positive = its names lagged the market); long share 57%. Raw: long 8.80%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.13% | 0.10 | 0.32 |
| mid | 63% | 1.06% | 0.57 | 0.34 |
| high | 30% | 0.50% | 0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.043% | 2.5% | 989 |
| AXSM@2015-11-19 | AXSM | 0.042% | 2.5% | 695 |
| SHOP@2015-05-21 | SHOP | 0.040% | 2.4% | 1407 |
| WLT@2004-01-02 | WLT | 0.040% | 2.3% | 670 |
| NVDA@2004-01-02 | NVDA | 0.039% | 2.3% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.037% | 2.2% | 1151 |
| BCEI@2011-12-15 |  | 0.037% | 2.2% | 1590 |
| AMD@2004-01-02 | AMD | 0.036% | 2.1% | 1532 |
| FLGT@2016-09-29 | FLGT | 0.033% | 2.0% | 442 |
| EHTH@2006-10-13 | EHTH | 0.033% | 2.0% | 1802 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00216 | 140.1% | 0.3025% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00153 | 145.0% | 0.2219% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00090 | 199.7% | 0.1797% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00207 | -81.2% | -0.1681% | -1.0% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00182 | 85.8% | -0.1560% | -0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00177 | 87.3% | 0.1547% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1520% | -0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00207 | 70.5% | 0.1460% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00144 | 97.6% | -0.1406% | -0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00135 | 101.1% | 0.1368% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -159% of the gross P&L (13% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.15% against 1.18%).
- Against the market: long side 0.84% a year (Sharpe 0.34), short side 0.35% (Sharpe 0.15; positive = its names lagged the market); long share 71%. Raw: long 8.67%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.08% | -0.06 | 0.32 |
| mid | 77% | 0.92% | 0.50 | 0.34 |
| high | 30% | 0.35% | 0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.039% | 3.3% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.039% | 3.3% | 695 |
| TGTX@2013-05-30 | TGTX | 0.037% | 3.2% | 1558 |
| WLT@2004-01-02 | WLT | 0.034% | 2.9% | 670 |
| SDRL@2010-04-15 | SDRL | 0.034% | 2.9% | 1151 |
| SHOP@2015-05-21 | SHOP | 0.033% | 2.8% | 1407 |
| AEGR@2010-10-22 | AEGR | 0.033% | 2.8% | 817 |
| TCK@2006-06-29 | TECK | 0.033% | 2.8% | 2434 |
| ENPH@2012-03-30 | ENPH | 0.032% | 2.7% | 989 |
| CCw@2015-06-19 | CC | 0.032% | 2.7% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00177 | 140.1% | 0.2487% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00129 | 145.0% | 0.1868% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00141 | 130.0% | -0.1829% | -1.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00086 | 188.8% | -0.1625% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00077 | 199.7% | 0.1548% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1521% | -1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1389% | -1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1343% | -1.1% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00185 | 70.5% | 0.1307% | 1.1% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00045 | 281.1% | 0.1256% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.91 | 1.12 |

## Trials

Trials in this window, every evaluation counted: **1,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
