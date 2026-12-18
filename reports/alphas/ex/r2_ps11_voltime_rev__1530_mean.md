# r2_ps11_voltime_rev__1530_mean

__1530 with ADV = 63-session mean dollar volume.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 16.7% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 1.27% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.84 | 0.58 |
| residual Sharpe after momentum and reversal | 0.45 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.67 |
| rank IC x 100 | 0.26 | 0.34 |
| IC t-stat | 1.63 | 1.68 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.70 |
| Sharpe, gross, best-net half-life | 0.79 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.64 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.89 | **0.45** | -0.02 | 0.93 | 0.86 |
| unsmoothed (h0) | 0.84 | 0.30 | 0.02 | 0.86 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.37 | 0.08 | -0.12 | 0.08 | 0.28 | -0.23 | -0.68 | -0.04 | -0.28 | 0.14 | 0.25 | 0.15 | 0.16 | -0.01 | 0.64 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.84 | -3.80% | 6.63% | 52.6% |
| 2 | -0.19 | 0.89 | -0.72% | 3.81% | 30.3% |
| 5 | 0.05 | 0.84 | 0.19% | 2.77% | 22.0% |
| 10 | 0.18 | 0.79 | 0.68% | 2.10% | 16.7% |
| 20 | 0.13 | 0.60 | 0.51% | 1.57% | 12.5% |
| 40 | -0.02 | 0.33 | -0.06% | 1.18% | 9.4% |
| 60 | -0.11 | 0.18 | -0.48% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.03 | -0.01 | -0.05 | -0.15 | -0.12 | -0.08 | -0.07 | -0.05 | -0.01 | 0.05 | 0.07 | -0.00 | -0.08 | -0.14 | -0.09 | -0.03 | -0.03 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.60 | -0.80 | 1.55 | -2.66 | 1.94 | 0.83 |
| 2013 | 0.30 | 1.83 | -0.98 | 1.66 | -3.15 | 0.57 | -0.77 |
| 2014 | 0.08 | -0.10 | -1.76 | -0.12 | -3.18 | -0.50 | -1.32 |
| 2015 | 0.16 | 0.29 | -1.18 | 0.63 | -2.14 | -0.50 | -1.23 |
| 2016 | 0.08 | 0.45 | -1.14 | 0.51 | -2.11 | 1.45 | 0.57 |
| 2017 | 0.60 | 1.32 | -0.81 | 1.18 | -2.57 | 1.30 | 0.18 |
| 2018 | 0.53 | 1.78 | -0.21 | 1.85 | -1.55 | 0.48 | -0.52 |
| 2019 | -0.34 | 0.31 | -1.32 | -0.65 | -3.43 | 2.01 | 1.09 |
| 2020 | 1.04 | 1.81 | 1.35 | 1.98 | 1.16 | 1.23 | 0.96 |
| 2021 | 0.08 | 0.67 | -0.20 | 0.34 | -1.15 | 1.04 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.89

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.32% against 3.34%).
- Against the market: long side 1.87% a year (Sharpe 0.88), short side 1.47% (Sharpe 0.84; positive = its names lagged the market); long share 56%. Raw: long 9.74%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.78% | 0.56 | 0.33 |
| mid | 44% | 1.48% | 1.00 | 0.34 |
| high | 32% | 1.08% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.033% | -1.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.028% | 0.8% | 2055 |
| NX@2008-04-24 | NX | 0.027% | 0.8% | 2517 |
| X@2004-01-02 | X | -0.027% | -0.8% | 2517 |
| STRP@2013-08-01 |  | -0.026% | -0.8% | 565 |
| MGNX@2013-10-10 | MGNX | 0.026% | 0.8% | 1742 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.8% | 1638 |
| AAVL@2014-07-31 | ADVM | 0.025% | 0.7% | 650 |
| ICPT@2012-10-11 | ICPT | -0.025% | -0.7% | 2014 |
| CENX@2004-01-02 | CENX | 0.024% | 0.7% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2326% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1691% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00094 | 140.1% | 0.1320% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1300% | -0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1196% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1178% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1158% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00122 | 95.1% | -0.1157% | -0.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00065 | 168.1% | -0.1096% | -0.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00132 | 78.6% | -0.1036% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.05% against 3.08%).
- Against the market: long side 1.41% a year (Sharpe 0.70), short side 1.67% (Sharpe 0.96; positive = its names lagged the market); long share 46%. Raw: long 9.29%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.30% | 0.95 | 0.33 |
| mid | 36% | 1.11% | 0.75 | 0.34 |
| high | 22% | 0.66% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.036% | -1.2% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.036% | -1.2% | 2013 |
| CWEI@2004-01-02 |  | -0.035% | -1.1% | 1336 |
| GCO@2004-01-02 | GCO | 0.030% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.9% | 2390 |
| NX@2008-04-24 | NX | 0.027% | 0.9% | 2517 |
| CENX@2004-01-02 | CENX | 0.026% | 0.9% | 1972 |
| KOP@2006-02-01 | KOP | 0.024% | 0.8% | 2501 |
| CAKE@2004-01-02 | CAKE | 0.024% | 0.8% | 2517 |
| STRP@2013-08-01 |  | -0.024% | -0.8% | 564 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00061 | 281.1% | -0.1702% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1487% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1366% | 0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00100 | 134.8% | -0.1354% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1267% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00128 | 95.2% | -0.1217% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1180% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1138% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00072 | 151.2% | -0.1086% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 130.4% | 0.1086% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.18 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **7,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
