# r2_ow73_activist_track_record__small

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half at K-1.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 207% / 57% / 96% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.29 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0318 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 1.86% |
| daily turnover | 6.0% |
| cost-model cost a year | 5.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.48% / -0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.39 |
| residual Sharpe after momentum and reversal | 0.36 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.37 |
| rank IC x 100 | -0.28 | -0.34 |
| IC t-stat | -1.29 | -2.01 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.23 |
| Sharpe, gross, best-net half-life | 0.36 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.36** | -0.08 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.36 | 0.36 | -0.08 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | -0.05 | 0.01 | 0.04 | 0.01 | -0.04 | -0.04 | -0.04 | 0.03 | 0.03 | 0.02 | 0.03 | 0.05 | -0.06 | 0.01 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.36 | 1.86% | 0.76% | 6.0% |
| 2 | 0.21 | 0.32 | 1.65% | 0.64% | 5.0% |
| 5 | 0.17 | 0.27 | 1.32% | 0.57% | 4.5% |
| 10 | 0.16 | 0.26 | 1.27% | 0.53% | 4.2% |
| 20 | 0.15 | 0.25 | 1.09% | 0.49% | 3.9% |
| 40 | 0.18 | 0.28 | 1.20% | 0.45% | 3.6% |
| 60 | 0.20 | 0.30 | 1.24% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.28 | -0.23 | -0.33 | -0.28 | -0.22 | -0.32 | -0.23 | -0.27 | -0.27 | -0.24 | -0.28 | -0.27 | -0.29 | -0.27 | -0.32 | -0.39 | -0.34 | -0.35 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.39 | -0.50 | -0.39 | -0.50 | -0.39 | -0.50 |
| 2013 | -0.18 | 0.15 | 0.04 | 0.15 | 0.04 | 0.15 | 0.04 |
| 2014 | -1.31 | -0.71 | -0.86 | -0.71 | -0.86 | -0.71 | -0.86 |
| 2015 | -0.96 | 1.42 | 1.29 | 1.42 | 1.29 | 1.42 | 1.29 |
| 2016 | -0.72 | 1.07 | 0.98 | 1.07 | 0.98 | 1.07 | 0.98 |
| 2017 | -0.55 | 1.19 | 1.09 | 1.19 | 1.09 | 1.19 | 1.09 |
| 2018 | -0.53 | -0.17 | -0.34 | -0.17 | -0.34 | -0.17 | -0.34 |
| 2019 | 0.78 | 0.18 | 0.03 | 0.18 | 0.03 | 0.18 | 0.03 |
| 2020 | -1.59 | -0.61 | -0.74 | -0.61 | -0.74 | -0.61 | -0.74 |
| 2021 | 2.33 | 1.35 | 1.18 | 1.35 | 1.18 | 1.35 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 207% of the gross P&L (57% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 2.71% against 2.86%).
- Against the market: long side 3.48% a year (Sharpe 0.52), short side -0.66% (Sharpe -0.13; positive = its names lagged the market); long share 123%. Raw: long 10.80%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.92% | 0.14 | 0.41 |
| mid | 77% | 2.20% | 0.37 | 0.37 |
| high | -9% | -0.26% | -0.22 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLOX@2012-04-20 |  | 1.028% | 35.9% | 867 |
| BETR@2015-08-05 |  | 0.760% | 26.5% | 356 |
| LOCK@2012-10-03 |  | 0.620% | 21.7% | 821 |
| GBX@2004-01-02 | GBX | -0.512% | -17.9% | 2479 |
| GMS@2016-05-26 | GMS | -0.497% | -17.4% | 1090 |
| VVI@2004-01-02 | VVI | 0.477% | 16.7% | 2479 |
| FMI@2013-09-25 |  | -0.450% | -15.7% | 824 |
| CSU@2004-01-02 | CSU | 0.449% | 15.7% | 758 |
| REZI@2018-10-29 | REZI | 0.440% | 15.4% | 103 |
| EVH@2015-06-05 | EVH | 0.431% | 15.1% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 28.5% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.10245 | 71.6% | 7.3328% | 25.6% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.14158 | 26.5% | -3.7500% | -13.1% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.11897 | -28.2% | 3.3519% | 11.7% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.14904 | 20.7% | 3.0860% | 10.8% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.13095 | 22.8% | -2.9842% | -10.4% |  |
| 2014-08-08 | MED@2004-01-02 | MED | -0.26671 | -9.8% | 2.6211% | 9.2% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.13266 | -19.1% | 2.5349% | 8.9% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.14263 | 17.5% | 2.4998% | 8.7% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.06734 | 30.9% | 2.0815% | 7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.33 | -0.60 |

## Trials

Trials in this window, every evaluation counted: **65,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
