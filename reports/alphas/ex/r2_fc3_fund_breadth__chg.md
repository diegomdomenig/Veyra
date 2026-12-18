# r2_fc3_fund_breadth__chg

Change of the breadth score from the previous quarter (FC3 b).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -338% / 12% / -32% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 18% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.22 |
| residual Sharpe after momentum and reversal | 0.07 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.24 |
| rank IC x 100 | 0.22 | 0.25 |
| IC t-stat | 3.79 | 4.00 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.71 |
| Sharpe, gross, best-net half-life | 0.12 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.07** | 0.08 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.15 | 0.07 | 0.08 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | -0.01 | 0.01 | -0.02 | -0.10 | 0.43 | 0.01 | -0.02 | 0.20 | -0.15 | -0.15 | -0.12 | -0.04 | 0.12 | 0.28 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.15 | -0.77% | 0.70% | 5.6% |
| 2 | -0.71 | -0.01 | -0.87% | 0.60% | 4.8% |
| 5 | -0.69 | -0.03 | -0.86% | 0.57% | 4.5% |
| 10 | -0.62 | -0.01 | -0.81% | 0.54% | 4.3% |
| 20 | -0.49 | 0.06 | -0.68% | 0.51% | 4.0% |
| 40 | -0.34 | 0.14 | -0.51% | 0.47% | 3.7% |
| 60 | -0.31 | 0.12 | -0.51% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.18 | 0.17 | 0.17 | 0.17 | 0.15 | 0.15 | 0.17 | 0.16 | 0.17 | 0.18 | 0.17 | 0.17 | 0.17 | 0.17 | 0.16 | 0.15 | 0.16 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.48 | 0.61 | 1.48 | 0.61 | 1.06 | 0.53 |
| 2013 | 0.27 | -0.17 | -1.16 | -0.17 | -1.16 | -1.33 | -1.89 |
| 2014 | 0.06 | -0.02 | -1.05 | -0.02 | -1.05 | -0.14 | -0.76 |
| 2015 | 0.41 | 0.56 | -0.23 | 0.56 | -0.23 | -0.64 | -1.07 |
| 2016 | 0.17 | -0.83 | -1.79 | -0.83 | -1.79 | -0.34 | -0.88 |
| 2017 | 0.35 | 1.37 | 0.42 | 1.37 | 0.42 | 2.84 | 2.32 |
| 2018 | 0.15 | -0.09 | -0.95 | -0.09 | -0.95 | -0.15 | -0.64 |
| 2019 | 0.15 | 0.73 | -0.13 | 0.73 | -0.13 | -0.48 | -0.94 |
| 2020 | 0.06 | -1.11 | -1.67 | -1.11 | -1.67 | -1.03 | -1.31 |
| 2021 | 0.14 | 0.42 | -0.28 | 0.42 | -0.28 | 1.98 | 1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: -338% of the gross P&L (12% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.19% against 0.17%).
- Against the market: long side 0.43% a year (Sharpe 0.42), short side -0.26% (Sharpe -0.28; positive = its names lagged the market); long share 249%. Raw: long 8.30%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.15% | 0.20 | 0.32 |
| mid | -93% | -0.16% | -0.23 | 0.33 |
| high | 107% | 0.19% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDE@2004-01-02 | CDE | 0.037% | 21.2% | 1968 |
| ISIS@2004-01-02 | IONS | 0.035% | 20.2% | 2476 |
| VSTO@2015-02-10 | VSTO | -0.035% | -20.1% | 1491 |
| ATRO@2004-01-02 | ATRO | -0.034% | -19.4% | 1890 |
| TASR@2004-01-02 | AXON | -0.033% | -19.0% | 2266 |
| GCO@2004-01-02 | GCO | -0.031% | -17.9% | 2407 |
| TWOU@2014-03-28 | TWOU | 0.031% | 17.9% | 1595 |
| GDP@2004-01-02 | GDP | 0.030% | 17.3% | 755 |
| PRTA@2012-12-21 | PRTA | -0.029% | -16.3% | 1865 |
| ACAD@2004-05-27 | ACAD | -0.028% | -16.2% | 2154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 230.9% | 0.2531% | 14.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00145 | 172.2% | 0.2501% | 14.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00126 | 168.1% | -0.2112% | -12.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00175 | 97.6% | 0.1707% | 9.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1386% | -7.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00099 | 130.0% | -0.1286% | -7.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00095 | 120.1% | 0.1144% | 6.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00100 | 112.4% | -0.1120% | -6.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00111 | 95.9% | -0.1065% | -6.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00155 | 65.2% | -0.1012% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.18 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **20,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
