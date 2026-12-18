# r2_pm42_signed_volume_co__daily_nov_b5

__daily_nov over u-251..u-5 (skip a week).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -130% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 5.64 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0091 / 5.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.06 |
| residual Sharpe after momentum and reversal | 0.34 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.26 |
| rank IC x 100 | 0.91 | 1.11 |
| IC t-stat | 5.64 | 5.20 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.20 |
| Sharpe, gross, best-net half-life | 0.46 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.34** | 0.76 | -0.03 | 0.86 |
| unsmoothed (h0) | 0.25 | -0.00 | 0.73 | -0.11 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.16 | 0.12 | 0.04 | -0.03 | -0.06 | 0.87 | 0.02 | 0.46 | 0.18 | -0.37 | -0.40 | -0.25 | -0.30 | 0.32 | 0.85 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.25 | -0.98% | 1.65% | 13.1% |
| 2 | 0.02 | 0.27 | 0.08% | 0.66% | 5.2% |
| 5 | 0.12 | 0.32 | 0.44% | 0.47% | 3.7% |
| 10 | 0.20 | 0.37 | 0.72% | 0.39% | 3.1% |
| 20 | 0.25 | 0.41 | 0.94% | 0.34% | 2.7% |
| 40 | 0.29 | 0.44 | 1.07% | 0.31% | 2.4% |
| 60 | 0.31 | 0.46 | 1.15% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.92 | 0.92 | 0.94 | 0.92 | 0.93 | 0.95 | 0.97 | 0.98 | 0.97 | 0.97 | 0.99 | 1.00 | 1.00 | 1.00 | 1.01 | 0.99 | 1.00 | 1.00 | 1.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 0.45 | 0.24 | -0.50 | -1.25 | 0.45 | 0.24 |
| 2013 | 0.59 | 0.25 | 0.01 | 0.30 | -0.54 | 0.25 | 0.01 |
| 2014 | 0.41 | -0.13 | -0.40 | -0.14 | -1.05 | -0.13 | -0.40 |
| 2015 | 1.92 | 1.80 | 1.68 | 1.59 | 1.16 | 1.80 | 1.68 |
| 2016 | 0.26 | -0.96 | -1.12 | -1.03 | -1.68 | -0.96 | -1.12 |
| 2017 | 0.92 | 0.83 | 0.64 | 0.28 | -0.42 | 0.83 | 0.64 |
| 2018 | 1.40 | 1.25 | 1.08 | 1.09 | 0.50 | 1.25 | 1.08 |
| 2019 | 0.26 | -0.60 | -0.74 | -0.87 | -1.40 | -0.60 | -0.74 |
| 2020 | 1.65 | 0.75 | 0.65 | 0.58 | 0.30 | 0.75 | 0.65 |
| 2021 | 1.23 | 0.60 | 0.47 | 0.36 | -0.12 | 0.60 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: -130% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.81% against 1.70%).
- Against the market: long side 0.79% a year (Sharpe 0.39), short side 0.90% (Sharpe 0.48; positive = its names lagged the market); long share 47%. Raw: long 8.66%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.18% | 0.15 | 0.32 |
| mid | 58% | 0.99% | 0.60 | 0.35 |
| high | 31% | 0.52% | 0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.046% | 2.7% | 857 |
| AMC@2013-12-18 | AMC | -0.045% | -2.7% | 1491 |
| ENPH@2012-03-30 | ENPH | 0.040% | 2.4% | 989 |
| BCEI@2011-12-15 |  | 0.038% | 2.2% | 1590 |
| TSLA@2010-06-29 | TSLA | 0.036% | 2.1% | 2517 |
| RGEN@2004-01-02 | RGEN | 0.035% | 2.1% | 1911 |
| AVII@2004-01-02 | SRPT | 0.035% | 2.1% | 2328 |
| BLUE@2013-06-19 | BLUE | 0.034% | 2.0% | 1868 |
| NVAX@2004-01-02 | NVAX | -0.033% | -1.9% | 985 |
| EXXI@2007-08-01 | EXXI | 0.032% | 1.9% | 733 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00071 | 295.4% | -0.2095% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00104 | 199.7% | 0.2069% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1893% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00132 | 140.1% | 0.1856% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00195 | 95.2% | -0.1854% | -1.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00192 | 85.8% | -0.1648% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00147 | 97.6% | -0.1436% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00094 | 146.0% | -0.1375% | -0.8% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00182 | 75.0% | -0.1363% | -0.8% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00209 | 59.9% | -0.1254% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -260% of the gross P&L (13% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.97% against 0.91%).
- Against the market: long side 0.42% a year (Sharpe 0.22), short side 0.47% (Sharpe 0.25; positive = its names lagged the market); long share 47%. Raw: long 8.29%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.03% | -0.02 | 0.32 |
| mid | 73% | 0.66% | 0.43 | 0.34 |
| high | 30% | 0.28% | 0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.041% | -4.5% | 1742 |
| PCYC@2004-01-02 |  | 0.040% | 4.4% | 857 |
| ENPH@2012-03-30 | ENPH | 0.039% | 4.3% | 989 |
| TSLA@2010-06-29 | TSLA | 0.038% | 4.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.038% | 4.2% | 2331 |
| BCEI@2011-12-15 |  | 0.036% | 4.0% | 1590 |
| ABFS@2004-01-02 | ARCB | 0.033% | 3.6% | 2517 |
| STMP@2004-01-02 |  | 0.032% | 3.5% | 2475 |
| SCST@2004-01-02 | SAIA | 0.028% | 3.1% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.028% | 3.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2177% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00088 | 199.7% | 0.1767% | 1.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00156 | 108.3% | 0.1689% | 1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00111 | 146.0% | -0.1621% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00141 | 114.4% | -0.1616% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00099 | 140.1% | 0.1387% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1377% | -1.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00148 | 85.8% | -0.1270% | -1.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00116 | 109.7% | -0.1268% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 130.4% | -0.1268% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.97 | 1.18 |

## Trials

Trials in this window, every evaluation counted: **38,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
