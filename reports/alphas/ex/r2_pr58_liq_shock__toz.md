# r2_pr58_liq_shock__toz

Turnover shock: the 21-session mean standardised against the 12 blocks before.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.99 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 13% / 3% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.20 |
| residual Sharpe after momentum and reversal | 0.99 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.46 |
| rank IC x 100 | -0.08 | -0.27 |
| IC t-stat | -1.06 | -3.12 |
| P&L t-stat, gross, unsmoothed | 1.23 | 0.65 |
| Sharpe, gross, best-net half-life | 0.81 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.81 | **0.99** | -0.11 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.39 | 0.43 | -0.07 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.08 | -0.19 | 0.03 | -0.05 | 0.07 | -0.30 | 0.03 | -0.22 | 0.29 | 0.28 | 0.24 | 0.27 | 0.24 | -0.22 | 0.31 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.39 | -1.16% | 1.51% | 12.0% |
| 2 | -0.50 | 0.35 | -0.75% | 1.02% | 8.1% |
| 5 | -0.40 | 0.31 | -0.61% | 0.83% | 6.6% |
| 10 | -0.23 | 0.37 | -0.35% | 0.67% | 5.3% |
| 20 | 0.02 | 0.52 | 0.04% | 0.53% | 4.2% |
| 40 | 0.27 | 0.71 | 0.44% | 0.43% | 3.4% |
| 60 | 0.41 | 0.81 | 0.65% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.06 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.04 | -0.04 | -0.03 | -0.01 | -0.00 | 0.02 | 0.02 | 0.04 | 0.05 | 0.07 | 0.09 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.45 | -0.13 | 1.14 | -0.34 | 0.45 | -0.13 |
| 2013 | 0.02 | -0.43 | -0.98 | -0.49 | -2.14 | -0.43 | -0.98 |
| 2014 | 0.11 | 1.04 | 0.55 | 0.13 | -1.17 | 1.04 | 0.55 |
| 2015 | 0.01 | -0.19 | -0.57 | 0.66 | -0.59 | -0.19 | -0.57 |
| 2016 | -0.14 | 2.83 | 2.40 | 1.28 | -0.07 | 2.83 | 2.40 |
| 2017 | -0.31 | 0.91 | 0.34 | -0.21 | -1.76 | 0.91 | 0.34 |
| 2018 | -0.34 | -0.16 | -0.64 | -0.39 | -1.80 | -0.16 | -0.64 |
| 2019 | -0.22 | 1.08 | 0.57 | 0.47 | -1.13 | 1.08 | 0.57 |
| 2020 | -0.54 | 0.56 | 0.30 | -0.84 | -1.51 | 0.56 | 0.30 |
| 2021 | 0.54 | 2.09 | 1.74 | 2.25 | 1.42 | 2.09 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.81

- Top 1% of name-days: 27% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.23% against 1.30%).
- Against the market: long side 0.83% a year (Sharpe 0.89), short side 0.49% (Sharpe 0.46; positive = its names lagged the market); long share 63%. Raw: long 8.69%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.29% | -0.19 | 0.34 |
| mid | 70% | 0.91% | 0.79 | 0.34 |
| high | 52% | 0.68% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.071% | 5.4% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.060% | 4.6% | 2014 |
| NFLX@2004-01-02 | NFLX | -0.050% | -3.9% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.046% | -3.5% | 2415 |
| SHOP@2015-05-21 | SHOP | 0.039% | 3.0% | 1106 |
| STMP@2004-01-02 |  | -0.036% | -2.8% | 2369 |
| TDSC@2004-01-02 | DDD | 0.035% | 2.7% | 2336 |
| KRA@2009-12-17 | KRA | 0.033% | 2.5% | 2414 |
| UBNT@2011-10-14 | UI | -0.032% | -2.4% | 2307 |
| INGN@2014-02-14 | INGN | -0.032% | -2.4% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00174 | 281.1% | 0.4894% | 3.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00184 | 168.1% | -0.3101% | -2.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00212 | 86.9% | 0.1839% | 1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00157 | 112.4% | -0.1766% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1610% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1432% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1409% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00126 | 110.5% | 0.1396% | 1.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00159 | 86.9% | -0.1383% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00066 | 199.7% | 0.1324% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 121% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.54% against 0.60%).
- Against the market: long side 0.65% a year (Sharpe 0.76), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 105%. Raw: long 8.50%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.07% | 0.05 | 0.33 |
| mid | 35% | 0.21% | 0.24 | 0.33 |
| high | 54% | 0.32% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.036% | 6.0% | 2014 |
| GME@2004-01-02 | GME | 0.036% | 6.0% | 2285 |
| STMP@2004-01-02 |  | -0.035% | -5.9% | 2357 |
| APA@2004-01-02 | APA | 0.032% | 5.3% | 2496 |
| SAM@2004-01-02 | SAM | -0.031% | -5.3% | 2416 |
| RH@2012-11-02 | RH | -0.030% | -5.0% | 2055 |
| NVAX@2004-01-02 | NVAX | -0.029% | -4.8% | 985 |
| PANL@2004-01-02 | OLED | -0.028% | -4.7% | 2411 |
| TLRY@2018-07-19 | TLRY | 0.028% | 4.7% | 588 |
| PBF@2012-12-13 | PBF | 0.027% | 4.6% | 1912 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00089 | 281.1% | 0.2515% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00112 | 168.1% | -0.1887% | -3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00127 | 146.0% | -0.1861% | -3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 130.4% | 0.1633% | 2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1578% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1366% | 2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1359% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1251% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1248% | 2.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00114 | 106.0% | -0.1211% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.22 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **37,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
