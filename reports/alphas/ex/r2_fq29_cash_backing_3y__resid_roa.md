# r2_fq29_cash_backing_3y__resid_roa

Rank of the main score less its fit on the rank of one-year net income / assets (current ROA instead of 12-quarter profitability).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.81 |
| residual Sharpe after momentum and reversal | 1.02 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.81 |
| rank IC x 100 | 0.24 | 0.24 |
| IC t-stat | 3.16 | 2.91 |
| P&L t-stat, gross, unsmoothed | 3.12 | 2.71 |
| Sharpe, gross, best-net half-life | 0.98 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.50 |
| best-net half-life | 0 | 0 |
| style R² | 0.19 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **1.02** | 0.12 | -0.06 | 0.14 |
| unsmoothed (h0) | 0.98 | 1.02 | 0.12 | -0.06 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.12 | 0.09 | 0.00 | 0.01 | 0.02 | 0.26 | 0.13 | 0.06 | 0.03 | -0.21 | -0.31 | -0.25 | -0.19 | 0.16 | 0.19 | 0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.61 | 0.98 | 0.97% | 0.33% | 2.7% |
| 2 | 0.58 | 0.92 | 0.92% | 0.30% | 2.3% |
| 5 | 0.58 | 0.91 | 0.91% | 0.28% | 2.2% |
| 10 | 0.56 | 0.89 | 0.90% | 0.28% | 2.2% |
| 20 | 0.56 | 0.88 | 0.88% | 0.27% | 2.1% |
| 40 | 0.53 | 0.85 | 0.84% | 0.26% | 2.1% |
| 60 | 0.52 | 0.84 | 0.82% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.23 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.13 | 0.65 | 1.13 | 0.65 | 1.13 | 0.65 |
| 2013 | 0.02 | -0.04 | -0.52 | -0.04 | -0.52 | -0.04 | -0.52 |
| 2014 | 0.58 | 1.75 | 1.34 | 1.75 | 1.34 | 1.75 | 1.34 |
| 2015 | 0.46 | 2.11 | 1.73 | 2.11 | 1.73 | 2.11 | 1.73 |
| 2016 | 0.05 | 0.11 | -0.21 | 0.11 | -0.21 | 0.11 | -0.21 |
| 2017 | 0.42 | 0.72 | 0.33 | 0.72 | 0.33 | 0.72 | 0.33 |
| 2018 | 0.58 | 2.08 | 1.71 | 2.08 | 1.71 | 2.08 | 1.71 |
| 2019 | -0.21 | -0.88 | -1.27 | -0.88 | -1.27 | -0.88 | -1.27 |
| 2020 | -0.18 | 0.01 | -0.29 | 0.01 | -0.29 | 0.01 | -0.29 |
| 2021 | 0.50 | 3.00 | 2.66 | 3.00 | 2.66 | 3.00 | 2.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.53% against 1.56%).
- Against the market: long side 0.68% a year (Sharpe 0.47), short side 0.88% (Sharpe 0.64; positive = its names lagged the market); long share 44%. Raw: long 8.55%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.30% | 0.33 | 0.33 |
| mid | 37% | 0.57% | 0.63 | 0.33 |
| high | 44% | 0.69% | 0.90 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.076% | 4.9% | 2517 |
| MED@2004-01-02 | MED | 0.061% | 3.9% | 2426 |
| EXAS@2004-01-02 | EXAS | -0.056% | -3.6% | 2430 |
| ZGNX@2010-11-23 | ZGNX | -0.049% | -3.2% | 1574 |
| TTD@2016-09-21 | TTD | -0.046% | -2.9% | 1070 |
| TSLA@2010-06-29 | TSLA | -0.044% | -2.8% | 2426 |
| FTNT@2009-11-18 | FTNT | 0.044% | 2.8% | 2429 |
| SPWRA@2008-09-30 | SPWR | 0.044% | 2.8% | 2331 |
| BCEI@2011-12-15 |  | 0.043% | 2.7% | 1397 |
| IMMU@2004-01-02 |  | 0.043% | 2.7% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00115 | 281.1% | 0.3222% | 2.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00158 | 199.7% | -0.3151% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00168 | 172.2% | -0.2888% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00156 | 170.8% | -0.2662% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00134 | 171.6% | -0.2291% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00142 | 146.0% | -0.2076% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00156 | 130.4% | -0.2036% | -1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00204 | 97.6% | -0.1996% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1917% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1859% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.26 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **52,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
