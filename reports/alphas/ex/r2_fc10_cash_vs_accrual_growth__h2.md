# r2_fc10_cash_vs_accrual_growth__h2

The main score held 2 sessions from the 10-Q (the event study's horizon).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.15 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 33% / 2% |
| rank IC (1 session ahead), mean | 0.0255 |
| IC information ratio, annualised | 5.44 |
| IC t-stat (Newey-West, 10 lags) | 7.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0192 / 4.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.86 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.09 | 0.68 |
| residual Sharpe after momentum and reversal | 1.06 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.87 |
| rank IC x 100 | 2.55 | 2.42 |
| IC t-stat | 7.51 | 7.03 |
| P&L t-stat, gross, unsmoothed | 3.29 | 2.21 |
| Sharpe, gross, best-net half-life | 0.64 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.16 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.10 | **1.06** | 0.04 | 0.05 | 0.00 |
| unsmoothed (h0) | 1.09 | 1.06 | 0.04 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.03 | 0.00 | -0.02 | -0.06 | 0.16 | -0.03 | 0.09 | 0.02 | -0.06 | -0.07 | -0.04 | -0.10 | 0.11 | 0.05 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 1.09 | -3.56% | 10.33% | 82.0% |
| 2 | -0.20 | 1.10 | -1.09% | 6.75% | 53.6% |
| 5 | -0.18 | 0.93 | -0.90% | 5.35% | 42.5% |
| 10 | -0.35 | 0.77 | -1.25% | 3.81% | 30.2% |
| 20 | -0.66 | 0.70 | -1.18% | 2.17% | 17.2% |
| 40 | 0.20 | 0.64 | 0.33% | 0.47% | 3.7% |
| 60 | 0.13 | 0.53 | 0.22% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.55 | 1.10 | 0.45 | 0.31 | 0.55 | 0.07 | 0.05 | 0.17 | 0.50 | 1.08 | 0.66 | -0.07 | 0.09 | 0.05 | 0.28 | 0.51 | 0.02 | 0.24 | -0.12 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.30 | 1.92 | 0.70 | 1.51 | -0.69 | 1.11 | 0.52 |
| 2013 | 2.36 | 0.27 | -1.23 | 0.21 | -2.12 | 0.69 | 0.09 |
| 2014 | 1.89 | -0.34 | -2.00 | -1.22 | -3.15 | 0.75 | 0.20 |
| 2015 | 3.42 | 0.75 | -0.65 | 1.39 | -0.48 | 1.90 | 1.35 |
| 2016 | 3.46 | 3.20 | 1.60 | 2.56 | 0.78 | 1.23 | 0.72 |
| 2017 | 5.74 | 3.06 | 1.41 | 2.74 | 0.49 | 1.55 | 1.14 |
| 2018 | 3.37 | 1.74 | 0.44 | 2.40 | 0.87 | 0.53 | 0.10 |
| 2019 | 1.34 | 0.19 | -1.19 | -0.43 | -2.13 | 1.14 | 0.72 |
| 2020 | -0.02 | 0.04 | -0.79 | 1.16 | 0.16 | -2.21 | -2.56 |
| 2021 | 2.38 | 1.79 | 0.51 | 1.17 | -0.63 | 1.35 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.10

- Top 1% of name-days: 36% of the gross P&L (33% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 5.99% against 5.85%).
- Against the market: long side 3.50% a year (Sharpe 0.74), short side 2.24% (Sharpe 0.48; positive = its names lagged the market); long share 61%. Raw: long 10.07%, short -4.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 3.29% | 0.87 | 0.20 |
| mid | -2% | -0.10% | -0.03 | 0.23 |
| high | 45% | 2.66% | 0.83 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | -0.547% | -9.3% | 99 |
| TUES@2004-01-02 | TUES | 0.513% | 8.8% | 19 |
| GCO@2004-01-02 | GCO | -0.512% | -8.7% | 214 |
| PVH@2004-01-02 | PVH | 0.443% | 7.6% | 217 |
| ANF@2004-01-02 | ANF | 0.421% | 7.2% | 227 |
| FL@2004-01-02 | FL | 0.356% | 6.1% | 232 |
| AZZ@2004-01-02 | AZZ | -0.346% | -5.9% | 81 |
| MW@2004-01-02 | TLRD | 0.316% | 5.4% | 183 |
| CREE@2004-01-02 | WOLF | -0.278% | -4.8% | 171 |
| FRAN@2011-07-22 | FRAN | -0.274% | -4.7% | 117 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-13 | GCO@2004-01-02 | GCO | 0.26242 | -12.1% | -3.1702% | -5.4% |  |
| 2015-08-27 | KMRT@2004-01-02 | SHLD | -0.19243 | 12.2% | -2.3493% | -4.0% |  |
| 2015-08-28 | TUES@2004-01-02 | TUES | 0.18837 | 11.8% | 2.2176% | 3.8% |  |
| 2013-05-30 | RFMD@2004-01-02 | RFMD | 0.32108 | 6.6% | 2.1280% | 3.6% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.04438 | 46.8% | -2.0782% | -3.6% |  |
| 2015-08-25 | TUES@2004-01-02 | TUES | 0.18463 | 11.0% | 2.0217% | 3.5% |  |
| 2020-09-21 | BKE@2004-01-02 | BKE | 0.36929 | -5.4% | -2.0040% | -3.4% |  |
| 2020-09-21 | ZUMZ@2005-05-06 | ZUMZ | -0.39245 | -5.0% | 1.9485% | 3.3% |  |
| 2015-08-24 | MIDD@2004-01-02 | MIDD | -0.30406 | -6.4% | 1.9314% | 3.3% |  |
| 2020-07-20 | AZZ@2004-01-02 | AZZ | 0.50000 | -3.8% | -1.8766% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.09

- Top 1% of name-days: 32% of the gross P&L (28% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 6.93% against 6.91%).
- Against the market: long side 3.65% a year (Sharpe 0.70), short side 3.41% (Sharpe 0.63; positive = its names lagged the market); long share 52%. Raw: long 7.87%, short -0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 5.73% | 1.32 | 0.15 |
| mid | 4% | 0.30% | 0.07 | 0.17 |
| high | 13% | 0.87% | 0.22 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.496% | 7.2% | 44 |
| FL@2004-01-02 | FL | 0.485% | 7.0% | 76 |
| PVH@2004-01-02 | PVH | 0.427% | 6.2% | 59 |
| DDS@2004-01-02 | DDS | 0.407% | 5.9% | 60 |
| ZUMZ@2005-05-06 | ZUMZ | 0.346% | 5.0% | 57 |
| URBN@2004-01-02 | URBN | -0.339% | -4.9% | 60 |
| TGI@2004-01-02 | TGI | 0.336% | 4.9% | 68 |
| GES@2004-01-02 | GES | -0.314% | -4.5% | 56 |
| BLNK@2018-02-14 | BLNK | 0.314% | 4.5% | 10 |
| DOMO@2018-06-29 | DOMO | 0.291% | 4.2% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | PVH@2004-01-02 | PVH | 0.20168 | 28.1% | 5.6749% | 8.2% |  |
| 2020-04-06 | GES@2004-01-02 | GES | -0.20168 | 18.4% | -3.7064% | -5.4% |  |
| 2020-11-17 | BLNK@2018-02-14 | BLNK | 0.19769 | 16.1% | 3.1786% | 4.6% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.13941 | 20.8% | 2.9047% | 4.2% |  |
| 2020-04-06 | GCO@2004-01-02 | GCO | -0.16807 | 16.2% | -2.7149% | -3.9% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.12280 | 21.4% | -2.6283% | -3.8% |  |
| 2015-12-03 | DBRN@2004-01-02 | ASNA | -0.22648 | -11.0% | 2.4805% | 3.6% |  |
| 2020-03-11 | REGI@2012-01-19 | REGI | -0.19728 | -12.5% | 2.4567% | 3.6% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.10148 | 22.9% | 2.3211% | 3.4% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.07109 | -32.2% | 2.2919% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 4.68 | 2.03 | 1.88 |

## Trials

Trials in this window, every evaluation counted: **48,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
