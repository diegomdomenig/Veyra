# r2_ow73_activist_track_record__small_drift

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, record of the drift AR(k + 1, k + 126).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 158% / 57% / 92% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.53 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0364 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 3.25% |
| daily turnover | 6.0% |
| cost-model cost a year | 6.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.11% / 0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.55 |
| residual Sharpe after momentum and reversal | 0.49 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.54 |
| rank IC x 100 | -0.33 | -0.32 |
| IC t-stat | -1.53 | -1.88 |
| P&L t-stat, gross, unsmoothed | 1.60 | 1.76 |
| Sharpe, gross, best-net half-life | 0.52 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.48 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.49** | 0.08 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.49 | 0.08 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | 0.00 | -0.00 | 0.03 | 0.02 | 0.04 | -0.04 | -0.01 | 0.05 | -0.00 | -0.01 | 0.00 | 0.03 | -0.02 | 0.01 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.52 | 3.25% | 0.76% | 6.0% |
| 2 | 0.36 | 0.47 | 2.92% | 0.64% | 5.1% |
| 5 | 0.31 | 0.41 | 2.49% | 0.57% | 4.6% |
| 10 | 0.29 | 0.38 | 2.30% | 0.53% | 4.2% |
| 20 | 0.26 | 0.35 | 1.91% | 0.49% | 3.9% |
| 40 | 0.25 | 0.35 | 1.71% | 0.45% | 3.6% |
| 60 | 0.24 | 0.35 | 1.57% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.33 | -0.27 | -0.37 | -0.32 | -0.26 | -0.34 | -0.26 | -0.33 | -0.33 | -0.30 | -0.31 | -0.31 | -0.32 | -0.31 | -0.33 | -0.41 | -0.35 | -0.36 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.39 | -0.50 | -0.39 | -0.50 | -0.39 | -0.50 |
| 2013 | -0.12 | 0.10 | -0.01 | 0.10 | -0.01 | 0.10 | -0.01 |
| 2014 | -0.32 | -0.76 | -0.92 | -0.76 | -0.92 | -0.76 | -0.92 |
| 2015 | -0.96 | 1.42 | 1.29 | 1.42 | 1.29 | 1.42 | 1.29 |
| 2016 | -0.72 | 1.07 | 0.98 | 1.07 | 0.98 | 1.07 | 0.98 |
| 2017 | -0.56 | 1.19 | 1.09 | 1.19 | 1.09 | 1.19 | 1.09 |
| 2018 | -0.85 | 0.07 | -0.10 | 0.07 | -0.10 | 0.07 | -0.10 |
| 2019 | 0.81 | 0.16 | 0.01 | 0.16 | 0.01 | 0.16 | 0.01 |
| 2020 | -1.57 | 0.63 | 0.52 | 0.63 | 0.52 | 0.63 | 0.52 |
| 2021 | 1.10 | 1.63 | 1.46 | 1.63 | 1.46 | 1.63 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 158% of the gross P&L (57% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 4.09% against 4.26%).
- Against the market: long side 4.11% a year (Sharpe 0.61), short side 0.11% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 11.43%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.72% | 0.26 | 0.42 |
| mid | 64% | 2.74% | 0.46 | 0.36 |
| high | -5% | -0.20% | -0.17 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLOX@2012-04-20 |  | 1.029% | 24.2% | 867 |
| BETR@2015-08-05 |  | 0.760% | 17.9% | 356 |
| LOCK@2012-10-03 |  | 0.620% | 14.6% | 821 |
| EVH@2015-06-05 | EVH | 0.591% | 13.9% | 1300 |
| GMS@2016-05-26 | GMS | -0.530% | -12.4% | 1090 |
| GDOT@2010-07-22 | GDOT | 0.514% | 12.1% | 2479 |
| GBX@2004-01-02 | GBX | -0.490% | -11.5% | 2479 |
| VVI@2004-01-02 | VVI | 0.484% | 11.4% | 2479 |
| REZI@2018-10-29 | REZI | 0.470% | 11.0% | 103 |
| SWIR@2004-01-02 | SWIR | 0.469% | 11.0% | 1849 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 19.1% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.10256 | 71.6% | 7.3403% | 17.3% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.14158 | 26.5% | -3.7500% | -8.8% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.11897 | -28.2% | 3.3519% | 7.9% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.14904 | 20.7% | 3.0860% | 7.3% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.13095 | 22.8% | -2.9842% | -7.0% |  |
| 2014-08-08 | MED@2004-01-02 | MED | -0.26671 | -9.8% | 2.6211% | 6.2% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.15165 | 17.3% | -2.6205% | -6.2% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.13266 | -19.1% | 2.5349% | 6.0% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | -0.17410 | 14.4% | -2.5049% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.30 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **65,795**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
