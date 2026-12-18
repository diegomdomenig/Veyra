# r2_pm42_signed_volume_co__daily_nov_a126

__daily_nov over u-125..u-21 (6-1 months).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 14% / 12% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 5.65 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 5.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.93% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.15 |
| residual Sharpe after momentum and reversal | 0.36 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.29 |
| rank IC x 100 | 0.76 | 0.91 |
| IC t-stat | 5.65 | 5.17 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.46 |
| Sharpe, gross, best-net half-life | 0.47 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.36** | 0.75 | -0.02 | 0.86 |
| unsmoothed (h0) | 0.33 | 0.10 | 0.58 | -0.04 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.12 | 0.04 | -0.03 | -0.04 | 0.87 | 0.01 | 0.41 | 0.21 | -0.36 | -0.38 | -0.26 | -0.28 | 0.30 | 0.84 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.33 | -1.78% | 2.56% | 20.3% |
| 2 | 0.01 | 0.40 | 0.04% | 0.97% | 7.7% |
| 5 | 0.16 | 0.45 | 0.51% | 0.67% | 5.3% |
| 10 | 0.22 | 0.46 | 0.70% | 0.53% | 4.2% |
| 20 | 0.24 | 0.45 | 0.82% | 0.44% | 3.5% |
| 40 | 0.27 | 0.45 | 0.97% | 0.38% | 3.0% |
| 60 | 0.30 | 0.47 | 1.12% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.76 | 0.78 | 0.79 | 0.80 | 0.80 | 0.80 | 0.83 | 0.84 | 0.83 | 0.84 | 0.83 | 0.83 | 0.82 | 0.81 | 0.82 | 0.81 | 0.79 | 0.79 | 0.80 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.36 | 0.12 | -1.08 | -2.40 | 0.36 | 0.12 |
| 2013 | 0.56 | 0.29 | 0.04 | 0.29 | -1.17 | 0.29 | 0.04 |
| 2014 | 0.44 | -0.98 | -1.28 | -0.11 | -1.37 | -0.98 | -1.28 |
| 2015 | 1.54 | 1.66 | 1.52 | 1.65 | 0.90 | 1.66 | 1.52 |
| 2016 | 0.60 | -0.78 | -0.97 | 0.15 | -0.98 | -0.78 | -0.97 |
| 2017 | 0.90 | 0.71 | 0.50 | 0.45 | -0.75 | 0.71 | 0.50 |
| 2018 | 0.90 | 1.32 | 1.14 | 0.64 | -0.44 | 1.32 | 1.14 |
| 2019 | 0.47 | -0.42 | -0.58 | -0.11 | -1.09 | -0.42 | -0.58 |
| 2020 | 1.16 | 0.82 | 0.71 | 0.52 | 0.01 | 0.82 | 0.71 |
| 2021 | 0.92 | 0.79 | 0.64 | 0.20 | -0.57 | 0.79 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: -116% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.81% against 1.72%).
- Against the market: long side 0.78% a year (Sharpe 0.38), short side 0.93% (Sharpe 0.51; positive = its names lagged the market); long share 46%. Raw: long 8.65%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.30% | 0.25 | 0.32 |
| mid | 53% | 0.91% | 0.56 | 0.34 |
| high | 30% | 0.51% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.046% | -2.7% | 2014 |
| PCYC@2004-01-02 |  | 0.045% | 2.6% | 857 |
| AMC@2013-12-18 | AMC | -0.041% | -2.4% | 1491 |
| ENPH@2012-03-30 | ENPH | 0.039% | 2.3% | 989 |
| GPAC@2015-10-29 | PRPL | 0.037% | 2.2% | 442 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 2.0% | 2331 |
| TSLA@2010-06-29 | TSLA | 0.034% | 2.0% | 2517 |
| PACB@2010-10-27 | PACB | 0.034% | 2.0% | 881 |
| AVII@2004-01-02 | SRPT | 0.033% | 1.9% | 2328 |
| DVAX@2004-02-19 | DVAX | 0.033% | 1.9% | 1029 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00114 | 281.1% | -0.3192% | -1.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00205 | 140.1% | 0.2874% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00093 | 199.7% | 0.1864% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1754% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00183 | 95.2% | -0.1744% | -1.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00223 | 75.0% | -0.1675% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1674% | -1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00201 | -81.2% | -0.1630% | -0.9% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00166 | 97.6% | -0.1621% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00130 | 121.7% | -0.1577% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -176% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.10% against 1.03%).
- Against the market: long side 0.47% a year (Sharpe 0.29), short side 0.55% (Sharpe 0.35; positive = its names lagged the market); long share 46%. Raw: long 8.34%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.08% | -0.08 | 0.33 |
| mid | 72% | 0.74% | 0.54 | 0.34 |
| high | 36% | 0.38% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.036% | 3.5% | 989 |
| AXK@2004-01-02 | AXDX | -0.032% | -3.1% | 1302 |
| STMP@2004-01-02 |  | 0.031% | 3.1% | 2475 |
| TCK@2006-06-29 | TECK | 0.031% | 3.0% | 2434 |
| UNFI@2004-01-02 | UNFI | 0.030% | 2.9% | 2517 |
| SCST@2004-01-02 | SAIA | 0.029% | 2.8% | 2517 |
| TSRO@2012-06-28 |  | 0.029% | 2.8% | 1407 |
| TSLA@2010-06-29 | TSLA | 0.028% | 2.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 2.7% | 2331 |
| BZH@2004-01-02 | BZH | 0.027% | 2.7% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1796% | -1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00128 | 140.1% | 0.1793% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1514% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1502% | -1.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00137 | 106.0% | -0.1447% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00071 | 193.5% | 0.1374% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00068 | 199.7% | 0.1356% | 1.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00153 | -86.4% | 0.1319% | 1.3% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00076 | 168.1% | -0.1275% | -1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00115 | 109.7% | -0.1259% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.80 | 0.99 |

## Trials

Trials in this window, every evaluation counted: **38,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
