# r2_nw7_large_move_no_news_reversal__ctrl_all_up_hold42

Control for __up_hold42: every name with z[k] >= 2.5, news or not, held 42, against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.36 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.47 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.44 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.40 | 0.22 |
| residual Sharpe after momentum and reversal | 0.36 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.48 |
| rank IC x 100 | 0.02 | 0.26 |
| IC t-stat | 0.18 | 2.95 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.63 |
| Sharpe, gross, best-net half-life | 0.49 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.13 |
| best-net half-life | 5 | 10 |
| style R² | 0.33 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.49 | **0.36** | -0.07 | 0.12 | 0.12 |
| unsmoothed (h0) | 0.40 | 0.07 | -0.04 | 0.21 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.30 | 0.26 | -0.13 | 0.02 | 0.37 | -0.12 | -0.27 | 0.04 | -0.37 | 0.03 | 0.11 | -0.00 | 0.02 | 0.09 | 0.33 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.40 | -0.68% | 1.08% | 8.6% |
| 2 | -0.23 | 0.47 | -0.35% | 0.84% | 6.7% |
| 5 | -0.16 | 0.49 | -0.25% | 0.75% | 6.0% |
| 10 | -0.18 | 0.40 | -0.29% | 0.68% | 5.4% |
| 20 | -0.29 | 0.22 | -0.48% | 0.60% | 4.7% |
| 40 | -0.44 | -0.00 | -0.77% | 0.51% | 4.1% |
| 60 | -0.52 | -0.12 | -0.94% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | 0.02 | 0.01 | 0.01 | 0.00 | -0.01 | -0.00 | -0.00 | -0.04 | -0.04 | -0.05 | -0.05 | -0.06 | -0.07 | -0.07 | -0.09 | -0.10 | -0.13 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.36 | 0.62 | 1.33 | 0.32 | 1.36 | 0.62 |
| 2013 | -0.17 | -0.79 | -1.72 | -0.95 | -2.28 | -0.79 | -1.72 |
| 2014 | -0.25 | -0.46 | -1.23 | -1.01 | -2.09 | -0.46 | -1.23 |
| 2015 | -0.15 | -0.57 | -1.29 | -0.79 | -1.83 | -0.57 | -1.29 |
| 2016 | 0.20 | 0.60 | -0.15 | 0.64 | -0.40 | 0.60 | -0.15 |
| 2017 | 0.33 | 0.28 | -0.51 | 0.30 | -0.81 | 0.28 | -0.51 |
| 2018 | -0.03 | -1.12 | -1.92 | -0.89 | -1.98 | -1.12 | -1.92 |
| 2019 | 0.19 | 1.25 | 0.54 | 0.62 | -0.34 | 1.25 | 0.54 |
| 2020 | 0.47 | 2.28 | 1.82 | 2.24 | 1.75 | 2.28 | 1.82 |
| 2021 | -0.43 | 0.31 | -0.15 | -0.20 | -0.82 | 0.31 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.49

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.73% against 0.75%).
- Against the market: long side 0.76% a year (Sharpe 0.78), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.63%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.05% | 0.06 | 0.34 |
| mid | 52% | 0.39% | 0.49 | 0.34 |
| high | 42% | 0.31% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.064% | 8.5% | 2328 |
| APA@2004-01-02 | APA | 0.035% | 4.7% | 2496 |
| TLRY@2018-07-19 | TLRY | 0.035% | 4.6% | 588 |
| PBF@2012-12-13 | PBF | -0.031% | -4.1% | 1974 |
| WTW@2004-01-02 | WW | -0.030% | -4.0% | 2411 |
| PTLA@2013-05-22 |  | -0.027% | -3.6% | 1446 |
| GEB@2004-01-02 | INO | 0.026% | 3.4% | 1305 |
| KRA@2009-12-17 | KRA | -0.025% | -3.3% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.024% | 3.2% | 1595 |
| ICHR@2016-12-09 | ICHR | 0.023% | 3.0% | 1027 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2320% | 3.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00078 | 281.1% | 0.2201% | 2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00106 | 199.7% | 0.2112% | 2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00131 | 140.1% | -0.1830% | -2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00108 | 146.0% | -0.1579% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1224% | -1.6% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.00188 | -54.9% | 0.1033% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00068 | 151.2% | 0.1026% | 1.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00132 | 74.6% | -0.0984% | -1.3% |  |
| 2013-01-23 | MAPP@2007-10-05 | MAPP | -0.00162 | 58.6% | -0.0952% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 1% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.63% against 0.65%).
- Against the market: long side 0.68% a year (Sharpe 0.69), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 104%. Raw: long 8.55%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.10% | 0.13 | 0.34 |
| mid | 59% | 0.38% | 0.46 | 0.34 |
| high | 27% | 0.17% | 0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.046% | 7.0% | 2328 |
| TLRY@2018-07-19 | TLRY | 0.045% | 7.0% | 588 |
| WTW@2004-01-02 | WW | -0.034% | -5.2% | 2411 |
| ENPH@2012-03-30 | ENPH | 0.033% | 5.0% | 989 |
| CCXI@2012-02-08 | CCXI | 0.030% | 4.6% | 483 |
| MGNX@2013-10-10 | MGNX | -0.028% | -4.3% | 1742 |
| GME@2004-01-02 | GME | -0.027% | -4.1% | 2285 |
| MNTA@2004-06-22 |  | 0.026% | 4.0% | 2224 |
| EPZM@2013-05-31 | EPZM | -0.025% | -3.9% | 1784 |
| SGMO@2004-01-02 | SGMO | 0.025% | 3.8% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00133 | 140.1% | -0.1870% | -2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00063 | 295.4% | 0.1854% | 2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00084 | 199.7% | 0.1675% | 2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00058 | 281.1% | 0.1634% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1479% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1428% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00094 | 134.8% | -0.1263% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00078 | 151.2% | 0.1186% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00054 | 193.5% | -0.1044% | -1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00115 | 85.3% | -0.0983% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.02 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **54,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
