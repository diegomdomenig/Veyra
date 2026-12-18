# r2_ma31_homebuilt_surprise_index_cyclical__dem

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: demand releases only (retail sales, housing starts, permits, new home sales).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / -0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 177% / 14% / 128% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.72 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | -0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.44 | -0.78 |
| residual Sharpe after momentum and reversal | 0.05 | -0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.34 |
| rank IC x 100 | -0.22 | -0.45 |
| IC t-stat | -1.72 | -2.00 |
| P&L t-stat, gross, unsmoothed | -1.32 | -2.28 |
| Sharpe, gross, best-net half-life | 0.13 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.05** | 0.06 | 0.02 | 0.02 |
| unsmoothed (h0) | -0.44 | -0.44 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.03 | -0.02 | -0.01 | 0.02 | 0.12 | -0.02 | 0.05 | 0.05 | -0.08 | -0.06 | -0.08 | -0.03 | 0.10 | 0.03 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.44 | -2.30% | 1.20% | 9.5% |
| 2 | -1.13 | -0.33 | -2.23% | 1.34% | 10.7% |
| 5 | -0.97 | -0.24 | -1.91% | 1.19% | 9.4% |
| 10 | -0.79 | -0.12 | -1.52% | 1.05% | 8.3% |
| 20 | -0.93 | -0.29 | -1.77% | 0.96% | 7.7% |
| 40 | -0.54 | 0.00 | -1.05% | 0.80% | 6.4% |
| 60 | -0.37 | 0.13 | -0.71% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.16 | -0.15 | -0.10 | -0.13 | -0.19 | -0.17 | -0.12 | -0.12 | -0.07 | -0.13 | -0.06 | 0.00 | 0.01 | 0.00 | 0.02 | -0.03 | 0.00 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.14 | 0.46 | 0.40 | -0.38 | 1.14 | 0.46 |
| 2013 | -0.66 | 0.26 | -0.41 | -1.68 | -2.95 | 0.26 | -0.41 |
| 2014 | 0.04 | -0.78 | -1.46 | 0.57 | -0.63 | -0.78 | -1.46 |
| 2015 | -0.61 | -0.91 | -1.30 | -1.45 | -1.90 | -0.91 | -1.30 |
| 2016 | -0.63 | 0.66 | 0.24 | -1.14 | -1.61 | 0.66 | 0.24 |
| 2017 | 0.57 | 1.21 | 0.84 | 2.01 | 1.22 | 1.21 | 0.84 |
| 2018 | 0.26 | 0.81 | 0.04 | 0.31 | -0.81 | 0.81 | 0.04 |
| 2019 | -0.24 | -0.13 | -0.78 | -0.65 | -1.37 | -0.13 | -0.78 |
| 2020 | -0.79 | 0.78 | 0.37 | -1.40 | -1.89 | 0.78 | 0.37 |
| 2021 | -0.09 | -1.82 | -2.22 | -0.17 | -1.02 | -1.82 | -2.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: 177% of the gross P&L (14% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.17% against 0.26%).
- Against the market: long side 0.45% a year (Sharpe 0.37), short side -0.19% (Sharpe -0.16; positive = its names lagged the market); long share 175%. Raw: long 8.32%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 194% | 0.50% | 0.47 | 0.32 |
| mid | -47% | -0.12% | -0.12 | 0.33 |
| high | -47% | -0.12% | -0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MCFT@2015-07-17 | MCFT | 0.133% | 51.3% | 438 |
| MBUU@2014-01-31 | MBUU | 0.103% | 39.8% | 480 |
| CHEF@2011-07-28 | CHEF | 0.065% | 25.2% | 480 |
| SONO@2018-08-02 | SONO | -0.060% | -23.1% | 291 |
| GPRO@2014-06-26 | GPRO | -0.057% | -22.2% | 926 |
| EAGL@2015-11-05 | WSC | 0.057% | 22.0% | 480 |
| BETR@2015-08-05 |  | -0.052% | -20.3% | 40 |
| WMIH@2015-09-28 | COOP | 0.049% | 18.8% | 459 |
| RUBI@2014-04-02 | MGNI | 0.047% | 18.4% | 627 |
| PTCT@2013-06-20 | PTCT | 0.047% | 18.2% | 1509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-09 | MCFT@2015-07-17 | MCFT | 0.01392 | 31.8% | 0.4426% | 17.2% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01082 | 37.5% | 0.4057% | 15.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00533 | 71.6% | -0.3814% | -14.8% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | 0.01639 | -19.7% | -0.3231% | -12.5% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | -0.00552 | -53.1% | 0.2931% | 11.4% |  |
| 2020-10-28 | TUP@2004-01-02 | TUP | 0.00817 | 35.1% | 0.2867% | 11.1% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | -0.00957 | 29.8% | -0.2856% | -11.1% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00494 | 55.2% | -0.2726% | -10.6% |  |
| 2021-06-02 | CNST@2018-07-19 | CNST | 0.00410 | 65.9% | 0.2699% | 10.5% |  |
| 2020-03-16 | CHEF@2011-07-28 | CHEF | -0.00599 | -43.2% | 0.2586% | 10.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: -0% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -0.91% against -0.85%).
- Against the market: long side 0.06% a year (Sharpe 0.05), short side -0.92% (Sharpe -0.77; positive = its names lagged the market); long share -7%. Raw: long 7.93%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | 0.45% | 0.44 | 0.31 |
| mid | 60% | -0.51% | -0.53 | 0.33 |
| high | 92% | -0.79% | -0.68 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.061% | -7.1% | 1677 |
| CHEF@2011-07-28 | CHEF | 0.053% | -6.2% | 480 |
| UNT@2004-01-02 | UNT | -0.047% | 5.5% | 1929 |
| GES@2004-01-02 | GES | 0.044% | -5.2% | 2517 |
| CLB@2004-01-02 | CLB | -0.039% | 4.6% | 2517 |
| RH@2012-11-02 | RH | 0.038% | -4.5% | 1740 |
| DOW@2004-01-02 | DD | -0.035% | 4.2% | 2517 |
| POL@2004-01-02 | AVNT | -0.035% | 4.1% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.034% | -4.0% | 2097 |
| FMC@2004-01-02 | FMC | -0.034% | 4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | -2.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | 1.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | -1.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | -1.5% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1233% | -1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | -1.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | 1.3% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00120 | 92.4% | 0.1113% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.09 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **70,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
