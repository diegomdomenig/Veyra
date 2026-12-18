# r2_pr2_lowrisk_short_leg_kink__z

As the main one, z-scored instead of ranked: keeps the kink's shape.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.23 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.46 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -334% / 15% / -43% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.05 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.36 | 0.05 |
| residual Sharpe after momentum and reversal | 0.23 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.16 |
| rank IC x 100 | 0.36 | 0.79 |
| IC t-stat | 3.21 | 6.14 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.14 |
| Sharpe, gross, best-net half-life | 0.21 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.37 | **0.23** | -0.06 | 0.17 | 0.08 |
| unsmoothed (h0) | 0.36 | 0.12 | -0.04 | 0.23 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.02 | -0.44 | 0.02 | 0.09 | -0.61 | -0.27 | -0.03 | -0.01 | 0.06 | 0.12 | 0.15 | 0.30 | 0.16 | -0.19 | 0.60 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.36 | -1.34% | 1.97% | 15.6% |
| 2 | -0.18 | 0.37 | -0.44% | 1.10% | 8.7% |
| 5 | -0.08 | 0.36 | -0.20% | 0.82% | 6.5% |
| 10 | -0.05 | 0.31 | -0.12% | 0.65% | 5.2% |
| 20 | -0.04 | 0.25 | -0.11% | 0.51% | 4.1% |
| 40 | -0.04 | 0.21 | -0.10% | 0.42% | 3.4% |
| 60 | -0.02 | 0.21 | -0.06% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.33 | 0.34 | 0.34 | 0.32 | 0.32 | 0.32 | 0.31 | 0.27 | 0.25 | 0.23 | 0.21 | 0.20 | 0.19 | 0.21 | 0.19 | 0.18 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 1.17 | 0.43 | 1.30 | 0.02 | 1.16 | 0.86 |
| 2013 | 0.19 | 0.04 | -0.74 | -0.07 | -1.40 | 0.07 | -0.24 |
| 2014 | 0.07 | 1.14 | 0.33 | 1.02 | -0.38 | 0.85 | 0.56 |
| 2015 | -0.07 | 0.24 | -0.53 | 0.35 | -0.90 | 0.70 | 0.41 |
| 2016 | 0.59 | 0.53 | -0.08 | 0.14 | -0.86 | 0.35 | 0.09 |
| 2017 | 0.46 | -0.10 | -0.74 | -0.25 | -1.30 | 0.62 | 0.36 |
| 2018 | 0.09 | -0.52 | -1.32 | -0.23 | -1.55 | -0.23 | -0.53 |
| 2019 | 0.67 | 1.24 | 0.58 | 1.21 | 0.09 | 0.47 | 0.20 |
| 2020 | 0.41 | -0.15 | -0.50 | 0.11 | -0.42 | -1.26 | -1.44 |
| 2021 | 0.67 | 0.72 | 0.36 | 0.59 | -0.00 | 0.59 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.37

- Top 1% of name-days: -334% of the gross P&L (15% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.11% against 0.91%).
- Against the market: long side 0.54% a year (Sharpe 0.45), short side 0.31% (Sharpe 0.15; positive = its names lagged the market); long share 64%. Raw: long 8.41%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 187% | 1.70% | 0.85 | 0.31 |
| mid | 20% | 0.18% | 0.16 | 0.34 |
| high | -107% | -0.98% | -0.65 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.101% | -11.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.074% | -8.2% | 1532 |
| EXAS@2004-01-02 | EXAS | -0.065% | -7.1% | 2517 |
| CWH@2016-10-07 | CWH | -0.056% | -6.1% | 1024 |
| GPRO@2014-06-26 | GPRO | 0.053% | 5.8% | 1198 |
| NFLX@2004-01-02 | NFLX | -0.051% | -5.6% | 2517 |
| ROKU@2017-09-28 | ROKU | -0.048% | -5.3% | 773 |
| ENPH@2012-03-30 | ENPH | -0.048% | -5.3% | 943 |
| ADPT@2014-06-25 | ADPT | 0.047% | 5.1% | 396 |
| CROX@2006-02-08 | CROX | -0.043% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00215 | 193.5% | -0.4161% | -4.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00172 | 172.2% | -0.2968% | -3.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00183 | 112.2% | 0.2055% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00122 | 168.1% | -0.2054% | -2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00181 | 112.4% | -0.2029% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1795% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00173 | 97.6% | -0.1688% | -1.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00183 | 84.4% | -0.1548% | -1.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00179 | -86.4% | 0.1547% | 1.7% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00066 | 230.9% | 0.1527% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -339% of the gross P&L (14% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.10% against 0.89%).
- Against the market: long side 0.42% a year (Sharpe 0.36), short side 0.40% (Sharpe 0.20; positive = its names lagged the market); long share 51%. Raw: long 8.30%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 177% | 1.56% | 0.81 | 0.32 |
| mid | 34% | 0.30% | 0.26 | 0.34 |
| high | -111% | -0.98% | -0.67 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.098% | -11.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.072% | -8.2% | 1532 |
| EXAS@2004-01-02 | EXAS | -0.064% | -7.2% | 2517 |
| CWH@2016-10-07 | CWH | -0.052% | -5.8% | 1024 |
| GPRO@2014-06-26 | GPRO | 0.050% | 5.7% | 1198 |
| ENPH@2012-03-30 | ENPH | -0.049% | -5.5% | 943 |
| ROKU@2017-09-28 | ROKU | -0.047% | -5.3% | 773 |
| CWEI@2004-01-02 |  | -0.047% | -5.3% | 1340 |
| NFLX@2004-01-02 | NFLX | -0.045% | -5.1% | 2517 |
| CROX@2006-02-08 | CROX | -0.045% | -5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00216 | 193.5% | -0.4179% | -4.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00161 | 172.2% | -0.2773% | -3.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00203 | 112.4% | -0.2287% | -2.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00172 | 112.2% | 0.1930% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00114 | 168.1% | -0.1918% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1755% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00167 | 97.6% | -0.1631% | -1.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00178 | -86.4% | 0.1536% | 1.7% | yes |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00169 | 84.4% | -0.1428% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00154 | -92.8% | 0.1425% | 1.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.62 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **9,788**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
