# r2_al62_tech_peer_momentum__ctrl_own_l2_1530

AL62 control: the company's own industry-adjusted return over row t-1 and the partial day to 15:30 of t (negative = short-term reversal), on AL62's E.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.19** |
| Sharpe, gross, unsmoothed | -0.86 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.22 / -0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.25 / -0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 374% / 18% / -97% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -1.17 |
| IC t-stat (Newey-West, 10 lags) | -3.45 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0061 / -3.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.62 |
| annual return, net of 5 bps | -3.13% |
| daily turnover | 14.4% |
| cost-model cost a year | 7.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.20% / -3.29% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.19 | -0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.86 | -0.33 |
| residual Sharpe after momentum and reversal | -0.22 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.21 |
| rank IC x 100 | -0.61 | -0.57 |
| IC t-stat | -3.45 | -2.71 |
| P&L t-stat, gross, unsmoothed | -2.69 | -1.14 |
| Sharpe, gross, best-net half-life | -0.19 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.19 | **-0.22** | 0.76 | -0.52 | 0.53 |
| unsmoothed (h0) | -0.86 | -0.55 | -0.03 | -0.48 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.25 | 0.03 | 0.08 | -0.06 | -0.16 | 0.57 | 0.31 | 0.23 | 0.30 | -0.23 | -0.28 | -0.19 | -0.19 | 0.16 | 0.52 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.95 | -0.86 | -15.59% | 11.94% | 94.8% |
| 2 | -2.77 | -1.08 | -12.30% | 7.25% | 57.5% |
| 5 | -2.24 | -1.09 | -10.30% | 5.03% | 39.9% |
| 10 | -1.85 | -1.00 | -8.64% | 3.72% | 29.5% |
| 20 | -1.31 | -0.69 | -6.34% | 2.75% | 21.8% |
| 40 | -0.81 | -0.36 | -4.23% | 2.09% | 16.6% |
| 60 | -0.57 | -0.19 | -3.13% | 1.81% | 14.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.02 | -0.07 | 0.04 | 0.08 | 0.03 | 0.00 | -0.04 | 0.17 | 0.20 | -0.12 | -0.24 | -0.22 | 0.10 | 0.21 | 0.09 | -0.01 | -0.08 | -0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.98 | -1.73 | -2.10 | -3.32 | -8.17 | -1.73 | -2.10 |
| 2013 | -0.42 | 0.56 | -0.11 | -0.54 | -6.36 | 0.56 | -0.11 |
| 2014 | -0.46 | 0.72 | 0.39 | -0.33 | -4.44 | 0.72 | 0.39 |
| 2015 | -1.10 | 0.72 | 0.32 | -1.11 | -4.89 | 0.72 | 0.32 |
| 2016 | -1.21 | -1.28 | -1.87 | -2.97 | -6.80 | -1.28 | -1.87 |
| 2017 | -0.50 | 0.09 | -0.41 | -0.44 | -4.61 | 0.09 | -0.41 |
| 2018 | -1.05 | 0.81 | 0.36 | -3.25 | -7.61 | 0.81 | 0.36 |
| 2019 | 0.56 | -1.28 | -1.75 | 1.57 | -1.92 | -1.28 | -1.75 |
| 2020 | -0.60 | -0.41 | -0.63 | -0.69 | -2.33 | -0.41 | -0.63 |
| 2021 | -0.33 | 0.07 | -0.28 | -0.06 | -2.28 | 0.07 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.19

- Top 1% of name-days: 374% of the gross P&L (18% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -1.23% against -1.07%).
- Against the market: long side 2.20% a year (Sharpe 0.47), short side -3.29% (Sharpe -0.92; positive = its names lagged the market); long share -203%. Raw: long 10.06%, short -11.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 164% | -1.75% | -0.90 | 0.27 |
| mid | -77% | 0.83% | 0.27 | 0.32 |
| high | 13% | -0.14% | -0.05 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.508% | -47.5% | 2014 |
| INHX@2004-06-04 |  | -0.325% | 30.4% | 40 |
| MVIS@2004-01-02 | MVIS | 0.166% | -15.5% | 232 |
| TNDM@2013-11-14 | TNDM | 0.144% | -13.4% | 903 |
| SPWRA@2008-09-30 | SPWR | 0.141% | -13.2% | 2331 |
| ENPH@2012-03-30 | ENPH | 0.140% | -13.1% | 989 |
| GPAC@2015-10-29 | PRPL | 0.139% | -13.0% | 442 |
| MGNX@2013-10-10 | MGNX | -0.130% | 12.1% | 1742 |
| TSLA@2010-06-29 | TSLA | 0.129% | -12.1% | 2517 |
| AVII@2004-01-02 | SRPT | 0.124% | -11.6% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01711 | 281.1% | 4.8092% | -45.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.02358 | 140.1% | -3.3041% | 31.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00760 | 199.7% | 1.5184% | -14.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.02071 | 61.6% | 1.2762% | -12.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00275 | 295.4% | -0.8124% | 7.6% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.02118 | 37.0% | -0.7842% | 7.3% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.02421 | -30.0% | -0.7259% | 6.8% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01366 | -48.4% | -0.6616% | 6.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00862 | 76.3% | -0.6578% | 6.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00468 | 130.4% | -0.6102% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.86

- Top 1% of name-days: 38% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe -0.93 (return a year -3.54% against -3.40%).
- Against the market: long side -0.48% a year (Sharpe -0.14), short side -2.92% (Sharpe -0.86; positive = its names lagged the market); long share 14%. Raw: long 7.40%, short -10.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | -1.93% | -1.14 | 0.27 |
| mid | 32% | -1.09% | -0.58 | 0.31 |
| high | 11% | -0.38% | -0.20 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.161% | -4.7% | 2014 |
| WATT@2014-03-28 | WATT | -0.126% | 3.7% | 669 |
| AVII@2004-01-02 | SRPT | -0.102% | 3.0% | 2328 |
| ZAGG@2009-11-10 | ZAGG | -0.098% | 2.9% | 856 |
| EXAS@2004-01-02 | EXAS | 0.094% | -2.8% | 2496 |
| IMGN@2004-01-02 | IMGN | -0.092% | 2.7% | 1508 |
| PRTA@2012-12-21 | PRTA | -0.085% | 2.5% | 1321 |
| SNTA@2007-02-06 | MDGL | -0.085% | 2.5% | 1319 |
| SGEN@2004-01-02 | SGEN | 0.077% | -2.3% | 2517 |
| CNCE@2014-02-13 | CNCE | -0.075% | 2.2% | 629 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00334 | 281.1% | 0.9391% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00321 | 230.9% | 0.7423% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00365 | 168.1% | -0.6128% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00304 | 199.7% | -0.6071% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00294 | 193.5% | -0.5685% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00343 | 145.0% | -0.4978% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00344 | 130.0% | 0.4469% | -1.3% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.00766 | 53.7% | -0.4116% | 1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00571 | 68.6% | 0.3915% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00291 | 130.4% | -0.3798% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.47 | -0.80 |

## Trials

Trials in this window, every evaluation counted: **58,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
