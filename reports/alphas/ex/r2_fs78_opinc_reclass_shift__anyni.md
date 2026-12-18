# r2_fs78_opinc_reclass_shift__anyni

As the main score without the net-income condition.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.10 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.01 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -218% / 38% / -116% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0039 / -1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.02 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.02 | -0.03 |
| residual Sharpe after momentum and reversal | -0.10 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.06 |
| rank IC x 100 | 0.46 | 0.26 |
| IC t-stat | 2.85 | 1.89 |
| P&L t-stat, gross, unsmoothed | 0.05 | -0.10 |
| Sharpe, gross, best-net half-life | 0.03 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.18 |
| best-net half-life | 5 | 5 |
| style R² | 0.06 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.03 | **-0.10** | 0.07 | 0.09 | 0.02 |
| unsmoothed (h0) | 0.02 | -0.12 | 0.07 | 0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.13 | -0.09 | 0.01 | 0.15 | 0.09 | -0.10 | 0.02 | -0.05 | -0.04 | -0.05 | -0.08 | -0.05 | 0.13 | 0.06 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.02 | -0.68% | 0.48% | 3.8% |
| 2 | -0.19 | 0.02 | -0.59% | 0.41% | 3.2% |
| 5 | -0.17 | 0.03 | -0.53% | 0.38% | 3.0% |
| 10 | -0.17 | 0.03 | -0.54% | 0.36% | 2.9% |
| 20 | -0.21 | -0.02 | -0.65% | 0.35% | 2.8% |
| 40 | -0.23 | -0.03 | -0.68% | 0.33% | 2.6% |
| 60 | -0.24 | -0.05 | -0.71% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.45 | 0.45 | 0.46 | 0.44 | 0.44 | 0.43 | 0.41 | 0.42 | 0.42 | 0.40 | 0.41 | 0.37 | 0.37 | 0.35 | 0.36 | 0.35 | 0.37 | 0.37 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.67 | 0.46 | 0.84 | 0.59 | 0.67 | 0.46 |
| 2013 | 0.68 | 1.28 | 0.96 | 1.15 | 0.80 | 1.28 | 0.96 |
| 2014 | 0.18 | 0.94 | 0.70 | 1.10 | 0.82 | 0.94 | 0.70 |
| 2015 | 0.91 | -1.04 | -1.27 | -1.13 | -1.39 | -1.04 | -1.27 |
| 2016 | 0.56 | 1.06 | 0.83 | 0.86 | 0.61 | 1.06 | 0.83 |
| 2017 | 0.06 | 3.08 | 2.83 | 2.97 | 2.68 | 3.08 | 2.83 |
| 2018 | -0.33 | -1.84 | -2.09 | -1.90 | -2.17 | -1.84 | -2.09 |
| 2019 | 0.88 | 0.94 | 0.73 | 1.13 | 0.85 | 0.94 | 0.73 |
| 2020 | 0.57 | -0.29 | -0.45 | -0.60 | -0.77 | -0.29 | -0.45 |
| 2021 | 0.82 | -2.15 | -2.31 | -1.90 | -2.08 | -2.15 | -2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.03

- Top 1% of name-days: -218% of the gross P&L (38% of the absolute contributions); top 10 names: -116%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.04% against 0.10%).
- Against the market: long side -0.16% a year (Sharpe -0.06), short side 0.27% (Sharpe 0.11; positive = its names lagged the market); long share -152%. Raw: long 7.69%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 793% | 0.82% | 0.43 | 0.32 |
| mid | -301% | -0.31% | -0.16 | 0.34 |
| high | -392% | -0.41% | -0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.308% | -297.8% | 525 |
| BE@2018-07-25 | BE | -0.205% | -198.1% | 547 |
| CVI@2007-10-23 | CVI | 0.193% | 186.2% | 2476 |
| RH@2012-11-02 | RH | 0.192% | 185.6% | 2055 |
| REGI@2012-01-19 | REGI | -0.189% | -182.3% | 2098 |
| NBR@2004-01-02 | NBR | 0.188% | 181.9% | 2037 |
| THC@2004-01-02 | THC | -0.175% | -168.8% | 2472 |
| DGI@2009-05-14 |  | 0.173% | 167.4% | 1428 |
| DBD@2004-01-02 | DBD | 0.172% | 166.4% | 1932 |
| FNKO@2017-11-02 | FNKO | -0.162% | -156.3% | 354 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.02173 | -35.3% | -0.7674% | -74.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00757 | 92.4% | -0.6993% | -67.6% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02014 | -33.3% | 0.6700% | 64.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00954 | 68.6% | 0.6549% | 63.3% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01247 | 50.9% | 0.6346% | 61.4% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01239 | -49.7% | -0.6154% | -59.5% |  |
| 2019-07-25 | DBD@2004-01-02 | DBD | 0.02163 | 28.0% | 0.6053% | 58.5% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.01265 | -47.8% | -0.6043% | -58.4% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | 0.00974 | 61.5% | 0.5986% | 57.9% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00799 | 74.6% | -0.5957% | -57.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -737% of the gross P&L (38% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.05%).
- Against the market: long side -0.25% a year (Sharpe -0.09), short side 0.31% (Sharpe 0.13; positive = its names lagged the market); long share -462%. Raw: long 7.60%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1625% | 0.82% | 0.42 | 0.32 |
| mid | -681% | -0.34% | -0.18 | 0.34 |
| high | -845% | -0.42% | -0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.335% | -666.0% | 525 |
| DBD@2004-01-02 | DBD | 0.273% | 541.8% | 1932 |
| BE@2018-07-25 | BE | -0.240% | -477.6% | 547 |
| CVI@2007-10-23 | CVI | 0.218% | 434.2% | 2476 |
| NBR@2004-01-02 | NBR | 0.207% | 412.0% | 2037 |
| DGI@2009-05-14 |  | 0.205% | 407.3% | 1428 |
| RH@2012-11-02 | RH | 0.196% | 389.3% | 2055 |
| REGI@2012-01-19 | REGI | -0.183% | -363.3% | 2098 |
| XEC@2004-01-02 |  | -0.172% | -341.1% | 2475 |
| THC@2004-01-02 | THC | -0.171% | -339.2% | 2472 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.02110 | -35.3% | -0.7450% | -148.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00734 | 92.4% | -0.6787% | -135.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00931 | 68.6% | 0.6388% | 127.1% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01237 | 50.9% | 0.6295% | 125.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01227 | -49.7% | -0.6097% | -121.3% |  |
| 2019-07-25 | DBD@2004-01-02 | DBD | 0.02172 | 28.0% | 0.6079% | 121.0% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.01258 | -47.8% | -0.6007% | -119.5% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.01029 | 58.3% | 0.5997% | 119.3% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00796 | 74.6% | -0.5933% | -118.1% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.01707 | -33.3% | 0.5676% | 113.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.36 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **38,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
