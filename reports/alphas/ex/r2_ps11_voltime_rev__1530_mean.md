# r2_ps11_voltime_rev__1530_mean

__1530 with ADV = 63-session mean dollar volume.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.48 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 16.7% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 1.24% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.58 |
| residual Sharpe after momentum and reversal | 0.48 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.66 |
| rank IC x 100 | 0.27 | 0.36 |
| IC t-stat | 1.70 | 1.77 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.71 |
| Sharpe, gross, best-net half-life | 0.78 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.63 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.48** | -0.02 | 0.94 | 0.86 |
| unsmoothed (h0) | 0.83 | 0.34 | 0.02 | 0.86 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.08 | -0.13 | 0.07 | 0.25 | -0.24 | -0.69 | -0.06 | -0.26 | 0.13 | 0.25 | 0.14 | 0.05 | -0.02 | 0.63 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 0.83 | -3.79% | 6.63% | 52.6% |
| 2 | -0.20 | 0.87 | -0.77% | 3.81% | 30.3% |
| 5 | 0.04 | 0.82 | 0.14% | 2.77% | 22.0% |
| 10 | 0.16 | 0.78 | 0.63% | 2.10% | 16.7% |
| 20 | 0.13 | 0.59 | 0.49% | 1.57% | 12.5% |
| 40 | -0.02 | 0.33 | -0.07% | 1.18% | 9.4% |
| 60 | -0.12 | 0.18 | -0.51% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.04 | -0.01 | -0.06 | -0.15 | -0.12 | -0.08 | -0.08 | -0.06 | -0.03 | 0.05 | 0.06 | -0.00 | -0.09 | -0.14 | -0.09 | -0.04 | -0.04 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.54 | -0.85 | 1.64 | -2.55 | 1.76 | 0.65 |
| 2013 | 0.36 | 1.78 | -1.03 | 1.72 | -3.10 | 0.56 | -0.78 |
| 2014 | 0.11 | -0.13 | -1.77 | -0.10 | -3.15 | -0.56 | -1.38 |
| 2015 | 0.17 | 0.29 | -1.20 | 0.62 | -2.16 | -0.42 | -1.15 |
| 2016 | 0.12 | 0.48 | -1.12 | 0.54 | -2.09 | 1.42 | 0.55 |
| 2017 | 0.61 | 1.28 | -0.85 | 1.12 | -2.64 | 1.26 | 0.13 |
| 2018 | 0.51 | 1.77 | -0.21 | 1.81 | -1.60 | 0.45 | -0.53 |
| 2019 | -0.34 | 0.27 | -1.36 | -0.63 | -3.42 | 1.93 | 1.01 |
| 2020 | 1.02 | 1.77 | 1.32 | 1.94 | 1.13 | 1.21 | 0.94 |
| 2021 | 0.08 | 0.66 | -0.21 | 0.35 | -1.13 | 1.09 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.27% against 3.29%).
- Against the market: long side 1.82% a year (Sharpe 0.86), short side 1.47% (Sharpe 0.83; positive = its names lagged the market); long share 55%. Raw: long 9.67%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.81% | 0.56 | 0.34 |
| mid | 44% | 1.46% | 1.00 | 0.34 |
| high | 31% | 1.03% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.032% | -1.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 0.8% | 2055 |
| NX@2004-01-02 | NX | 0.027% | 0.8% | 2517 |
| X@2004-01-02 | X | -0.027% | -0.8% | 2517 |
| CENX@2004-01-02 | CENX | 0.026% | 0.8% | 2078 |
| MGNX@2013-10-10 | MGNX | 0.025% | 0.8% | 1742 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.8% | 1638 |
| ICPT@2004-01-02 | ICPT | -0.025% | -0.7% | 2014 |
| AAVL@2014-07-31 | ADVM | 0.025% | 0.7% | 650 |
| CWEI@2004-01-02 |  | -0.024% | -0.7% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00083 | 281.1% | -0.2326% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1694% | 0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00070 | 229.0% | -0.1602% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00091 | 134.8% | -0.1226% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00082 | 140.1% | 0.1155% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1154% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1139% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00091 | 124.5% | 0.1136% | 0.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00071 | 151.2% | -0.1076% | -0.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00064 | 168.1% | -0.1070% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.05% against 3.09%).
- Against the market: long side 1.38% a year (Sharpe 0.69), short side 1.70% (Sharpe 0.96; positive = its names lagged the market); long share 45%. Raw: long 9.24%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.37% | 0.97 | 0.34 |
| mid | 36% | 1.10% | 0.75 | 0.34 |
| high | 20% | 0.62% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.036% | -1.2% | 2013 |
| GME@2004-01-02 | GME | -0.035% | -1.1% | 2285 |
| CWEI@2004-01-02 |  | -0.035% | -1.1% | 1336 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.9% | 2390 |
| CENX@2004-01-02 | CENX | 0.028% | 0.9% | 2078 |
| NX@2004-01-02 | NX | 0.027% | 0.9% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.024% | 0.8% | 2517 |
| KOP@2006-02-01 | KOP | 0.023% | 0.8% | 2496 |
| SUPN@2012-05-01 | SUPN | 0.023% | 0.7% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00061 | 281.1% | -0.1721% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1466% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00101 | 134.8% | -0.1366% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00045 | 295.4% | 0.1342% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1259% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00128 | 95.2% | -0.1222% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1159% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1139% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1079% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00082 | 130.4% | 0.1063% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.17 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **4,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
