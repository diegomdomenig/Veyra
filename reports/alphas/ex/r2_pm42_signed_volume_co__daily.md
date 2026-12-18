# r2_pm42_signed_volume_co__daily

Daily: sum w sign(e) dv / sum w dv over u-251..u-21, linear weights.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 14% / 31% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.68 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.13 |
| residual Sharpe after momentum and reversal | 0.19 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.17 |
| rank IC x 100 | 0.54 | 0.59 |
| IC t-stat | 3.68 | 3.22 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.41 |
| Sharpe, gross, best-net half-life | 0.41 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.19** | 0.76 | -0.01 | 0.90 |
| unsmoothed (h0) | 0.30 | -0.04 | 0.71 | -0.03 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.22 | -0.00 | -0.03 | 0.04 | 0.91 | -0.01 | 0.38 | 0.15 | -0.34 | -0.39 | -0.30 | -0.33 | 0.28 | 0.88 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.30 | -0.71% | 1.52% | 12.1% |
| 2 | 0.07 | 0.33 | 0.24% | 0.67% | 5.3% |
| 5 | 0.16 | 0.37 | 0.54% | 0.50% | 3.9% |
| 10 | 0.20 | 0.39 | 0.70% | 0.41% | 3.3% |
| 20 | 0.22 | 0.39 | 0.79% | 0.36% | 2.9% |
| 40 | 0.24 | 0.40 | 0.85% | 0.33% | 2.6% |
| 60 | 0.25 | 0.41 | 0.92% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.54 | 0.54 | 0.55 | 0.56 | 0.56 | 0.57 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.58 | 0.58 | 0.57 | 0.58 | 0.57 | 0.58 | 0.58 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.52 | 0.32 | -0.16 | -0.79 | 0.52 | 0.32 |
| 2013 | 0.30 | 0.43 | 0.19 | 0.22 | -0.62 | 0.43 | 0.19 |
| 2014 | 0.25 | -0.14 | -0.39 | 0.05 | -0.71 | -0.14 | -0.39 |
| 2015 | 1.50 | 1.42 | 1.29 | 1.34 | 0.91 | 1.42 | 1.29 |
| 2016 | 0.06 | -1.30 | -1.46 | -0.99 | -1.59 | -1.30 | -1.46 |
| 2017 | 0.59 | 1.02 | 0.84 | 0.60 | -0.01 | 1.02 | 0.84 |
| 2018 | 0.98 | 0.95 | 0.77 | 1.01 | 0.40 | 0.95 | 0.77 |
| 2019 | 0.09 | -0.74 | -0.90 | -0.60 | -1.12 | -0.74 | -0.90 |
| 2020 | 0.99 | 0.80 | 0.69 | 0.57 | 0.28 | 0.80 | 0.69 |
| 2021 | 0.46 | 0.82 | 0.66 | 0.55 | 0.05 | 0.82 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -32% of the gross P&L (14% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.35% against 1.49%).
- Against the market: long side 0.71% a year (Sharpe 0.33), short side 0.80% (Sharpe 0.47; positive = its names lagged the market); long share 47%. Raw: long 8.56%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.11% | 0.09 | 0.34 |
| mid | 48% | 0.72% | 0.46 | 0.34 |
| high | 44% | 0.66% | 0.44 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.062% | 4.2% | 985 |
| AVII@2004-01-02 | SRPT | 0.060% | 4.0% | 2328 |
| AEGR@2010-10-22 | AEGR | 0.046% | 3.1% | 817 |
| AXSM@2015-11-19 | AXSM | 0.045% | 3.0% | 695 |
| BLNK@2018-02-14 | BLNK | 0.045% | 3.0% | 336 |
| ACAD@2004-05-27 | ACAD | 0.044% | 3.0% | 2245 |
| INHX@2004-06-04 |  | 0.043% | 2.9% | 40 |
| GPAC@2015-10-29 | PRPL | 0.043% | 2.9% | 442 |
| BLUE@2013-06-19 | BLUE | 0.039% | 2.6% | 1868 |
| IMMU@2004-01-02 |  | 0.039% | 2.6% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00227 | 199.7% | 0.4541% | 3.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00291 | 140.1% | 0.4078% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00174 | 193.5% | -0.3374% | -2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00205 | 103.9% | 0.2133% | 1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00124 | 146.0% | -0.1815% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00123 | 145.0% | 0.1789% | 1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00209 | -81.2% | -0.1695% | -1.1% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1537% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00157 | 97.6% | -0.1536% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00053 | 281.1% | -0.1501% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -49% of the gross P&L (14% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.96% against 1.06%).
- Against the market: long side 0.62% a year (Sharpe 0.31), short side 0.48% (Sharpe 0.30; positive = its names lagged the market); long share 56%. Raw: long 8.45%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.03% | 0.03 | 0.33 |
| mid | 51% | 0.54% | 0.37 | 0.35 |
| high | 47% | 0.49% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.046% | 4.3% | 985 |
| AEGR@2010-10-22 | AEGR | 0.044% | 4.2% | 817 |
| IMMU@2004-01-02 |  | 0.039% | 3.7% | 926 |
| SPWRA@2008-09-30 | SPWR | 0.038% | 3.5% | 2331 |
| BLNK@2018-02-14 | BLNK | 0.037% | 3.5% | 336 |
| GME@2004-01-02 | GME | 0.036% | 3.4% | 2285 |
| TSRO@2012-06-28 |  | 0.035% | 3.3% | 1407 |
| AVII@2004-01-02 | SRPT | 0.035% | 3.3% | 2328 |
| MAXR@2017-10-10 | MAXR | 0.034% | 3.2% | 756 |
| INHX@2004-06-04 |  | 0.032% | 3.0% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00183 | 199.7% | 0.3664% | 3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00116 | 295.4% | -0.3419% | -3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00216 | 140.1% | 0.3025% | 2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2276% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00140 | 130.0% | -0.1819% | -1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00178 | 98.0% | 0.1741% | 1.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00152 | 103.9% | 0.1577% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1565% | -1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1389% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1367% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.53 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **36,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
