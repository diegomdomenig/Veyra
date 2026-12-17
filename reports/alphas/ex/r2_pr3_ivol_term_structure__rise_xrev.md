# r2_pr3_ivol_term_structure__rise_xrev

The rise score after removing the 5- and 21-session returns among the rising names.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 12% / 38% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.70 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.35 |
| residual Sharpe after momentum and reversal | 0.06 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.24 |
| rank IC x 100 | 0.24 | 0.25 |
| IC t-stat | 2.71 | 2.68 |
| P&L t-stat, gross, unsmoothed | 0.48 | 1.02 |
| Sharpe, gross, best-net half-life | 0.09 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.29 |
| best-net half-life | 40 | 60 |
| style R² | 0.52 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **0.06** | 0.11 | 0.01 | 0.07 |
| unsmoothed (h0) | 0.18 | 0.06 | 0.11 | 0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.42 | -0.11 | -0.02 | 0.36 | 0.50 | -0.05 | 0.27 | -0.13 | -0.26 | -0.33 | -0.35 | -0.20 | 0.34 | 0.52 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.70 | 0.18 | -4.92% | 5.00% | 39.7% |
| 2 | -1.42 | 0.00 | -2.46% | 2.22% | 17.6% |
| 5 | -0.92 | 0.11 | -1.58% | 1.51% | 12.0% |
| 10 | -0.76 | -0.01 | -1.35% | 1.09% | 8.7% |
| 20 | -0.38 | 0.07 | -0.74% | 0.63% | 5.0% |
| 40 | -0.26 | 0.09 | -0.52% | 0.44% | 3.5% |
| 60 | -0.26 | 0.06 | -0.54% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.20 | 0.16 | 0.16 | 0.14 | 0.11 | 0.09 | 0.11 | 0.05 | 0.05 | 0.06 | 0.00 | 0.05 | 0.06 | 0.03 | 0.03 | 0.02 | 0.06 | 0.08 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.18 | -3.66 | 0.18 | -3.66 | -0.33 | -0.83 |
| 2013 | 0.09 | -1.46 | -5.27 | -1.46 | -5.27 | -0.12 | -0.62 |
| 2014 | 0.31 | 0.64 | -2.82 | 0.64 | -2.82 | 0.56 | 0.04 |
| 2015 | 0.23 | 0.32 | -2.86 | 0.32 | -2.86 | 0.96 | 0.62 |
| 2016 | 0.23 | -0.99 | -4.39 | -0.99 | -4.39 | -1.84 | -2.18 |
| 2017 | 0.12 | -0.12 | -3.91 | -0.12 | -3.91 | -0.24 | -0.69 |
| 2018 | 0.33 | 0.26 | -3.70 | 0.26 | -3.70 | 1.01 | 0.60 |
| 2019 | 0.02 | -0.81 | -4.03 | -0.81 | -4.03 | -1.33 | -1.81 |
| 2020 | 0.92 | 1.95 | 0.16 | 1.95 | 0.16 | 1.47 | 1.26 |
| 2021 | -0.12 | -0.01 | -2.19 | -0.01 | -2.19 | -0.64 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: -64% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.11% against 0.32%).
- Against the market: long side -0.04% a year (Sharpe -0.02), short side 0.38% (Sharpe 0.20; positive = its names lagged the market); long share -11%. Raw: long 7.80%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.09% | -0.08 | 0.31 |
| mid | 86% | 0.28% | 0.26 | 0.34 |
| high | 42% | 0.14% | 0.13 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.088% | -27.1% | 601 |
| NVAX@2004-01-02 | NVAX | 0.069% | 21.2% | 586 |
| AVII@2004-01-02 | SRPT | 0.063% | 19.6% | 1319 |
| ENPH@2012-03-30 | ENPH | 0.062% | 19.1% | 489 |
| NVDA@2004-01-02 | NVDA | 0.057% | 17.5% | 1542 |
| STRP@2013-08-01 |  | 0.056% | 17.2% | 166 |
| CIR@2004-01-02 | CIR | -0.047% | -14.5% | 1117 |
| ANF@2004-01-02 | ANF | -0.046% | -14.0% | 1215 |
| QDEL@2004-01-02 | QDEL | -0.045% | -13.8% | 1447 |
| LSCC@2004-01-02 | LSCC | 0.042% | 13.0% | 1005 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00316 | 230.9% | -0.7302% | -22.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00251 | 199.7% | 0.5007% | 15.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00190 | 229.0% | 0.4346% | 13.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00214 | 151.2% | 0.3243% | 10.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00276 | 112.4% | 0.3107% | 9.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00418 | 64.9% | 0.2709% | 8.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00276 | 98.0% | 0.2702% | 8.3% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00418 | -57.8% | -0.2416% | -7.5% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00361 | -64.7% | -0.2336% | -7.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00261 | -84.5% | 0.2204% | 6.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.35 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
