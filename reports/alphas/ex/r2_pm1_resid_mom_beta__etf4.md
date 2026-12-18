# r2_pm1_resid_mom_beta__etf4

Residual on SPY, sector SPDR, IWM-SPY and IWD-IWF, loadings fitted.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 13% / 29% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 4.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.15 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.33 | 0.13 |
| residual Sharpe after momentum and reversal | 0.06 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.15 |
| rank IC x 100 | 0.75 | 0.85 |
| IC t-stat | 4.22 | 3.84 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.39 |
| Sharpe, gross, best-net half-life | 0.36 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.81 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.06** | 0.71 | -0.01 | 0.83 |
| unsmoothed (h0) | 0.33 | 0.01 | 0.75 | -0.03 | 0.85 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.11 | 0.18 | -0.03 | -0.01 | -0.02 | 0.88 | -0.00 | 0.37 | 0.12 | -0.30 | -0.36 | -0.25 | -0.31 | 0.25 | 0.81 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.33 | -0.24% | 1.20% | 9.5% |
| 2 | 0.09 | 0.32 | 0.34% | 0.59% | 4.7% |
| 5 | 0.14 | 0.33 | 0.50% | 0.44% | 3.5% |
| 10 | 0.15 | 0.33 | 0.56% | 0.37% | 2.9% |
| 20 | 0.16 | 0.33 | 0.59% | 0.32% | 2.6% |
| 40 | 0.18 | 0.34 | 0.64% | 0.30% | 2.4% |
| 60 | 0.21 | 0.36 | 0.73% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.72 | 0.73 | 0.73 | 0.72 | 0.72 | 0.73 | 0.73 | 0.71 | 0.71 | 0.72 | 0.72 | 0.70 | 0.69 | 0.69 | 0.70 | 0.69 | 0.70 | 0.69 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 0.24 | 0.05 | 0.11 | -0.36 | 0.24 | 0.05 |
| 2013 | 0.47 | 0.28 | 0.06 | 0.41 | -0.16 | 0.28 | 0.06 |
| 2014 | 0.56 | 0.01 | -0.22 | 0.44 | -0.13 | 0.01 | -0.22 |
| 2015 | 2.14 | 1.62 | 1.49 | 1.58 | 1.25 | 1.62 | 1.49 |
| 2016 | -0.16 | -1.16 | -1.31 | -1.10 | -1.52 | -1.16 | -1.31 |
| 2017 | 1.14 | 1.28 | 1.10 | 1.31 | 0.84 | 1.28 | 1.10 |
| 2018 | 1.01 | 0.19 | 0.02 | 0.73 | 0.32 | 0.19 | 0.02 |
| 2019 | 0.07 | -0.48 | -0.60 | -0.66 | -0.98 | -0.48 | -0.60 |
| 2020 | 0.56 | 0.15 | 0.02 | -0.59 | -0.88 | 0.15 | 0.02 |
| 2021 | 1.14 | 1.69 | 1.53 | 1.75 | 1.32 | 1.69 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -64% of the gross P&L (13% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.27% against 1.27%).
- Against the market: long side 0.72% a year (Sharpe 0.37), short side 0.55% (Sharpe 0.32; positive = its names lagged the market); long share 57%. Raw: long 8.59%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.04 | 0.32 |
| mid | 70% | 0.89% | 0.55 | 0.34 |
| high | 27% | 0.34% | 0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.053% | 4.2% | 695 |
| ENPH@2012-03-30 | ENPH | 0.039% | 3.1% | 989 |
| GNRC@2010-02-11 | GNRC | 0.037% | 2.9% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.035% | 2.8% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.035% | 2.8% | 1151 |
| SHOP@2015-05-21 | SHOP | 0.035% | 2.7% | 1310 |
| FLGT@2016-09-29 | FLGT | 0.035% | 2.7% | 442 |
| AMD@2004-01-02 | AMD | 0.034% | 2.7% | 1532 |
| PCYC@2004-01-02 |  | 0.032% | 2.5% | 857 |
| INHX@2004-06-04 |  | 0.032% | 2.5% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00219 | 140.1% | 0.3074% | 2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00186 | 145.0% | 0.2694% | 2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00217 | 87.3% | 0.1892% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00107 | 170.8% | -0.1830% | -1.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00243 | 70.5% | 0.1714% | 1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00162 | 101.1% | 0.1640% | 1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00197 | -81.2% | -0.1599% | -1.3% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00164 | 97.6% | -0.1598% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00176 | 87.7% | -0.1543% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1389% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -105% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.20% against 1.21%).
- Against the market: long side 0.86% a year (Sharpe 0.44), short side 0.35% (Sharpe 0.19; positive = its names lagged the market); long share 71%. Raw: long 8.73%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.05% | -0.04 | 0.32 |
| mid | 72% | 0.87% | 0.55 | 0.34 |
| high | 32% | 0.39% | 0.23 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.045% | 3.7% | 695 |
| NVDA@2004-01-02 | NVDA | 0.039% | 3.2% | 2517 |
| CCw@2015-06-19 | CC | 0.038% | 3.1% | 1290 |
| ARIA@2004-01-02 |  | 0.037% | 3.0% | 1257 |
| AEGR@2010-10-22 | AEGR | 0.035% | 2.9% | 817 |
| MGNX@2013-10-10 | MGNX | -0.033% | -2.7% | 1715 |
| TCK@2006-06-29 | TECK | 0.032% | 2.7% | 2434 |
| LL@2007-11-09 | LL | 0.032% | 2.7% | 2075 |
| FLGT@2016-09-29 | FLGT | 0.032% | 2.7% | 442 |
| TSE@2014-06-12 | TSE | 0.031% | 2.6% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 230.9% | -0.2585% | -2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00179 | 140.1% | 0.2514% | 2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00167 | 130.0% | -0.2178% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00149 | 145.0% | 0.2165% | 1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00161 | 97.6% | -0.1570% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00105 | 146.0% | -0.1531% | -1.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00157 | 87.3% | 0.1374% | 1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00190 | 70.5% | 0.1343% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00164 | -81.2% | -0.1330% | -1.1% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00156 | 83.0% | -0.1292% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.77 | 0.99 |

## Trials

Trials in this window, every evaluation counted: **7,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
